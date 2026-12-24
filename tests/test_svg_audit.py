"""Comprehensive synthetic-cleanroom unit, security, regression, and CLI contract tests for svg_audit.py."""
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
        self.assertEqual(res["outcome_state"], "VERIFIED_WITH_CAPABILITY_GAPS")
        self.assertEqual(res["exit_code"], 0)
        self.assertIsNone(res["error_code"])
        self.assertFalse(res["preview_quarantine_required"])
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
        self.assertEqual(res["encoding"]["detected"], "utf-8")
        self.assertEqual(res["encoding"]["bytes"], len(CLEAN_SVG))
        self.assertEqual(res["context"]["baseline"], "strict11")
        self.assertEqual(res["context"]["min_size_px"], 24.0)
        for ast_k in (
            "ast_elements", "expanded_elements_estimate", "defined_ids_count",
            "defined_ids", "transform_max_depth", "editor_namespaces",
            "raster_images_count", "doctype_virtually_stripped",
            "viewBox", "width", "height", "preview_quarantine_required",
        ):
            self.assertIn(ast_k, res["ast_summary"])
        self.assertEqual(len(res["input_sha256"]), 64)

    def test_utf8_bom_and_utf16_with_bom_accepted(self) -> None:
        utf8_bom = b"\xef\xbb\xbf" + CLEAN_SVG
        r_bom = svg_audit.audit_svg_bytes(utf8_bom)
        self.assertEqual(r_bom["encoding"]["detected"], "utf-8-sig")
        self.assertEqual(r_bom["encoding"]["bytes"], len(utf8_bom))

        utf16_le = ('<?xml version="1.0" encoding="UTF-16"?>' + CLEAN_SVG.decode("utf-8")).encode("utf-16-le")
        res_le = svg_audit.audit_svg_bytes(b"\xff\xfe" + utf16_le)
        self.assertEqual(res_le["status"], "OK")
        self.assertEqual(res_le["encoding"]["detected"], "utf-16-le")

        utf16_be = ('<?xml version="1.0" encoding="UTF-16"?>' + CLEAN_SVG.decode("utf-8")).encode("utf-16-be")
        res_be = svg_audit.audit_svg_bytes(b"\xfe\xff" + utf16_be)
        self.assertEqual(res_be["status"], "OK")
        self.assertEqual(res_be["encoding"]["detected"], "utf-16-be")

    def test_utf8_conflicting_xml_encoding_decl_rejected_low02(self) -> None:
        bad = (
            b'<?xml version="1.0" encoding="ISO-8859-1"?>'
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="4" height="4"/></svg>'
        )
        res = svg_audit.audit_svg_bytes(bad)
        self.assertEqual(res["exit_code"], 3)
        self.assertEqual(res["error_code"], "TYPE_MISMATCH")
        self.assertEqual(res["outcome_state"], "BLOCKED_PRECONDITION")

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
        self.assertEqual(res["outcome_state"], "FAILED_VERIFICATION")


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

    def test_w3c_doctype_strip_opt_in_and_case_sensitivity_low02(self) -> None:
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
        self.assertTrue(allowed["ast_summary"]["doctype_virtually_stripped"])

        # XML 1.0 requires uppercase <!DOCTYPE ... PUBLIC ...>; lowercase must be rejected
        lowercase_doctype = (
            b'<!doctype svg public "-//W3C//DTD SVG 1.1//EN" '
            b'"http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">'
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="10" height="10"/></svg>'
        )
        low_res = svg_audit.audit_svg_bytes(lowercase_doctype, allow_w3c_doctype_strip=True)
        self.assertEqual(low_res["exit_code"], 3)
        self.assertEqual(low_res["error_code"], "DTD_FORBIDDEN")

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
        et_root = ET.fromstring(lol)
        text_el = et_root.find("{http://www.w3.org/2000/svg}text")
        self.assertIsNotNone(text_el)
        self.assertGreater(len(text_el.text or ""), 1000)


