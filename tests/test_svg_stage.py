"""Unit, security, rollback, and atomicity tests for svg_stage.py."""
from __future__ import annotations

import base64
import hashlib
import json
import os
import struct
import sys
import tempfile
import unittest
import zlib

sys.dont_write_bytecode = True

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS_DIR = os.path.join(REPO_ROOT, "iconography", "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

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
    def test_stage_validate_touches_zero_live_files_and_commits_cleanly(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
            target = os.path.join(ws, "icon.svg")
            manifest = {
                "items": [{
                    "item_id": "icon_01",
                    "target_path": target,
                    "candidate_bytes": VALID_SVG,
                    "mode": "create",
                }]
            }
            sv = svg_stage.stage_validate(manifest, workspace_root=ws, stage_dir=st)
            self.assertEqual(sv["exit_code"], 0)
            self.assertEqual(sv["live_files_touched"], 0)
            self.assertFalse(os.path.exists(target))

            cm = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
            self.assertEqual(cm["exit_code"], 0)
            self.assertEqual(cm["committed_count"], 1)
            self.assertEqual(cm["commit_guarantee"], "per-file-os-replace-only (no multi-file OS transaction)")
            self.assertTrue(os.path.isfile(target))
            # Zero leftover .iconography-tmp-* files
            leftovers = [f for f in os.listdir(ws) if f.startswith(".iconography-tmp-")]
            self.assertEqual(leftovers, [])

    def test_item_id_traversal_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
            manifest = {
                "items": [{
                    "item_id": "../evil",
                    "target_path": os.path.join(ws, "a.svg"),
                    "candidate_bytes": VALID_SVG,
                }]
            }
            sv = svg_stage.stage_validate(manifest, workspace_root=ws, stage_dir=st)
            self.assertEqual(sv["exit_code"], 3)
            self.assertEqual(sv["error_code"], "PATH_VIOLATION")

    def test_overwrite_requires_explicit_authorization_and_toctou_hash(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
            target = os.path.join(ws, "existing.svg")
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(VALID_SVG)

            manifest = {
                "items": [{
                    "item_id": "ov_1",
                    "target_path": target,
                    "candidate_bytes": VALID_SVG_2,
                    "mode": "edit",
                }]
            }
            sv = svg_stage.stage_validate(manifest, workspace_root=ws, stage_dir=st)
            self.assertEqual(sv["exit_code"], 0)

            # Empty/omitted authorization -> blocked
            c1 = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
            self.assertEqual(c1["exit_code"], 3)
            self.assertEqual(c1["committed_count"], 0)
            self.assertEqual(c1["items"][0]["error_code"], "OVERWRITE_UNAUTHORIZED")

            c2 = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all", authorized_overwrite_targets=[])
            self.assertEqual(c2["exit_code"], 3)

            # Mutate live file to simulate TOCTOU race
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(VALID_SVG.replace("10", "12"))
            c3 = svg_stage.commit_stage(
                st, workspace_root=ws, policy="atomic-all", authorized_overwrite_targets=[target]
            )
            self.assertEqual(c3["exit_code"], 3)
            self.assertEqual(c3["items"][0]["error_code"], "HASH_MISMATCH")

    def test_halt_before_first_overwrite_and_partial_commit_exit_4(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
            good_t = os.path.join(ws, "good.svg")
            bad_t = os.path.join(ws, "bad.svg")
            manifest = {
                "items": [
                    {"item_id": "ok1", "target_path": good_t, "candidate_bytes": VALID_SVG},
                    {"item_id": "bad1", "target_path": bad_t, "candidate_bytes": BAD_SVG},
                ]
            }
            sv = svg_stage.stage_validate(manifest, workspace_root=ws, stage_dir=st)
            self.assertEqual(sv["exit_code"], 2)
            self.assertEqual(sv["valid_count"], 1)
            self.assertEqual(sv["blocked_count"], 1)

            # atomic-all halts before touching good.svg
            ca = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
            self.assertEqual(ca["exit_code"], 3)
            self.assertFalse(os.path.exists(good_t))

            # partial without confirm -> blocked
            cp_no = svg_stage.commit_stage(st, workspace_root=ws, policy="commit-valid-with-ledger")
            self.assertEqual(cp_no["exit_code"], 3)
            self.assertEqual(cp_no["error_code"], "PARTIAL_COMMIT_UNCONFIRMED")
            self.assertFalse(os.path.exists(good_t))

            # partial with confirm -> exit 4 COMPLETED_PARTIAL
            cp_ok = svg_stage.commit_stage(
                st, workspace_root=ws, policy="commit-valid-with-ledger", confirm_partial_commit=True
            )
            self.assertEqual(cp_ok["exit_code"], 4)
            self.assertEqual(cp_ok["status"], "COMPLETED_PARTIAL")
            self.assertTrue(os.path.isfile(good_t))
            self.assertFalse(os.path.exists(bad_t))

    def test_mid_commit_io_failure_rollback_and_rollback_failed(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
            t1 = os.path.join(ws, "one.svg")
            t2 = os.path.join(ws, "two.svg")
            with open(t1, "w", encoding="utf-8") as fh:
                fh.write(VALID_SVG)
            orig_sha = hashlib.sha256(VALID_SVG.encode("utf-8")).hexdigest()

            manifest = {
                "items": [
                    {"item_id": "i1", "target_path": t1, "candidate_bytes": VALID_SVG_2},
                    {"item_id": "i2", "target_path": t2, "candidate_bytes": VALID_SVG_2},
                ]
            }
            svg_stage.stage_validate(manifest, workspace_root=ws, stage_dir=st)

            rb = svg_stage.commit_stage(
                st, workspace_root=ws, policy="atomic-all",
                authorized_overwrite_targets=[t1],
                _inject_fail_after=1,
            )
            self.assertEqual(rb["exit_code"], 5)
            self.assertEqual(rb["status"], "IO_COMMIT_ABORTED")
            self.assertFalse(rb["rollback_incomplete"])
            with open(t1, "rb") as fh:
                self.assertEqual(hashlib.sha256(fh.read()).hexdigest(), orig_sha)
            self.assertFalse(os.path.exists(t2))

            # Simulated rollback failure surfaces ROLLBACK_FAILED
            rbf = svg_stage.commit_stage(
                st, workspace_root=ws, policy="atomic-all",
                authorized_overwrite_targets=[t1],
                _inject_fail_after=1,
                _inject_rollback_fail=True,
            )
            self.assertEqual(rbf["exit_code"], 5)
            self.assertEqual(rbf["error_code"], "ROLLBACK_FAILED")
            self.assertTrue(rbf["rollback_incomplete"])

    def test_tampered_receipt_and_unguarded_cleanup_blocked(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st, tempfile.TemporaryDirectory() as ext:
            ext_file = os.path.join(ext, "outside.svg")
            with open(ext_file, "w", encoding="utf-8") as fh:
                fh.write(VALID_SVG)
            manifest = {
                "items": [{
                    "item_id": "t1",
                    "target_path": os.path.join(ws, "t1.svg"),
                    "candidate_bytes": VALID_SVG,
                }]
            }
            svg_stage.stage_validate(manifest, workspace_root=ws, stage_dir=st)
            receipt_path = os.path.join(st, svg_stage.RECEIPT_FILENAME)
            with open(receipt_path, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            data["items"][0]["staged_file"] = ext_file
            with open(receipt_path, "w", encoding="utf-8") as fh:
                json.dump(data, fh)

            cm = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
            self.assertEqual(cm["exit_code"], 3)
            self.assertEqual(cm["items"][0]["error_code"], "PATH_VIOLATION")

            # Unguarded cleanup refuses directory without receipt
            bad_cl = svg_stage.cleanup_stage(ext)
            self.assertEqual(bad_cl["exit_code"], 3)
            self.assertTrue(os.path.isdir(ext))

    def test_companion_raster_and_pres_01_comment_preservation(self) -> None:
        with tempfile.TemporaryDirectory() as ws, tempfile.TemporaryDirectory() as st:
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
                        "target_path": os.path.join(ws, "preview.png"),
                        "candidate_bytes": png_b64,
                        "candidate_encoding": "base64",
                        "is_companion_raster": True,
                    },
                    {
                        "item_id": "e1",
                        "target_path": os.path.join(ws, "legacy.svg"),
                        "candidate_bytes": commented,
                        "mode": "edit",
                    },
                ]
            }
            sv = svg_stage.stage_validate(manifest, workspace_root=ws, stage_dir=st, allow_companion_raster=True)
            self.assertEqual(sv["exit_code"], 0)
            cm = svg_stage.commit_stage(st, workspace_root=ws, policy="atomic-all")
            self.assertEqual(cm["exit_code"], 0)
            with open(os.path.join(ws, "legacy.svg"), "r", encoding="utf-8") as fh:
                self.assertIn("<!-- preserve me -->", fh.read())

            cl = svg_stage.cleanup_stage(st)
            self.assertEqual(cl["exit_code"], 0)
            self.assertEqual(cl["removed_dir"], os.path.abspath(st))


if __name__ == "__main__":
    unittest.main()
