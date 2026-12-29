"""Comprehensive tests for deep static SVG engineering rules (ENG-04..16, VIS-03) and native non-root EACCES handling."""
from __future__ import annotations

import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS_DIR = os.path.join(REPO_ROOT, "iconography", "scripts")
FIXTURES_DIR = os.path.join(REPO_ROOT, "tests", "fixtures")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import svg_audit  # noqa: E402
import svg_preview_sanitize as sps  # noqa: E402
import svg_stage  # noqa: E402


def _codes(res: dict) -> set[str]:
    return {f["code"] for f in res.get("findings", [])}


class TestEngineeringDepth(unittest.TestCase):
    def test_bm06_broken_catches_all_four_defects_and_bloated_stays_clean(self) -> None:
        broken_p = pathlib.Path(FIXTURES_DIR) / "clean" / "bm06_broken_multi_defect.svg"
        res = svg_audit.audit_svg_file(str(broken_p), workspace_root=FIXTURES_DIR, profile="p1", mode="repair")
        self.assertEqual(res["exit_code"], 2)
        self.assertEqual(res["asset_audit_verdict"], "DEFECTS_FOUND")
        codes = _codes(res)
        self.assertIn("OBB_DEGENERATE_TARGET", codes)
        self.assertIn("FILTER_REGION_TOO_SMALL", codes)
        self.assertIn("MISSING_SRGB_COLOR_INTERPOLATION_FILTERS", codes)
        self.assertIn("COMPOUND_WINDING_HOLE_FAIL", codes)
        self.assertIn("ACUTE_MITER_SILENT_BEVEL", codes)

        bloated_p = pathlib.Path(FIXTURES_DIR) / "clean" / "bm06_valid_bloated_legacy.svg"
        ok = svg_audit.audit_svg_file(str(bloated_p), workspace_root=FIXTURES_DIR, profile="p1", mode="repair")
        self.assertEqual(ok["exit_code"], 0)
        self.assertEqual(ok["asset_audit_verdict"], "CLEAN")

        # Notice the difference: newly created output flags redundant wrappers & dead defs
        bloated_create = svg_audit.audit_svg_bytes(bloated_p.read_bytes(), profile="p1", mode="create")
        self.assertEqual(bloated_create["exit_code"], 2)

    def test_eng04_primitives_and_path_checks(self) -> None:
        bad_rect = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect x="2" y="2" width="0" height="4"/></svg>'
        self.assertIn("INVALID_PRIMITIVE_BOUNDS", _codes(svg_audit.audit_svg_bytes(bad_rect, mode="create")))

        bad_poly = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><polygon points="2,2 10,2 10"/></svg>'
        self.assertIn("ODD_POINTS_COORDINATE_LIST", _codes(svg_audit.audit_svg_bytes(bad_poly, mode="audit")))

        no_m = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="L10 10 20 20" fill="none" stroke="#111"/></svg>'
        self.assertIn("PATH_MISSING_INITIAL_MOVETO", _codes(svg_audit.audit_svg_bytes(no_m, mode="audit")))

        coinc_arc = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<path d="M12 12 A6 6 0 1 0 12 12 Z" fill="#111"/></svg>'
        )
        self.assertIn("COINCIDENT_SINGLE_ARC", _codes(svg_audit.audit_svg_bytes(coinc_arc, mode="create")))

        zero_line = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><line x1="5" y1="5" x2="5" y2="5" stroke="#111"/></svg>'
        zres = svg_audit.audit_svg_bytes(zero_line, mode="create")
        self.assertEqual(zres["exit_code"], 2)
        self.assertIn("ZERO_LENGTH_LINE", _codes(zres))

    def test_eng05_compound_winding_directions_and_evenodd(self) -> None:
        same_winding = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<path d="M2 2 H22 V22 H2 Z M6 6 H18 V18 H6 Z" fill="#111"/></svg>'
        )
        r_bad = svg_audit.audit_svg_bytes(same_winding, mode="audit")
        self.assertEqual(r_bad["exit_code"], 2)
        self.assertIn("COMPOUND_WINDING_HOLE_FAIL", _codes(r_bad))

        opp_winding = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<path d="M2 2 H22 V22 H2 Z M6 6 V18 H18 V6 Z" fill="#111"/></svg>'
        )
        r_ok = svg_audit.audit_svg_bytes(opp_winding, mode="audit")
        self.assertEqual(r_ok["exit_code"], 0)
        self.assertNotIn("COMPOUND_WINDING_HOLE_FAIL", _codes(r_ok))

        evenodd = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<path d="M2 2 H22 V22 H2 Z M6 6 H18 V18 H6 Z" fill="#111" fill-rule="evenodd"/></svg>'
        )
        self.assertEqual(svg_audit.audit_svg_bytes(evenodd, mode="audit")["exit_code"], 0)

    def test_eng06_singular_noop_and_css_transforms(self) -> None:
        sing = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect x="2" y="2" width="4" height="4" transform="scale(0, 1)"/></svg>'
        self.assertIn("SINGULAR_TRANSFORM", _codes(svg_audit.audit_svg_bytes(sing, mode="audit")))

        noop = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><g transform="translate(0,0)"><rect x="2" y="2" width="4" height="4"/></g></svg>'
        self.assertIn("NOOP_TRANSFORM_IN_NEW_OUTPUT", _codes(svg_audit.audit_svg_bytes(noop, mode="create")))
        self.assertNotIn("NOOP_TRANSFORM_IN_NEW_OUTPUT", _codes(svg_audit.audit_svg_bytes(noop, mode="audit")))

        css_tf = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<rect x="4" y="4" width="6" height="6" style="transform-origin: center"/></svg>'
        )
        self.assertIn("CSS_TRANSFORM_IN_NEW_OUTPUT", _codes(svg_audit.audit_svg_bytes(css_tf, mode="create")))

    def test_eng07_stroke_alignment_open_fill_miter_and_overhang(self) -> None:
        sa = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect x="4" y="4" width="8" height="8" stroke-alignment="inside" stroke="#111" fill="none"/></svg>'
        self.assertIn("INVALID_STROKE_ALIGNMENT", _codes(svg_audit.audit_svg_bytes(sa, mode="audit")))

        open_p = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><polyline points="4,18 12,6 20,18" stroke="#111" stroke-width="2"/></svg>'
        self.assertIn("OPEN_STROKE_MISSING_FILL_NONE", _codes(svg_audit.audit_svg_bytes(open_p, mode="audit")))

        # 20 deg corner: sin(10 deg) ~= 0.1736, ratio ~= 5.76 > miterlimit=4 -> silent bevel
        bevel = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<path d="M2 10 L20 12 L2 14" fill="none" stroke="#111" stroke-width="2" stroke-linejoin="miter"/></svg>'
        )
        self.assertIn("ACUTE_MITER_SILENT_BEVEL", _codes(svg_audit.audit_svg_bytes(bevel, mode="audit")))

        # Diagonal square-cap overhang at edge: (1, 1) with sw=2 + linecap="square" extends by sqrt(2) = 1.414 -> -0.414 -> edge overhang at 0.3,0.3
        sq_over = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<line x1="0.3" y1="0.3" x2="10" y2="10" stroke="#111" stroke-width="2" stroke-linecap="square"/></svg>'
        )
        self.assertIn("STROKE_OVERHANG_VIEWBOX", _codes(svg_audit.audit_svg_bytes(sq_over, mode="audit")))

        # Clipped branch skips viewBox overhang false alarm
        clipped = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<defs><clipPath id="c"><rect x="0" y="0" width="24" height="24"/></clipPath></defs>'
            b'<circle cx="0" cy="0" r="10" fill="#111" clip-path="url(#c)"/></svg>'
        )
        self.assertEqual(svg_audit.audit_svg_bytes(clipped, mode="audit")["exit_code"], 0)

    def test_eng08_09_10_11_12_stops_radial_colors_masks_filters(self) -> None:
        bad_stops = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><defs>'
            b'<linearGradient id="g"><stop offset="80%" stop-color="#111"/><stop offset="20%" stop-color="transparent"/></linearGradient>'
            b'</defs><rect width="20" height="20" fill="url(#g)"/></svg>'
        )
        scodes = _codes(svg_audit.audit_svg_bytes(bad_stops, mode="audit"))
        self.assertIn("NON_MONOTONIC_GRADIENT_STOP", scodes)
        self.assertIn("INVALID_STOP_COLOR", scodes)

        bad_rad = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><defs>'
            b'<radialGradient id="rg" cx="0.5" cy="0.5" r="0.3" fx="0.9" fy="0.5" fr="0.1">'
            b'<stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>'
            b'</defs><rect width="20" height="20" fill="url(#rg)"/></svg>'
        )
        rcodes = _codes(svg_audit.audit_svg_bytes(bad_rad, profile="p1", mode="create"))
        self.assertIn("RADIAL_FR_IN_STRICT11", rcodes)
        self.assertIn("RADIAL_FOCAL_OUT_OF_BOUNDS", rcodes)

        bad_col = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<rect x="2" y="2" width="10" height="10" fill="oklch(0.6 0.2 250)"/></svg>'
        )
        self.assertIn("FORBIDDEN_COLOR_SYNTAX", _codes(svg_audit.audit_svg_bytes(bad_col, mode="create")))

        clip_g = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<defs><clipPath id="cg" fill-rule="evenodd"><g><rect width="10" height="10"/></g></clipPath></defs>'
            b'<rect width="20" height="20" clip-path="url(#cg)"/></svg>'
        )
        ccodes = _codes(svg_audit.audit_svg_bytes(clip_g, profile="p1", mode="create"))
        self.assertIn("CLIPPATH_FILL_RULE_IGNORED", ccodes)
        self.assertIn("CLIPPATH_CONTAINS_GROUP", ccodes)

        tight_filter = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><defs>'
            b'<filter id="ft" filterUnits="userSpaceOnUse" x="12" y="12" width="176" height="176" color-interpolation-filters="sRGB">'
            b'<feGaussianBlur stdDeviation="4"/></filter>'
            b'</defs><rect x="20" y="20" width="160" height="160" filter="url(#ft)"/></svg>'
        )
        # Actual margins = 8px; >= 2*4=8px so not Blocking, < 3*4=12px so Major FILTER_REGION_TIGHT!
        tres = svg_audit.audit_svg_bytes(tight_filter, profile="p2", mode="audit")
        self.assertEqual(tres["exit_code"], 2)
        self.assertIn("FILTER_REGION_TIGHT", _codes(tres))

        blend = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect x="2" y="2" width="10" height="10" style="mix-blend-mode: multiply"/></svg>'
        self.assertIn("FORBIDDEN_MIX_BLEND_MODE", _codes(svg_audit.audit_svg_bytes(blend, profile="p2", mode="create")))

    def test_eng13_14_15_16_typography_a11y_ncname_and_strict11(self) -> None:
        # Profile 3 text box collision must detect inner card rect behind large background rect,
        # dominant-baseline + dy on <text> (not multiline <tspan dy>), unit font-size, missing text-anchor
        bad_text = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100">'
            b'<rect x="0" y="0" width="200" height="100" fill="#f8fafc"/>'
            b'<rect x="40" y="30" width="60" height="16" fill="#0f172a"/>'
            b'<text x="70" y="42" font-size="14px" dominant-baseline="middle" dy="2" fill="#ffffff">VERY LONG LABEL</text>'
            b'<text x="70" y="80" font-size="12" text-anchor="middle" fill="#111"><tspan x="70" dy="14">Line2</tspan></text>'
            b'</svg>'
        )
        tcodes = _codes(svg_audit.audit_svg_bytes(bad_text, profile="p3", mode="create"))
        self.assertIn("TEXT_BOX_CLEARANCE_VIOLATION", tcodes)
        self.assertIn("TEXT_BASELINE_DY_COLLISION", tcodes)
        self.assertIn("FONT_SIZE_WITH_UNIT", tcodes)
        self.assertIn("MISSING_TEXT_ANCHOR", tcodes)

        # Standalone multi-line <tspan dy> without dominant-baseline on <text> must NOT false-trigger
        multiline_clean = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100">'
            b'<rect x="20" y="10" width="160" height="80" fill="#0f172a"/>'
            b'<text x="100" y="40" font-size="14" text-anchor="middle" font-family="sans-serif" fill="#ffffff">'
            b'<tspan x="100" dy="0">Alpha</tspan><tspan x="100" dy="18">Beta</tspan></text></svg>'
        )
        mres = svg_audit.audit_svg_bytes(multiline_clean, profile="p3", mode="create")
        self.assertNotIn("TEXT_BASELINE_DY_COLLISION", _codes(mres))
        self.assertEqual(mres["exit_code"], 0)

        desc_lbl = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-labelledby="d1">'
            b'<desc id="d1">Hidden desc</desc><rect x="2" y="2" width="10" height="10"/></svg>'
        )
        self.assertIn("DESC_IN_ARIA_LABELLEDBY", _codes(svg_audit.audit_svg_bytes(desc_lbl, mode="audit")))

        bad_nc = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect id="1bad" x="2" y="2" width="10" height="10"/></svg>'
        self.assertIn("INVALID_NCNAME_ID", _codes(svg_audit.audit_svg_bytes(bad_nc, mode="create")))

        mod_in_s11 = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<circle cx="12" cy="12" r="8" fill="#111" stroke="#fff" paint-order="stroke"/></svg>'
        )
        self.assertIn("STRICT11_PAINT_ORDER", _codes(svg_audit.audit_svg_bytes(mod_in_s11, profile="p1", mode="create")))

    def test_preview_sanitize_supports_profile2_filter_and_profile3_text(self) -> None:
        p3_fx = pathlib.Path(FIXTURES_DIR) / "clean" / "bm10_profile3_schematic_rtl.svg"
        res = sps.sanitize_preview_bytes(p3_fx.read_bytes(), source_label="schematic.svg")
        try:
            self.assertEqual(res["exit_code"], 0)
            self.assertEqual(res["re_audit_verdict"], "CLEAN")
        finally:
            if res.get("ephemeral_out_dir"):
                sps.cleanup_preview_dir(res["ephemeral_out_dir"])

    def test_benchmark_harness_offline_checks(self) -> None:
        harness = os.path.join(REPO_ROOT, "tests", "benchmark_harness.py")
        proc = subprocess.run(
            [sys.executable, "-B", harness, "--run-offline-checks"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        payload = json.loads(proc.stdout)
        summary = payload["offline_checks"]["summary"]
        self.assertEqual(summary["fail"], 0)
        self.assertGreaterEqual(summary["pass"], 25)
        self.assertGreaterEqual(summary["blocked"], 1)


class TestNativeNonRootLinuxEACCES(unittest.TestCase):
    """Un-skipped native EACCES tests running directly under non-root POSIX UID (e.g. appuser)."""

    @unittest.skipUnless(
        os.name == "posix" and hasattr(os, "geteuid") and os.geteuid() != 0,
        "Requires non-root POSIX user so chmod 0o555 enforces real OS EACCES",
    )
    def test_preview_sanitize_unwritable_dir_returns_structured_io_error(self) -> None:
        base_tmp = tempfile.mkdtemp(prefix="iconography-ro-prev-")
        os.chmod(base_tmp, 0o555)
        try:
            clean = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="6"/></svg>'
            res = sps.sanitize_preview_bytes(clean, out_dir=base_tmp)
            self.assertEqual(res["exit_code"], 5)
            self.assertEqual(res["error_code"], "IO_COMMIT_ABORTED")
        finally:
            os.chmod(base_tmp, 0o755)
            shutil.rmtree(base_tmp, ignore_errors=True)

    @unittest.skipUnless(
        os.name == "posix" and hasattr(os, "geteuid") and os.geteuid() != 0,
        "Requires non-root POSIX user so chmod 0o555 enforces real OS EACCES",
    )
    def test_stage_commit_mid_commit_eacces_triggers_real_compensating_rollback(self) -> None:
        with tempfile.TemporaryDirectory(prefix="ico-ro-ws-") as ws, tempfile.TemporaryDirectory(prefix="ico-ro-st-") as st:
            t1 = pathlib.Path(ws) / "first.svg"
            orig = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect x="2" y="2" width="10" height="10"/></svg>'
            cand = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="6"/></svg>'
            t1.write_bytes(orig)
            orig_sha = hashlib.sha256(orig).hexdigest()

            ro_sub = pathlib.Path(ws) / "ro_sub"
            ro_sub.mkdir()
            ro_tgt = ro_sub / "blocked.svg"

            manifest = {
                "items": [
                    {
                        "item_id": "item_ok",
                        "target_rel_path": "first.svg",
                        "candidate_bytes": cand.decode("utf-8"),
                        "overwrite_authorized": True,
                        "expected_sha256": orig_sha,
                    },
                    {
                        "item_id": "item_eacces",
                        "target_rel_path": "ro_sub/blocked.svg",
                        "candidate_bytes": cand.decode("utf-8"),
                    },
                ]
            }
            sv = svg_stage.stage_validate(manifest, workspace_root=ws, staging_dir=st, allow_overwrite=True)
            self.assertEqual(sv["exit_code"], 0)

            os.chmod(ro_sub, 0o555)
            try:
                cm = svg_stage.commit_stage(
                    st,
                    workspace_root=ws,
                    policy="atomic-all",
                    authorized_overwrite_targets=["first.svg"],
                )
                self.assertEqual(cm["exit_code"], 5)
                self.assertEqual(cm["error_code"], "IO_COMMIT_ABORTED")
                self.assertTrue(cm["compensating_rollback_attempted"])
                self.assertFalse(cm["rollback_incomplete"])
                self.assertEqual(cm["rolled_back_count"], 1)
                self.assertEqual(hashlib.sha256(t1.read_bytes()).hexdigest(), orig_sha)
                self.assertFalse(ro_tgt.exists())
                states = {e["item_id"]: e["disk_state"] for e in cm["ledger"]}
                self.assertEqual(states["item_ok"], "STAGED_ROLLED_BACK")
                self.assertEqual(states["item_eacces"], "IO_ABORTED")
            finally:
                os.chmod(ro_sub, 0o755)


if __name__ == "__main__":
    unittest.main()
