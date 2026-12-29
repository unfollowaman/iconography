"""Tests for canonical-source parity, Layer C manifests, repository hygiene, and license/protection locks."""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

sys.dont_write_bytecode = True

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS_DIR = REPO_ROOT / "tools"
CANONICAL_DIR = REPO_ROOT / "iconography"
MIRROR_DIR = REPO_ROOT / "skills" / "iconography"

if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import build_dist  # noqa: E402
import sync_adapters  # noqa: E402

EXPECTED_PROTECTED_HASHES = {
    "SPECIFICATION.md": "2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359",
    "iconography/scripts/svg_audit.py": "98f96ebe43902e62c3117a28c36acab45fea8a51524737a3673e9941be8c0ab7",
    "iconography/scripts/svg_preview_sanitize.py": "d1c5238c8cb7a997501bd0a7e2e1578ea4bf8e32f5bd9d9b4ef0f1d8fe522658",
    "iconography/scripts/svg_stage.py": "b26d38d6cba9a7da2b763cb0a666da7fcca78960169bc4f2424d3d87ca3478d6",
    "iconography/scripts/README.md": "fdcd6cdbb7d5639349a22d9d42446fff9b1393594fb2eda427a49515775aac26",
    "tests/test_svg_audit.py": "daf385b2c95540fdb03bd0175309f11668f253f5f86bf6131769d432de4d1ef0",
    "tests/test_svg_preview_sanitize.py": "e49fbaf205990b81db08adb465bc93bfbbe996cdb0d974218c64ebc1c961227b",
    "tests/test_svg_stage.py": "1c11be29e71ec7174d21610ae51733f7a3cc975323331a624a791f1f55760261",
}


