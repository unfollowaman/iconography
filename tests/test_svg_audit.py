"""Comprehensive synthetic-cleanroom unit, security, and parity tests for svg_audit.py."""
from __future__ import annotations

import base64
import json
import os
import struct
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zlib
from unittest import mock

sys.dont_write_bytecode = True

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS_DIR = os.path.join(REPO_ROOT, "iconography", "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import svg_audit  # noqa: E402


def _make_minimal_png(width: int = 1, height: int = 1) -> bytes:
    """Build a valid minimal PNG using stdlib struct + zlib."""
    def _chunk(ctype: bytes, data: bytes) -> bytes:
        body = ctype + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    raw_scanline = b"\x00" + b"\xff\x00\x00" * width
    idat = zlib.compress(raw_scanline * height)
    return b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) + _chunk(b"IDAT", idat) + _chunk(b"IEND", b"")


CLEAN_SVG = (
    b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24">'
    b'<title>Home</title>'
    b'<path id="roof" d="M3 12L12 3L21 12" fill="none" stroke="#111111" stroke-width="2"/>'
    b'</svg>'
)


class TestIngestionAndEncoding(unittest.TestCase):
    def test_clean_svg_audit_and_envelope_schema(self) -> None:
        res = svg_audit.audit_svg_bytes(CLEAN_SVG, "home.svg", profile="p1", mode="create")
        self.assertEqual(res["status"], "OK")
        self.assertEqual(res["asset_audit_verdict"], "CLEAN")
        self.assertEqual(res["exit_code"], 0)
        self.assertIsNone(res["error_code"])
        self.assertFalse(res["preview_quarantine_required"])
        # Verify superset keys
        for key in (
            "schema_version", "tool", "subcommand", "status", "error_code", "exit_code",
            "resolved_baseline", "asset_audit_verdict", "outcome_state",
            "preview_quarantine_required", "file", "input_sha256", "dtd_stripped",
            "encoding", "context", "ast_summary", "unexpanded_ast_only", "cycle_chain",
            "findings", "hazards", "sprites_checked", "checks_executed", "checks_skipped",
            "scope_note",
        ):
            self.assertIn(key, res)
        self.assertNotIn("metrics", res)
        self.assertEqual(len(res["input_sha256"]), 64)

    def test_utf8_bom_and_utf16_with_bom_accepted(self) -> None:
        utf8_bom = b"\xef\xbb\xbf" + CLEAN_SVG
        self.assertEqual(svg_audit.audit_svg_bytes(utf8_bom)["encoding"], "utf-8-sig")

        utf16_le = ('<?xml version="1.0" encoding="UTF-16"?>' + CLEAN_SVG.decode("utf-8")).encode("utf-16-le")
        res_le = svg_audit.audit_svg_bytes(b"\xff\xfe" + utf16_le)
        self.assertEqual(res_le["status"], "OK")
        self.assertEqual(res_le["encoding"], "utf-16-le")

        utf16_be = ('<?xml version="1.0" encoding="UTF-16"?>' + CLEAN_SVG.decode("utf-8")).encode("utf-16-be")
        res_be = svg_audit.audit_svg_bytes(b"\xfe\xff" + utf16_be)
        self.assertEqual(res_be["status"], "OK")
        self.assertEqual(res_be["encoding"], "utf-16-be")

    def test_utf32_and_bomless_utf16_rejected(self) -> None:
        for bad in (b"\xff\xfe\x00\x00<svg/>", b"\x00\x00\xfe\xff<svg/>", CLEAN_SVG.decode("utf-8").encode("utf-16-le")):
            res = svg_audit.audit_svg_bytes(bad)
            self.assertEqual(res["exit_code"], 3)
            self.assertEqual(res["error_code"], "TYPE_MISMATCH")
            self.assertIsNone(res["asset_audit_verdict"])

    def test_binary_signatures_and_masquerades_rejected(self) -> None:
        samples = [
            _make_minimal_png(),
            b"\xff\xd8\xff\xe0\x00\x10JFIF",
            b"GIF89a\x01\x00",
            b"%PDF-1.7",
            b"PK\x03\x04fakezip",
            b"\x1f\x8b\x08\x00gzip",
            b"<!DOCTYPE html><html><body>x</body></html>",
            b"export const Icon = () => null;",
            b"",
        ]
        for s in samples:
            res = svg_audit.audit_svg_bytes(s)
            self.assertEqual(res["exit_code"], 3)
            self.assertEqual(res["error_code"], "TYPE_MISMATCH")

    def test_control_char_rejected(self) -> None:
        bad = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><title>bad\x07</title></svg>'
        res = svg_audit.audit_svg_bytes(bad)
        self.assertEqual(res["exit_code"], 3)
        self.assertEqual(res["error_code"], "TYPE_MISMATCH")

    def test_xml_syntax_error_exits_2(self) -> None:
        bad = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><path d="M0 0"></svg>'
        res = svg_audit.audit_svg_bytes(bad)
        self.assertEqual(res["exit_code"], 2)
        self.assertEqual(res["error_code"], "XML_SYNTAX_ERROR")


