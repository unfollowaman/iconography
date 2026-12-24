"""Comprehensive unit, security, rollback, atomicity, and CLI contract tests for svg_stage.py."""
from __future__ import annotations

import base64
import hashlib
import inspect
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from unittest import mock
try:
    import pwd
except ImportError:
    pwd = None  # type: ignore[assignment]

sys.dont_write_bytecode = True

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS_DIR = os.path.join(REPO_ROOT, "iconography", "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import svg_audit  # noqa: E402
import svg_stage  # noqa: E402

VALID_SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="10" height="10"/></svg>'
VALID_SVG_2 = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="6"/></svg>'
BAD_SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><script>alert(1)</script></svg>'


def _make_minimal_png() -> bytes:
    def _chunk(ctype: bytes, data: bytes) -> bytes:
        body = ctype + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)
    idat = zlib.compress(b"\x00\xff\x00\x00")
    return b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) + _chunk(b"IDAT", idat) + _chunk(b"IEND", b"")


class TestSvgStage(unittest.TestCase):
    def test_no_test_only_fault_injection_hooks_in_public_api_low02(self) -> None:
        sig = inspect.signature(svg_stage.commit_stage)
        for name in sig.parameters:
            self.assertFalse(name.startswith("_inject"), msg=f"Forbidden test-only hook param: {name}")

    def test_stage_validate_touches_zero_live_files_and_commits_cleanly(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
            target = os.path.join(ws, "icon.svg")
            manifest = {
                "items": [{
                    "item_id": "icon_01",
                    "target_rel_path": "icon.svg",
                    "kind": "svg",
                    "candidate_bytes": VALID_SVG,
                }]
            }
            sv = svg_stage.stage_validate(manifest, workspace_root=ws, staging_dir=st, edit_mode="create")
            self.assertEqual(sv["exit_code"], 0)
            self.assertEqual(sv["live_files_touched"], 0)
            self.assertEqual(sv["total_count"], 1)
            self.assertEqual(sv["valid_count"], 1)
            self.assertEqual(sv["staging_dir"], os.path.realpath(st))
            self.assertEqual(sv["ledger"][0]["preflight_status"], "VALIDATED")
            self.assertFalse(os.path.exists(target))

            cm = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
            self.assertEqual(cm["exit_code"], 0)
            self.assertEqual(cm["status"], "OK")
            self.assertEqual(cm["committed_count"], 1)
            self.assertFalse(cm["compensating_rollback_attempted"])
            self.assertEqual(cm["ledger"][0]["disk_state"], "COMMITTED")
            self.assertEqual(cm["commit_guarantee"], "per-file-os-replace-only (no multi-file OS transaction)")
            self.assertTrue(os.path.isfile(target))
            leftovers = [f for f in os.listdir(ws) if "iconography-tmp-" in f]
            self.assertEqual(leftovers, [])

    def test_path_overlap_and_unsafe_roots_blocked_everywhere_crit01(self) -> None:
        with tempfile.TemporaryDirectory() as outer:
            ws = os.path.join(outer, "workspace")
            nested_st = os.path.join(ws, "nested_stage")
            os.makedirs(ws, exist_ok=True)
            sentinel = os.path.join(ws, "KEEP_SENTINEL.svg")
            with open(sentinel, "w", encoding="utf-8") as fh:
                fh.write(VALID_SVG)

            manifest = {
                "items": [{
                    "item_id": "ok1",
                    "target_rel_path": "out.svg",
                    "candidate_bytes": VALID_SVG,
                }]
            }

            bad_stages = [
                ws,                         # equal to workspace_root
                nested_st,                  # inside workspace_root
                outer,                      # enclosing workspace_root
                "/",                        # filesystem root
                tempfile.gettempdir(),      # OS temp root itself
                os.path.expanduser("~"),    # user home directory
            ]
            for bad_st in bad_stages:
                sv = svg_stage.stage_validate(manifest, workspace_root=ws, staging_dir=bad_st)
                self.assertEqual(sv["exit_code"], 3, msg=f"stage_validate allowed {bad_st}")
                self.assertEqual(sv["error_code"], "PATH_VIOLATION")

                cm = svg_stage.commit_stage(staging_dir=bad_st, workspace_root=ws)
                self.assertEqual(cm["exit_code"], 3, msg=f"commit_stage allowed {bad_st}")
                self.assertEqual(cm["error_code"], "PATH_VIOLATION")

                cl = svg_stage.cleanup_stage(staging_dir=bad_st, workspace_root=ws)
                self.assertEqual(cl["exit_code"], 3, msg=f"cleanup_stage allowed {bad_st}")
                self.assertEqual(cl["error_code"], "PATH_VIOLATION")

            # Even if someone forged _stage_receipt.json directly inside ws, cleanup-stage CLI must refuse and preserve sentinel
            forged_receipt = os.path.join(ws, svg_stage.RECEIPT_FILENAME)
            with open(forged_receipt, "w", encoding="utf-8") as fh:
                json.dump({
                    "schema_version": svg_audit.SCHEMA_VERSION,
                    "tool": "svg_stage",
                    "workspace_root": ws,
                    "staging_dir": ws,
                    "created_at": "2026-01-01T00:00:00Z",
                    "commit_guarantee": svg_stage.COMMIT_GUARANTEE,
                    "items": [{"item_id": "x"}],
                }, fh)
            proc = subprocess.run(
                [
                    sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_stage.py"),
                    "cleanup-stage", "--staging-dir", ws, "--workspace-root", ws, "--json",
                ],
                capture_output=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 3)
            self.assertEqual(json.loads(proc.stdout.decode("utf-8"))["error_code"], "PATH_VIOLATION")
            self.assertTrue(os.path.isfile(sentinel))

    def test_bounded_inline_decode_and_batch_total_bytes_high05(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
            # 6 MiB raw binary -> 8M base64 chars rejected BEFORE b64decode
            giant_b64 = "A" * (8 * 1024 * 1024)
            with mock.patch("svg_stage.base64.b64decode", side_effect=AssertionError("Must not decode oversized base64")):
                sv_b64 = svg_stage.stage_validate(
                    {"items": [{
                        "item_id": "big_b64",
                        "target_rel_path": "big.png",
                        "kind": "png",
                        "candidate_bytes": giant_b64,
                        "candidate_encoding": "base64",
                    }]},
                    workspace_root=ws,
                    staging_dir=st,
                    allow_companion_raster=True,
                )
            self.assertEqual(sv_b64["exit_code"], 3)
            self.assertEqual(sv_b64["error_code"], "RESOURCE_LIMIT_EXCEEDED")

            # Exact MAX_INPUT_BYTES + 1 decoded base64 boundary
            exact_over_b64 = base64.b64encode(b"\x89PNG\r\n\x1a\n" + b"X" * (svg_audit.MAX_INPUT_BYTES - 7)).decode("ascii")
            sv_over_b64 = svg_stage.stage_validate(
                {"items": [{
                    "item_id": "over_b64",
                    "target_rel_path": "over.png",
                    "kind": "png",
                    "candidate_bytes": exact_over_b64,
                    "candidate_encoding": "base64",
                }]},
                workspace_root=ws,
                staging_dir=st,
                allow_companion_raster=True,
            )
            self.assertEqual(sv_over_b64["exit_code"], 3)
            self.assertEqual(sv_over_b64["error_code"], "RESOURCE_LIMIT_EXCEEDED")

            # MAX_INPUT_BYTES + 1 raw UTF-8 string rejected without staging
            oversize_str = " " * (svg_audit.MAX_INPUT_BYTES + 1)
            sv_str = svg_stage.stage_validate(
                {"items": [{"item_id": "big_str", "target_rel_path": "big.svg", "candidate_bytes": oversize_str}]},
                workspace_root=ws,
                staging_dir=st,
            )
            self.assertEqual(sv_str["exit_code"], 3)
            self.assertEqual(sv_str["error_code"], "RESOURCE_LIMIT_EXCEEDED")

            # Cumulative > MAX_BATCH_TOTAL_BYTES (6 items * 4.5 MiB = 27 MiB > 25 MiB)
            chunk_payload = (
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
                '<!-- ' + ("X" * (4_500_000)) + ' --><rect width="4" height="4"/></svg>'
            )
            items = [
                {
                    "item_id": f"b{i}",
                    "target_rel_path": f"b{i}.svg",
                    "candidate_bytes": chunk_payload,
                }
                for i in range(6)
            ]
            sv_batch = svg_stage.stage_validate(
                {"items": items},
                workspace_root=ws,
                staging_dir=st,
                edit_mode="edit",
            )
            self.assertEqual(sv_batch["exit_code"], 3)
            self.assertEqual(sv_batch["error_code"], "RESOURCE_LIMIT_EXCEEDED")

    def test_item_id_traversal_and_extensionless_rejected_med02(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
            sv = svg_stage.stage_validate(
                {"items": [{"item_id": "../evil", "target_rel_path": "a.svg", "candidate_bytes": VALID_SVG}]},
                workspace_root=ws,
                staging_dir=st,
            )
            self.assertEqual(sv["exit_code"], 3)
            self.assertEqual(sv["error_code"], "PATH_VIOLATION")

            sv_noext = svg_stage.stage_validate(
                {"items": [{"item_id": "noext", "target_rel_path": "icons/no_ext", "candidate_bytes": VALID_SVG}]},
                workspace_root=ws,
                staging_dir=st,
            )
            self.assertEqual(sv_noext["exit_code"], 3)
            self.assertEqual(sv_noext["error_code"], "TYPE_MISMATCH")

    def test_overwrite_requires_explicit_authorization_and_toctou_hash_par03(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
            target = os.path.join(ws, "existing.svg")
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(VALID_SVG)
            orig_sha = hashlib.sha256(VALID_SVG.encode("utf-8")).hexdigest()

            # Stage without allow_overwrite -> AUTHORIZATION_REQUIRED
            manifest_unauth = {
                "items": [{
                    "item_id": "ov_1",
                    "target_rel_path": "existing.svg",
                    "candidate_bytes": VALID_SVG_2,
                    "overwrite_authorized": False,
                }]
            }
            sv_denied = svg_stage.stage_validate(manifest_unauth, workspace_root=ws, staging_dir=st, allow_overwrite=False, edit_mode="edit")
            self.assertEqual(sv_denied["exit_code"], 3)
            self.assertEqual(sv_denied["error_code"], "AUTHORIZATION_REQUIRED")

            # Stage WITH allow_overwrite + overwrite_authorized + expected_sha256
            manifest_auth = {
                "items": [{
                    "item_id": "ov_1",
                    "target_rel_path": "existing.svg",
                    "candidate_bytes": VALID_SVG_2,
                    "overwrite_authorized": True,
                    "expected_sha256": orig_sha,
                }]
            }
            sv_ok = svg_stage.stage_validate(manifest_auth, workspace_root=ws, staging_dir=st, allow_overwrite=True, edit_mode="edit")
            self.assertEqual(sv_ok["exit_code"], 0)

            # Empty/omitted authorization targets at commit -> AUTHORIZATION_REQUIRED
            c1 = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
            self.assertEqual(c1["exit_code"], 3)
            self.assertEqual(c1["error_code"], "AUTHORIZATION_REQUIRED")
            self.assertEqual(c1["ledger"][0]["error_code"], "AUTHORIZATION_REQUIRED")

            c2 = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all", authorized_overwrite_targets=[])
            self.assertEqual(c2["exit_code"], 3)
            self.assertEqual(c2["error_code"], "AUTHORIZATION_REQUIRED")

            # Mutate live file to simulate TOCTOU race -> HASH_MISMATCH
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(VALID_SVG.replace("10", "12"))
            c3 = svg_stage.commit_stage(
                st, workspace_root=ws, policy="atomic-all", authorized_overwrite_targets=["existing.svg"]
            )
            self.assertEqual(c3["exit_code"], 3)
            self.assertEqual(c3["error_code"], "HASH_MISMATCH")
            self.assertEqual(c3["ledger"][0]["error_code"], "HASH_MISMATCH")

    def test_halt_before_first_overwrite_and_partial_commit_exit_4(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
            good_t = os.path.join(ws, "good.svg")
            bad_t = os.path.join(ws, "bad.svg")
            manifest = {
                "items": [
                    {"item_id": "ok1", "target_rel_path": "good.svg", "candidate_bytes": VALID_SVG},
                    {"item_id": "bad1", "target_rel_path": "bad.svg", "candidate_bytes": BAD_SVG},
                ]
            }
            sv = svg_stage.stage_validate(manifest, workspace_root=ws, staging_dir=st, edit_mode="create")
            self.assertEqual(sv["exit_code"], 2)
            self.assertEqual(sv["valid_count"], 1)
            self.assertEqual(sv["blocked_count"], 1)

            ca = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
            self.assertEqual(ca["exit_code"], 3)
            self.assertFalse(os.path.exists(good_t))

            cp_no = svg_stage.commit_stage(st, workspace_root=ws, policy="commit-valid-with-ledger")
            self.assertEqual(cp_no["exit_code"], 3)
            self.assertEqual(cp_no["error_code"], "AUTHORIZATION_REQUIRED")
            self.assertFalse(os.path.exists(good_t))

            cp_ok = svg_stage.commit_stage(
                st, workspace_root=ws, policy="commit-valid-with-ledger", confirm_partial_commit=True
            )
            self.assertEqual(cp_ok["exit_code"], 4)
            self.assertEqual(cp_ok["status"], "COMPLETED_PARTIAL")
            self.assertEqual(cp_ok["ledger"][0]["disk_state"], "COMMITTED")
            self.assertEqual(cp_ok["ledger"][1]["disk_state"], "SKIPPED_FAILED")
            self.assertTrue(os.path.isfile(good_t))
            self.assertFalse(os.path.exists(bad_t))

    def test_mocked_mid_commit_io_failure_rollback_dir_cleanup_and_ledger_fail_high06(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
            t1 = os.path.join(ws, "one.svg")
            t2 = os.path.join(ws, "new_sub", "deep", "two.svg")
            t3 = os.path.join(ws, "three.svg")
            pre_sub = os.path.join(ws, "preexisting_dir")
            os.makedirs(pre_sub, exist_ok=True)
            with open(t1, "w", encoding="utf-8") as fh:
                fh.write(VALID_SVG)
            orig_sha = hashlib.sha256(VALID_SVG.encode("utf-8")).hexdigest()

            manifest = {
                "items": [
                    {
                        "item_id": "i1",
                        "target_rel_path": "one.svg",
                        "candidate_bytes": VALID_SVG_2,
                        "overwrite_authorized": True,
                        "expected_sha256": orig_sha,
                    },
                    {"item_id": "i2", "target_rel_path": "new_sub/deep/two.svg", "candidate_bytes": VALID_SVG_2},
                    {"item_id": "i3", "target_rel_path": "three.svg", "candidate_bytes": VALID_SVG},
                ]
            }
            sv = svg_stage.stage_validate(manifest, workspace_root=ws, staging_dir=st, allow_overwrite=True, edit_mode="edit")
            self.assertEqual(sv["exit_code"], 0)

            real_write = svg_stage._write_file_fsync
            calls = {"n": 0}

            def fail_on_third(path: str, data: bytes) -> None:
                calls["n"] += 1
                if calls["n"] == 3 and path.endswith("three.svg"):
                    raise OSError("Simulated disk full on three.svg")
                real_write(path, data)

            with mock.patch("svg_stage._write_file_fsync", side_effect=fail_on_third):
                rb = svg_stage.commit_stage(
                    st, workspace_root=ws, policy="atomic-all", authorized_overwrite_targets=["one.svg"]
                )

            self.assertEqual(rb["exit_code"], 5)
            self.assertEqual(rb["status"], "FAILED_VERIFICATION")
            self.assertEqual(rb["error_code"], "IO_COMMIT_ABORTED")
            self.assertTrue(rb["compensating_rollback_attempted"])
            self.assertFalse(rb["rollback_incomplete"])
            self.assertEqual(rb["committed_count"], 0)
            states = {le["item_id"]: le["disk_state"] for le in rb["ledger"]}
            self.assertEqual(states["i1"], "STAGED_ROLLED_BACK")
            self.assertEqual(states["i2"], "STAGED_ROLLED_BACK")
            self.assertEqual(states["i3"], "IO_ABORTED")
            with open(t1, "rb") as fh:
                self.assertEqual(hashlib.sha256(fh.read()).hexdigest(), orig_sha)
            # Newly created empty parent dir 'new_sub' removed cleanly; pre_sub intact
            self.assertFalse(os.path.exists(os.path.join(ws, "new_sub")))
            self.assertTrue(os.path.isdir(pre_sub))
            self.assertFalse(os.path.exists(t3))

            # Simulated rollback failure AND post-commit ledger write OSError (no raw traceback)
            calls2 = {"n": 0}

            def fail_write_and_restore(path: str, data: bytes) -> None:
                calls2["n"] += 1
                if path.endswith("three.svg"):
                    raise OSError("Simulated mid-commit write error")
                if path.endswith("one.svg") and calls2["n"] > 1:
                    raise OSError("Simulated rollback write failure")
                real_write(path, data)

            with mock.patch("svg_stage._write_file_fsync", side_effect=fail_write_and_restore):
                rbf = svg_stage.commit_stage(
                    st, workspace_root=ws, policy="atomic-all", authorized_overwrite_targets=["one.svg"]
                )
            self.assertEqual(rbf["exit_code"], 5)
            self.assertEqual(rbf["status"], "FAILED_VERIFICATION")
            self.assertEqual(rbf["error_code"], "IO_ROLLBACK_FAILED")
            self.assertTrue(rbf["rollback_incomplete"])
            # t1 failed rollback (still modified on disk), so committed_count == 1 (accurate disk state!)
            self.assertEqual(rbf["committed_count"], 1)

            # Cleanup t2 leftover from second run before ledger failure test on fresh stage
            with open(t1, "w", encoding="utf-8") as fh:
                fh.write(VALID_SVG)
            if os.path.exists(os.path.join(ws, "new_sub")):
                shutil.rmtree(os.path.join(ws, "new_sub"))

            def fail_ledger_only(path: str, data: bytes) -> None:
                if path.endswith(svg_stage.LEDGER_FILENAME):
                    raise OSError("Simulated ledger write error")
                real_write(path, data)

            manifest_simple = {"items": [{"item_id": "s1", "target_rel_path": "s1.svg", "candidate_bytes": VALID_SVG}]}
            with tempfile.TemporaryDirectory() as st2:
                svg_stage.stage_validate(manifest_simple, workspace_root=ws, staging_dir=st2)
                with mock.patch("svg_stage._write_file_fsync", side_effect=fail_ledger_only):
                    rl = svg_stage.commit_stage(st2, workspace_root=ws, policy="atomic-all")
                self.assertEqual(rl["exit_code"], 5)
                self.assertEqual(rl["status"], "FAILED_VERIFICATION")
                self.assertEqual(rl["error_code"], "IO_COMMIT_ABORTED")
                self.assertFalse(os.path.exists(os.path.join(ws, "s1.svg")))

    def test_tampered_and_forged_receipts_blocked_high06(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st, tempfile.TemporaryDirectory() as ext:
            ext_file = os.path.join(ext, "outside.svg")
            with open(ext_file, "w", encoding="utf-8") as fh:
                fh.write(VALID_SVG)
            manifest = {
                "items": [{"item_id": "t1", "target_rel_path": "t1.svg", "candidate_bytes": VALID_SVG}]
            }
            svg_stage.stage_validate(manifest, workspace_root=ws, staging_dir=st)
            receipt_path = os.path.join(st, svg_stage.RECEIPT_FILENAME)

            with open(receipt_path, "r", encoding="utf-8") as fh:
                orig_receipt = json.load(fh)

            # 1. Tampered staged_file outside staging_dir
            bad_rec = json.loads(json.dumps(orig_receipt))
            bad_rec["items"][0]["staged_file"] = ext_file
            with open(receipt_path, "w", encoding="utf-8") as fh:
                json.dump(bad_rec, fh)

            cm = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
            self.assertEqual(cm["exit_code"], 3)
            self.assertEqual(cm["ledger"][0]["error_code"], "PATH_VIOLATION")

            # 2. Forged/mismatched receipts must block cleanup_stage
            forged_variants = [
                "",  # empty receipt
                "{broken json",  # malformed
                json.dumps({**orig_receipt, "tool": "other_tool"}),
                json.dumps({**orig_receipt, "staging_dir": ext}),
                json.dumps({**orig_receipt, "workspace_root": ext}),
                json.dumps({**orig_receipt, "created_at": ""}),
            ]
            for idx, content in enumerate(forged_variants):
                with open(receipt_path, "w", encoding="utf-8") as fh:
                    fh.write(content)
                cl_bad = svg_stage.cleanup_stage(st, workspace_root=ws)
                self.assertEqual(cl_bad["exit_code"], 3, msg=f"Forged variant {idx} was allowed")
                self.assertTrue(os.path.isdir(st))

            # Unguarded cleanup refuses dir lacking receipt
            bad_cl = svg_stage.cleanup_stage(ext, workspace_root=ws)
            self.assertEqual(bad_cl["exit_code"], 3)
            self.assertTrue(os.path.isdir(ext))

    def test_companion_raster_and_allow_preserved_hazards_par03(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st, tempfile.TemporaryDirectory() as st_haz:
            png_b64 = base64.b64encode(_make_minimal_png()).decode("ascii")
            commented = (
                '<!-- preserve me -->'
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
                '<style><![CDATA[/* benign <use> note */ .a { fill: #111111; }]]></style>'
                '<rect class="a" width="8" height="8"/></svg>'
            )
            manifest = {
                "items": [
                    {
                        "item_id": "r1",
                        "target_rel_path": "preview.png",
                        "kind": "png",
                        "candidate_bytes": png_b64,
                        "candidate_encoding": "base64",
                        "is_companion_raster": True,
                    },
                    {
                        "item_id": "e1",
                        "target_rel_path": "legacy.svg",
                        "kind": "svg",
                        "candidate_bytes": commented,
                        "mode": "edit",
                    },
                ]
            }
            sv = svg_stage.stage_validate(manifest, workspace_root=ws, staging_dir=st, allow_companion_raster=True)
            self.assertEqual(sv["exit_code"], 0)
            cm = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
            self.assertEqual(cm["exit_code"], 0)
            with open(os.path.join(ws, "legacy.svg"), "r", encoding="utf-8") as fh:
                self.assertIn("<!-- preserve me -->", fh.read())

            cl = svg_stage.cleanup_stage(st, workspace_root=ws)
            self.assertEqual(cl["exit_code"], 0)
            self.assertEqual(cl["removed_dir"], os.path.abspath(st))

            # Hazard preservation requires --allow-preserved-hazards and only in existing-asset mode
            haz_manifest = {"items": [{"item_id": "h1", "target_rel_path": "haz.svg", "candidate_bytes": BAD_SVG}]}
            sv_denied = svg_stage.stage_validate(haz_manifest, workspace_root=ws, staging_dir=st_haz, edit_mode="edit", allow_preserved_hazards=False)
            self.assertEqual(sv_denied["exit_code"], 3)
            self.assertEqual(sv_denied["error_code"], "AUTHORIZATION_REQUIRED")

            sv_allowed = svg_stage.stage_validate(haz_manifest, workspace_root=ws, staging_dir=st_haz, edit_mode="edit", allow_preserved_hazards=True)
            self.assertEqual(sv_allowed["exit_code"], 0)

    def test_cli_end_to_end_canonical_flags_and_json_usage_error_low02_par03(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st, tempfile.TemporaryDirectory() as plan_dir:
            existing = os.path.join(ws, "icons", "check.svg")
            os.makedirs(os.path.dirname(existing), exist_ok=True)
            with open(existing, "w", encoding="utf-8") as fh:
                fh.write(VALID_SVG)
            orig_sha = hashlib.sha256(VALID_SVG.encode("utf-8")).hexdigest()

            plan_path = os.path.join(plan_dir, "plan.json")
            with open(plan_path, "w", encoding="utf-8") as fh:
                json.dump({
                    "items": [{
                        "item_id": "ic-check",
                        "target_rel_path": "icons/check.svg",
                        "kind": "svg",
                        "candidate_bytes": VALID_SVG_2,
                        "overwrite_authorized": True,
                        "expected_sha256": orig_sha,
                    }]
                }, fh)

            p_sv = subprocess.run(
                [
                    sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_stage.py"),
                    "stage-validate", "--workspace-root", ws, "--staging-dir", st,
                    "--manifest", plan_path, "--edit-mode", "edit", "--allow-overwrite", "--json",
                ],
                capture_output=True,
                check=False,
            )
            self.assertEqual(p_sv.returncode, 0, msg=p_sv.stdout.decode() + p_sv.stderr.decode())
            sv_j = json.loads(p_sv.stdout.decode("utf-8"))
            self.assertEqual(sv_j["live_files_touched"], 0)
            self.assertEqual(sv_j["total_count"], 1)

            p_cm = subprocess.run(
                [
                    sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_stage.py"),
                    "commit", "--workspace-root", ws, "--staging-dir", st,
                    "--policy", "atomic-all", "--authorized-overwrite-targets", "icons/check.svg,icons/other.svg", "--json",
                ],
                capture_output=True,
                check=False,
            )
            self.assertEqual(p_cm.returncode, 0, msg=p_cm.stdout.decode() + p_cm.stderr.decode())
            cm_j = json.loads(p_cm.stdout.decode("utf-8"))
            self.assertEqual(cm_j["committed_count"], 1)
            self.assertEqual(cm_j["ledger"][0]["disk_state"], "COMMITTED")

            p_cl = subprocess.run(
                [
                    sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_stage.py"),
                    "cleanup-stage", "--staging-dir", st, "--workspace-root", ws, "--json",
                ],
                capture_output=True,
                check=False,
            )
            self.assertEqual(p_cl.returncode, 0)
            self.assertFalse(os.path.exists(st))

        bad_cli = subprocess.run(
            [sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_stage.py"), "commit", "--json"],
            capture_output=True,
            check=False,
        )
        self.assertEqual(bad_cli.returncode, 64)
        self.assertEqual(json.loads(bad_cli.stdout.decode("utf-8"))["error_code"], "USAGE_ERROR")

    def test_reused_staging_dir_invalidates_stale_receipt_on_fatal_abort_new07(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
            r1 = svg_stage.stage_validate(
                {"items": [{"item_id": "ok1", "target_rel_path": "ok.svg", "candidate_bytes": VALID_SVG}]},
                workspace_root=ws,
                staging_dir=st,
            )
            self.assertEqual(r1["exit_code"], 0)
            receipt_file = os.path.join(st, svg_stage.RECEIPT_FILENAME)
            self.assertTrue(os.path.isfile(receipt_file))

            # Second stage-validate on the same --staging-dir aborts fatally on bad item_id
            r2 = svg_stage.stage_validate(
                {"items": [{"item_id": "../bad", "target_rel_path": "bad.svg", "candidate_bytes": VALID_SVG}]},
                workspace_root=ws,
                staging_dir=st,
            )
            self.assertEqual(r2["exit_code"], 3)
            self.assertEqual(r2["error_code"], "PATH_VIOLATION")
            self.assertFalse(os.path.exists(receipt_file))

            # Stale receipt must NOT remain to authorize committing ok.svg
            cm = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
            self.assertEqual(cm["exit_code"], 3)
            self.assertEqual(cm["error_code"], "PATH_VIOLATION")
            self.assertFalse(os.path.exists(os.path.join(ws, "ok.svg")))


def _has_appuser() -> bool:
    if pwd is None or not hasattr(os, "geteuid") or os.geteuid() != 0:
        return False
    try:
        pwd.getpwnam("appuser")
        return True
    except KeyError:
        return False


class TestStageNonRootAndPlatformGated(unittest.TestCase):
    @unittest.skipUnless(_has_appuser(), "Requires root container with unprivileged 'appuser' to test native EACCES")
    def test_nonroot_os_permission_failures_and_compensating_rollback_new04(self) -> None:
        pw = pwd.getpwnam("appuser")
        tmp = tempfile.mkdtemp(prefix="iconography-nr-stage-")
        os.chmod(tmp, 0o755)
        ws = os.path.join(tmp, "ws")
        ro_tgt_parent = os.path.join(ws, "ro_sub")
        ro_stg = os.path.join(tmp, "ro_stg")
        ro_cstg = os.path.join(tmp, "ro_cstg")
        ro_pre = os.path.join(tmp, "ro_pre")
        ro_post = os.path.join(tmp, "ro_post")
        stg_mid = os.path.join(tmp, "stg_mid")

        def _drop() -> None:
            os.setgid(pw.pw_gid)
            os.setuid(pw.pw_uid)

        def _run(args: list[str]) -> subprocess.CompletedProcess[str]:
            return subprocess.run(
                [sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_stage.py")] + args,
                capture_output=True,
                text=True,
                preexec_fn=_drop,
                check=False,
            )

        try:
            for d in (ws, ro_tgt_parent, ro_stg, ro_cstg, ro_pre, ro_post, stg_mid):
                os.makedirs(d, exist_ok=True)
                os.chown(d, pw.pw_uid, pw.pw_gid)

            plan = os.path.join(tmp, "plan.json")
            bad_plan = os.path.join(tmp, "bad_plan.json")
            post_plan = os.path.join(tmp, "post_plan.json")
            mid_plan = os.path.join(tmp, "mid_plan.json")
            exist_file = os.path.join(ws, "exist.svg")
            with open(exist_file, "w", encoding="utf-8") as f:
                f.write(VALID_SVG)
            orig_sha = hashlib.sha256(VALID_SVG.encode("utf-8")).hexdigest()

            with open(plan, "w", encoding="utf-8") as f:
                json.dump({"items": [{"item_id": "i1", "target_rel_path": "t.svg", "candidate_bytes": VALID_SVG}]}, f)
            with open(bad_plan, "w", encoding="utf-8") as f:
                json.dump({"items": [{"item_id": "b1", "target_rel_path": "b.svg", "candidate_bytes": BAD_SVG}]}, f)
            with open(post_plan, "w", encoding="utf-8") as f:
                json.dump({"items": [{"item_id": "p1", "target_rel_path": "post_tgt.svg", "candidate_bytes": VALID_SVG}]}, f)
            with open(mid_plan, "w", encoding="utf-8") as f:
                json.dump({"items": [
                    {"item_id": "m1", "target_rel_path": "exist.svg", "candidate_bytes": VALID_SVG_2, "overwrite_authorized": True, "expected_sha256": orig_sha},
                    {"item_id": "m2", "target_rel_path": "ro_sub/fail.svg", "candidate_bytes": VALID_SVG},
                ]}, f)
            for p in (plan, bad_plan, post_plan, mid_plan, exist_file):
                os.chown(p, pw.pw_uid, pw.pw_gid)

            # 1. Unwritable --staging-dir during stage-validate -> exit 5 IO_COMMIT_ABORTED
            os.chmod(ro_stg, 0o555)
            r_sv = _run(["stage-validate", "--staging-dir", ro_stg, "--workspace-root", ws, "--manifest", plan, "--json"])
            self.assertEqual(r_sv.returncode, 5)
            self.assertEqual(r_sv.stderr.strip(), "")
            self.assertEqual(json.loads(r_sv.stdout)["error_code"], "IO_COMMIT_ABORTED")

            # 2. Unwritable --staging-dir during cleanup-stage -> exit 5 IO_COMMIT_ABORTED
            self.assertEqual(_run(["stage-validate", "--staging-dir", ro_cstg, "--workspace-root", ws, "--manifest", plan, "--json"]).returncode, 0)
            os.chmod(ro_cstg, 0o555)
            r_cs = _run(["cleanup-stage", "--staging-dir", ro_cstg, "--workspace-root", ws, "--json"])
            self.assertEqual(r_cs.returncode, 5)
            self.assertEqual(r_cs.stderr.strip(), "")
            self.assertEqual(json.loads(r_cs.stdout)["error_code"], "IO_COMMIT_ABORTED")

            # 3. Pre-commit ledger write failure -> exit 5 IO_COMMIT_ABORTED
            self.assertEqual(_run(["stage-validate", "--staging-dir", ro_pre, "--workspace-root", ws, "--manifest", bad_plan, "--json"]).returncode, 2)
            os.chmod(ro_pre, 0o555)
            r_pre = _run(["commit", "--staging-dir", ro_pre, "--workspace-root", ws, "--policy", "atomic-all", "--json"])
            self.assertEqual(r_pre.returncode, 5)
            self.assertEqual(json.loads(r_pre.stdout)["error_code"], "IO_COMMIT_ABORTED")

            # 4. Mid-commit target parent EACCES -> exit 5 + rollback restores exist.svg SHA-256
            self.assertEqual(_run([
                "stage-validate", "--staging-dir", stg_mid, "--workspace-root", ws,
                "--manifest", mid_plan, "--edit-mode", "edit", "--allow-overwrite", "--json",
            ]).returncode, 0)
            os.chmod(ro_tgt_parent, 0o555)
            r_mid = _run([
                "commit", "--staging-dir", stg_mid, "--workspace-root", ws,
                "--policy", "atomic-all", "--authorized-overwrite-targets", "exist.svg", "--json",
            ])
            self.assertEqual(r_mid.returncode, 5)
            j_mid = json.loads(r_mid.stdout)
            self.assertEqual(j_mid["error_code"], "IO_COMMIT_ABORTED")
            self.assertTrue(j_mid["compensating_rollback_attempted"])
            self.assertFalse(j_mid["rollback_incomplete"])
            self.assertEqual([le["disk_state"] for le in j_mid["ledger"]], ["STAGED_ROLLED_BACK", "IO_ABORTED"])
            with open(exist_file, "rb") as f:
                self.assertEqual(hashlib.sha256(f.read()).hexdigest(), orig_sha)

            # 5. Post-commit ledger EACCES -> exit 5 + rollback removes committed post_tgt.svg
            self.assertEqual(_run(["stage-validate", "--staging-dir", ro_post, "--workspace-root", ws, "--manifest", post_plan, "--json"]).returncode, 0)
            os.chmod(ro_post, 0o555)
            r_post = _run(["commit", "--staging-dir", ro_post, "--workspace-root", ws, "--policy", "atomic-all", "--json"])
            self.assertEqual(r_post.returncode, 5)
            j_post = json.loads(r_post.stdout)
            self.assertEqual(j_post["error_code"], "IO_COMMIT_ABORTED")
            self.assertTrue(j_post["compensating_rollback_attempted"])
            self.assertEqual([le["disk_state"] for le in j_post["ledger"]], ["STAGED_ROLLED_BACK"])
            self.assertFalse(os.path.exists(os.path.join(ws, "post_tgt.svg")))
        finally:
            for d in (ro_tgt_parent, ro_stg, ro_cstg, ro_pre, ro_post):
                if os.path.exists(d):
                    os.chmod(d, 0o755)
            shutil.rmtree(tmp, ignore_errors=True)

    @unittest.skipUnless(os.name == "nt", "Requires native Windows NTFS junction & reserved-name filesystem")
    def test_native_windows_stage_reserved_and_junction_blocked(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st, tempfile.TemporaryDirectory() as outside:
            junc = os.path.join(outside, "junc_stage")
            proc = subprocess.run(["cmd", "/c", "mklink", "/J", junc, st], capture_output=True, text=True, check=False)
            self.assertEqual(proc.returncode, 0, msg=proc.stderr)
            res = svg_stage.stage_validate(
                {"items": [{"item_id": "w1", "target_rel_path": "ok.svg", "candidate_bytes": VALID_SVG}]},
                workspace_root=ws,
                staging_dir=junc,
            )
            self.assertEqual(res["exit_code"], 3)
            self.assertEqual(res["error_code"], "PATH_VIOLATION")

            res_con = svg_stage.stage_validate(
                {"items": [{"item_id": "w2", "target_rel_path": "COM1.svg", "candidate_bytes": VALID_SVG}]},
                workspace_root=ws,
                staging_dir=st,
            )
            self.assertEqual(res_con["exit_code"], 3)
            self.assertEqual(res_con["error_code"], "PATH_VIOLATION")

    @unittest.skipUnless(sys.platform == "darwin", "Requires native macOS /var -> /private/var APFS host")
    def test_native_macos_stage_canonicalization_and_cleanup(self) -> None:
        with tempfile.TemporaryDirectory() as ws:
            st = tempfile.mkdtemp(prefix="iconography-mac-stage-")
            try:
                sv = svg_stage.stage_validate(
                    {"items": [{"item_id": "m1", "target_rel_path": "mac.svg", "candidate_bytes": VALID_SVG}]},
                    workspace_root=ws,
                    staging_dir=st,
                )
                self.assertEqual(sv["exit_code"], 0)
                cm = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
                self.assertEqual(cm["exit_code"], 0)
                cl = svg_stage.cleanup_stage(st, workspace_root=ws)
                self.assertEqual(cl["exit_code"], 0)
            finally:
                if os.path.exists(st):
                    shutil.rmtree(st, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
