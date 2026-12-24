"""Unit, security, regression, and CLI contract tests for svg_preview_sanitize.py."""
from __future__ import annotations

import base64
import hashlib
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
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

    def test_dual_href_mixed_text_and_xlink_promotion_high03(self) -> None:
        # Both identical href + xlink:href, long >512 byte decoy attr on root, and mixed <text> order
        long_title = "T" * 600
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 24" '
            f'data-decoy=\'xmlns:xlink="http://www.w3.org/1999/xlink" {long_title}\'>'
            '<defs><rect id="box" width="4" height="4"/></defs>'
            '<use href="#box" xmlns:x="http://www.w3.org/1999/xlink" x:href="#box"/>'
            '<text x="2" y="16">Alpha<tspan font-weight="bold">Beta</tspan>Gamma</text>'
            '</svg>'
        ).encode("utf-8")
        res = sps.sanitize_preview_bytes(svg, source_label="mixed.svg")
        try:
            self.assertEqual(res["exit_code"], 0)
            with open(res["sanitized_preview_path"], "r", encoding="utf-8") as fh:
                out_xml = fh.read()
            # Decoy inside data-decoy plus promoted xmlns:xlink on root <svg>
            root_tag = out_xml.split(">", 1)[0]
            self.assertEqual(root_tag.count('xmlns:xlink="http://www.w3.org/1999/xlink"'), 2)
            self.assertEqual(out_xml.count('xlink:href="#box"'), 1)
            self.assertIn("Alpha<tspan", out_xml)
            self.assertIn("</tspan>Gamma</text>", out_xml)
        finally:
            if res.get("ephemeral_out_dir"):
                sps.cleanup_preview_dir(res["ephemeral_out_dir"])

        # Conflicting href vs xlink:href must fail closed
        conflict = (
            b'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 24 24">'
            b'<defs><rect id="a" width="2" height="2"/><rect id="b" width="2" height="2"/></defs>'
            b'<use href="#a" xlink:href="#b"/></svg>'
        )
        r_conf = sps.sanitize_preview_bytes(conflict, source_label="conflict.svg")
        self.assertEqual(r_conf["exit_code"], 3)
        self.assertEqual(r_conf["error_code"], "PREVIEW_BLOCKED_UNSAFE")

    def test_unique_filenames_and_no_clobber_on_failure_high04(self) -> None:
        out_dir = tempfile.mkdtemp(prefix="iconography-shared-out-")
        try:
            sentinel = os.path.join(out_dir, "preview.sanitized.svg")
            with open(sentinel, "wb") as fh:
                fh.write(b"<svg>SENTINEL_KEEP_ME</svg>")

            good = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="4" height="4"/></svg>'
            r1 = sps.sanitize_preview_bytes(good, source_label="same.svg", out_dir=out_dir)
            r2 = sps.sanitize_preview_bytes(good, source_label="same.svg", out_dir=out_dir)
            self.assertEqual(r1["exit_code"], 0)
            self.assertEqual(r2["exit_code"], 0)
            self.assertNotEqual(r1["sanitized_preview_path"], r2["sanitized_preview_path"])
            self.assertNotEqual(r1["sanitized_preview_path"], sentinel)

            # Subsequent failing run must leave sentinel and earlier outputs byte-identical
            bad_lol = b'<!DOCTYPE svg [<!ENTITY x "1">]><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"/>'
            r_fail = sps.sanitize_preview_bytes(bad_lol, source_label="same.svg", out_dir=out_dir)
            self.assertEqual(r_fail["exit_code"], 3)
            self.assertTrue(os.path.isfile(sentinel))
            with open(sentinel, "rb") as fh:
                self.assertEqual(fh.read(), b"<svg>SENTINEL_KEEP_ME</svg>")
            self.assertTrue(os.path.isfile(r1["sanitized_preview_path"]))
            self.assertTrue(os.path.isfile(r2["sanitized_preview_path"]))
        finally:
            shutil.rmtree(out_dir, ignore_errors=True)

    def test_css_quoted_import_combinator_and_symlink_outdir_low01(self) -> None:
        css_svg = (
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            b'<style>@import url("https://evil.invalid/a;b.css"); .a > .b { fill: #333333; }</style>'
            b'<g class="a"><rect class="b" width="8" height="8"/></g></svg>'
        )
        res = sps.sanitize_preview_bytes(css_svg, source_label="css_combo.svg")
        try:
            self.assertEqual(res["exit_code"], 0)
            with open(res["sanitized_preview_path"], "r", encoding="utf-8") as fh:
                out_xml = fh.read()
            self.assertNotIn("evil.invalid", out_xml)
            self.assertNotIn("b.css", out_xml)
            self.assertIn(".a > .b", out_xml)
            # Re-verify direct audit passes cleanly
            re_a = svg_audit.audit_svg_file(res["sanitized_preview_path"], mode="audit")
            self.assertEqual(re_a["exit_code"], 0)
        finally:
            if res.get("ephemeral_out_dir"):
                sps.cleanup_preview_dir(res["ephemeral_out_dir"])

        # Symlinked leaf --out-dir with trailing slash must be caught before realpath
        real_tmp = tempfile.mkdtemp(prefix="iconography-real-")
        sym_parent = tempfile.mkdtemp(prefix="iconography-symholder-")
        sym_out = os.path.join(sym_parent, "link_out")
        try:
            os.symlink(real_tmp, sym_out)
            clean = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="4" height="4"/></svg>'
            blocked = sps.sanitize_preview_bytes(clean, out_dir=sym_out + os.sep)
            self.assertEqual(blocked["exit_code"], 3)
            self.assertEqual(blocked["error_code"], "PATH_VIOLATION")
        finally:
            shutil.rmtree(sym_parent, ignore_errors=True)
            shutil.rmtree(real_tmp, ignore_errors=True)

    def test_blocking_causes_wrapped_as_preview_blocked_unsafe_par02(self) -> None:
        samples = [
            ("XML_SYNTAX_ERROR", b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><path></svg>'),
            ("CIRCULAR_REFERENCE", b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><defs><g id="a"><use href="#a"/></g></defs><use href="#a"/></svg>'),
            ("TYPE_MISMATCH", b'\x89PNG\r\n\x1a\nnot_an_svg'),
        ]
        for expected_cause, payload in samples:
            r = sps.sanitize_preview_bytes(payload, source_label="bad.svg")
            self.assertEqual(r["exit_code"], 3)
            self.assertEqual(r["error_code"], "PREVIEW_BLOCKED_UNSAFE")
            self.assertEqual(r["cause_code"], expected_cause)

    def test_workspace_overlap_and_non_temp_out_dir_blocked(self) -> None:
        clean = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="4" height="4"/></svg>'
        with tempfile.TemporaryDirectory() as ws:
            res_ws = sps.sanitize_preview_bytes(clean, out_dir=os.path.join(ws, "out"), workspace_root=ws)
            self.assertEqual(res_ws["exit_code"], 3)
            self.assertEqual(res_ws["error_code"], "PATH_VIOLATION")

        res_root = sps.sanitize_preview_bytes(clean, out_dir=tempfile.gettempdir())
        self.assertEqual(res_root["exit_code"], 3)
        self.assertEqual(res_root["error_code"], "PREVIEW_BLOCKED_UNSAFE")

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

    def test_cli_stdin_cleanup_and_json_usage_error_low02(self) -> None:
        clean = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/></svg>'
        with tempfile.TemporaryDirectory() as ws:
            proc = subprocess.run(
                [
                    sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_preview_sanitize.py"),
                    "sanitize-preview", "--stdin", "--stdin-name", "sample.svg",
                    "--workspace-root", ws, "--json",
                ],
                input=clean,
                capture_output=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0)
            payload = json.loads(proc.stdout.decode("utf-8"))
            self.assertEqual(payload["re_audit_verdict"], "CLEAN")
            out_dir = payload["ephemeral_out_dir"]
            cl_proc = subprocess.run(
                [
                    sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_preview_sanitize.py"),
                    "cleanup", out_dir, "--workspace-root", ws, "--json",
                ],
                capture_output=True,
                check=False,
            )
            self.assertEqual(cl_proc.returncode, 0)
            self.assertFalse(os.path.exists(out_dir))

        bad_cli = subprocess.run(
            [sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_preview_sanitize.py"), "cleanup", "--json"],
            capture_output=True,
            check=False,
        )
        self.assertEqual(bad_cli.returncode, 64)
        err_payload = json.loads(bad_cli.stdout.decode("utf-8"))
        self.assertEqual(err_payload["error_code"], "USAGE_ERROR")

    def test_reserved_device_stem_prefixed_and_reaudited_new03(self) -> None:
        clean = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="8" height="8"/></svg>'
        res = sps.sanitize_preview_bytes(clean, source_label="CON.svg")
        try:
            self.assertEqual(res["exit_code"], 0)
            out_name = os.path.basename(res["sanitized_preview_path"])
            self.assertTrue(out_name.startswith("svg-CON."), msg=f"Unexpected output name: {out_name}")
            re_a = svg_audit.audit_svg_file(res["sanitized_preview_path"], mode="audit")
            self.assertEqual(re_a["exit_code"], 0)
            self.assertEqual(re_a["asset_audit_verdict"], "CLEAN")
        finally:
            if res.get("ephemeral_out_dir"):
                sps.cleanup_preview_dir(res["ephemeral_out_dir"])

    def test_cleanup_sentinel_binding_rejects_corrupt_wrong_tool_and_foreign_dir_new05(self) -> None:
        clean = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="4" height="4"/></svg>'
        victim = tempfile.mkdtemp(prefix="iconography-victim-")
        victim_file = os.path.join(victim, "keep.txt")
        with open(victim_file, "w", encoding="utf-8") as fh:
            fh.write("do-not-delete")
        sentinel_p = os.path.join(victim, sps.PREVIEW_SENTINEL)
        real_res = sps.sanitize_preview_bytes(clean, source_label="legit.svg")
        try:
            self.assertEqual(real_res["exit_code"], 0)
            real_sent_path = os.path.join(real_res["ephemeral_out_dir"], sps.PREVIEW_SENTINEL)
            with open(real_sent_path, "r", encoding="utf-8") as fh:
                real_sent = json.load(fh)
            self.assertEqual(real_sent["schema_version"], svg_audit.SCHEMA_VERSION)
            self.assertEqual(real_sent["tool"], sps.TOOL_NAME)
            self.assertEqual(
                os.path.realpath(real_sent["ephemeral_out_dir"]),
                os.path.realpath(real_res["ephemeral_out_dir"]),
            )

            # 1. Corrupt sentinel
            with open(sentinel_p, "w", encoding="utf-8") as fh:
                fh.write("{not-json")
            r_bad = sps.cleanup_preview_dir(victim)
            self.assertEqual(r_bad["exit_code"], 3)
            self.assertEqual(r_bad["error_code"], "PATH_VIOLATION")
            self.assertTrue(os.path.isfile(victim_file))

            # 2. Wrong tool / missing binding
            with open(sentinel_p, "w", encoding="utf-8") as fh:
                json.dump({"schema_version": svg_audit.SCHEMA_VERSION, "tool": "other", "ephemeral_out_dir": victim}, fh)
            r_tool = sps.cleanup_preview_dir(victim)
            self.assertEqual(r_tool["exit_code"], 3)
            self.assertEqual(r_tool["error_code"], "PATH_VIOLATION")

            # 3. Valid sentinel copied from another directory
            with open(sentinel_p, "w", encoding="utf-8") as fh:
                json.dump(real_sent, fh)
            r_foreign = sps.cleanup_preview_dir(victim)
            self.assertEqual(r_foreign["exit_code"], 3)
            self.assertEqual(r_foreign["error_code"], "PATH_VIOLATION")
            self.assertTrue(os.path.isfile(victim_file))
        finally:
            if real_res.get("ephemeral_out_dir"):
                sps.cleanup_preview_dir(real_res["ephemeral_out_dir"])
            shutil.rmtree(victim, ignore_errors=True)

    def test_css_semicolon_unclosed_url_and_quoted_braces_sanitized_new06(self) -> None:
        cases = [
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect style="fill: url(https://evil.invalid/a;b)" width="10" height="10"/></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><style>.a { fill: url(https://evil.invalid/a;b); }</style><rect class="a" width="10" height="10"/></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><style>.a { fill: url(https://evil.invalid/a; }</style><rect class="a" width="10" height="10"/></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M0 0 L10 10" marker-end="url(https://evil.invalid/m"/></svg>',
            b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><style>.a { content: "}"; fill: url(https://evil.invalid/a); }</style><rect class="a" width="10" height="10"/></svg>',
        ]
        for idx, payload in enumerate(cases):
            res = sps.sanitize_preview_bytes(payload, source_label=f"css_{idx}.svg")
            try:
                self.assertEqual(res["exit_code"], 0, msg=f"Case {idx} failed: {res}")
                with open(res["sanitized_preview_path"], "r", encoding="utf-8") as fh:
                    out_xml = fh.read()
                self.assertNotIn("evil.invalid", out_xml)
                self.assertNotIn("url(", out_xml.lower())
                if idx == 4:
                    self.assertIn('content: "}"', out_xml)
                re_a = svg_audit.audit_svg_file(res["sanitized_preview_path"], mode="audit")
                self.assertEqual(re_a["exit_code"], 0)
                self.assertEqual(re_a["asset_audit_verdict"], "CLEAN")
            finally:
                if res.get("ephemeral_out_dir"):
                    sps.cleanup_preview_dir(res["ephemeral_out_dir"])


def _has_appuser() -> bool:
    if pwd is None or not hasattr(os, "geteuid") or os.geteuid() != 0:
        return False
    try:
        pwd.getpwnam("appuser")
        return True
    except KeyError:
        return False


class TestPreviewNonRootIOErrors(unittest.TestCase):
    @unittest.skipUnless(_has_appuser(), "Requires root container with unprivileged 'appuser' to test native EACCES")
    def test_nonroot_unwritable_outdir_and_cleanup_return_structured_json_new04(self) -> None:
        pw = pwd.getpwnam("appuser")
        tmp = tempfile.mkdtemp(prefix="iconography-nr-prev-")
        os.chmod(tmp, 0o755)
        ro_out = os.path.join(tmp, "ro_out")
        ro_clean = os.path.join(tmp, "ro_clean")
        clean = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="4" height="4"/></svg>'

        def _drop() -> None:
            os.setgid(pw.pw_gid)
            os.setuid(pw.pw_uid)

        try:
            os.makedirs(ro_out)
            os.makedirs(ro_clean)
            os.chown(ro_out, pw.pw_uid, pw.pw_gid)
            os.chown(ro_clean, pw.pw_uid, pw.pw_gid)
            os.chmod(ro_out, 0o555)

            p_out = subprocess.run(
                [sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_preview_sanitize.py"), "sanitize-preview", "--stdin", "--out-dir", ro_out, "--json"],
                input=clean,
                capture_output=True,
                text=True,
                preexec_fn=_drop,
                check=False,
            )
            self.assertEqual(p_out.returncode, 5)
            self.assertEqual(p_out.stderr.strip(), "")
            j_out = json.loads(p_out.stdout)
            self.assertEqual(j_out["status"], "FAILED_VERIFICATION")
            self.assertEqual(j_out["error_code"], "IO_COMMIT_ABORTED")

            p_prep = subprocess.run(
                [sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_preview_sanitize.py"), "sanitize-preview", "--stdin", "--out-dir", ro_clean, "--json"],
                input=clean,
                capture_output=True,
                text=True,
                preexec_fn=_drop,
                check=False,
            )
            self.assertEqual(p_prep.returncode, 0)
            os.chmod(ro_clean, 0o555)
            p_cl = subprocess.run(
                [sys.executable, "-B", os.path.join(SCRIPTS_DIR, "svg_preview_sanitize.py"), "cleanup", ro_clean, "--json"],
                capture_output=True,
                text=True,
                preexec_fn=_drop,
                check=False,
            )
            self.assertEqual(p_cl.returncode, 5)
            self.assertEqual(p_cl.stderr.strip(), "")
            j_cl = json.loads(p_cl.stdout)
            self.assertEqual(j_cl["status"], "FAILED_VERIFICATION")
            self.assertEqual(j_cl["error_code"], "IO_COMMIT_ABORTED")
        finally:
            for d in (ro_out, ro_clean):
                if os.path.exists(d):
                    os.chmod(d, 0o755)
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