class TestDTDAndBillionLaughs(unittest.TestCase):
    def test_doctype_and_xxe_blocked_by_default(self) -> None:
        xxe = (
            b'<?xml version="1.0"?>'
            b'<!DOCTYPE svg [<!ENTITY xxe SYSTEM "file:///etc/passwd">]>'
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><text>&xxe;</text></svg>'
        )
        res = svg_audit.audit_svg_bytes(xxe)
        self.assertEqual(res["exit_code"], 3)
        self.assertEqual(res["error_code"], "DTD_FORBIDDEN")

    def test_w3c_doctype_strip_opt_in(self) -> None:
        w3c = (
            b'<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN" '
            b'"http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">'
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="10" height="10"/></svg>'
        )
        denied = svg_audit.audit_svg_bytes(w3c, allow_w3c_doctype_strip=False)
        self.assertEqual(denied["error_code"], "DTD_FORBIDDEN")
        self.assertEqual(denied["exit_code"], 3)

        allowed = svg_audit.audit_svg_bytes(w3c, allow_w3c_doctype_strip=True)
        self.assertEqual(allowed["exit_code"], 0)
        self.assertTrue(allowed["dtd_stripped"])

    def test_billion_laughs_xml_blocked_vs_elementtree_baseline(self) -> None:
        lol = (
            b'<!DOCTYPE lolz [<!ENTITY lol "lol">'
            b'<!ENTITY lol1 "&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;">'
            b'<!ENTITY lol2 "&lol1;&lol1;&lol1;&lol1;&lol1;&lol1;&lol1;&lol1;&lol1;&lol1;">'
            b'<!ENTITY lol3 "&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;">]>'
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><text>&lol3;</text></svg>'
        )
        res = svg_audit.audit_svg_bytes(lol, allow_w3c_doctype_strip=True)
        self.assertEqual(res["exit_code"], 3)
        self.assertEqual(res["error_code"], "DTD_FORBIDDEN")
        # Confirm unhardened stdlib ElementTree actually parses/expands this small DTD entity payload (negative baseline)
        et_root = ET.fromstring(lol)
        text_el = et_root.find("{http://www.w3.org/2000/svg}text")
        self.assertIsNotNone(text_el)
        self.assertGreater(len(text_el.text or ""), 1000)