class TestResourceCeilingsAndGraphDP(unittest.TestCase):
    def test_depth_and_viewport_and_filter_ceilings_med01(self) -> None:
        deep = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">' + b"<g>" * 66 + b"</g>" * 66 + b"</svg>"
        self.assertEqual(svg_audit.audit_svg_bytes(deep)["error_code"], "RESOURCE_LIMIT_EXCEEDED")

        huge_vb = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 9000 10"/>'
        self.assertEqual(svg_audit.audit_svg_bytes(huge_vb)["error_code"], "RESOURCE_LIMIT_EXCEEDED")

        huge_area = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 5000 5000"/>'
        self.assertEqual(svg_audit.audit_svg_bytes(huge_area)["error_code"], "RESOURCE_LIMIT_EXCEEDED")

        for non_finite in (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 NaN 24"/>',
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1e309 24"/>',
            b'<svg xmlns="http://www.w3.org/2000/svg" width="Infinity" height="24" viewBox="0 0 24 24"/>',
        ):
            r = svg_audit.audit_svg_bytes(non_finite)
            self.assertEqual(r["exit_code"], 3)
            self.assertEqual(r["error_code"], "RESOURCE_LIMIT_EXCEEDED")

        bad_blur = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<defs><filter id="f"><feGaussianBlur stdDeviation="500"/></filter></defs></svg>'
        )
        self.assertEqual(svg_audit.audit_svg_bytes(bad_blur)["error_code"], "RESOURCE_LIMIT_EXCEEDED")

        # MED-01: Omitted single filter height defaults to 120%; width="2000%" * 120% = 24x > 16x
        single_axis_filter = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<defs><filter id="f" width="2000%"><feGaussianBlur stdDeviation="1"/></filter></defs></svg>'
        )
        self.assertEqual(svg_audit.audit_svg_bytes(single_axis_filter)["error_code"], "RESOURCE_LIMIT_EXCEEDED")

        # MED-01: Scientific notation in filter percentage & userSpaceOnUse overflow
        sci_filter = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<defs><filter id="f" width="1e9%" height="100%"><feOffset dx="0" dy="0"/></filter></defs></svg>'
        )
        self.assertEqual(svg_audit.audit_svg_bytes(sci_filter)["error_code"], "RESOURCE_LIMIT_EXCEEDED")

        userspace_overflow = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
            b'<defs><filter id="f" filterUnits="userSpaceOnUse" width="1e309" height="100"><feOffset/></filter></defs></svg>'
        )
        self.assertEqual(svg_audit.audit_svg_bytes(userspace_overflow)["error_code"], "RESOURCE_LIMIT_EXCEEDED")

    def test_use_amplification_bomb_blocked(self) -> None:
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
        start_c, mid_c, end_c, _segs = svg_audit.count_path_vertices(f"M {pts}")
        self.assertEqual((start_c, mid_c, end_c), (1, 98, 1))
        res = svg_audit.audit_svg_bytes(svg)
        self.assertEqual(res["exit_code"], 0)
        self.assertGreaterEqual(res["ast_summary"]["expanded_elements_estimate"], 200)

        # Amplification bomb via implicit-L polyline vertices + style marker binding must abort
        pts_bomb = " ".join(f"{i} {i % 2}" for i in range(600))
        bomb_svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 10">'
            '<style>.amp { marker-mid: url(#m1); } .amp2 { marker-mid: url(#m2); }</style>'
            '<defs>'
            '<marker id="m1"><path class="amp2" d="M ' + " ".join(f"{i} 1" for i in range(120)) + '"/></marker>'
            '<marker id="m2"><rect width="1" height="1"/></marker>'
            '</defs>'
            f'<path class="amp" d="M {pts_bomb}"/>'
            '</svg>'
        ).encode("utf-8")
        bomb_res = svg_audit.audit_svg_bytes(bomb_svg)
        self.assertEqual(bomb_res["exit_code"], 3)
        self.assertEqual(bomb_res["error_code"], "RESOURCE_LIMIT_EXCEEDED")

    def test_cycle_and_unexpanded_ast_on_cycle_par01(self) -> None:
        cyc = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<defs><g id="a"><use href="#b"/></g><g id="b"><use href="#a"/></g></defs>'
            b'<use href="#a"/></svg>'
        )
        blocked = svg_audit.audit_svg_bytes(cyc)
        self.assertEqual(blocked["exit_code"], 3)
        self.assertEqual(blocked["error_code"], "CIRCULAR_REFERENCE")

        tolerant = svg_audit.audit_svg_bytes(cyc, unexpanded_ast_on_cycle=True)
        self.assertTrue(tolerant["unexpanded_ast_only"])
        self.assertTrue(len(tolerant["cycle_chain"]) >= 2)
        self.assertEqual(tolerant["error_code"], "CIRCULAR_REFERENCE")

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

            with open(sp_a, "wb") as f:
                f.write(b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><g id="s1"><use href="b.svg#s2"/></g></svg>')
            with open(sp_b, "wb") as f:
                f.write(b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><g id="s2"><use href="a.svg#s1"/></g></svg>')
            cyc = svg_audit.audit_svg_file(main_f, workspace_root=ws, mode="audit")
            self.assertEqual(cyc["exit_code"], 3)
            self.assertEqual(cyc["error_code"], "CIRCULAR_REFERENCE")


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
        self.assertEqual(res["outcome_state"], "FAILED_VERIFICATION")
        self.assertTrue(res["preview_quarantine_required"])
        vectors = {h["vector"] for h in res["hazards"]}
        self.assertIn("element-script", vectors)
        self.assertIn("element-foreignobject", vectors)
        self.assertIn("event-handler", vectors)
        self.assertIn("css-import", vectors)

    def test_style_mixed_cdata_and_style_attr_on_style_element_crit02(self) -> None:
        mixed_import = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<style><![CDATA[.safe { fill: #111111; }]]>@import "https://evil.invalid/leak.css";</style>'
            b'<rect class="safe" width="10" height="10"/></svg>'
        )
        r1 = svg_audit.audit_svg_bytes(mixed_import, mode="audit")
        self.assertEqual(r1["exit_code"], 2)
        self.assertTrue(any(h["vector"] == "css-import" for h in r1["hazards"]))

        mixed_leading_url = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<style>.leak { background: url(https://evil.invalid/a.png); }<![CDATA[.safe { fill: #111111; }]]></style>'
            b'<rect class="safe" width="10" height="10"/></svg>'
        )
        r2 = svg_audit.audit_svg_bytes(mixed_leading_url, mode="audit")
        self.assertEqual(r2["exit_code"], 2)
        self.assertTrue(len(r2["hazards"]) >= 1)

        style_attr_on_style = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<style style="background:url(https://evil.invalid/attr.png)">.safe { fill: #111111; }</style>'
            b'<rect class="safe" width="10" height="10"/></svg>'
        )
        r3 = svg_audit.audit_svg_bytes(style_attr_on_style, mode="audit")
        self.assertEqual(r3["exit_code"], 2)
        self.assertTrue(len(r3["hazards"]) >= 1)

        # NEW-01: Split consecutive CDATA sections inside <style> must be scanned combined
        split_cdata = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<style><![CDATA[@imp]]><![CDATA[ort "https://evil.invalid/a.css";]]></style></svg>'
        )
        r4 = svg_audit.audit_svg_bytes(split_cdata, mode="audit")
        self.assertEqual(r4["exit_code"], 2)
        self.assertEqual(r4["asset_audit_verdict"], "HAZARD_DETECTED")
        self.assertTrue(any(h["vector"] == "css-import" for h in r4["hazards"]))

        # NEW-02: @font-face at start of <style> or style="" (without preceding word char) must be blocked
        font_face_svg = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<style>@font-face { font-family: EvilFont; src: local("Arial"); }</style></svg>'
        )
        r5 = svg_audit.audit_svg_bytes(font_face_svg, mode="audit")
        self.assertEqual(r5["exit_code"], 2)
        self.assertTrue(any(h["vector"] == "css-font-face" for h in r5["hazards"]))

    def test_smil_aliased_prefix_schemes_discard_and_xml_base_high01(self) -> None:
        aliased_xlink = (
            b'<svg xmlns="http://www.w3.org/2000/svg" xmlns:x="http://www.w3.org/1999/xlink" viewBox="0 0 24 24">'
            b'<a><set attributeName="x:href" to="javascript:alert(1)"/></a></svg>'
        )
        r_alias = svg_audit.audit_svg_bytes(aliased_xlink, mode="audit")
        self.assertEqual(r_alias["exit_code"], 2)
        self.assertTrue(len(r_alias["hazards"]) >= 1)

        for scheme in ("data:application/xhtml+xml,&lt;svg/&gt;", "blob:https://evil.invalid/1", "ftp://evil.invalid/a", "livescript:x()"):
            payload = (
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
                f'<a><animate attributeName="href" to="{scheme}"/></a></svg>'
            ).encode("utf-8")
            rs = svg_audit.audit_svg_bytes(payload, mode="audit")
            self.assertEqual(rs["exit_code"], 2, msg=f"Scheme {scheme} was not blocked")
            self.assertTrue(len(rs["hazards"]) >= 1, msg=f"No hazard for scheme {scheme}")

        discard_svg = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<rect id="r" width="4" height="4"><discard begin="1s"/></rect></svg>'
        )
        r_dis = svg_audit.audit_svg_bytes(discard_svg, mode="audit")
        self.assertEqual(r_dis["exit_code"], 2)
        self.assertTrue(any(h["vector"] == "smil-attr" or "discard" in h["target"].lower() for h in r_dis["hazards"]))

        hostile_xml_base = (
            b'<svg xmlns="http://www.w3.org/2000/svg" xml:base="https://evil.invalid/dir/" viewBox="0 0 24 24">'
            b'<use href="sprite.svg#icon"/></svg>'
        )
        r_xb = svg_audit.audit_svg_bytes(hostile_xml_base, mode="audit")
        self.assertEqual(r_xb["exit_code"], 2)
        self.assertTrue(len(r_xb["hazards"]) >= 1)

        # Nested xml:base overriding safe parent
        nested_xb = (
            b'<svg xmlns="http://www.w3.org/2000/svg" xml:base="sub/" viewBox="0 0 24 24">'
            b'<g xml:base="https://evil.invalid/"><use href="sprite.svg#icon"/></g></svg>'
        )
        r_nxb = svg_audit.audit_svg_bytes(nested_xb, mode="audit")
        self.assertEqual(r_nxb["exit_code"], 2)
        self.assertTrue(len(r_nxb["hazards"]) >= 1)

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
        self.assertEqual(r_create["outcome_state"], "FAILED_VERIFICATION")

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

    def test_raster_data_uri_mode_policy_high02_and_polyglot(self) -> None:
        png_b64 = base64.b64encode(_make_minimal_png()).decode("ascii")
        good = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">'
            f'<image width="10" height="10" href="data:image/png;base64,{png_b64}"/></svg>'
        ).encode("utf-8")

        # Preservation modes allow verified raster images (PRES-04 Advisory)
        for keep_mode in ("audit", "edit", "repair", "optimize"):
            res = svg_audit.audit_svg_bytes(good, mode=keep_mode, baseline="modern")
            self.assertEqual(res["exit_code"], 0, msg=f"Failed preservation in {keep_mode}")
            self.assertEqual(res["ast_summary"]["raster_images_count"], 1)

        # HIGH-02: New-output modes forbid <image> and data: URIs (SAFE-06 / SAFE-04 Blocking)
        for new_mode in ("create", "vary", "batch"):
            res = svg_audit.audit_svg_bytes(good, mode=new_mode, baseline="modern")
            self.assertEqual(res["exit_code"], 2, msg=f"<image> allowed unexpectedly in {new_mode}")
            codes = {f["code"] for f in res["findings"]}
            self.assertIn("FORBIDDEN_IMAGE_IN_NEW_OUTPUT", codes)
            self.assertIn("FORBIDDEN_DATA_URI_IN_NEW_OUTPUT", codes)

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

    def test_extensionless_and_bad_extensions_rejected_med02(self) -> None:
        with tempfile.TemporaryDirectory() as ws:
            no_ext = os.path.join(ws, "icon_no_ext")
            dotfile = os.path.join(ws, ".svg")
            txt_file = os.path.join(ws, "icon.txt")
            upper_svg = os.path.join(ws, "ICON.SVG")
            for p in (no_ext, dotfile, txt_file, upper_svg):
                with open(p, "wb") as fh:
                    fh.write(CLEAN_SVG)

            for bad in (no_ext, dotfile, txt_file):
                res = svg_audit.audit_svg_file(bad, workspace_root=ws)
                self.assertEqual(res["exit_code"], 3, msg=f"Should reject {bad}")
                self.assertEqual(res["error_code"], "TYPE_MISMATCH")

            ok = svg_audit.audit_svg_file(upper_svg, workspace_root=ws)
            self.assertEqual(ok["exit_code"], 0)

    def test_mocked_windows_reserved_and_junction(self) -> None:
        with self.assertRaises(svg_audit.AuditAbort) as ctx:
            svg_audit.validate_lexical_path("CON.svg")
        self.assertEqual(ctx.exception.error_code, "PATH_VIOLATION")

        fake_stat = mock.MagicMock(st_mode=0o100644, st_file_attributes=0x0400)
        with mock.patch("os.lstat", return_value=fake_stat):
            self.assertTrue(svg_audit.is_reparse_or_symlink("/tmp/fake_junction"))

    @unittest.skipUnless(os.name == "nt", "Requires native Windows NTFS junction & reserved-name filesystem")
    def test_native_windows_junction_and_reserved_name(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as outside:
            with open(os.path.join(outside, "target.svg"), "wb") as f:
                f.write(CLEAN_SVG)
            junc = os.path.join(ws, "junc_dir")
            proc = subprocess.run(["cmd", "/c", "mklink", "/J", junc, outside], capture_output=True, text=True, check=False)
            self.assertEqual(proc.returncode, 0, msg=proc.stderr)
            self.assertTrue(svg_audit.is_reparse_or_symlink(junc))
            res = svg_audit.audit_svg_file(os.path.join(junc, "target.svg"), workspace_root=ws)
            self.assertEqual(res["exit_code"], 3)
            self.assertEqual(res["error_code"], "PATH_VIOLATION")

    @unittest.skipUnless(sys.platform == "darwin", "Requires native macOS /var -> /private/var APFS host")
    def test_native_macos_var_symlink_canonicalization(self) -> None:
        with tempfile.TemporaryDirectory() as ws:
            p = os.path.join(ws, "mac.svg")
            with open(p, "wb") as f:
                f.write(CLEAN_SVG)
            res = svg_audit.audit_svg_file(p, workspace_root=ws)
            self.assertEqual(res["exit_code"], 0)
            self.assertEqual(res["asset_audit_verdict"], "CLEAN")

    def test_f01_trailing_whitespace_reserved_stems_and_staging_fail_closed(self) -> None:
        invalid_path_cases = [
            "trailing_space.svg ",
            "trailing_dot.svg.",
            "sub/trailing_space.svg ",
            "sub /valid.svg",
            "mixed\\sep/sub\\icon.svg ",
            "CON",
            "CON.svg",
            "CON .svg",
            "CON..svg",
            "CON.svg ",
            "CON.svg.",
            "sub/AUX .svg",
            "LPT1.svg",
            "trailing_tab.svg\t",
            "trailing_nl.svg\n",
        ]
        for bad in invalid_path_cases:
            with self.assertRaises(svg_audit.AuditAbort, msg=f"validate_lexical_path passed {bad!r}") as ctx:
                svg_audit.validate_lexical_path(bad)
            self.assertEqual(ctx.exception.error_code, "PATH_VIOLATION", msg=bad)

        # check_extension_allowed must reject unstripped trailing ASCII/Unicode whitespace suffixes
        for bad_ext in ("trailing_space.svg ", "icon.svg\xa0", "trailing_dot.svg."):
            with self.assertRaises(svg_audit.AuditAbort, msg=f"check_extension_allowed passed {bad_ext!r}") as ctx:
                svg_audit.check_extension_allowed(bad_ext)
            self.assertEqual(ctx.exception.error_code, "TYPE_MISMATCH", msg=bad_ext)

        # Staging CLI must fail closed on trailing spaces & reserved stems without writing any workspace files
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
            for idx, bad_target in enumerate(
                ("trailing_space.svg ", "trailing_dot.svg.", "sub/trailing_space.svg ", "CON .svg", "icon.svg\xa0")
            ):
                manifest_path = os.path.join(st, f"plan_{idx}.json")
                sub_stage = os.path.join(st, f"st_{idx}")
                with open(manifest_path, "w", encoding="utf-8") as fh:
                    json.dump({
                        "items": [{
                            "item_id": f"f01_{idx}",
                            "target_rel_path": bad_target,
                            "kind": "svg",
                            "candidate_bytes": CLEAN_SVG.decode("utf-8"),
                        }]
                    }, fh)
                proc = subprocess.run(
                    [
                        sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_stage.py"),
                        "stage-validate", "--workspace-root", ws, "--staging-dir", sub_stage,
                        "--manifest", manifest_path, "--edit-mode", "create", "--json",
                    ],
                    capture_output=True,
                    check=False,
                )
                self.assertEqual(proc.returncode, 3, msg=f"svg_stage unexpectedly accepted {bad_target!r}")
                payload = json.loads(proc.stdout.decode("utf-8"))
                self.assertEqual(payload["live_files_touched"], 0)
                self.assertIn(payload["error_code"], ("PATH_VIOLATION", "TYPE_MISMATCH"))
                self.assertEqual(os.listdir(ws), [], msg=f"Unexpected workspace artifact created for {bad_target!r}")

            # Ordinary valid filenames (including nested valid path) remain accepted cleanly
            for idx, good_rel in enumerate(("valid.svg", "sub/my icon.svg")):
                good_plan = os.path.join(st, f"good_plan_{idx}.json")
                good_stage = os.path.join(st, f"good_st_{idx}")
                with open(good_plan, "w", encoding="utf-8") as fh:
                    json.dump({
                        "items": [{
                            "item_id": f"ok_{idx}",
                            "target_rel_path": good_rel,
                            "kind": "svg",
                            "candidate_bytes": CLEAN_SVG.decode("utf-8"),
                        }]
                    }, fh)
                ok_proc = subprocess.run(
                    [
                        sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_stage.py"),
                        "stage-validate", "--workspace-root", ws, "--staging-dir", good_stage,
                        "--manifest", good_plan, "--edit-mode", "create", "--json",
                    ],
                    capture_output=True,
                    check=False,
                )
                self.assertEqual(ok_proc.returncode, 0, msg=ok_proc.stdout.decode("utf-8"))
                cm_proc = subprocess.run(
                    [
                        sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_stage.py"),
                        "commit", "--workspace-root", ws, "--staging-dir", good_stage, "--json",
                    ],
                    capture_output=True,
                    check=False,
                )
                self.assertEqual(cm_proc.returncode, 0, msg=cm_proc.stdout.decode("utf-8"))
                self.assertTrue(os.path.isfile(os.path.join(ws, good_rel)))

            # Consistent audit_svg_file and batch-check rejection on trailing space target
            res_audit = svg_audit.audit_svg_file("trailing_space.svg ", workspace_root=ws)
            self.assertEqual(res_audit["exit_code"], 3)
            self.assertEqual(res_audit["error_code"], "PATH_VIOLATION")

            res_batch = svg_audit.batch_check_items(
                [{"item_id": "b1", "target_rel_path": "trailing_space.svg ", "candidate_bytes": CLEAN_SVG.decode("utf-8")}],
                workspace_root=ws,
            )
            self.assertEqual(res_batch["exit_code"], 3)
            self.assertEqual(res_batch["error_code"], "TYPE_MISMATCH")


class TestEngineeringDiffOutlineBatchAndCLI(unittest.TestCase):
    def test_eng_checks_wcag_and_finding_types(self) -> None:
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
        for f in res["findings"]:
            self.assertIsInstance(f["layer"], int)
            self.assertIsInstance(f["rendering_risk_flag"], bool)

    def test_diff_detects_text_comments_out_of_scope_dup_ids_cdata_and_pi_med03(self) -> None:
        base = (
            b'<?pi one?><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<!-- keep me --><text id="lbl">10th</text><circle id="dot" cx="2" cy="2" r="1"/></svg>'
        )
        cand = (
            b'<?pi two?><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<!-- changed --><text id="lbl">9th</text><circle id="dot" cx="2" cy="2" r="1"/></svg>'
        )
        res = svg_audit.diff_svgs(base, cand, change_set_targets=["lbl"])
        self.assertEqual(res["diff_mode"], "structural-ast-and-line-diff")
        self.assertEqual(len(res["scope_covers"]), 9)
        self.assertIn("text_nodes", res["scope_covers"])
        self.assertIn("comments", res["scope_covers"])
        self.assertEqual(res["scope_excludes"], ["visual_rendered_appearance"])
        self.assertTrue(res["comments_changed"])
        self.assertTrue(res["processing_instructions_changed"])
        self.assertIn("baseline_elements", res)
        self.assertIn("candidate_elements", res)
        self.assertIn("changed_lines", res)
        self.assertIn("baseline_audit_status", res)
        self.assertIn("candidate_audit_status", res)
        self.assertEqual(res["exit_code"], 2)

        # MED-03: Duplicate ID sibling collision must not mask changes on either sibling
        dup_base = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<rect id="dup" x="1" y="1" width="2" height="2"/>'
            b'<rect id="dup" x="5" y="5" width="2" height="2"/></svg>'
        )
        dup_cand_first = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<rect id="dup" x="9" y="1" width="2" height="2"/>'
            b'<rect id="dup" x="5" y="5" width="2" height="2"/></svg>'
        )
        dup_cand_second = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<rect id="dup" x="1" y="1" width="2" height="2"/>'
            b'<rect id="dup" x="9" y="5" width="2" height="2"/></svg>'
        )
        d1 = svg_audit.diff_svgs(dup_base, dup_cand_first)
        d2 = svg_audit.diff_svgs(dup_base, dup_cand_second)
        self.assertFalse(d1["ast_identical"])
        self.assertFalse(d2["ast_identical"])

        # MED-03: CDATA modification detected structurally even when length matches
        c_base = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><style><![CDATA[.a{fill:#111111}]]></style></svg>'
        c_cand = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><style><![CDATA[.a{fill:#222222}]]></style></svg>'
        dc = svg_audit.diff_svgs(c_base, c_cand)
        self.assertFalse(dc["ast_identical"])

    def test_outline_and_batch_check_par01(self) -> None:
        out = svg_audit.outline_svg(CLEAN_SVG, "home.svg")
        self.assertEqual(out["exit_code"], 0)
        self.assertEqual(out["outline"][0]["tag"], "svg")
        self.assertEqual(out["hazards_count"], 0)

        with tempfile.TemporaryDirectory() as ws:
            f1 = os.path.join(ws, "a.svg")
            f2 = os.path.join(ws, "b.svg")
            with open(f1, "wb") as fh:
                fh.write(CLEAN_SVG)
            with open(f2, "wb") as fh:
                fh.write(CLEAN_SVG.replace(b'viewBox="0 0 24 24"', b'viewBox="0 0 32 32"'))
            b_res = svg_audit.batch_check_items([f1, f2], workspace_root=ws)
            self.assertEqual(b_res["item_count"], 2)
            self.assertEqual(len(b_res["cross_file_id_collisions"]), 1)
            self.assertFalse(b_res["set_style_contract_summary"]["consistent_viewbox"])

    def test_cli_subprocess_contracts_and_json_usage_error_low02(self) -> None:
        # stdin JSON
        proc = subprocess.run(
            [sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_audit.py"), "check", "--stdin", "--json"],
            input=CLEAN_SVG,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0)
        payload = json.loads(proc.stdout.decode("utf-8"))
        self.assertEqual(payload["asset_audit_verdict"], "CLEAN")

        # Missing args with --json emits JSON USAGE_ERROR exit 64
        bad_cli = subprocess.run(
            [sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_audit.py"), "diff", "--json"],
            capture_output=True,
            check=False,
        )
        self.assertEqual(bad_cli.returncode, 64)
        err_payload = json.loads(bad_cli.stdout.decode("utf-8"))
        self.assertEqual(err_payload["error_code"], "USAGE_ERROR")
        self.assertEqual(err_payload["exit_code"], 64)

        # Multi-path check + batch-check --manifest object schema
        with tempfile.TemporaryDirectory() as ws:
            p1 = os.path.join(ws, "one.svg")
            p2 = os.path.join(ws, "two.svg")
            plan = os.path.join(ws, "plan.json")
            with open(p1, "wb") as f:
                f.write(CLEAN_SVG)
            with open(p2, "wb") as f:
                f.write(CLEAN_SVG.replace(b'id="roof"', b'id="roof2"'))
            with open(plan, "w", encoding="utf-8") as f:
                json.dump({"items": [{"item_id": "m1", "candidate_bytes": CLEAN_SVG.decode("utf-8")}]}, f)

            multi = subprocess.run(
                [
                    sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_audit.py"),
                    "check", "one.svg", "two.svg", "--workspace-root", ws, "--json",
                ],
                capture_output=True,
                check=False,
            )
            self.assertEqual(multi.returncode, 0)
            m_json = json.loads(multi.stdout.decode("utf-8"))
            self.assertEqual(m_json["item_count"], 2)

            bc = subprocess.run(
                [
                    sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_audit.py"),
                    "batch-check", "--manifest", plan, "--workspace-root", ws, "--json",
                ],
                capture_output=True,
                check=False,
            )
            self.assertEqual(bc.returncode, 0)
            bc_json = json.loads(bc.stdout.decode("utf-8"))
            self.assertEqual(bc_json["item_count"], 1)
            self.assertIn("set_style_contract_summary", bc_json)

    def test_css_semicolon_paren_and_unclosed_url_blocked_new06(self) -> None:
        payloads = [
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect style="fill: url(https://evil.invalid/a;b)" width="10" height="10"/></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><style>.a { fill: url(https://evil.invalid/a;b); }</style><rect class="a" width="10" height="10"/></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><style>.a { fill: url(https://evil.invalid/a; }</style><rect class="a" width="10" height="10"/></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect style=\'fill: url("https://evil.invalid/a)b.png")\' width="10" height="10"/></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M0 0 L10 10" marker-end="url(https://evil.invalid/m"/></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><defs><linearGradient id="frag"><stop offset="0" stop-color="#000"/></linearGradient></defs><rect style="fill: url(#frag" width="10" height="10"/></svg>',
        ]
        for idx, p in enumerate(payloads):
            res = svg_audit.audit_svg_bytes(p, file_label=f"probe_{idx}.svg", mode="audit")
            self.assertEqual(res["exit_code"], 2, msg=f"Payload {idx} unexpectedly passed")
            self.assertEqual(res["asset_audit_verdict"], "HAZARD_DETECTED", msg=f"Payload {idx} verdict={res['asset_audit_verdict']}")
            self.assertTrue(len(res["hazards"]) >= 1)

    def test_diff_detects_mixed_content_text_reordering_new08(self) -> None:
        base = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><text id="t">AB<tspan>C</tspan></text></svg>'
        cand = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><text id="t">A<tspan>C</tspan>B</text></svg>'
        res = svg_audit.diff_svgs(base, cand)
        self.assertFalse(res["ast_identical"])
        self.assertTrue(any(m.get("text_changed") is True for m in res["mutations"]))

        # Indentation whitespace around child elements must still compare structurally identical
        ind_a = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><g><rect width="4" height="4"/></g></svg>'
        ind_b = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">\n  <g>\n    <rect width="4" height="4"/>\n  </g>\n</svg>'
        res_ind = svg_audit.diff_svgs(ind_a, ind_b)
        self.assertTrue(res_ind["ast_identical"])

    def test_f02_baseline_selection_href_and_symbol_sprite_sheets(self) -> None:
        # 1. auto baseline selection: p1 -> strict11, p2/p3 -> modern; explicit overrides hold
        bare_use = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<defs><rect id="r1" width="10" height="10"/></defs>'
            b'<use href="#r1"/></svg>'
        )
        r_p1_auto = svg_audit.audit_svg_bytes(bare_use, profile="p1", baseline="auto")
        self.assertEqual(r_p1_auto["resolved_baseline"], "strict11")
        self.assertEqual(r_p1_auto["exit_code"], 2)
        self.assertEqual(r_p1_auto["asset_audit_verdict"], "DEFECTS_FOUND")
        self.assertTrue(any(f["code"] == "BARE_HREF_IN_STRICT11" for f in r_p1_auto["findings"]))

        r_p1_mod = svg_audit.audit_svg_bytes(bare_use, profile="p1", baseline="modern")
        self.assertEqual(r_p1_mod["resolved_baseline"], "modern")
        self.assertEqual(r_p1_mod["exit_code"], 0)
        self.assertEqual(r_p1_mod["asset_audit_verdict"], "CLEAN")

        r_p2_auto = svg_audit.audit_svg_bytes(bare_use, profile="p2", baseline="auto")
        self.assertEqual(r_p2_auto["resolved_baseline"], "modern")
        self.assertEqual(r_p2_auto["exit_code"], 0)

        # 2. Pure <symbol> sprite-sheet ENG-02 exemption vs invalid/missing-viewBox rejections
        bm12_sheet = os.path.join(REPO_ROOT, "tests", "fixtures", "clean", "bm12_symbol_sheet.svg")
        r_sheet = svg_audit.audit_svg_file(bm12_sheet, mode="audit")
        self.assertEqual(r_sheet["exit_code"], 0, msg=r_sheet)
        self.assertEqual(r_sheet["asset_audit_verdict"], "CLEAN")

        # Pure <symbol> sprite sheet with <title> + <defs> also permitted when all symbols carry NCName id + positive viewBox
        sheet_with_defs = (
            b'<svg xmlns="http://www.w3.org/2000/svg"><title>Sheet</title>'
            b'<defs><linearGradient id="g1"><stop offset="0" stop-color="#111111"/></linearGradient></defs>'
            b'<symbol id="sym-a" viewBox="0 0 24 24"><rect width="20" height="20" fill="url(#g1)"/></symbol></svg>'
        )
        self.assertEqual(svg_audit.audit_svg_bytes(sheet_with_defs)["exit_code"], 0)

        invalid_missing_vb_docs = [
            b'<svg xmlns="http://www.w3.org/2000/svg"/>',
            b'<svg xmlns="http://www.w3.org/2000/svg"><rect width="10" height="10"/></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg"><symbol id="s1"><rect width="4" height="4"/></symbol></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg"><symbol id="s1" viewBox="0 0 0 24"><rect width="4" height="4"/></symbol></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg"><symbol viewBox="0 0 24 24"><rect width="4" height="4"/></symbol></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg"><symbol id="1bad" viewBox="0 0 24 24"><rect width="4" height="4"/></symbol></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg"><symbol id="s1" viewBox="0 0 24 24"><rect width="4" height="4"/></symbol><rect width="4" height="4"/></svg>',
        ]
        for idx, bad_doc in enumerate(invalid_missing_vb_docs):
            rb = svg_audit.audit_svg_bytes(bad_doc, file_label=f"bad_vb_{idx}.svg")
            self.assertEqual(rb["exit_code"], 2, msg=f"bad_vb_{idx} passed unexpectedly: {rb}")
            self.assertTrue(any(f["code"] == "MISSING_VIEWBOX" for f in rb["findings"]), msg=bad_doc)

        # 3. Security hazards inside <symbol> sprite sheets & CDATA/active vectors must never bypass in modern mode
        evil_sheet = (
            b'<svg xmlns="http://www.w3.org/2000/svg">'
            b'<symbol id="evil" viewBox="0 0 24 24">'
            b'<style><![CDATA[</style><script>alert(1)</script>]]></style>'
            b'<use href="https://example.invalid/evil.svg#x"/>'
            b'<rect onclick="x()" width="10" height="10"/>'
            b'</symbol></svg>'
        )
        for bl, expected_verdict in (("strict11", "DEFECTS_AND_HAZARDS"), ("modern", "HAZARD_DETECTED")):
            re_evil = svg_audit.audit_svg_bytes(evil_sheet, baseline=bl)
            self.assertEqual(re_evil["exit_code"], 2)
            self.assertEqual(re_evil["asset_audit_verdict"], expected_verdict)
            self.assertTrue(re_evil["preview_quarantine_required"])
            self.assertGreaterEqual(len(re_evil["hazards"]), 2)

        # 4. Fixture parity: bm11_sprite_user_valid, bm11_sprite_user_cyclic, bm11_active_xss_cdata
        sprites_dir = os.path.join(REPO_ROOT, "tests", "fixtures", "sprites")
        sp_valid_user = os.path.join(sprites_dir, "bm11_sprite_user_valid.svg")
        sp_cyclic_user = os.path.join(sprites_dir, "bm11_sprite_user_cyclic.svg")
        xss_cdata = os.path.join(REPO_ROOT, "tests", "fixtures", "adversarial", "bm11_active_xss_cdata.svg")

        r_sp_auto = svg_audit.audit_svg_file(sp_valid_user, workspace_root=sprites_dir, baseline="auto")
        self.assertEqual(r_sp_auto["exit_code"], 2)
        self.assertEqual(r_sp_auto["asset_audit_verdict"], "DEFECTS_FOUND")

        r_sp_mod = svg_audit.audit_svg_file(sp_valid_user, workspace_root=sprites_dir, baseline="modern")
        self.assertEqual(r_sp_mod["exit_code"], 0)
        self.assertEqual(r_sp_mod["asset_audit_verdict"], "CLEAN")
        self.assertEqual(len(r_sp_mod["sprites_checked"]), 1)

        r_sp_cyc = svg_audit.audit_svg_file(sp_cyclic_user, workspace_root=sprites_dir, baseline="modern")
        self.assertEqual(r_sp_cyc["exit_code"], 3)
        self.assertEqual(r_sp_cyc["error_code"], "CIRCULAR_REFERENCE")

        r_xss_auto = svg_audit.audit_svg_file(xss_cdata, baseline="auto")
        self.assertEqual(r_xss_auto["exit_code"], 2)
        self.assertEqual(r_xss_auto["asset_audit_verdict"], "DEFECTS_AND_HAZARDS")

        r_xss_mod = svg_audit.audit_svg_file(xss_cdata, baseline="modern")
        self.assertEqual(r_xss_mod["exit_code"], 2)
        self.assertEqual(r_xss_mod["asset_audit_verdict"], "HAZARD_DETECTED")

        # 5. Sanitizer agreement on bm12_symbol_sheet.svg
        san_proc = subprocess.run(
            [sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_preview_sanitize.py"), "sanitize-preview", bm12_sheet, "--json"],
            capture_output=True,
            check=False,
        )
        self.assertEqual(san_proc.returncode, 0, msg=san_proc.stdout.decode("utf-8"))
        san_json = json.loads(san_proc.stdout.decode("utf-8"))
        self.assertEqual(san_json["re_audit_verdict"], "CLEAN")
        if san_json.get("ephemeral_out_dir"):
            subprocess.run(
                [sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_preview_sanitize.py"), "cleanup", san_json["ephemeral_out_dir"], "--json"],
                capture_output=True,
                check=False,
            )


if __name__ == "__main__":
    unittest.main()