def _sha256(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class TestPlatformAdaptersAndParity(unittest.TestCase):
    def test_protected_and_frozen_files_untouched(self) -> None:
        for rel, expected in EXPECTED_PROTECTED_HASHES.items():
            fpath = REPO_ROOT / rel
            self.assertTrue(fpath.is_file(), msg=f"Missing protected file: {rel}")
            self.assertEqual(_sha256(fpath), expected, msg=f"Protected file hash changed: {rel}")

    def test_sync_adapters_check_cli_and_exact_byte_parity(self) -> None:
        proc = subprocess.run(
            [sys.executable, "-B", str(TOOLS_DIR / "sync_adapters.py"), "--check"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["status"], "CHECK_PASSED")
        self.assertEqual(payload["parity"]["canonical_file_count"], 18)
        self.assertEqual(payload["parity"]["mirror_file_count"], 18)
        self.assertEqual(payload["parity"]["byte_parity"], "EXACT_MATCH")

        canonical_files = sorted(p.relative_to(CANONICAL_DIR).as_posix() for p in CANONICAL_DIR.rglob("*") if p.is_file())
        mirror_files = sorted(p.relative_to(MIRROR_DIR).as_posix() for p in MIRROR_DIR.rglob("*") if p.is_file())
        self.assertEqual(canonical_files, mirror_files)
        for rel in canonical_files:
            self.assertEqual(_sha256(CANONICAL_DIR / rel), _sha256(MIRROR_DIR / rel), msg=f"Parity drift: {rel}")

    def test_layer_c_manifests_consistent_and_non_fabricated(self) -> None:
        manifests = sync_adapters.validate_manifests(REPO_ROOT)
        self.assertEqual(
            sorted(manifests.keys()),
            [
                ".claude-plugin/plugin.json",
                ".cursor-plugin/plugin.json",
                ".tessl-plugin/plugin.json",
            ],
        )
        self.assertEqual(
            manifests[".tessl-plugin/plugin.json"]["unresolved_owner_placeholders"],
            ["name: <TESSL_WORKSPACE> requires Owner Tessl workspace slug"],
        )

        # Ensure MIT attribution intact & zero MIT-0 drift across root, canonical, and mirror
        for lic_path in (REPO_ROOT / "LICENSE", CANONICAL_DIR / "LICENSE.txt", MIRROR_DIR / "LICENSE.txt"):
            txt = lic_path.read_text(encoding="utf-8")
            self.assertIn("MIT License", txt)
            self.assertIn("Copyright (c) 2026 Aman Modi", txt)
            self.assertNotIn("MIT-0", txt)

    def test_five_modes_four_supporting_capabilities_preserved_in_mirror(self) -> None:
        skill_txt = (MIRROR_DIR / "SKILL.md").read_text(encoding="utf-8")
        for token in (
            "MODE-01",
            "MODE-02",
            "MODE-03",
            "MODE-04",
            "MODE-05",
            "SUP-01",
            "SUP-02",
            "SUP-03",
            "SUP-04",
        ):
            self.assertIn(token, skill_txt, msg=f"Missing capability token in mirror SKILL.md: {token}")

        # Verify self-contained mirror contains no parent-traversal links and resolves all relative docs
        for md in MIRROR_DIR.rglob("*.md"):
            content = md.read_text(encoding="utf-8")
            self.assertNotIn("../", content, msg=f"Parent traversal inside mirror markdown {md}")

    def test_negative_parity_and_manifest_drift_fail_closed(self) -> None:
        with tempfile.TemporaryDirectory(prefix="ico_adapter_neg_") as td:
            tmp_repo = pathlib.Path(td) / "repo"
            tmp_repo.mkdir()
            shutil.copy2(REPO_ROOT / "SPECIFICATION.md", tmp_repo / "SPECIFICATION.md")
            shutil.copy2(REPO_ROOT / "LICENSE", tmp_repo / "LICENSE")
            shutil.copytree(CANONICAL_DIR, tmp_repo / "iconography")
            for mdir in (".cursor-plugin", ".claude-plugin", ".tessl-plugin"):
                shutil.copytree(REPO_ROOT / mdir, tmp_repo / mdir)

            # 1. Sync generates clean mirror
            sync_info = sync_adapters.sync_mirror(tmp_repo)
            self.assertEqual(sync_info["file_count"], 18)
            sync_adapters.verify_mirror_parity(tmp_repo)
            sync_adapters.validate_manifests(tmp_repo)

            # 2. Content drift in mirror fails parity check
            (tmp_repo / "skills" / "iconography" / "SKILL.md").write_text("drifted\n", encoding="utf-8")
            with self.assertRaises(sync_adapters.AdapterValidationError):
                sync_adapters.verify_mirror_parity(tmp_repo)

            # 3. Extra file in mirror fails parity check
            sync_adapters.sync_mirror(tmp_repo)
            (tmp_repo / "skills" / "iconography" / "EXTRA.md").write_text("extra\n", encoding="utf-8")
            with self.assertRaises(sync_adapters.AdapterValidationError):
                sync_adapters.verify_mirror_parity(tmp_repo)

            # 4. Fabricated privacyPolicyUrl fails manifest validation
            sync_adapters.sync_mirror(tmp_repo)
            claude_manifest = tmp_repo / ".claude-plugin" / "plugin.json"
            cdata = json.loads(claude_manifest.read_text(encoding="utf-8"))
            cdata["privacyPolicyUrl"] = "https://example.com/privacy"
            claude_manifest.write_text(json.dumps(cdata, indent=2), encoding="utf-8")
            with self.assertRaises(sync_adapters.AdapterValidationError):
                sync_adapters.validate_manifests(tmp_repo)

    def test_dist_zip_excludes_layer_c_manifests_and_workspace_junk(self) -> None:
        with tempfile.TemporaryDirectory(prefix="ico_zip_hygiene_") as td:
            build_dist.run_build(REPO_ROOT, pathlib.Path(td), tier=0, check_only=False)
            with zipfile.ZipFile(pathlib.Path(td) / "iconography.zip", "r") as zf:
                names = zf.namelist()
                self.assertEqual(len(names), 18)
                for forbidden in (
                    ".cursor-plugin",
                    ".claude-plugin",
                    ".tessl-plugin",
                    "node_modules",
                    "preview_server",
                    "package.json",
                    "aistudio",
                    "__pycache__",
                ):
                    self.assertFalse(any(forbidden in n for n in names), msg=f"Forbidden entry in dist zip: {forbidden}")

    def test_gitignore_and_doc_links(self) -> None:
        gi = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
        for pat in ("dist/", "node_modules/", "public/assets/aistudio/", "__pycache__/", "*.py[cod]", ".env"):
            self.assertIn(pat, gi)

        for doc in (
            REPO_ROOT / "README.md",
            REPO_ROOT / "PLATFORMS.md",
            REPO_ROOT / "docs" / "README.md",
            REPO_ROOT / "docs" / "platforms" / "FIVE_PLATFORM_PREPARATION.md",
        ):
            txt = doc.read_text(encoding="utf-8")
            for m in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", txt):
                target = m.group(1).split("#", 1)[0].strip()
                if not target or target.startswith(("http://", "https://", "mailto:")):
                    continue
                resolved = (doc.parent / target).resolve()
                self.assertTrue(resolved.exists(), msg=f"Broken link in {doc}: {target}")


if __name__ == "__main__":
    unittest.main()
