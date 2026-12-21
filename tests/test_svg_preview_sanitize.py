"""Unit and security tests for svg_preview_sanitize.py."""
from __future__ import annotations

import base64
import hashlib
import json
import os
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib

sys.dont_write_bytecode = True

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS_DIR = os.path.join(REPO_ROOT, "iconography", "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import svg_preview_sanitize as sps  # noqa: E402


def _make_minimal_png() -> bytes:
    def _chunk(ctype: bytes, data: bytes) -> bytes:
        body = ctype + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)
    idat = zlib.compress(b"\x00\x00\xff\x00")
    return b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) + _chunk(b"IDAT", idat) + _chunk(b"IEND", b"")


class TestPreviewSanitize(unittest.TestCase):
    def test_strips_active_vectors_promotes_xlink_and_preserves_raster(self) -> None:
        png_b64 = base64.b64encode(_make_minimal_png()).decode("ascii")
        dirty = (
            '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            'viewBox="0 0 24 24" cursor="url(https://evil.invalid/c.cur), auto">'
            '<!-- comment -->'
            '<?xml-stylesheet type="text/xsl" href="evil.xsl"?>'
            '<script>alert(1)</script>'
            '<foreignObject width="10" height="10"/>'
            '<style><![CDATA[/* comment */ @import "https://evil.invalid/x.css"; .a { fill: #222222; cursor: pointer; }]]></style>'
            '<defs><rect id="box" width="4" height="4"/></defs>'
            '<use xlink:href="#box" onclick="alert(2)"/>'
            '<circle cx="12" cy="12" r="3"><animate attributeName="r" values="3;6;3" dur="1s"/></circle>'
            f'<image width="4" height="4" href="data:image/png;base64,{png_b64}"/>'
            '<image width="4" height="4" href="https://evil.invalid/track.png"/>'
            '</svg>'
        ).encode("utf-8")

        with tempfile.TemporaryDirectory() as ws:
            src = os.path.join(ws, "dirty.svg")
            with open(src, "wb") as fh:
                fh.write(dirty)
            orig_sha = hashlib.sha256(dirty).hexdigest()

            res = sps.sanitize_preview_bytes(dirty, source_label=src, workspace_root=ws)
            try:
                self.assertEqual(res["status"], "OK")
                self.assertEqual(res["exit_code"], 0)
                self.assertEqual(res["caveat"], "sanitized-copy")
                self.assertEqual(res["re_audit_verdict"], "CLEAN")
                self.assertEqual(res["re_audit_outcome"], "VERIFIED_WITH_CAPABILITY_GAPS")
                self.assertEqual(res["preserved_raster_images"], 1)
                self.assertFalse(res["source_mutated"])

                # Source must be untouched
                with open(src, "rb") as fh:
                    self.assertEqual(hashlib.sha256(fh.read()).hexdigest(), orig_sha)

                preview_path = res["sanitized_preview_path"]
                with open(preview_path, "r", encoding="utf-8") as pf:
                    out_xml = pf.read()

                self.assertNotIn("<script", out_xml.lower())
                self.assertNotIn("foreignobject", out_xml.lower())
                self.assertNotIn("onclick", out_xml.lower())
                self.assertNotIn("<animate", out_xml.lower())
                self.assertNotIn("@import", out_xml.lower())
                self.assertNotIn("cursor", out_xml.lower())
                self.assertNotIn("evil.invalid", out_xml.lower())
                self.assertNotIn("CDATA", out_xml)
                self.assertIn('xmlns:xlink="http://www.w3.org/1999/xlink"', out_xml)
                self.assertIn("data:image/png;base64,", out_xml)
            finally:
                if res.get("ephemeral_out_dir"):
                    cl = sps.cleanup_preview_dir(res["ephemeral_out_dir"], workspace_root=ws)
                    self.assertEqual(cl["exit_code"], 0)
                    self.assertEqual(cl["removed_dir"], os.path.abspath(res["ephemeral_out_dir"]))

    def test_workspace_overlap_and_non_temp_out_dir_blocked(self) -> None:
        clean = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="4" height="4"/></svg>'
        with tempfile.TemporaryDirectory() as ws:
            # Workspace overlap -> PATH_VIOLATION
            res_ws = sps.sanitize_preview_bytes(clean, out_dir=os.path.join(ws, "out"), workspace_root=ws)
            self.assertEqual(res_ws["exit_code"], 3)
            self.assertEqual(res_ws["error_code"], "PATH_VIOLATION")

        # OS temp root itself -> PREVIEW_BLOCKED_UNSAFE
        res_root = sps.sanitize_preview_bytes(clean, out_dir=tempfile.gettempdir())
        self.assertEqual(res_root["exit_code"], 3)
        self.assertEqual(res_root["error_code"], "PREVIEW_BLOCKED_UNSAFE")

        # Path outside OS temp -> PREVIEW_BLOCKED_UNSAFE
        res_ext = sps.sanitize_preview_bytes(clean, out_dir="/var/log/iconography_nope")
        self.assertEqual(res_ext["exit_code"], 3)
        self.assertEqual(res_ext["error_code"], "PREVIEW_BLOCKED_UNSAFE")

    def test_cleanup_refuses_dir_without_sentinel(self) -> None:
        d = tempfile.mkdtemp(prefix="iconography-nosentinel-")
        try:
            res = sps.cleanup_preview_dir(d)
            self.assertEqual(res["exit_code"], 3)
            self.assertEqual(res["error_code"], "PATH_VIOLATION")
            self.assertTrue(os.path.isdir(d))
        finally:
            os.rmdir(d)

    def test_cli_stdin_and_cleanup(self) -> None:
        clean = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/></svg>'
        proc = subprocess.run(
            [sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_preview_sanitize.py"), "sanitize-preview", "--stdin", "--json"],
            input=clean,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0)
        payload = json.loads(proc.stdout.decode("utf-8"))
        self.assertEqual(payload["re_audit_verdict"], "CLEAN")
        out_dir = payload["ephemeral_out_dir"]
        cl_proc = subprocess.run(
            [sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_preview_sanitize.py"), "cleanup", out_dir, "--json"],
            capture_output=True,
            check=False,
        )
        self.assertEqual(cl_proc.returncode, 0)
        self.assertFalse(os.path.exists(out_dir))


if __name__ == "__main__":
    unittest.main()