class TestResourceCeilingsAndGraphDP(unittest.TestCase):
    def test_depth_and_viewport_and_filter_ceilings(self) -> None:
        deep = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">' + b"<g>" * 66 + b"</g>" * 66 + b"</svg>"
        self.assertEqual(svg_audit.audit_svg_bytes(deep)["error_code"], "RESOURCE_LIMIT_EXCEEDED")

        huge_vb = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 9000 10"/>'
        self.assertEqual(svg_audit.audit_svg_bytes(huge_vb)["error_code"], "RESOURCE_LIMIT_EXCEEDED")

        huge_area = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 5000 5000"/>'
        self.assertEqual(svg_audit.audit_svg_bytes(huge_area)["error_code"], "RESOURCE_LIMIT_EXCEEDED")

        nan_vb = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 NaN 24"/>'
        self.assertEqual(svg_audit.audit_svg_bytes(nan_vb)["error_code"], "RESOURCE_LIMIT_EXCEEDED")

        bad_blur = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<defs><filter id="f"><feGaussianBlur stdDeviation="500"/></filter></defs></svg>'
        )
        self.assertEqual(svg_audit.audit_svg_bytes(bad_blur)["error_code"], "RESOURCE_LIMIT_EXCEEDED")

    def test_use_amplification_bomb_blocked(self) -> None:
        # 5 levels of 10x <use> = 100,000+ expanded elements (> 50,000 ceiling)
        layers = ['<g id="l0"><rect width="1" height="1"/></g>']
        for i in range(1, 6):
            uses = "".join(f'<use href="#l{i - 1}"/>' for _ in range(10))
            layers.append(f'<g id="l{i}">{uses}</g>')
        bomb = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            f'<defs>{"".join(layers)}</defs><use href="#l5"/></svg>'
        ).encode("utf-8")
        res = svg_audit.audit_svg_bytes(bomb)
        self.assertEqual(res["exit_code"], 3)
        self.assertEqual(res["error_code"], "RESOURCE_LIMIT_EXCEEDED")

    def test_implicit_L_marker_amplification_and_style_selector(self) -> None:
        # Marker-mid amplification using implicit L coordinates and CSS <style> rule
        pts = " ".join(f"{i} {i % 2}" for i in range(100))
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 10">'
            '<style>.amp { marker-mid: url(#m1); }</style>'
            '<defs>'
            '<marker id="m1"><path class="amp2" d="M0 0 1 1 2 0 3 1 4 0 5 1 6 0 7 1 8 0 9 1"/></marker>'
            '<marker id="m2"><rect width="1" height="1"/></marker>'
            '</defs>'
            f'<path class="amp" d="M {pts}"/>'
            '</svg>'
        ).encode("utf-8")
        # Just verify implicit L vertex count helper directly + audit execution
        start_c, mid_c, end_c, _segs = svg_audit.count_path_vertices(f"M {pts}")
        self.assertEqual((start_c, mid_c, end_c), (1, 98, 1))
        res = svg_audit.audit_svg_bytes(svg)
        self.assertIn(res["exit_code"], (0, 2))

    def test_cycle_and_unexpanded_ast_on_cycle(self) -> None:
        cyc = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<defs><g id="a"><use href="#b"/></g><g id="b"><use href="#a"/></g></defs>'
            b'<use href="#a"/></svg>'
        )
        blocked = svg_audit.audit_svg_bytes(cyc)
        self.assertEqual(blocked["exit_code"], 3)
        self.assertEqual(blocked["error_code"], "CYCLE_DETECTED")

        tolerant = svg_audit.audit_svg_bytes(cyc, unexpanded_ast_on_cycle=True)
        self.assertTrue(tolerant["unexpanded_ast_only"])
        self.assertTrue(len(tolerant["cycle_chain"]) >= 2)

    def test_cross_file_sprite_resolution_and_cycle(self) -> None:
        with tempfile.TemporaryDirectory() as ws:
            sp_a = os.path.join(ws, "a.svg")
            sp_b = os.path.join(ws, "b.svg")
            main_f = os.path.join(ws, "main.svg")
            with open(sp_a, "wb") as f:
                f.write(b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><symbol id="s1"><rect width="4" height="4"/></symbol></svg>')
            with open(main_f, "wb") as f:
                f.write(b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><use href="a.svg#s1"/></svg>')
            ok = svg_audit.audit_svg_file(main_f, workspace_root=ws, mode="audit", baseline="modern")
            self.assertEqual(ok["exit_code"], 0)
            self.assertEqual(len(ok["sprites_checked"]), 1)

            # Now introduce cross-file cycle a.svg -> b.svg -> a.svg
            with open(sp_a, "wb") as f:
                f.write(b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><g id="s1"><use href="b.svg#s2"/></g></svg>')
            with open(sp_b, "wb") as f:
                f.write(b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><g id="s2"><use href="a.svg#s1"/></g></svg>')
            cyc = svg_audit.audit_svg_file(main_f, workspace_root=ws, mode="audit")
            self.assertEqual(cyc["exit_code"], 3)
            self.assertEqual(cyc["error_code"], "CYCLE_DETECTED")


class TestSecurityHazardsAndCDATA(unittest.TestCase):
    def test_scripts_handlers_foreignobject_and_obfuscated_uris(self) -> None:
        evil = (
            b'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 24 24">'
            b'<script>alert(1)</script>'
            b'<foreignObject width="10" height="10"/>'
            b'<rect onclick="x()" width="10" height="10"/>'
            b'<use xlink:href="java&#x09;script:alert(1)"/>'
            b'<image href="https://example.invalid/tracker.png"/>'
            b'<style>@import "https://example.invalid/a.css"; .x { background: \\75 rl(https://example.invalid/b); }</style>'
            b'</svg>'
        )
        res = svg_audit.audit_svg_bytes(evil)
        self.assertEqual(res["exit_code"], 2)
        self.assertIsNone(res["error_code"])
        self.assertIn(res["asset_audit_verdict"], ("HAZARD_DETECTED", "DEFECTS_AND_HAZARDS"))
        self.assertTrue(res["preview_quarantine_required"])
        vectors = {h["vector"] for h in res["hazards"]}
        self.assertIn("element-script", vectors)
        self.assertIn("element-foreignobject", vectors)
        self.assertIn("event-handler", vectors)
        self.assertIn("css-import", vectors)

    def test_smil_benign_vs_hostile(self) -> None:
        benign = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<circle cx="12" cy="12" r="5"><animate attributeName="r" values="5;8;5" dur="1s"/></circle>'
            b'</svg>'
        )
        r_audit = svg_audit.audit_svg_bytes(benign, mode="audit")
        self.assertEqual(r_audit["exit_code"], 0)
        self.assertEqual(r_audit["asset_audit_verdict"], "CLEAN")

        r_create = svg_audit.audit_svg_bytes(benign, mode="create")
        self.assertEqual(r_create["exit_code"], 2)
        self.assertEqual(r_create["asset_audit_verdict"], "DEFECTS_FOUND")

        hostile = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<a><set attributeName="href" to="javascript:alert(1)"/></a>'
            b'</svg>'
        )
        r_hostile = svg_audit.audit_svg_bytes(hostile, mode="audit")
        self.assertEqual(r_hostile["exit_code"], 2)
        self.assertIsNone(r_hostile["error_code"])
        self.assertEqual(r_hostile["asset_audit_verdict"], "HAZARD_DETECTED")

    def test_legacy_benign_cdata_parity_and_breakout(self) -> None:
        # <use> inside CSS comment inside CDATA must be treated as LEGACY_BENIGN_CDATA
        benign_cdata = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<style><![CDATA[/* note: styled for <use> */ .a { fill: #111111; }]]></style>'
            b'<rect class="a" width="10" height="10"/></svg>'
        )
        ra = svg_audit.audit_svg_bytes(benign_cdata, mode="audit")
        self.assertEqual(ra["exit_code"], 0)
        self.assertEqual(ra["hazards"], [])
        self.assertTrue(any(f["code"] == "LEGACY_BENIGN_CDATA" and f["severity"] == "Advisory" for f in ra["findings"]))

        rc = svg_audit.audit_svg_bytes(benign_cdata, mode="create")
        self.assertEqual(rc["exit_code"], 2)
        self.assertIsNone(rc["error_code"])
        self.assertTrue(any(f["code"] == "LEGACY_BENIGN_CDATA" and f["severity"] == "Blocking" and f["rule_id"] == "SAFE-04" for f in rc["findings"]))

        breakout = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<style><![CDATA[</style><script>alert(1)</script>]]></style></svg>'
        )
        rb = svg_audit.audit_svg_bytes(breakout, mode="audit")
        self.assertEqual(rb["exit_code"], 2)
        self.assertEqual(rb["asset_audit_verdict"], "HAZARD_DETECTED")

    def test_raster_data_uri_valid_vs_polyglot(self) -> None:
        png_b64 = base64.b64encode(_make_minimal_png()).decode("ascii")
        good = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">'
            f'<image width="10" height="10" href="data:image/png;base64,{png_b64}"/></svg>'
        ).encode("utf-8")
        res = svg_audit.audit_svg_bytes(good, mode="audit", baseline="modern")
        self.assertEqual(res["exit_code"], 0)
        self.assertEqual(res["ast_summary"]["raster_data_count"], 1)

        fake_b64 = base64.b64encode(b"<svg><script>alert(1)</script></svg>").decode("ascii")
        bad = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">'
            f'<image width="10" height="10" href="data:image/png;base64,{fake_b64}"/></svg>'
        ).encode("utf-8")
        self.assertEqual(svg_audit.audit_svg_bytes(bad, baseline="modern")["asset_audit_verdict"], "HAZARD_DETECTED")


class TestPathContainmentAndMockedWindows(unittest.TestCase):
    def test_posix_symlink_escape_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as outside:
            ext_file = os.path.join(outside, "secret.svg")
            with open(ext_file, "wb") as f:
                f.write(CLEAN_SVG)
            link_path = os.path.join(ws, "escape.svg")
            os.symlink(ext_file, link_path)
            res = svg_audit.audit_svg_file(link_path, workspace_root=ws)
            self.assertEqual(res["exit_code"], 3)
            self.assertEqual(res["error_code"], "PATH_VIOLATION")

    def test_mocked_windows_reserved_and_junction(self) -> None:
        with self.assertRaises(svg_audit.AuditAbort) as ctx:
            svg_audit.validate_lexical_path("CON.svg")
        self.assertEqual(ctx.exception.error_code, "PATH_VIOLATION")

        fake_stat = mock.MagicMock(st_mode=0o100644, st_file_attributes=0x0400)
        with mock.patch("os.lstat", return_value=fake_stat):
            self.assertTrue(svg_audit.is_reparse_or_symlink("/tmp/fake_junction"))


class TestEngineeringDiffOutlineBatchAndCLI(unittest.TestCase):
    def test_eng_checks_and_wcag_contrast(self) -> None:
        svg = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<rect width="24" height="24" fill="#ffffff"/>'
            b'<circle id="c1" cx="12" cy="12" r="4" fill="#eeeeee"/>'
            b'<circle id="c1" cx="6" cy="6" r="2"/>'
            b'<use href="#missing"/>'
            b'</svg>'
        )
        res = svg_audit.audit_svg_bytes(svg, mode="create", embed_context="inline-informative")
        self.assertEqual(res["exit_code"], 2)
        codes = {f["code"] for f in res["findings"]}
        self.assertIn("DUPLICATE_ID", codes)
        self.assertIn("DANGLING_FRAGMENT_REF", codes)
        self.assertIn("MISSING_ACCESSIBLE_NAME", codes)
        self.assertIn("LOW_COLOR_CONTRAST", codes)

    def test_diff_detects_text_comments_and_out_of_scope(self) -> None:
        base = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<!-- keep me --><text id="lbl">10th</text><circle id="dot" cx="2" cy="2" r="1"/></svg>'
        )
        cand = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<!-- changed --><text id="lbl">9th</text><circle id="dot" cx="2" cy="2" r="1"/></svg>'
        )
        res = svg_audit.diff_svgs(base, cand, change_set_targets=["lbl"])
        self.assertEqual(res["diff_mode"], "structural-ast-and-line-diff")
        self.assertIn("text_nodes", res["scope_covers"])
        self.assertIn("comments", res["scope_covers"])
        self.assertEqual(res["scope_excludes"], ["visual_rendered_appearance"])
        self.assertTrue(res["comments_changed"])
        self.assertTrue(len(res["out_of_scope_mutations"]) >= 1)
        self.assertEqual(res["exit_code"], 2)

    def test_outline_and_batch_check(self) -> None:
        out = svg_audit.outline_svg(CLEAN_SVG, "home.svg")
        self.assertEqual(out["exit_code"], 0)
        self.assertEqual(out["outline"][0]["tag"], "svg")

        with tempfile.TemporaryDirectory() as ws:
            f1 = os.path.join(ws, "a.svg")
            f2 = os.path.join(ws, "b.svg")
            with open(f1, "wb") as fh:
                fh.write(CLEAN_SVG)
            with open(f2, "wb") as fh:
                fh.write(CLEAN_SVG.replace(b'viewBox="0 0 24 24"', b'viewBox="0 0 32 32"'))
            b_res = svg_audit.batch_check_items([f1, f2], workspace_root=ws)
            self.assertEqual(b_res["item_count"], 2)
            self.assertTrue(len(b_res["cross_file_id_collisions"]) == 1)
            self.assertFalse(b_res["set_style_contract"]["consistent_viewbox"])

    def test_cli_subprocess_stdin_json(self) -> None:
        proc = subprocess.run(
            [sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_audit.py"), "check", "--stdin", "--json"],
            input=CLEAN_SVG,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0)
        payload = json.loads(proc.stdout.decode("utf-8"))
        self.assertEqual(payload["asset_audit_verdict"], "CLEAN")


if __name__ == "__main__":
    unittest.main()
