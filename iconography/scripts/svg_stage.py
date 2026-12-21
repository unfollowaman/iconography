#!/usr/bin/env python3
"""Controlled SVG staging, preflight validation, atomic commit, and rollback utility.

Stdlib-only, offline, zero third-party dependencies.
Enforces:
- Strict item_id validation and workspace/stage path containment
- Fail-closed explicit overwrite authorization
- TOCTOU baseline SHA-256 verification before replacement
- Same-directory temp file + fsync + os.replace() per-file swap
- Backward compensating rollback on mid-commit I/O failure
- Sentinel-guarded stage cleanup
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import argparse
import base64
import binascii
import hashlib
import json
import os
import shutil
import tempfile
import time
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

_SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

import svg_audit  # noqa: E402

TOOL_NAME = "svg_stage"
RECEIPT_FILENAME = "_stage_receipt.json"
LEDGER_FILENAME = "_commit_ledger.json"
COMMIT_GUARANTEE = "per-file-os-replace-only (no multi-file OS transaction)"

# OUT-03 10-token ledger statuses
LEDGER_STATUSES = (
    "PENDING",
    "VALIDATED",
    "BLOCKED",
    "AUTHORIZED",
    "COMMITTED",
    "SKIPPED",
    "FAILED_PREFLIGHT",
    "ABORTED_NO_WRITE",
    "ROLLED_BACK",
    "ROLLBACK_FAILED",
)


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: str) -> Optional[str]:
    if not os.path.exists(path):
        return None
    raw = svg_audit.read_bounded_bytes(path, max(svg_audit.MAX_INPUT_BYTES, 16 * 1024 * 1024))
    return _sha256_bytes(raw)


def _norm_key(path: str) -> str:
    return os.path.normcase(os.path.realpath(os.path.abspath(path)))


def _decode_candidate_bytes(entry: Dict[str, Any], workspace_root: str) -> Tuple[bytes, str]:
    """Extract candidate bytes from either 'candidate_bytes' or 'candidate_path'."""
    has_bytes = "candidate_bytes" in entry and entry["candidate_bytes"] is not None
    has_path = "candidate_path" in entry and entry["candidate_path"] is not None
    if has_bytes == has_path:
        raise svg_audit.AuditAbort(
            "TYPE_MISMATCH",
            "Manifest item must specify exactly one of 'candidate_bytes' or 'candidate_path'.",
            target=str(entry.get("item_id", "")),
        )
    if has_bytes:
        val = entry["candidate_bytes"]
        if isinstance(val, (bytes, bytearray)):
            return bytes(val), "<candidate_bytes>"
        if isinstance(val, str):
            enc = str(entry.get("candidate_encoding", "utf-8")).lower()
            if enc == "base64":
                try:
                    return base64.b64decode(val, validate=True), "<candidate_bytes:base64>"
                except (binascii.Error, ValueError) as exc:
                    raise svg_audit.AuditAbort("TYPE_MISMATCH", f"Invalid base64 candidate_bytes: {exc}") from exc
            return val.encode("utf-8"), "<candidate_bytes:utf-8>"
        raise svg_audit.AuditAbort("TYPE_MISMATCH", "'candidate_bytes' must be a string or bytes.")

    cpath = str(entry["candidate_path"])
    resolved = svg_audit.resolve_contained_path(cpath, workspace_root, must_exist=True, expect_file=True)
    raw = svg_audit.read_bounded_bytes(resolved, svg_audit.MAX_INPUT_BYTES)
    return raw, resolved


def _ensure_stage_dir(stage_dir: Optional[str]) -> str:
    if stage_dir is None:
        return tempfile.mkdtemp(prefix="iconography-stage-")
    svg_audit.validate_lexical_path(stage_dir)
    if svg_audit.is_reparse_or_symlink(stage_dir):
        raise svg_audit.AuditAbort("PATH_VIOLATION", f"Stage directory cannot be a symlink/reparse point: '{stage_dir}'.")
    abs_stage = os.path.abspath(stage_dir)
    svg_audit.check_ancestors_no_reparse(abs_stage)
    os.makedirs(abs_stage, mode=0o700, exist_ok=True)
    if not os.path.isdir(abs_stage):
        raise svg_audit.AuditAbort("PATH_VIOLATION", f"Stage path is not a directory: '{stage_dir}'.")
    return abs_stage


def _write_file_fsync(path: str, data: bytes) -> None:
    parent = os.path.dirname(path) or "."
    fd, tmp_name = tempfile.mkstemp(prefix=".iconography-tmp-", dir=parent)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_name, path)
    except Exception:
        if os.path.exists(tmp_name):
            try:
                os.unlink(tmp_name)
            except OSError:
                pass
        raise


def stage_validate(
    manifest: Dict[str, Any],
    *,
    workspace_root: str,
    stage_dir: Optional[str] = None,
    allow_companion_raster: bool = False,
    allow_w3c_doctype_strip: bool = False,
    profile: str = "p1",
    baseline: str = "auto",
) -> Dict[str, Any]:
    """Validate candidate assets and copy them into an isolated stage directory (0 live touches)."""
    try:
        ws_real = svg_audit.resolve_contained_path(workspace_root, None, must_exist=True, expect_file=False)
        items_raw = manifest.get("items")
        if not isinstance(items_raw, list) or not items_raw:
            raise svg_audit.AuditAbort("TYPE_MISMATCH", "Manifest must contain a non-empty 'items' array.")
        if len(items_raw) > svg_audit.MAX_BATCH_FILES:
            raise svg_audit.AuditAbort(
                "RESOURCE_LIMIT_EXCEEDED",
                f"Manifest item count ({len(items_raw)}) exceeds ceiling of {svg_audit.MAX_BATCH_FILES}.",
            )
        resolved_stage = _ensure_stage_dir(stage_dir)
    except svg_audit.AuditAbort as exc:
        return {
            "schema_version": svg_audit.SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "subcommand": "stage-validate",
            "status": "BLOCKED_PRECONDITION",
            "error_code": exc.error_code,
            "exit_code": svg_audit.EXIT_BLOCKED,
            "live_files_touched": 0,
            "stage_dir": None,
            "receipt_path": None,
            "commit_guarantee": COMMIT_GUARANTEE,
            "items": [],
            "message": exc.message,
        }

    seen_ids: Set[str] = set()
    seen_targets: Set[str] = set()
    receipt_items: List[Dict[str, Any]] = []
    valid_count = 0
    blocked_count = 0

    for entry in items_raw:
        if not isinstance(entry, dict):
            return {
                "schema_version": svg_audit.SCHEMA_VERSION,
                "tool": TOOL_NAME,
                "subcommand": "stage-validate",
                "status": "BLOCKED_PRECONDITION",
                "error_code": "TYPE_MISMATCH",
                "exit_code": svg_audit.EXIT_BLOCKED,
                "live_files_touched": 0,
                "stage_dir": resolved_stage,
                "receipt_path": None,
                "commit_guarantee": COMMIT_GUARANTEE,
                "items": [],
                "message": "Each manifest item must be a JSON object.",
            }
        item_id = str(entry.get("item_id", ""))
        if not svg_audit.ITEM_ID_RE.match(item_id):
            return {
                "schema_version": svg_audit.SCHEMA_VERSION,
                "tool": TOOL_NAME,
                "subcommand": "stage-validate",
                "status": "BLOCKED_PRECONDITION",
                "error_code": "PATH_VIOLATION",
                "exit_code": svg_audit.EXIT_BLOCKED,
                "live_files_touched": 0,
                "stage_dir": resolved_stage,
                "receipt_path": None,
                "commit_guarantee": COMMIT_GUARANTEE,
                "items": [],
                "message": f"Invalid item_id '{item_id}'; must match ^[A-Za-z0-9_-]{{1,64}}$.",
            }
        if item_id in seen_ids:
            return {
                "schema_version": svg_audit.SCHEMA_VERSION,
                "tool": TOOL_NAME,
                "subcommand": "stage-validate",
                "status": "BLOCKED_PRECONDITION",
                "error_code": "TYPE_MISMATCH",
                "exit_code": svg_audit.EXIT_BLOCKED,
                "live_files_touched": 0,
                "stage_dir": resolved_stage,
                "receipt_path": None,
                "commit_guarantee": COMMIT_GUARANTEE,
                "items": [],
                "message": f"Duplicate item_id '{item_id}' in manifest.",
            }
        seen_ids.add(item_id)

        target_raw = str(entry.get("target_path", ""))
        try:
            resolved_target = svg_audit.resolve_contained_path(
                target_raw, ws_real, must_exist=False, expect_file=True
            )
            t_key = _norm_key(resolved_target)
            if t_key in seen_targets:
                raise svg_audit.AuditAbort("TYPE_MISMATCH", f"Duplicate target_path '{target_raw}' in manifest.")
            seen_targets.add(t_key)

            ext = os.path.splitext(resolved_target)[1].lower()
            is_raster = bool(entry.get("is_companion_raster", False)) or ext in (".png", ".webp")
            allowed_exts = {".svg", ".png", ".webp"} if allow_companion_raster else {".svg"}
            svg_audit.check_extension_allowed(resolved_target, allowed_exts=allowed_exts)

            raw_bytes, source_label = _decode_candidate_bytes(entry, ws_real)
            cand_sha = _sha256_bytes(raw_bytes)
            existing_sha = _sha256_file(resolved_target)
            expected_sha = entry.get("expected_baseline_sha256")
            if expected_sha is None:
                expected_sha = existing_sha

            if is_raster and ext in (".png", ".webp"):
                if not allow_companion_raster:
                    raise svg_audit.AuditAbort(
                        "TYPE_MISMATCH",
                        "Companion raster staging requires --allow-companion-raster.",
                        target=resolved_target,
                    )
                sniffed = svg_audit.sniff_raster_magic(raw_bytes)
                want = "png" if ext == ".png" else "webp"
                if sniffed != want:
                    raise svg_audit.AuditAbort(
                        "TYPE_MISMATCH",
                        f"Companion raster magic bytes do not match expected {want.upper()} format.",
                        target=resolved_target,
                    )
                audit_verdict = "CLEAN"
                audit_ok = True
                audit_findings: List[Dict[str, Any]] = []
                audit_hazards: List[Dict[str, Any]] = []
            else:
                item_mode = str(entry.get("mode", manifest.get("mode", "create")))
                if item_mode not in svg_audit.VALID_MODES:
                    item_mode = "create"
                item_profile = str(entry.get("profile", profile))
                if item_profile not in svg_audit.VALID_PROFILES:
                    item_profile = profile
                res = svg_audit.audit_svg_bytes(
                    raw_bytes,
                    file_label=resolved_target,
                    workspace_root=ws_real,
                    profile=item_profile,
                    baseline=baseline,
                    mode=item_mode,
                    allow_w3c_doctype_strip=allow_w3c_doctype_strip,
                )
                audit_verdict = res.get("asset_audit_verdict")
                audit_hazards = res.get("hazards", [])
                audit_findings = res.get("findings", [])
                audit_ok = (res.get("status") == "OK" and not audit_hazards)

            staged_filename = f"{item_id}{ext}"
            staged_path = os.path.join(resolved_stage, staged_filename)
            if audit_ok:
                _write_file_fsync(staged_path, raw_bytes)
                valid_count += 1
                ledger_status = "VALIDATED"
                error_code = None
                err_msg = None
            else:
                blocked_count += 1
                staged_path = None  # type: ignore[assignment]
                ledger_status = "FAILED_PREFLIGHT"
                error_code = "VALIDATION_FAILED"
                err_msg = f"Asset audit verdict={audit_verdict} ({len(audit_findings)} finding(s), {len(audit_hazards)} hazard(s))."

            receipt_items.append({
                "item_id": item_id,
                "target_path": resolved_target,
                "source_label": source_label,
                "extension": ext,
                "is_companion_raster": is_raster and ext in (".png", ".webp"),
                "staged_file": staged_path,
                "candidate_sha256": cand_sha,
                "candidate_bytes": len(raw_bytes),
                "target_existed_at_stage": existing_sha is not None,
                "expected_baseline_sha256": expected_sha,
                "validation_ok": audit_ok,
                "asset_audit_verdict": audit_verdict,
                "ledger_status": ledger_status,
                "error_code": error_code,
                "message": err_msg,
                "finding_count": len(audit_findings),
                "hazard_count": len(audit_hazards),
            })
        except svg_audit.AuditAbort as exc:
            blocked_count += 1
            receipt_items.append({
                "item_id": item_id,
                "target_path": target_raw,
                "staged_file": None,
                "candidate_sha256": None,
                "target_existed_at_stage": False,
                "expected_baseline_sha256": None,
                "validation_ok": False,
                "asset_audit_verdict": None,
                "ledger_status": "BLOCKED",
                "error_code": exc.error_code,
                "message": exc.message,
                "finding_count": 0,
                "hazard_count": 0,
            })

    receipt_path = os.path.join(resolved_stage, RECEIPT_FILENAME)
    receipt = {
        "schema_version": svg_audit.SCHEMA_VERSION,
        "tool": TOOL_NAME,
        "workspace_root": ws_real,
        "stage_dir": resolved_stage,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "allow_companion_raster": allow_companion_raster,
        "commit_guarantee": COMMIT_GUARANTEE,
        "valid_count": valid_count,
        "blocked_count": blocked_count,
        "items": receipt_items,
    }
    _write_file_fsync(receipt_path, json.dumps(receipt, indent=2).encode("utf-8"))

    all_ok = blocked_count == 0
    return {
        "schema_version": svg_audit.SCHEMA_VERSION,
        "tool": TOOL_NAME,
        "subcommand": "stage-validate",
        "status": "OK" if all_ok else "DEFECTS_FOUND",
        "error_code": None if all_ok else "VALIDATION_FAILED",
        "exit_code": svg_audit.EXIT_OK if all_ok else svg_audit.EXIT_FINDINGS,
        "live_files_touched": 0,
        "stage_dir": resolved_stage,
        "receipt_path": receipt_path,
        "valid_count": valid_count,
        "blocked_count": blocked_count,
        "commit_guarantee": COMMIT_GUARANTEE,
        "items": receipt_items,
    }


def _resolve_authorized_overwrites(
    authorized_targets: Optional[Sequence[str]],
    workspace_root: str,
) -> Set[str]:
    out: Set[str] = set()
    if not authorized_targets:
        return out
    for raw in authorized_targets:
        if not raw or not str(raw).strip():
            continue
        try:
            res = svg_audit.resolve_contained_path(str(raw), workspace_root, must_exist=False, expect_file=True)
            out.add(_norm_key(res))
        except svg_audit.AuditAbort:
            # Invalid entry never authorizes anything
            continue
    return out


def commit_stage(
    stage_dir: str,
    *,
    workspace_root: str,
    policy: str = "atomic-all",
    confirm_partial_commit: bool = False,
    authorized_overwrite_targets: Optional[Sequence[str]] = None,
    _inject_fail_after: Optional[int] = None,
    _inject_rollback_fail: bool = False,
) -> Dict[str, Any]:
    """Commit validated staged items to workspace using per-file os.replace() + rollback."""
    if policy not in ("atomic-all", "commit-valid-with-ledger"):
        return {
            "schema_version": svg_audit.SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "subcommand": "commit",
            "status": "BLOCKED_PRECONDITION",
            "error_code": "INVALID_POLICY",
            "exit_code": svg_audit.EXIT_USAGE,
            "commit_guarantee": COMMIT_GUARANTEE,
            "committed_count": 0,
            "message": f"Unsupported policy '{policy}'.",
        }

    try:
        ws_real = svg_audit.resolve_contained_path(workspace_root, None, must_exist=True, expect_file=False)
        svg_audit.validate_lexical_path(stage_dir)
        if svg_audit.is_reparse_or_symlink(stage_dir):
            raise svg_audit.AuditAbort("PATH_VIOLATION", f"Stage directory is a symlink/reparse point: '{stage_dir}'.")
        abs_stage = os.path.abspath(stage_dir)
        svg_audit.check_ancestors_no_reparse(abs_stage)
        receipt_path = os.path.join(abs_stage, RECEIPT_FILENAME)
        if not os.path.isfile(receipt_path) or svg_audit.is_reparse_or_symlink(receipt_path):
            raise svg_audit.AuditAbort("PATH_VIOLATION", f"Missing or unsafe stage receipt '{RECEIPT_FILENAME}'.")
        receipt = json.loads(svg_audit.read_bounded_bytes(receipt_path, svg_audit.MAX_INPUT_BYTES).decode("utf-8"))
        if not isinstance(receipt, dict) or not isinstance(receipt.get("items"), list):
            raise svg_audit.AuditAbort("TYPE_MISMATCH", "Malformed stage receipt schema.")
    except (svg_audit.AuditAbort, json.JSONDecodeError, UnicodeDecodeError) as exc:
        code = exc.error_code if isinstance(exc, svg_audit.AuditAbort) else "TYPE_MISMATCH"
        msg = exc.message if isinstance(exc, svg_audit.AuditAbort) else str(exc)
        return {
            "schema_version": svg_audit.SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "subcommand": "commit",
            "status": "BLOCKED_PRECONDITION",
            "error_code": code,
            "exit_code": svg_audit.EXIT_BLOCKED,
            "commit_guarantee": COMMIT_GUARANTEE,
            "committed_count": 0,
            "message": msg,
        }

    authorized_set = _resolve_authorized_overwrites(authorized_overwrite_targets, ws_real)
    items: List[Dict[str, Any]] = receipt["items"]
    ledger_entries: List[Dict[str, Any]] = []
    ready_to_commit: List[Tuple[Dict[str, Any], bytes, Optional[bytes], bool]] = []
    preflight_failures = 0

    # Phase 1: Preflight ALL items before ANY live write (Halt-Before-First-Overwrite)
    for item in items:
        item_id = str(item.get("item_id", ""))
        target_raw = str(item.get("target_path", ""))
        staged_raw = item.get("staged_file")
        if not item.get("validation_ok") or not staged_raw:
            preflight_failures += 1
            ledger_entries.append({
                "item_id": item_id,
                "target_path": target_raw,
                "status": "FAILED_PREFLIGHT",
                "error_code": item.get("error_code") or "VALIDATION_FAILED",
                "message": item.get("message") or "Item failed stage validation.",
            })
            continue

        try:
            if not svg_audit.ITEM_ID_RE.match(item_id):
                raise svg_audit.AuditAbort("PATH_VIOLATION", f"Invalid receipt item_id '{item_id}'.")
            resolved_target = svg_audit.resolve_contained_path(
                target_raw, ws_real, must_exist=False, expect_file=True
            )
            # Strictly verify staged_file is contained inside stage_dir (no symlink escape)
            resolved_staged = svg_audit.resolve_contained_path(
                str(staged_raw), abs_stage, must_exist=True, expect_file=True
            )
            staged_bytes = svg_audit.read_bounded_bytes(
                resolved_staged, max(svg_audit.MAX_INPUT_BYTES, 16 * 1024 * 1024)
            )
            actual_cand_sha = _sha256_bytes(staged_bytes)
            if actual_cand_sha != item.get("candidate_sha256"):
                raise svg_audit.AuditAbort(
                    "HASH_MISMATCH",
                    f"Staged file integrity mismatch for '{item_id}'.",
                    target=resolved_staged,
                )

            target_exists = os.path.exists(resolved_target)
            backup_bytes: Optional[bytes] = None
            if target_exists:
                if svg_audit.is_reparse_or_symlink(resolved_target):
                    raise svg_audit.AuditAbort(
                        "PATH_VIOLATION",
                        f"Refusing to overwrite symlink/reparse target '{resolved_target}'.",
                    )
                if _norm_key(resolved_target) not in authorized_set:
                    raise svg_audit.AuditAbort(
                        "OVERWRITE_UNAUTHORIZED",
                        f"Overwrite of existing file '{resolved_target}' requires explicit --authorized-overwrite-targets entry.",
                        target=resolved_target,
                    )
                backup_bytes = svg_audit.read_bounded_bytes(
                    resolved_target, max(svg_audit.MAX_INPUT_BYTES, 16 * 1024 * 1024)
                )
                live_sha = _sha256_bytes(backup_bytes)
                expected_sha = item.get("expected_baseline_sha256")
                if expected_sha is None or live_sha != expected_sha:
                    raise svg_audit.AuditAbort(
                        "HASH_MISMATCH",
                        f"TOCTOU baseline hash mismatch on '{resolved_target}'.",
                        target=resolved_target,
                    )
            elif item.get("expected_baseline_sha256") is not None:
                raise svg_audit.AuditAbort(
                    "HASH_MISMATCH",
                    f"Expected baseline file '{resolved_target}' no longer exists.",
                    target=resolved_target,
                )

            ready_to_commit.append((
                {**item, "target_path": resolved_target, "staged_file": resolved_staged},
                staged_bytes,
                backup_bytes,
                target_exists,
            ))
            ledger_entries.append({
                "item_id": item_id,
                "target_path": resolved_target,
                "status": "AUTHORIZED" if target_exists else "VALIDATED",
                "error_code": None,
                "message": "Ready for commit.",
            })
        except svg_audit.AuditAbort as exc:
            preflight_failures += 1
            ledger_entries.append({
                "item_id": item_id,
                "target_path": target_raw,
                "status": "BLOCKED",
                "error_code": exc.error_code,
                "message": exc.message,
            })

    ledger_path = os.path.join(abs_stage, LEDGER_FILENAME)

    # Enforce Halt-Before-First-Overwrite on atomic-all
    if policy == "atomic-all" and preflight_failures > 0:
        for le in ledger_entries:
            if le["status"] in ("VALIDATED", "AUTHORIZED"):
                le["status"] = "ABORTED_NO_WRITE"
        _write_file_fsync(ledger_path, json.dumps({
            "schema_version": svg_audit.SCHEMA_VERSION,
            "policy": policy,
            "commit_guarantee": COMMIT_GUARANTEE,
            "items": ledger_entries,
        }, indent=2).encode("utf-8"))
        return {
            "schema_version": svg_audit.SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "subcommand": "commit",
            "status": "BLOCKED_PRECONDITION",
            "error_code": "PREFLIGHT_ABORT",
            "exit_code": svg_audit.EXIT_BLOCKED,
            "commit_guarantee": COMMIT_GUARANTEE,
            "committed_count": 0,
            "failed_count": preflight_failures,
            "rollback_incomplete": False,
            "ledger_path": ledger_path,
            "items": ledger_entries,
        }

    # Partial commit requires explicit confirmation
    if policy == "commit-valid-with-ledger" and preflight_failures > 0:
        if not ready_to_commit or not confirm_partial_commit:
            for le in ledger_entries:
                if le["status"] in ("VALIDATED", "AUTHORIZED"):
                    le["status"] = "SKIPPED"
            _write_file_fsync(ledger_path, json.dumps({
                "schema_version": svg_audit.SCHEMA_VERSION,
                "policy": policy,
                "commit_guarantee": COMMIT_GUARANTEE,
                "items": ledger_entries,
            }, indent=2).encode("utf-8"))
            return {
                "schema_version": svg_audit.SCHEMA_VERSION,
                "tool": TOOL_NAME,
                "subcommand": "commit",
                "status": "BLOCKED_PRECONDITION",
                "error_code": "PARTIAL_COMMIT_UNCONFIRMED" if ready_to_commit else "PREFLIGHT_ABORT",
                "exit_code": svg_audit.EXIT_BLOCKED,
                "commit_guarantee": COMMIT_GUARANTEE,
                "committed_count": 0,
                "failed_count": preflight_failures,
                "rollback_incomplete": False,
                "ledger_path": ledger_path,
                "items": ledger_entries,
            }

    # Commit step: Same-dir temp + fsync + os.replace() with backward compensating rollback
    committed_stack: List[Tuple[str, Optional[bytes], bool, str]] = []
    ledger_by_id = {le["item_id"]: le for le in ledger_entries}
    io_error_msg: Optional[str] = None
    rollback_incomplete = False

    try:
        for idx, (meta, new_bytes, backup_bytes, existed) in enumerate(ready_to_commit):
            if _inject_fail_after is not None and idx >= _inject_fail_after:
                raise OSError(f"Simulated mid-commit I/O failure at item index {idx}.")
            target_path = meta["target_path"]
            parent = os.path.dirname(target_path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            _write_file_fsync(target_path, new_bytes)
            committed_stack.append((target_path, backup_bytes, existed, meta["item_id"]))
            ledger_by_id[meta["item_id"]]["status"] = "COMMITTED"
    except OSError as exc:
        io_error_msg = str(exc)
        # Backward compensating rollback
        for target_path, backup_bytes, existed, item_id in reversed(committed_stack):
            try:
                if _inject_rollback_fail:
                    raise OSError("Simulated rollback failure.")
                if existed and backup_bytes is not None:
                    _write_file_fsync(target_path, backup_bytes)
                elif not existed and os.path.exists(target_path):
                    os.unlink(target_path)
                ledger_by_id[item_id]["status"] = "ROLLED_BACK"
            except OSError as rb_exc:
                rollback_incomplete = True
                ledger_by_id[item_id]["status"] = "ROLLBACK_FAILED"
                ledger_by_id[item_id]["message"] = f"Rollback failed: {rb_exc}"

        _write_file_fsync(ledger_path, json.dumps({
            "schema_version": svg_audit.SCHEMA_VERSION,
            "policy": policy,
            "commit_guarantee": COMMIT_GUARANTEE,
            "rollback_incomplete": rollback_incomplete,
            "items": ledger_entries,
        }, indent=2).encode("utf-8"))
        return {
            "schema_version": svg_audit.SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "subcommand": "commit",
            "status": "IO_COMMIT_ABORTED",
            "error_code": "ROLLBACK_FAILED" if rollback_incomplete else "IO_COMMIT_ABORTED",
            "exit_code": svg_audit.EXIT_IO_FAILED,
            "commit_guarantee": COMMIT_GUARANTEE,
            "committed_count": 0 if not rollback_incomplete else len(committed_stack),
            "rolled_back_count": sum(1 for le in ledger_entries if le["status"] == "ROLLED_BACK"),
            "rollback_incomplete": rollback_incomplete,
            "ledger_path": ledger_path,
            "message": io_error_msg,
            "items": ledger_entries,
        }

    # Write final OUT-03 ledger
    _write_file_fsync(ledger_path, json.dumps({
        "schema_version": svg_audit.SCHEMA_VERSION,
        "policy": policy,
        "commit_guarantee": COMMIT_GUARANTEE,
        "items": ledger_entries,
    }, indent=2).encode("utf-8"))

    committed_count = len(committed_stack)
    if preflight_failures > 0 and committed_count > 0:
        return {
            "schema_version": svg_audit.SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "subcommand": "commit",
            "status": "COMPLETED_PARTIAL",
            "error_code": None,
            "exit_code": svg_audit.EXIT_PARTIAL,
            "commit_guarantee": COMMIT_GUARANTEE,
            "committed_count": committed_count,
            "failed_count": preflight_failures,
            "rollback_incomplete": False,
            "ledger_path": ledger_path,
            "items": ledger_entries,
        }

    return {
        "schema_version": svg_audit.SCHEMA_VERSION,
        "tool": TOOL_NAME,
        "subcommand": "commit",
        "status": "OK",
        "error_code": None,
        "exit_code": svg_audit.EXIT_OK,
        "commit_guarantee": COMMIT_GUARANTEE,
        "committed_count": committed_count,
        "failed_count": 0,
        "rollback_incomplete": False,
        "ledger_path": ledger_path,
        "items": ledger_entries,
    }


def cleanup_stage(stage_dir: str) -> Dict[str, Any]:
    """Sentinel-gated removal of a staging directory containing _stage_receipt.json."""
    try:
        svg_audit.validate_lexical_path(stage_dir)
        if svg_audit.is_reparse_or_symlink(stage_dir):
            raise svg_audit.AuditAbort("PATH_VIOLATION", f"Refusing to remove symlink/reparse path '{stage_dir}'.")
        abs_stage = os.path.abspath(stage_dir)
        svg_audit.check_ancestors_no_reparse(abs_stage)
        if not os.path.isdir(abs_stage):
            raise svg_audit.AuditAbort("PATH_VIOLATION", f"Stage directory does not exist: '{stage_dir}'.")
        receipt = os.path.join(abs_stage, RECEIPT_FILENAME)
        if not os.path.isfile(receipt) or svg_audit.is_reparse_or_symlink(receipt):
            raise svg_audit.AuditAbort(
                "PATH_VIOLATION",
                f"Refusing to remove unverified directory lacking {RECEIPT_FILENAME}.",
            )
        shutil.rmtree(abs_stage)
        return {
            "schema_version": svg_audit.SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "subcommand": "cleanup-stage",
            "status": "OK",
            "error_code": None,
            "exit_code": svg_audit.EXIT_OK,
            "removed_dir": abs_stage,
        }
    except svg_audit.AuditAbort as exc:
        return {
            "schema_version": svg_audit.SCHEMA_VERSION,
            "tool": TOOL_NAME,
            "subcommand": "cleanup-stage",
            "status": "BLOCKED_PRECONDITION",
            "error_code": exc.error_code,
            "exit_code": svg_audit.EXIT_BLOCKED,
            "removed_dir": None,
            "message": exc.message,
        }


def _emit(result: Dict[str, Any], as_json: bool) -> int:
    if as_json:
        sys.stdout.write(json.dumps(result, indent=2) + "\n")
    else:
        sys.stdout.write(
            f"[{TOOL_NAME} {result.get('subcommand')}] status={result.get('status')} "
            f"exit={result.get('exit_code')}\n"
        )
        if result.get("stage_dir"):
            sys.stdout.write(f"  stage_dir: {result['stage_dir']}\n")
        if result.get("removed_dir"):
            sys.stdout.write(f"  removed_dir: {result['removed_dir']}\n")
        if result.get("error_code"):
            sys.stdout.write(f"  error_code: {result['error_code']} {result.get('message', '')}\n")
    return int(result.get("exit_code", svg_audit.EXIT_OK))


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="svg_stage.py", description="Controlled SVG staging and atomic commit utility.")
    sub = p.add_subparsers(dest="subcommand", required=True)

    sv = sub.add_parser("stage-validate", help="Stage and validate candidates without touching live targets.")
    sv.add_argument("--manifest", required=True, help="JSON manifest describing candidate items.")
    sv.add_argument("--workspace-root", required=True)
    sv.add_argument("--stage-dir", default=None)
    sv.add_argument("--allow-companion-raster", action="store_true")
    sv.add_argument("--allow-w3c-doctype-strip", action="store_true")
    sv.add_argument("--profile", choices=svg_audit.VALID_PROFILES, default="p1")
    sv.add_argument("--baseline", choices=svg_audit.VALID_BASELINES, default="auto")
    sv.add_argument("--json", action="store_true")

    sc = sub.add_parser("commit", help="Commit a validated stage directory to workspace targets.")
    sc.add_argument("--stage-dir", required=True)
    sc.add_argument("--workspace-root", required=True)
    sc.add_argument("--policy", choices=("atomic-all", "commit-valid-with-ledger"), default="atomic-all")
    sc.add_argument("--confirm-partial-commit", action="store_true")
    sc.add_argument("--authorized-overwrite-targets", nargs="*", default=None)
    sc.add_argument("--json", action="store_true")

    cl = sub.add_parser("cleanup-stage", help="Sentinel-gated removal of a staging directory.")
    cl.add_argument("stage_dir")
    cl.add_argument("--json", action="store_true")
    return p


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = _build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        code = exc.code if isinstance(exc.code, int) else svg_audit.EXIT_USAGE
        return svg_audit.EXIT_OK if code == 0 else svg_audit.EXIT_USAGE

    if args.subcommand == "stage-validate":
        try:
            m_raw = svg_audit.read_bounded_bytes(args.manifest, svg_audit.MAX_INPUT_BYTES)
            manifest = json.loads(m_raw.decode("utf-8"))
            if not isinstance(manifest, dict):
                raise svg_audit.AuditAbort("TYPE_MISMATCH", "Manifest root must be a JSON object.")
        except (svg_audit.AuditAbort, json.JSONDecodeError, UnicodeDecodeError) as exc:
            err_code = exc.error_code if isinstance(exc, svg_audit.AuditAbort) else "TYPE_MISMATCH"
            res = {
                "schema_version": svg_audit.SCHEMA_VERSION,
                "tool": TOOL_NAME,
                "subcommand": "stage-validate",
                "status": "BLOCKED_PRECONDITION",
                "error_code": err_code,
                "exit_code": svg_audit.EXIT_BLOCKED,
                "live_files_touched": 0,
                "message": str(exc),
            }
            return _emit(res, args.json)
        res = stage_validate(
            manifest,
            workspace_root=args.workspace_root,
            stage_dir=args.stage_dir,
            allow_companion_raster=args.allow_companion_raster,
            allow_w3c_doctype_strip=args.allow_w3c_doctype_strip,
            profile=args.profile,
            baseline=args.baseline,
        )
        return _emit(res, args.json)

    if args.subcommand == "commit":
        res = commit_stage(
            args.stage_dir,
            workspace_root=args.workspace_root,
            policy=args.policy,
            confirm_partial_commit=args.confirm_partial_commit,
            authorized_overwrite_targets=args.authorized_overwrite_targets,
        )
        return _emit(res, args.json)

    if args.subcommand == "cleanup-stage":
        res = cleanup_stage(args.stage_dir)
        return _emit(res, args.json)

    return svg_audit.EXIT_USAGE


if __name__ == "__main__":
    raise SystemExit(main())
