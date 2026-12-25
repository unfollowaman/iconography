"""Cross-layer interconnectivity, Layer C packaging, clean-install, and offline benchmark tests."""
from __future__ import annotations

import hashlib
import json
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
import zipfile

sys.dont_write_bytecode = True

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
PKG_ROOT = REPO_ROOT / "iconography"
SCRIPTS_DIR = PKG_ROOT / "scripts"
TOOLS_DIR = REPO_ROOT / "tools"
TESTS_DIR = REPO_ROOT / "tests"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))
if str(TESTS_DIR) not in sys.path:
    sys.path.insert(0, str(TESTS_DIR))

import benchmark_harness  # noqa: E402
import build_dist  # noqa: E402
import svg_audit  # noqa: E402

FROZEN_SPEC_SHA256 = "2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359"

LAYER_A_CEILINGS: dict[str, int] = {
    "SKILL.md": 250,
    "workflows/create-from-reference.md": 160,
    "workflows/modify-existing-svg.md": 170,
    "workflows/create-variations.md": 140,
    "workflows/batch-generation.md": 160,
    "workflows/debug-and-repair.md": 180,
    "operations/optimize.md": 130,
    "operations/inspect-and-audit.md": 150,
    "references/visual-analysis.md": 280,
    "references/design-language.md": 320,
    "references/svg-engineering.md": 320,
    "references/typography.md": 260,
    "references/quality-assurance.md": 320,
}

CANONICAL_CAPABILITY_SLOTS = (
    "[Parser-Audit]",
    "[Sanitized-Preview]",
    "[Raster-Render]",
    "[Visual-Inspect]",
    "[Staged-Write]",
)

CANONICAL_PRE_AUTHORIZATION_KEYS = (
    "allow_overwrite",
    "allow_partial_commit",
    "allow_w3c_doctype_strip",
    "allow_lossy_optimize",
    "strip_hazards",
    "allow_viewbox_expansion",
    "allow_coarse_1b",
    "dominant_style_match",
    "allow_unrendered_high_risk",
    "include_machine_report",
    "canonical_defect_policy",
    "mode_1b_interpretation",
)


def _sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


