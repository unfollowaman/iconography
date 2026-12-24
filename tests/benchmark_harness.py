#!/usr/bin/env python3
"""Offline deterministic benchmark harness & validator for ICONOGRAPHY BM-01..BM-12.

Phase 3D Role:
  - Deterministic discovery of tests/cases/BM-*.json
  - Integrity & cleanroom provenance check against tests/fixtures/manifest.json
  - iconography.report.v1 schema validation & result-envelope serialization
  - Dry-run plan generation cleanly marking all cases NOT_RUN / DEFERRED

Integrated benchmark execution across BM-01..BM-12, external renderers, and target
host platforms is intentionally deferred to the separate Phase 3E testing assignment.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import platform
import re
import sys
import tempfile
from typing import Any

sys.dont_write_bytecode = True

ALLOWED_HARNESS_STATUSES = ("pass", "fail", "skipped", "blocked", "not-run")
ALLOWED_OUTCOME_STATES = (
    "BLOCKED_PRECONDITION",
    "FAILED_VERIFICATION",
    "COMPLETED_PARTIAL",
    "VERIFIED_WITH_CAPABILITY_GAPS",
    "VERIFIED_COMPLETE",
)
ALLOWED_VERDICTS = (
    "CLEAN",
    "DEFECTS_FOUND",
    "HAZARD_DETECTED",
    "DEFECTS_AND_HAZARDS",
    None,
)
ALLOWED_MODES = (
    "Mode 1",
    "Mode 2",
    "Mode 3",
    "Mode 4",
    "Mode 5",
    "SUP-01",
    "SUP-02",
    "SUP-03",
)
REQUIRED_REPORT_KEYS = (
    "schema",
    "script_schema_version",
    "mode",
    "compound_phases",
    "asset_profile",
    "interop_baseline",
    "capability_context",
    "outcome_state",
    "asset_audit_verdict",
    "exit_code",
    "status_tokens",
    "script_evidence",
    "claims",
    "unverified",
    "findings",
    "refinement_budget",
    "manifest",
    "token_traceability",
    "blocking_reason",
    "required_authorizations",
)
FORBIDDEN_PROVENANCE_REGEX = re.compile(
    r"(#freepik--|storyset|icons8|realfavicongenerator|horizon\s+app)",
    re.IGNORECASE,
)


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def capture_environment() -> dict[str, Any]:
    return {
        "python_version": platform.python_version(),
        "platform": platform.system(),
        "machine": platform.machine(),
        "dont_write_bytecode": sys.dont_write_bytecode,
        "network_policy": "offline_no_network",
    }


def validate_fixtures(fixtures_root: pathlib.Path) -> dict[str, Any]:
    manifest_path = fixtures_root / "manifest.json"
    if not manifest_path.is_file():
        raise RuntimeError(f"Missing fixtures manifest: {manifest_path}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("schema") != "iconography.fixtures_manifest.v1":
        raise RuntimeError("Invalid fixtures manifest schema")

    errors: list[str] = []
    verified_paths: set[str] = set()
    for entry in manifest.get("fixtures", []):
        rel = entry["path"]
        fp = fixtures_root / rel
        if not fp.is_file() or fp.is_symlink():
            errors.append(f"Missing or symlink fixture: {rel}")
            continue
        actual_bytes = fp.stat().st_size
        actual_sha = sha256_file(fp)
        if actual_bytes != entry["bytes"] or actual_sha != entry["sha256"]:
            errors.append(
                f"Checksum/size drift on {rel}: expected {entry['sha256']} ({entry['bytes']}B), "
                f"got {actual_sha} ({actual_bytes}B)"
            )
            continue
        # Text-scan non-binary fixtures for forbidden third-party markers
        if fp.suffix.lower() in {".svg", ".json", ".tsx", ".md"}:
            try:
                content = fp.read_text(encoding="utf-8", errors="ignore")
                m = FORBIDDEN_PROVENANCE_REGEX.search(content)
                if m:
                    errors.append(f"Forbidden third-party provenance token '{m.group(0)}' in {rel}")
            except OSError as exc:
                errors.append(f"Unreadable fixture {rel}: {exc}")
        verified_paths.add(rel)

    return {
        "fixture_count": len(verified_paths),
        "verified_paths": sorted(verified_paths),
        "errors": errors,
        "valid": len(errors) == 0,
    }


def discover_cases(cases_root: pathlib.Path) -> list[dict[str, Any]]:
    case_files = sorted(cases_root.glob("BM-*.json"))
    cases: list[dict[str, Any]] = []
    for cf in case_files:
        cases.append(json.loads(cf.read_text(encoding="utf-8")))
    return cases


def validate_cases(cases: list[dict[str, Any]], verified_fixtures: set[str]) -> list[str]:
    errors: list[str] = []
    expected_ids = [f"BM-{i:02d}" for i in range(1, 13)]
    actual_ids = [c.get("id") for c in cases]
    if actual_ids != expected_ids:
        errors.append(f"Expected case IDs {expected_ids}, got {actual_ids}")

    for c in cases:
        cid = c.get("id", "<unknown>")
        if c.get("schema") != "iconography.benchmark_case.v1":
            errors.append(f"{cid}: invalid schema")
        if c.get("status") in {"PASSED", "EXECUTED", "pass"}:
            errors.append(f"{cid}: prematurely marked passed/executed during construction phase")
        ctx = c.get("capability_context", {})
        for axis in ("CORE", "FS", "EXEC", "RENDER", "VISION", "PREVIEW"):
            if axis not in ctx:
                errors.append(f"{cid}: missing capability_context axis {axis}")
        for sub in c.get("subcases", []):
            for fx in sub.get("fixtures", []):
                if fx not in verified_fixtures:
                    errors.append(f"{cid}/{sub.get('subcase_id')}: unknown fixture '{fx}'")
    return errors


def validate_report_envelope(report: dict[str, Any]) -> list[str]:
    """Validate structure of an iconography.report.v1 Meta-Consumer result payload."""
    errors: list[str] = []
    for key in REQUIRED_REPORT_KEYS:
        if key not in report:
            errors.append(f"Missing required report key: {key}")
    if report.get("schema") != "iconography.report.v1":
        errors.append(f"Unexpected report schema: {report.get('schema')}")
    if report.get("mode") not in ALLOWED_MODES:
        errors.append(f"Invalid mode: {report.get('mode')}")
    if report.get("outcome_state") not in ALLOWED_OUTCOME_STATES:
        errors.append(f"Invalid outcome_state: {report.get('outcome_state')}")
    if report.get("asset_audit_verdict") not in ALLOWED_VERDICTS:
        errors.append(f"Invalid asset_audit_verdict: {report.get('asset_audit_verdict')}")
    if not isinstance(report.get("claims"), list) or not isinstance(report.get("findings"), list):
        errors.append("claims and findings must be arrays")
    return errors


def run_dry_run_plan(cases: list[dict[str, Any]]) -> dict[str, Any]:
    """Produce a machine-readable harness run manifest cleanly marking all cases not-run."""
    # Verify isolated temp dir creation and immediate cleanup capability
    with tempfile.TemporaryDirectory(prefix="iconography_bm_dryrun_") as tmp_dir:
        tmp_probe = pathlib.Path(tmp_dir) / "probe.txt"
        tmp_probe.write_text("ok", encoding="utf-8")
        assert tmp_probe.read_text(encoding="utf-8") == "ok"

    results = []
    for c in cases:
        sub_results = []
        for sub in c.get("subcases", []):
            sub_results.append(
                {
                    "subcase_id": sub["subcase_id"],
                    "status": "not-run",
                    "phase_3e_deferred": True,
                }
            )
        results.append(
            {
                "benchmark_id": c["id"],
                "title": c["title"],
                "status": "not-run",
                "definition_status": c["status"],
                "subcases": sub_results,
            }
        )

    # Self-test iconography.report.v1 serializer & validator cleanly using synthetic sample
    sample_report = {
        "schema": "iconography.report.v1",
        "script_schema_version": "1.0.0",
        "mode": "Mode 1",
        "compound_phases": [],
        "asset_profile": "Profile 1",
        "interop_baseline": "Strict SVG 1.1 Baseline",
        "capability_context": {
            "CORE": "AlwaysPresent",
            "FS": "None",
            "EXEC": "None",
            "RENDER": "None",
            "VISION": "None",
            "PREVIEW": "None",
        },
        "outcome_state": "VERIFIED_WITH_CAPABILITY_GAPS",
        "asset_audit_verdict": None,
        "exit_code": 0,
        "status_tokens": [],
        "script_evidence": {},
        "claims": [
            {
                "category": "Syntax Checked",
                "token": "source-syntax-reviewed",
                "provenance": "manual",
                "scope": {"engine": None, "sizes_px": [], "backdrops": [], "diff_mode": None, "caveats": []},
                "artifact_sha256": None,
            }
        ],
        "unverified": [{"layer": "Rendering", "reason": "Harness dry-run self-test only"}],
        "findings": [],
        "refinement_budget": {"per_asset_used": 0, "per_asset_limit": 3, "session_used": 0, "session_limit": 3},
        "manifest": [],
        "token_traceability": [],
        "blocking_reason": None,
        "required_authorizations": [],
    }
    schema_errors = validate_report_envelope(sample_report)
    if schema_errors:
        raise RuntimeError(f"Sample report envelope invalid: {schema_errors}")

    return {
        "schema": "iconography.harness_run.v1",
        "execution_mode": "dry_run_plan_only",
        "integrated_campaign_started": False,
        "allowed_statuses": list(ALLOWED_HARNESS_STATUSES),
        "environment": capture_environment(),
        "report_schema_self_test": "OK",
        "benchmark_count": len(results),
        "benchmarks": results,
    }


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="ICONOGRAPHY BM-01..BM-12 Offline Benchmark Harness")
    parser.add_argument("--list", action="store_true", help="List discovered BM-01..BM-12 benchmark cases.")
    parser.add_argument(
        "--validate-suite",
        action="store_true",
        help="Validate fixture SHA-256 provenance, case schemas, and iconography.report.v1 validator.",
    )
    parser.add_argument(
        "--dry-run-plan",
        action="store_true",
        help="Emit machine-readable NOT_RUN execution plan across BM-01..BM-12.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    tests_root = pathlib.Path(__file__).resolve().parent
    fixtures_root = tests_root / "fixtures"
    cases_root = tests_root / "cases"

    if not (args.list or args.validate_suite or args.dry_run_plan):
        print(
            json.dumps(
                {
                    "message": "Use --list, --validate-suite, or --dry-run-plan. Integrated Phase 3E execution is deferred.",
                    "environment": capture_environment(),
                },
                indent=2,
            )
        )
        return 0

    fx_result = validate_fixtures(fixtures_root)
    cases = discover_cases(cases_root)
    case_errors = validate_cases(cases, set(fx_result["verified_paths"]))

    if args.list and not (args.validate_suite or args.dry_run_plan):
        print(
            json.dumps(
                {
                    "benchmarks": [
                        {"id": c["id"], "title": c["title"], "subcases": len(c.get("subcases", [])), "status": c["status"]}
                        for c in cases
                    ]
                },
                indent=2,
            )
        )
        return 0

    if not fx_result["valid"] or case_errors:
        print(
            json.dumps(
                {
                    "status": "FAILED",
                    "fixture_errors": fx_result["errors"],
                    "case_errors": case_errors,
                },
                indent=2,
            ),
            file=sys.stderr,
        )
        return 2

    output: dict[str, Any] = {
        "suite_validation": {
            "status": "STATICALLY_CHECKED",
            "fixture_count": fx_result["fixture_count"],
            "case_count": len(cases),
            "subcase_count": sum(len(c.get("subcases", [])) for c in cases),
            "environment": capture_environment(),
        }
    }
    if args.dry_run_plan or args.validate_suite:
        output["dry_run_plan"] = run_dry_run_plan(cases)

    print(json.dumps(output, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
