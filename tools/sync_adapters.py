#!/usr/bin/env python3
"""Deterministic Layer C adapter mirror & manifest validator for ICONOGRAPHY.

Maintains one canonical source of truth in `iconography/` (18 allowlisted files)
and generates/verifies the shared platform skill mirror at `skills/iconography/`
plus root Layer C manifests:
  - `.cursor-plugin/plugin.json` (Cursor Marketplace)
  - `.claude-plugin/plugin.json` (Anthropic Claude Plugin Directory)
  - `.tessl-plugin/plugin.json`  (Tessl Registry)

Usage:
  python3 -B tools/sync_adapters.py --sync
  python3 -B tools/sync_adapters.py --check
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import re
import shutil
import sys

sys.dont_write_bytecode = True

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import build_dist  # noqa: E402

FROZEN_SPEC_SHA256 = "2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359"
CANONICAL_NAME = "iconography"
CANONICAL_DISPLAY_NAME = "ICONOGRAPHY"
CANONICAL_AUTHOR_NAME = "Aman Modi"
CANONICAL_LICENSE = "MIT"
CANONICAL_REPO_URL = "https://github.com/unfollowaman/iconography"
TESSL_UNRESOLVED_WORKSPACE_PREFIX = "<TESSL_WORKSPACE>/"

MANIFEST_PATHS = (
    ".cursor-plugin/plugin.json",
    ".claude-plugin/plugin.json",
    ".tessl-plugin/plugin.json",
)


class AdapterValidationError(RuntimeError):
    """Raised when mirror parity, manifest validation, or canonical rules fail."""


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_skill_frontmatter(skill_md_path: pathlib.Path) -> dict[str, str]:
    text = skill_md_path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise AdapterValidationError(f"Missing YAML frontmatter opening delimiter in {skill_md_path}")
    end_idx = text.find("\n---\n", 4)
    if end_idx == -1:
        raise AdapterValidationError(f"Missing YAML frontmatter closing delimiter in {skill_md_path}")
    block = text[4:end_idx]
    parsed: dict[str, str] = {}
    for line in block.splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        parsed[k.strip()] = v.strip()
    return parsed


def sync_mirror(repo_root: pathlib.Path) -> dict[str, object]:
    """Deterministically generate `skills/iconography/` from canonical `iconography/`."""
    canonical_dir = repo_root / "iconography"
    metrics = build_dist.validate_package_tree(canonical_dir)

    mirror_root = repo_root / "skills"
    mirror_pkg = mirror_root / "iconography"
    mirror_root.mkdir(parents=True, exist_ok=True)

    # Clean replace of mirror package directory so zero stale/extra files persist
    if mirror_pkg.exists() or mirror_pkg.is_symlink():
        if mirror_pkg.is_symlink() or mirror_pkg.is_file():
            mirror_pkg.unlink()
        else:
            shutil.rmtree(mirror_pkg)

    mirror_pkg.mkdir(parents=True, exist_ok=True)
    copied: list[str] = []
    for rel in build_dist.PACKAGE_ALLOWLIST:
        src = canonical_dir / rel
        dst = mirror_pkg / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        copied.append(rel)

    return {
        "status": "SYNCED",
        "canonical_dir": "iconography",
        "mirror_dir": "skills/iconography",
        "file_count": len(copied),
        "layer_a_total_lines": metrics["layer_a_total_lines"],
    }


def verify_mirror_parity(repo_root: pathlib.Path) -> dict[str, object]:
    """Verify exact 18-file byte-for-byte parity between `iconography/` and `skills/iconography/`."""
    canonical_dir = repo_root / "iconography"
    mirror_pkg = repo_root / "skills" / "iconography"

    canonical_metrics = build_dist.validate_package_tree(canonical_dir)
    if not mirror_pkg.is_dir() or mirror_pkg.is_symlink():
        raise AdapterValidationError(f"Generated mirror directory missing or invalid: {mirror_pkg}")

    # Check mirror directory tree using exact same strict allowlist & hygiene validator
    try:
        mirror_metrics = build_dist.validate_package_tree(mirror_pkg)
    except build_dist.BuildValidationError as exc:
        raise AdapterValidationError(f"Mirror tree hygiene/allowlist failure: {exc}") from exc

    mismatches: list[str] = []
    for rel in build_dist.PACKAGE_ALLOWLIST:
        c_hash = sha256_file(canonical_dir / rel)
        m_hash = sha256_file(mirror_pkg / rel)
        if c_hash != m_hash:
            mismatches.append(rel)

    if mismatches:
        raise AdapterValidationError(f"Content drift detected between canonical and mirror: {mismatches}")

    # Verify root LICENSE matches canonical LICENSE.txt and mirror LICENSE.txt
    root_lic = repo_root / "LICENSE"
    canon_lic = canonical_dir / "LICENSE.txt"
    mirror_lic = mirror_pkg / "LICENSE.txt"
    if not root_lic.is_file():
        raise AdapterValidationError("Root LICENSE file is missing")
    if sha256_file(root_lic) != sha256_file(canon_lic) or sha256_file(canon_lic) != sha256_file(mirror_lic):
        raise AdapterValidationError("LICENSE / LICENSE.txt parity mismatch")

    # Verify internal Load Map references resolve inside mirror_pkg
    skill_text = (mirror_pkg / "SKILL.md").read_text(encoding="utf-8")
    for rel, stem in build_dist.LAYER_A_ORDER:
        if stem != "SKILL":
            if rel not in skill_text:
                raise AdapterValidationError(f"SKILL.md Load Map missing relative path: {rel}")
            if not (mirror_pkg / rel).is_file():
                raise AdapterValidationError(f"Load Map file missing in mirror: {rel}")
    if "scripts/README.md" not in skill_text or not (mirror_pkg / "scripts" / "README.md").is_file():
        raise AdapterValidationError("scripts/README.md missing or unlinked in mirror")

    # Verify zero sibling skills accidentally placed under skills/
    extra_skill_entries = [p.name for p in (repo_root / "skills").iterdir() if p.name != "iconography"]
    if extra_skill_entries:
        raise AdapterValidationError(f"Unexpected entries under skills/: {extra_skill_entries}")

    return {
        "mirror_file_count": mirror_metrics["package_file_count"],
        "canonical_file_count": canonical_metrics["package_file_count"],
        "byte_parity": "EXACT_MATCH",
    }


def validate_manifests(repo_root: pathlib.Path) -> dict[str, object]:
    """Validate Layer C plugin manifests against canonical SKILL.md & non-fabrication rules."""
    fm = parse_skill_frontmatter(repo_root / "iconography" / "SKILL.md")
    canonical_desc = fm["description"]

    if fm.get("name") != CANONICAL_NAME or fm.get("license") != CANONICAL_LICENSE:
        raise AdapterValidationError("Canonical SKILL.md frontmatter does not match expected identity")

    spec_path = repo_root / "SPECIFICATION.md"
    if not spec_path.is_file() or sha256_file(spec_path) != FROZEN_SPEC_SHA256:
        raise AdapterValidationError("SPECIFICATION.md frozen SHA-256 mismatch")

    manifest_results: dict[str, dict[str, object]] = {}
    name_kebab_re = re.compile(r"^[a-z0-9]([a-z0-9.-]*[a-z0-9])?$")

    for rel in MANIFEST_PATHS:
        mpath = repo_root / rel
        if not mpath.is_file():
            raise AdapterValidationError(f"Missing required Layer C manifest: {rel}")
        try:
            data = json.loads(mpath.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise AdapterValidationError(f"Invalid JSON in {rel}: {exc}") from exc

        if not isinstance(data, dict):
            raise AdapterValidationError(f"Manifest root must be a JSON object: {rel}")

        # Shared consistency checks
        for key in ("description", "version", "license", "repository", "homepage", "skills", "author"):
            if key not in data:
                raise AdapterValidationError(f"Missing field '{key}' in {rel}")

        if data["description"] != canonical_desc:
            raise AdapterValidationError(f"Description drift in {rel}")
        if data["license"] != CANONICAL_LICENSE:
            raise AdapterValidationError(f"License mismatch in {rel}: {data['license']}")
        if data["repository"] != CANONICAL_REPO_URL or data["homepage"] != CANONICAL_REPO_URL:
            raise AdapterValidationError(f"Repository/homepage mismatch in {rel}")
        if data["author"] != {"name": CANONICAL_AUTHOR_NAME}:
            raise AdapterValidationError(f"Author mismatch or unapproved contact field in {rel}")

        # Prevent fabricated URLs or support contacts
        for forbidden_key in ("supportUrl", "privacyPolicyUrl", "termsOfServiceUrl"):
            if forbidden_key in data:
                raise AdapterValidationError(f"Unapproved URL field '{forbidden_key}' present in {rel}")

        # Strict relative path rules (./skills/ resolving to skills/iconography/SKILL.md)
        skills_ref = data["skills"]
        if not isinstance(skills_ref, str) or not skills_ref.startswith("./") or ".." in skills_ref or "\\" in skills_ref:
            raise AdapterValidationError(f"Invalid relative skills path in {rel}: {skills_ref!r}")
        resolved_skills = (repo_root / skills_ref).resolve()
        if not resolved_skills.is_dir() or not (resolved_skills / "iconography" / "SKILL.md").is_file():
            raise AdapterValidationError(f"Resolved skills path missing iconography/SKILL.md for {rel}")

        # Platform-specific checks
        unresolved_placeholders: list[str] = []
        if rel == ".tessl-plugin/plugin.json":
            name_val = str(data.get("name", ""))
            if name_val.startswith(TESSL_UNRESOLVED_WORKSPACE_PREFIX):
                suffix = name_val[len(TESSL_UNRESOLVED_WORKSPACE_PREFIX) :]
                if suffix != CANONICAL_NAME:
                    raise AdapterValidationError(f"Invalid Tessl plugin suffix in {rel}: {name_val}")
                unresolved_placeholders.append("name: <TESSL_WORKSPACE> requires Owner Tessl workspace slug")
            elif "/" not in name_val or not name_val.endswith(f"/{CANONICAL_NAME}"):
                raise AdapterValidationError(f"Tessl name must follow <workspace>/iconography: {name_val}")
            if data.get("private") is not False:
                raise AdapterValidationError(f"Tessl public plugin manifest should set private=false: {rel}")
        else:
            name_val = str(data.get("name", ""))
            if name_val != CANONICAL_NAME or not name_kebab_re.match(name_val):
                raise AdapterValidationError(f"Invalid plugin name in {rel}: {name_val!r}")
            if rel == ".cursor-plugin/plugin.json" and "logo" in data:
                logo_path = (repo_root / str(data["logo"])).resolve()
                if not logo_path.is_file():
                    raise AdapterValidationError(f"Cursor logo path does not exist: {data['logo']}")

        manifest_results[rel] = {
            "valid_json": True,
            "name": data["name"],
            "skills_path": skills_ref,
            "unresolved_owner_placeholders": unresolved_placeholders,
        }

    return manifest_results


def run_check(repo_root: pathlib.Path) -> dict[str, object]:
    parity = verify_mirror_parity(repo_root)
    manifests = validate_manifests(repo_root)
    return {
        "status": "CHECK_PASSED",
        "canonical_source": "iconography",
        "generated_mirror": "skills/iconography",
        "parity": parity,
        "manifests": manifests,
    }


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Sync and parity-check Layer C platform adapters.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--sync", action="store_true", help="Regenerate skills/iconography/ from canonical iconography/.")
    group.add_argument("--check", action="store_true", help="Verify mirror parity and validate Layer C manifests.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    repo_root = SCRIPT_DIR.parent
    try:
        if args.sync:
            sync_info = sync_mirror(repo_root)
            check_info = run_check(repo_root)
            payload = {"sync": sync_info, "check": check_info}
        else:
            payload = run_check(repo_root)
    except (AdapterValidationError, build_dist.BuildValidationError) as exc:
        print(json.dumps({"status": "FAILED", "error": str(exc)}, indent=2), file=sys.stderr)
        return 2

    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