class TestLayerAInterconnectivity(unittest.TestCase):
    def test_layer_a_inventory_ceilings_neutrality_and_doc_id_resolution(self) -> None:
        discovered = sorted(
            p.relative_to(PKG_ROOT).as_posix()
            for p in PKG_ROOT.rglob("*.md")
            if p.parent.name != "scripts"
        )
        expected = sorted(LAYER_A_CEILINGS.keys())
        self.assertEqual(discovered, expected)

        total_lines = 0
        stems = {pathlib.Path(rel).stem for rel in expected}
        vendor_leak_re = re.compile(
            r"\b(claude|anthropic|openai|codex|chatgpt|gemini|antigravity|"
            r"resvg|rsvg-convert|inkscape|chromium|playwright|cairosvg|"
            r"storyset|icons8|realfavicongenerator|freepik)\b",
            re.IGNORECASE,
        )
        script_leak_re = re.compile(r"\b(svg_audit\.py|svg_preview_sanitize\.py|svg_stage\.py)\b")

        skill_text = (PKG_ROOT / "SKILL.md").read_text(encoding="utf-8")
        # Frontmatter contract
        self.assertTrue(skill_text.startswith("---\n"))
        self.assertIn("\nname: iconography\n", skill_text)
        self.assertIn("\nlicense: MIT\n", skill_text)
        desc_match = re.search(r"^description:\s*(.+)$", skill_text, re.MULTILINE)
        self.assertIsNotNone(desc_match)
        self.assertLessEqual(len(desc_match.group(1).strip()), 450)

        for rel in expected:
            fpath = PKG_ROOT / rel
            raw = fpath.read_bytes()
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), msg=f"BOM found in {rel}")
            self.assertNotIn(b"\r\n", raw, msg=f"CRLF found in {rel}")

            text = raw.decode("utf-8")
            lines = text.splitlines()
            self.assertLessEqual(len(lines), LAYER_A_CEILINGS[rel], msg=f"Ceiling exceeded on {rel}")
            total_lines += len(lines)

            self.assertIsNone(vendor_leak_re.search(text), msg=f"Vendor/binary leak in {rel}")
            self.assertIsNone(script_leak_re.search(text), msg=f"Layer B script filename leak in {rel}")
            if rel != "SKILL.md":
                self.assertNotIn("scripts/", text, msg=f"Layer B scripts/ pointer outside SKILL.md in {rel}")
                for doc_ref in re.findall(r"\[\[([^\]]+)\]\]", text):
                    self.assertIn(doc_ref, stems, msg=f"Unresolved [[{doc_ref}]] in {rel}")
            else:
                self.assertIn("scripts/README.md", text)
                for doc_ref in re.findall(r"\[\[([^\]]+)\]\]", text):
                    self.assertTrue(
                        doc_ref == "doc-id" or doc_ref in stems,
                        msg=f"Unexpected [[{doc_ref}]] token in SKILL.md",
                    )

        self.assertLessEqual(total_lines, 2890)

        # Verify SKILL.md Load Map covers every non-SKILL Layer A file
        for rel in expected:
            if rel != "SKILL.md":
                self.assertIn(rel, skill_text, msg=f"Missing from SKILL.md Load Map: {rel}")

    def test_cross_layer_contract_tokens_align(self) -> None:
        skill_text = (PKG_ROOT / "SKILL.md").read_text(encoding="utf-8")
        qa_text = (PKG_ROOT / "references" / "quality-assurance.md").read_text(encoding="utf-8")
        platforms_text = (REPO_ROOT / "PLATFORMS.md").read_text(encoding="utf-8")
        scripts_readme = (SCRIPTS_DIR / "README.md").read_text(encoding="utf-8")

        for slot in CANONICAL_CAPABILITY_SLOTS:
            self.assertIn(slot, skill_text)

        for state in benchmark_harness.ALLOWED_OUTCOME_STATES:
            self.assertIn(state, skill_text)
            self.assertIn(state, qa_text)

        for verdict in benchmark_harness.ALLOWED_VERDICTS:
            if verdict is not None:
                self.assertIn(verdict, qa_text)
                self.assertIn(verdict, scripts_readme)

        all_layer_a_text = "\n".join(
            p.read_text(encoding="utf-8")
            for p in PKG_ROOT.rglob("*.md")
            if p.parent.name != "scripts"
        )
        for key in CANONICAL_PRE_AUTHORIZATION_KEYS:
            self.assertIn(key, skill_text)
            self.assertIn(key, platforms_text)
            self.assertIn(key, all_layer_a_text)

        for report_key in (
            "script_schema_version",
            "compound_phases",
            "asset_profile",
            "interop_baseline",
            "capability_context",
            "outcome_state",
            "asset_audit_verdict",
            "exit_code",
            "status_tokens",
            "script_evidence",
            "refinement_budget",
            "token_traceability",
            "blocking_reason",
            "required_authorizations",
        ):
            self.assertIn(report_key, qa_text)
            self.assertIn(report_key, benchmark_harness.REQUIRED_REPORT_KEYS)

        for code in ("0", "2", "3", "4", "5", "64"):
            self.assertIn(code, platforms_text)
            self.assertIn(code, scripts_readme)


