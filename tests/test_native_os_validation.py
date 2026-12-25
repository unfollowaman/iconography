"""Native Windows (nt) and macOS (darwin) OS-gated validation tests closing coverage gaps.

Protected Phase 3A test files (test_svg_audit.py, test_svg_preview_sanitize.py, test_svg_stage.py)
remain unmodified. These tests strictly run ONLY on native Windows (os.name == "nt") or native
macOS (sys.platform == "darwin") and cover real filesystem/ACL/Symlink/Packaging parity gaps
that cannot execute in an offline Linux container.
"""
from __future__ import annotations

import hashlib
import os
import pathlib
import shutil
import stat
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "iconography" / "scripts"
TOOLS_DIR = REPO_ROOT / "tools"
TESTS_DIR = REPO_ROOT / "tests"

for _p in (str(SCRIPTS_DIR), str(TOOLS_DIR), str(TESTS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import build_dist  # noqa: E402
import svg_audit  # noqa: E402
import svg_preview_sanitize as sps  # noqa: E402
import svg_stage  # noqa: E402

VALID_SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="6"/></svg>'
VALID_SVG_ALT = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16"/></svg>'
DIRTY_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
    '<script>alert(1)</script><rect x="2" y="2" width="20" height="20"/></svg>'
).encode("utf-8")


def _sha256(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class TestNativeWindowsValidation(unittest.TestCase):
    @unittest.skipUnless(os.name == "nt", "Requires native Windows NTFS/Win32 host")
    def test_windows_trailing_space_dot_reserved_stems_and_sanitize_preview(self) -> None:
        with tempfile.TemporaryDirectory(prefix="ico_win_path_") as ws, tempfile.TemporaryDirectory(
            prefix="ico_win_st_"
        ) as st:
            bad_names = ["trailing_space.svg ", "trailing_dot.svg.", "COM1 .svg", "LPT9.svg", "CON.svg"]
            for name in bad_names:
                res_audit = svg_audit.audit_svg_file(os.path.join(ws, name), workspace_root=ws)
                self.assertEqual(res_audit["exit_code"], 3, msg=name)
                self.assertEqual(res_audit["error_code"], "PATH_VIOLATION", msg=name)

                res_stage = svg_stage.stage_validate(
                    {"items": [{"item_id": "bad", "target_rel_path": name, "candidate_bytes": VALID_SVG}]},
                    workspace_root=ws,
                    staging_dir=st,
                )
                self.assertEqual(res_stage["exit_code"], 3, msg=name)
                self.assertEqual(res_stage["error_code"], "PATH_VIOLATION", msg=name)

                res_prev = sps.sanitize_preview_bytes(DIRTY_SVG, source_label=name, workspace_root=ws)
                self.assertEqual(res_prev["exit_code"], 3, msg=name)
                self.assertEqual(res_prev["error_code"], "PATH_VIOLATION", msg=name)

            self.assertEqual(os.listdir(ws), [])

    @unittest.skipUnless(os.name == "nt", "Requires native Windows NTFS/Win32 host")
    def test_windows_ntfs_case_collision_and_toctou_safety(self) -> None:
        with tempfile.TemporaryDirectory(prefix="ico_win_case_") as ws, tempfile.TemporaryDirectory(
            prefix="ico_win_st_"
        ) as st:
            upper_file = pathlib.Path(ws) / "Icon.svg"
            upper_file.write_text(VALID_SVG, encoding="utf-8")
            pre_hash = _sha256(upper_file)

            # On case-insensitive NTFS, targeting 'icon.svg' maps to 'Icon.svg' -> overwrite blocked unless authorized
            sv = svg_stage.stage_validate(
                {"items": [{"item_id": "c1", "target_rel_path": "icon.svg", "candidate_bytes": VALID_SVG_ALT}]},
                workspace_root=ws,
                staging_dir=st,
            )
            self.assertEqual(sv["exit_code"], 0)
            cm = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
            self.assertEqual(cm["exit_code"], 3)
            self.assertEqual(_sha256(upper_file), pre_hash)

    @unittest.skipUnless(os.name == "nt", "Requires native Windows NTFS/Win32 host")
    def test_windows_readonly_attribute_rollback(self) -> None:
        with tempfile.TemporaryDirectory(prefix="ico_win_ro_") as ws, tempfile.TemporaryDirectory(
            prefix="ico_win_st_"
        ) as st:
            first_tgt = pathlib.Path(ws) / "first.svg"
            first_tgt.write_text(VALID_SVG, encoding="utf-8")
            orig_hash = _sha256(first_tgt)

            locked_tgt = pathlib.Path(ws) / "locked.svg"
            locked_tgt.write_text(VALID_SVG, encoding="utf-8")
            os.chmod(locked_tgt, stat.S_IREAD)
            try:
                sv = svg_stage.stage_validate(
                    {
                        "items": [
                            {
                                "item_id": "i1",
                                "target_rel_path": "first.svg",
                                "candidate_bytes": VALID_SVG_ALT,
                                "allow_overwrite": True,
                            },
                            {
                                "item_id": "i2",
                                "target_rel_path": "locked.svg",
                                "candidate_bytes": VALID_SVG_ALT,
                                "allow_overwrite": True,
                            },
                        ]
                    },
                    workspace_root=ws,
                    staging_dir=st,
                )
                self.assertEqual(sv["exit_code"], 0)
                cm = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
                self.assertEqual(cm["exit_code"], 5)
                self.assertEqual(cm["error_code"], "IO_COMMIT_ABORTED")
                self.assertEqual(_sha256(first_tgt), orig_hash)
            finally:
                os.chmod(locked_tgt, stat.S_IWRITE | stat.S_IREAD)

    @unittest.skipUnless(os.name == "nt", "Requires native Windows NTFS/Win32 host")
    def test_windows_build_dist_sha256_parity(self) -> None:
        with tempfile.TemporaryDirectory(prefix="ico_win_dist_") as out:
            res = build_dist.run_build(REPO_ROOT, pathlib.Path(out), tier=0, check_only=False)
            dist_manifest = REPO_ROOT / "dist" / "BUILD_MANIFEST.json"
            self.assertIn("artifacts", res)
            if dist_manifest.is_file():
                import json

                baseline = json.loads(dist_manifest.read_text(encoding="utf-8"))
                self.assertEqual(res["artifacts"], baseline["artifacts"])


class TestNativeMacOSValidation(unittest.TestCase):
    @unittest.skipUnless(sys.platform == "darwin", "Requires native macOS /var -> /private/var APFS host")
    def test_macos_var_symlink_preview_sanitize_and_cleanup(self) -> None:
        with tempfile.TemporaryDirectory(prefix="ico_mac_ws_") as ws:
            res = sps.sanitize_preview_bytes(DIRTY_SVG, source_label="dirty.svg", workspace_root=ws)
            self.assertEqual(res["exit_code"], 0)
            self.assertEqual(res["re_audit_verdict"], "CLEAN")
            ephem = res["ephemeral_out_dir"]
            self.assertTrue(os.path.isdir(ephem))
            cl = sps.cleanup_preview_dir(ephem, workspace_root=ws)
            self.assertEqual(cl["exit_code"], 0)
            self.assertFalse(os.path.exists(ephem))

    @unittest.skipUnless(sys.platform == "darwin", "Requires native macOS APFS host")
    def test_macos_apfs_unicode_nfc_and_workspace_symlink_escape(self) -> None:
        with tempfile.TemporaryDirectory(prefix="ico_mac_u_") as ws, tempfile.TemporaryDirectory(
            prefix="ico_mac_out_"
        ) as outside:
            nfc_name = "caf\u00e9_icon.svg"
            nfc_path = pathlib.Path(ws) / nfc_name
            nfc_path.write_text(VALID_SVG, encoding="utf-8")
            res_ok = svg_audit.audit_svg_file(str(nfc_path), workspace_root=ws)
            self.assertEqual(res_ok["exit_code"], 0)
            self.assertEqual(res_ok["asset_audit_verdict"], "CLEAN")

            ext_file = pathlib.Path(outside) / "secret.svg"
            ext_file.write_text(VALID_SVG, encoding="utf-8")
            link_path = pathlib.Path(ws) / "escape_link.svg"
            os.symlink(ext_file, link_path)
            res_esc = svg_audit.audit_svg_file(str(link_path), workspace_root=ws)
            self.assertEqual(res_esc["exit_code"], 3)
            self.assertEqual(res_esc["error_code"], "PATH_VIOLATION")

    @unittest.skipUnless(sys.platform == "darwin", "Requires native macOS APFS host")
    def test_macos_non_root_readonly_dir_eacces_rollback(self) -> None:
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            self.skipTest("Requires non-root macOS user to enforce 0o555 EACCES")
        with tempfile.TemporaryDirectory(prefix="ico_mac_ro_") as ws, tempfile.TemporaryDirectory(
            prefix="ico_mac_st_"
        ) as st:
            one = pathlib.Path(ws) / "one.svg"
            one.write_text(VALID_SVG, encoding="utf-8")
            orig_hash = _sha256(one)

            ro_dir = pathlib.Path(ws) / "ro_sub"
            ro_dir.mkdir()
            ro_tgt = ro_dir / "two.svg"
            os.chmod(ro_dir, 0o555)
            try:
                sv = svg_stage.stage_validate(
                    {
                        "items": [
                            {
                                "item_id": "m1",
                                "target_rel_path": "one.svg",
                                "candidate_bytes": VALID_SVG_ALT,
                                "allow_overwrite": True,
                            },
                            {
                                "item_id": "m2",
                                "target_rel_path": "ro_sub/two.svg",
                                "candidate_bytes": VALID_SVG_ALT,
                            },
                        ]
                    },
                    workspace_root=ws,
                    staging_dir=st,
                )
                self.assertEqual(sv["exit_code"], 0)
                cm = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
                self.assertEqual(cm["exit_code"], 5)
                self.assertEqual(cm["error_code"], "IO_COMMIT_ABORTED")
                self.assertEqual(_sha256(one), orig_hash)
                self.assertFalse(ro_tgt.exists())
            finally:
                os.chmod(ro_dir, 0o755)

    @unittest.skipUnless(sys.platform == "darwin", "Requires native macOS host")
    def test_macos_build_dist_sha256_parity(self) -> None:
        with tempfile.TemporaryDirectory(prefix="ico_mac_dist_") as out:
            res = build_dist.run_build(REPO_ROOT, pathlib.Path(out), tier=0, check_only=False)
            dist_manifest = REPO_ROOT / "dist" / "BUILD_MANIFEST.json"
            self.assertIn("artifacts", res)
            if dist_manifest.is_file():
                import json

                baseline = json.loads(dist_manifest.read_text(encoding="utf-8"))
                self.assertEqual(res["artifacts"], baseline["artifacts"])


if __name__ == "__main__":
    unittest.main()