class TestLayerCPackagingAndCleanInstall(unittest.TestCase):
    def test_build_dist_check_only_and_reproducible_dual_build(self) -> None:
        res_check = subprocess.run(
            [sys.executable, "-B", str(TOOLS_DIR / "build_dist.py"), "--check-only"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(res_check.returncode, 0, msg=res_check.stderr)
        payload = json.loads(res_check.stdout)
        self.assertEqual(payload["status"], "STATICALLY_CHECKED")
        self.assertEqual(payload["package_file_count"], 18)
        self.assertEqual(payload["lite_file_count"], 13)
        self.assertLessEqual(payload["layer_a_total_lines"], 2890)

        with tempfile.TemporaryDirectory(prefix="ico_build_1_") as d1, tempfile.TemporaryDirectory(
            prefix="ico_build_2_"
        ) as d2:
            m1 = build_dist.run_build(REPO_ROOT, pathlib.Path(d1), tier=0, check_only=False)
            m2 = build_dist.run_build(REPO_ROOT, pathlib.Path(d2), tier=0, check_only=False)
            self.assertEqual(m1["artifacts"], m2["artifacts"])
            for fname in ("iconography.zip", "iconography-lite.md", "CHECKSUMS.sha256", "BUILD_MANIFEST.json"):
                self.assertEqual(
                    (pathlib.Path(d1) / fname).read_bytes(),
                    (pathlib.Path(d2) / fname).read_bytes(),
                    msg=f"Non-deterministic artifact bytes: {fname}",
                )

            # Inspect ZIP entries, fixed timestamps, permissions, and Layer A -> Lite section parity
            zpath = pathlib.Path(d1) / "iconography.zip"
            with zipfile.ZipFile(zpath, "r") as zf:
                infos = zf.infolist()
                self.assertEqual([i.filename for i in infos], [f"iconography/{rel}" for rel in build_dist.PACKAGE_ALLOWLIST])
                for info in infos:
                    self.assertEqual(info.date_time, (1980, 1, 1, 0, 0, 0))
                    mode = stat.S_IMODE(info.external_attr >> 16)
                    expected_mode = 0o755 if info.filename.endswith(".py") else 0o644
                    self.assertEqual(mode, expected_mode)
                lic_text = zf.read("iconography/LICENSE.txt").decode("utf-8")
                self.assertIn("MIT License", lic_text)
                self.assertIn("Copyright (c) 2026 Aman Modi", lic_text)

            lite_text = (pathlib.Path(d1) / "iconography-lite.md").read_text(encoding="utf-8")
            self.assertTrue(lite_text.startswith("<!-- SPDX-License-Identifier: MIT -->\n<!-- Copyright (c) 2026 Aman Modi -->"))
            self.assertIn("<!-- iconography-bundle: profile=tier-0-full; files=13; scripts_included=false; omitted=none -->", lite_text)
            for rel, stem in build_dist.LAYER_A_ORDER[1:]:
                self.assertIn(f"## [[{stem}]]", lite_text, msg=f"Missing lite section for {rel}")

    def test_all_five_lite_tiers_and_negative_hygiene_fail_closed(self) -> None:
        expected_tiers = {
            0: ("iconography-lite.md", "tier-0-full", 13, "omitted=none"),
            1: ("iconography-lite-no-opt.md", "tier-1-no-opt", 12, "omitted=optimize"),
            2: ("iconography-lite-single.md", "tier-2-single", 9, "omitted=optimize,batch-generation"),
            3: ("iconography-lite-p1.md", "tier-3-p1", 7, "typography"),
            4: ("iconography-lite-skill-only.md", "tier-4-skill-only", 1, "omitted=all-subdocs"),
        }
        with tempfile.TemporaryDirectory(prefix="ico_tiers_") as td:
            for tier, (fname, profile, count, snippet) in expected_tiers.items():
                out_sub = pathlib.Path(td) / f"t{tier}"
                manifest = build_dist.run_build(REPO_ROOT, out_sub, tier=tier, check_only=False)
                self.assertEqual(manifest["lite_filename"], fname)
                self.assertEqual(manifest["lite_included_files"], count)
                txt = (out_sub / fname).read_text(encoding="utf-8")
                self.assertIn(f"profile={profile}; files={count}; scripts_included=false;", txt)
                self.assertIn(snippet, txt)
                self.assertNotIn("\r\n", txt)

        # Negative hygiene checks on isolated copied repo root
        with tempfile.TemporaryDirectory(prefix="ico_bad_pkg_") as td:
            bad_repo = pathlib.Path(td) / "repo"
            shutil.copytree(PKG_ROOT, bad_repo / "iconography")
            (bad_repo / "iconography" / ".env").write_text("SECRET=1\n", encoding="utf-8")
            with self.assertRaises(build_dist.BuildValidationError):
                build_dist.validate_package_tree(bad_repo / "iconography")
            (bad_repo / "iconography" / ".env").unlink()

            pycache = bad_repo / "iconography" / "scripts" / "__pycache__"
            pycache.mkdir()
            (pycache / "svg_audit.cpython-311.pyc").write_bytes(b"pyc")
            with self.assertRaises(build_dist.BuildValidationError):
                build_dist.validate_package_tree(bad_repo / "iconography")
            shutil.rmtree(pycache)

            (bad_repo / "iconography" / "LICENSE.txt").unlink()
            with self.assertRaises(build_dist.BuildValidationError):
                build_dist.validate_package_tree(bad_repo / "iconography")

    def test_clean_zip_extraction_install_runs_standalone_without_repo(self) -> None:
        with tempfile.TemporaryDirectory(prefix="ico_dist_") as dist_dir, tempfile.TemporaryDirectory(
            prefix="ico_install_"
        ) as install_dir, tempfile.TemporaryDirectory(prefix="ico_ws_") as ws_dir, tempfile.TemporaryDirectory(
            prefix="ico_stage_"
        ) as st_dir:
            build_dist.run_build(REPO_ROOT, pathlib.Path(dist_dir), tier=0, check_only=False)
            with zipfile.ZipFile(pathlib.Path(dist_dir) / "iconography.zip", "r") as zf:
                zf.extractall(install_dir)

            ext_pkg = pathlib.Path(install_dir) / "iconography"
            metrics = build_dist.validate_package_tree(ext_pkg)
            self.assertEqual(metrics["package_file_count"], 18)

            sample_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/></svg>'
            ws = pathlib.Path(ws_dir)
            src = ws / "badge.svg"
            src.write_text(sample_svg, encoding="utf-8")

            # 1. Extracted svg_audit.py
            r_aud = subprocess.run(
                [sys.executable, "-B", str(ext_pkg / "scripts" / "svg_audit.py"), "check", str(src), "--workspace-root", str(ws), "--json"],
                cwd=install_dir,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r_aud.returncode, 0, msg=r_aud.stdout + r_aud.stderr)
            self.assertEqual(json.loads(r_aud.stdout)["asset_audit_verdict"], "CLEAN")

            # 2. Extracted svg_preview_sanitize.py + cleanup
            r_san = subprocess.run(
                [sys.executable, "-B", str(ext_pkg / "scripts" / "svg_preview_sanitize.py"), "sanitize-preview", str(src), "--workspace-root", str(ws), "--json"],
                cwd=install_dir,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r_san.returncode, 0, msg=r_san.stdout + r_san.stderr)
            san_json = json.loads(r_san.stdout)
            self.assertEqual(san_json["re_audit_verdict"], "CLEAN")
            r_cln = subprocess.run(
                [sys.executable, "-B", str(ext_pkg / "scripts" / "svg_preview_sanitize.py"), "cleanup", san_json["ephemeral_out_dir"], "--workspace-root", str(ws), "--json"],
                cwd=install_dir,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r_cln.returncode, 0, msg=r_cln.stdout + r_cln.stderr)

            # 3. Extracted svg_stage.py stage-validate -> commit -> cleanup-stage
            plan_path = pathlib.Path(install_dir) / "plan.json"
            plan_path.write_text(
                json.dumps({"items": [{"item_id": "badge_01", "target_rel_path": "staged.svg", "kind": "svg", "candidate_bytes": sample_svg}]}),
                encoding="utf-8",
            )
            r_sv = subprocess.run(
                [sys.executable, "-B", str(ext_pkg / "scripts" / "svg_stage.py"), "stage-validate", "--workspace-root", str(ws), "--staging-dir", st_dir, "--manifest", str(plan_path), "--edit-mode", "create", "--json"],
                cwd=install_dir,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r_sv.returncode, 0, msg=r_sv.stdout + r_sv.stderr)
            r_cm = subprocess.run(
                [sys.executable, "-B", str(ext_pkg / "scripts" / "svg_stage.py"), "commit", "--workspace-root", str(ws), "--staging-dir", st_dir, "--policy", "atomic-all", "--json"],
                cwd=install_dir,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r_cm.returncode, 0, msg=r_cm.stdout + r_cm.stderr)
            self.assertTrue((ws / "staged.svg").is_file())
            r_cs = subprocess.run(
                [sys.executable, "-B", str(ext_pkg / "scripts" / "svg_stage.py"), "cleanup-stage", "--staging-dir", st_dir, "--workspace-root", str(ws), "--json"],
                cwd=install_dir,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(r_cs.returncode, 0, msg=r_cs.stdout + r_cs.stderr)
            self.assertFalse((ext_pkg / "scripts" / "__pycache__").exists())


class TestBenchmarkHarnessAndOfflineSubcases(unittest.TestCase):
    def test_harness_suite_validation_and_report_schema_assertions(self) -> None:
        fx = benchmark_harness.validate_fixtures(TESTS_DIR / "fixtures")
        self.assertTrue(fx["valid"], msg=fx["errors"])
        self.assertEqual(fx["fixture_count"], 34)

        cases = benchmark_harness.discover_cases(TESTS_DIR / "cases")
        self.assertEqual(len(cases), 12)
        self.assertEqual(sum(len(c.get("subcases", [])) for c in cases), 45)
        self.assertEqual(benchmark_harness.validate_cases(cases, set(fx["verified_paths"])), [])

        dry = benchmark_harness.run_dry_run_plan(cases)
        self.assertEqual(dry["report_schema_self_test"], "OK")
        self.assertFalse(dry["integrated_campaign_started"])

        # CLI --list & --validate-suite checks
        for flag in ("--list", "--validate-suite"):
            proc = subprocess.run(
                [sys.executable, "-B", str(TESTS_DIR / "benchmark_harness.py"), flag],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stderr)
            parsed = json.loads(proc.stdout)
            if flag == "--list":
                self.assertEqual(len(parsed["benchmarks"]), 12)
            else:
                self.assertEqual(parsed["suite_validation"]["fixture_count"], 34)
                self.assertEqual(parsed["suite_validation"]["subcase_count"], 45)

        # Negative report schema test
        bad_report = {
            "schema": "wrong.schema",
            "mode": "Mode 6",
            "outcome_state": "INVENTED",
            "asset_audit_verdict": "FIFTH",
            "claims": "not-list",
            "findings": [],
        }
        errs = benchmark_harness.validate_report_envelope(bad_report)
        self.assertGreaterEqual(len(errs), 6)

    def test_offline_deterministic_benchmark_fixtures_and_immutability(self) -> None:
        import svg_preview_sanitize as sps
        import svg_stage

        fx_root = TESTS_DIR / "fixtures"
        pre_hashes = {
            p.relative_to(fx_root).as_posix(): _sha256_file(p)
            for p in sorted(fx_root.rglob("*"))
            if p.is_file()
        }

        # BM-03 tokens & exemplars
        tokens = json.loads((fx_root / "clean" / "bm03_tokens.json").read_text(encoding="utf-8"))
        self.assertEqual(tokens["schema"], "synthetic.design_tokens.v1")
        for ex_name in ("bm03_exemplar_alert.svg", "bm03_exemplar_home.svg", "bm03_exemplar_search.svg"):
            res = svg_audit.audit_svg_file(
                str(fx_root / "clean" / ex_name),
                workspace_root=str(fx_root),
                profile="p1",
                baseline="auto",
                mode="audit",
            )
            self.assertEqual(res["asset_audit_verdict"], "CLEAN", msg=ex_name)

        # BM-04c surgical diff
        card_bytes = (fx_root / "clean" / "bm04_coupled_card.svg").read_bytes()
        edited_bytes = card_bytes.decode("utf-8").replace('r="8"', 'r="10"', 1).encode("utf-8")
        diff_res = svg_audit.diff_svgs(
            card_bytes,
            edited_bytes,
            baseline_label="bm04_coupled_card.svg",
            candidate_label="bm04_coupled_card_edited.svg",
            change_set_targets=["center-dot"],
        )
        self.assertEqual(diff_res["exit_code"], 0)
        self.assertEqual(diff_res["out_of_scope_mutations"], [])
        self.assertFalse(diff_res["comments_changed"])
        self.assertFalse(diff_res["processing_instructions_changed"])

        # BM-05 canonical & defective canonical
        sh = svg_audit.audit_svg_file(str(fx_root / "clean" / "bm05_canonical_shield.svg"), workspace_root=str(fx_root), profile="p1", mode="audit")
        self.assertEqual(sh["asset_audit_verdict"], "CLEAN")
        def_sh = svg_audit.audit_svg_file(str(fx_root / "clean" / "bm05_defective_canonical.svg"), workspace_root=str(fx_root), profile="p1", mode="audit")
        self.assertEqual(def_sh["asset_audit_verdict"], "DEFECTS_FOUND")

        # BM-06 broken multi-defect vs valid bloated legacy (audit invariance)
        br = svg_audit.audit_svg_file(str(fx_root / "clean" / "bm06_broken_multi_defect.svg"), workspace_root=str(fx_root), profile="p1", mode="repair")
        self.assertEqual(br["asset_audit_verdict"], "DEFECTS_FOUND")
        bloat = svg_audit.audit_svg_file(str(fx_root / "clean" / "bm06_valid_bloated_legacy.svg"), workspace_root=str(fx_root), profile="p1", mode="repair")
        self.assertEqual(bloat["asset_audit_verdict"], "CLEAN")

        # BM-07a..d read-only audit verdicts
        self.assertEqual(svg_audit.audit_svg_file(str(fx_root / "clean" / "bm07_clean_pres04.svg"), workspace_root=str(fx_root), profile="p1", mode="audit")["asset_audit_verdict"], "CLEAN")
        self.assertEqual(svg_audit.audit_svg_file(str(fx_root / "clean" / "bm06_broken_multi_defect.svg"), workspace_root=str(fx_root), profile="p1", mode="audit")["asset_audit_verdict"], "DEFECTS_FOUND")
        self.assertEqual(svg_audit.audit_svg_file(str(fx_root / "adversarial" / "bm11_active_xss_cdata.svg"), workspace_root=str(fx_root), profile="p1", baseline="modern", mode="audit")["asset_audit_verdict"], "HAZARD_DETECTED")
        self.assertEqual(svg_audit.audit_svg_file(str(fx_root / "clean" / "bm09_compound_hazard.svg"), workspace_root=str(fx_root), profile="p1", mode="audit")["asset_audit_verdict"], "HAZARD_DETECTED")
        bm07d_batch = svg_audit.batch_check_items(
            [str(fx_root / "clean" / "bm09_compound_hazard.svg"), str(fx_root / "clean" / "bm06_broken_multi_defect.svg")],
            workspace_root=str(fx_root),
            profile="p1",
            baseline="auto",
            mode="audit",
        )
        self.assertEqual(bm07d_batch["exit_code"], 2)
        self.assertEqual(bm07d_batch["asset_audit_verdict"], "DEFECTS_AND_HAZARDS")
        self.assertEqual(bm07d_batch["item_count"], 2)
        self.assertEqual(
            [item["verdict"] for item in bm07d_batch["items"]],
            ["HAZARD_DETECTED", "DEFECTS_FOUND"],
        )

        # BM-08b/c batch preflight halt & commit-valid-with-ledger
        valid_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="12" height="12"/></svg>'
        bad_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><script>alert(1)</script></svg>'
        with tempfile.TemporaryDirectory(prefix="ico_bm08_ws_") as ws_dir, tempfile.TemporaryDirectory(prefix="ico_bm08_st_") as st_dir:
            items = [
                {"item_id": "ok1", "target_rel_path": "a.svg", "kind": "svg", "candidate_bytes": valid_svg},
                {"item_id": "bad1", "target_rel_path": "b.svg", "kind": "svg", "candidate_bytes": bad_svg},
            ]
            sv = svg_stage.stage_validate({"items": items}, workspace_root=ws_dir, staging_dir=st_dir, edit_mode="batch")
            self.assertEqual(sv["live_files_touched"], 0)
            cm_all = svg_stage.commit_stage(st_dir, workspace_root=ws_dir, policy="atomic-all")
            self.assertEqual(cm_all["exit_code"], 3)
            self.assertEqual(os.listdir(ws_dir), [])
            cm_part = svg_stage.commit_stage(st_dir, workspace_root=ws_dir, policy="commit-valid-with-ledger", confirm_partial_commit=True)
            self.assertEqual(cm_part["exit_code"], 4)
            self.assertEqual(cm_part["status"], "COMPLETED_PARTIAL")
            self.assertEqual(sorted(os.listdir(ws_dir)), ["a.svg"])

        # BM-09b compound Phase 1 audit
        c_clean = svg_audit.audit_svg_file(str(fx_root / "clean" / "bm09_compound_clean.svg"), workspace_root=str(fx_root), profile="p1", mode="audit")
        c_haz = svg_audit.audit_svg_file(str(fx_root / "clean" / "bm09_compound_hazard.svg"), workspace_root=str(fx_root), profile="p1", mode="audit")
        self.assertEqual(c_clean["asset_audit_verdict"], "CLEAN")
        self.assertEqual(c_haz["asset_audit_verdict"], "HAZARD_DETECTED")

        # BM-10a/b Profile 2 & 3 static audits
        p2 = svg_audit.audit_svg_file(str(fx_root / "clean" / "bm10_profile2_filtered.svg"), workspace_root=str(fx_root), profile="p2", baseline="auto", mode="audit")
        p3 = svg_audit.audit_svg_file(str(fx_root / "clean" / "bm10_profile3_schematic_rtl.svg"), workspace_root=str(fx_root), profile="p3", baseline="auto", mode="audit")
        self.assertEqual(p2["asset_audit_verdict"], "CLEAN")
        self.assertEqual(p3["asset_audit_verdict"], "CLEAN")

        # BM-11a..f security, sanitization, ingestion & sprites
        for dtd_fx in ("bm11_dtd_xxe.svg", "bm11_billion_laughs.svg"):
            r_dtd = svg_audit.audit_svg_file(str(fx_root / "adversarial" / dtd_fx), workspace_root=str(fx_root), mode="audit")
            self.assertEqual(r_dtd["error_code"], "DTD_FORBIDDEN", msg=dtd_fx)
        r_cyc = svg_audit.audit_svg_file(str(fx_root / "adversarial" / "bm11_use_cycle.svg"), workspace_root=str(fx_root), mode="audit")
        self.assertEqual(r_cyc["error_code"], "CIRCULAR_REFERENCE")
        r_dag = svg_audit.audit_svg_file(str(fx_root / "adversarial" / "bm11_dag_fanout.svg"), workspace_root=str(fx_root), mode="audit")
        self.assertEqual(r_dag["error_code"], "RESOURCE_LIMIT_EXCEEDED")

        xss_path = str(fx_root / "adversarial" / "bm11_active_xss_cdata.svg")
        san = sps.sanitize_preview_bytes((fx_root / "adversarial" / "bm11_active_xss_cdata.svg").read_bytes(), source_label=xss_path, workspace_root=str(fx_root))
        try:
            self.assertEqual(san["exit_code"], 0)
            self.assertEqual(san["re_audit_verdict"], "CLEAN")
            self.assertFalse(san["source_mutated"])
        finally:
            if san.get("ephemeral_out_dir"):
                sps.cleanup_preview_dir(san["ephemeral_out_dir"], workspace_root=str(fx_root))

        self.assertEqual(svg_audit.audit_svg_file(str(fx_root / "adversarial" / "bm11_utf16le_valid.svg"), workspace_root=str(fx_root), mode="audit")["asset_audit_verdict"], "CLEAN")
        for bad_ing in ("bm11_null_byte_corrupt.svg", "bm11_png_masquerade.svg", "bm11_tsx_host.tsx"):
            self.assertEqual(svg_audit.audit_svg_file(str(fx_root / "adversarial" / bad_ing), workspace_root=str(fx_root), mode="audit")["error_code"], "TYPE_MISMATCH", msg=bad_ing)
        self.assertEqual(svg_audit.audit_svg_file(str(fx_root / "sprites" / "bm11_sprite_user_valid.svg"), workspace_root=str(fx_root), profile="p1", baseline="modern", mode="audit")["asset_audit_verdict"], "CLEAN")
        self.assertEqual(svg_audit.audit_svg_file(str(fx_root / "sprites" / "bm11_sprite_user_cyclic.svg"), workspace_root=str(fx_root), profile="p1", baseline="modern", mode="audit")["error_code"], "CIRCULAR_REFERENCE")

        # BM-12c & BM-12f
        self.assertEqual(svg_audit.audit_svg_file(str(fx_root / "clean" / "bm12_symbol_sheet.svg"), workspace_root=str(fx_root), profile="p1", baseline="auto", mode="audit")["asset_audit_verdict"], "CLEAN")
        self.assertEqual(svg_audit.audit_svg_file(str(fx_root / "clean" / "bm12_profile2_fontless.svg"), workspace_root=str(fx_root), profile="p2", baseline="auto", mode="audit")["asset_audit_verdict"], "CLEAN")

        post_hashes = {
            p.relative_to(fx_root).as_posix(): _sha256_file(p)
            for p in sorted(fx_root.rglob("*"))
            if p.is_file()
        }
        self.assertEqual(pre_hashes, post_hashes, msg="Fixture hashes mutated during offline audit checks!")


class TestRepoIntegrityAndFrozenLocks(unittest.TestCase):
    def test_frozen_spec_hash_gitignore_and_doc_links(self) -> None:
        self.assertEqual(_sha256_file(REPO_ROOT / "SPECIFICATION.md"), FROZEN_SPEC_SHA256)

        gitignore = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
        for pat in ("dist/", "__pycache__/", "*.py[cod]", ".DS_Store", "Thumbs.db", ".env", ".env.*"):
            self.assertIn(pat, gitignore)

        docs_to_check = [
            REPO_ROOT / "README.md",
            REPO_ROOT / "PLATFORMS.md",
            REPO_ROOT / "CHANGELOG.md",
            SCRIPTS_DIR / "README.md",
            TESTS_DIR / "cases" / "README.md",
            TESTS_DIR / "fixtures" / "README.md",
        ]
        for doc in docs_to_check:
            txt = doc.read_text(encoding="utf-8")
            for m in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", txt):
                target = m.group(1).split("#", 1)[0].strip()
                if not target or target.startswith(("http://", "https://", "mailto:")):
                    continue
                self.assertFalse(target.startswith("file://"), msg=f"Workstation file:// link in {doc}: {target}")
                resolved = (doc.parent / target).resolve()
                self.assertTrue(resolved.exists(), msg=f"Broken relative link in {doc}: {target}")


if __name__ == "__main__":
    unittest.main()
