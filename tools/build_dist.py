#!/usr/bin/env python3
"""Deterministic, stdlib-only Layer C builder for ICONOGRAPHY release bundles.

Produces untracked artifacts under dist/:
  - dist/iconography.zip       (clean 18-file archive with fixed 1980-01-01 timestamps)
  - dist/iconography-lite.md   (Tier 0 full concatenation of all 13 Layer A files, LF UTF-8)
  - dist/CHECKSUMS.sha256      (SHA-256 digests of built artifacts)
  - dist/BUILD_MANIFEST.json   (machine-readable build & line-budget verification metadata)

Enforces the ratified non-silent 5-tier lite-bundle policy (PORT-DEC-05 / OD-P2-01):
silently truncating or omitting files under the default filename dist/iconography-lite.md
is strictly prohibited.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import shutil
import stat
import sys
import tempfile
import zipfile

sys.dont_write_bytecode = True

FIXED_ZIP_TIME = (1980, 1, 1, 0, 0, 0)
SKILL_MAX_LINES = 250
SKILL_DESC_MAX_CHARS = 450
LAYER_A_MAX_LINES = 2890

# Canonical Layer A ordering (PORTABILITY_DISTRIBUTION_ARCHITECTURE.md §5.2)
LAYER_A_ORDER: list[tuple[str, str]] = [
    ("SKILL.md", "SKILL"),
    ("workflows/create-from-reference.md", "create-from-reference"),
    ("workflows/modify-existing-svg.md", "modify-existing-svg"),
    ("workflows/create-variations.md", "create-variations"),
    ("workflows/batch-generation.md", "batch-generation"),
    ("workflows/debug-and-repair.md", "debug-and-repair"),
    ("operations/optimize.md", "optimize"),
    ("operations/inspect-and-audit.md", "inspect-and-audit"),
    ("references/visual-analysis.md", "visual-analysis"),
    ("references/design-language.md", "design-language"),
    ("references/svg-engineering.md", "svg-engineering"),
    ("references/typography.md", "typography"),
    ("references/quality-assurance.md", "quality-assurance"),
]

# Strictly ratified 18-file depth-1 allowlist inside iconography/
PACKAGE_ALLOWLIST: tuple[str, ...] = tuple(
    sorted(
        [rel for rel, _ in LAYER_A_ORDER]
        + [
            "LICENSE.txt",
            "scripts/README.md",
            "scripts/svg_audit.py",
            "scripts/svg_preview_sanitize.py",
            "scripts/svg_stage.py",
        ]
    )
)

# Approved non-silent 5-tier lite-bundle policy (PORTABILITY_DISTRIBUTION_ARCHITECTURE.md §6.2)
TIER_SPECS: dict[int, dict[str, object]] = {
    0: {
        "filename": "iconography-lite.md",
        "profile": "tier-0-full",
        "omitted": [],
    },
    1: {
        "filename": "iconography-lite-no-opt.md",
        "profile": "tier-1-no-opt",
        "omitted": ["optimize"],
    },
    2: {
        "filename": "iconography-lite-single.md",
        "profile": "tier-2-single",
        "omitted": ["optimize", "batch-generation", "create-variations", "design-language"],
    },
    3: {
        "filename": "iconography-lite-p1.md",
        "profile": "tier-3-p1",
        "omitted": [
            "optimize",
            "batch-generation",
            "create-variations",
            "design-language",
            "typography",
            "inspect-and-audit",
        ],
    },
    4: {
        "filename": "iconography-lite-skill-only.md",
        "profile": "tier-4-skill-only",
        "omitted": ["all-subdocs"],
    },
}

FORBIDDEN_DIR_NAMES = {"__pycache__", ".git", ".pytest_cache", "assets", "dist", "docs", "tests"}
FORBIDDEN_SUFFIXES = {".pyc", ".pyo", ".pyd", ".zip", ".tar", ".gz", ".tsx", ".jsx", ".ts", ".php"}
FORBIDDEN_FILENAMES = {".DS_Store", "Thumbs.db", ".env"}


class BuildValidationError(RuntimeError):
    """Raised when package hygiene, allowlist, or size-ceiling validation fails."""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def validate_package_tree(pkg_root: pathlib.Path) -> dict[str, object]:
    """Verify exact 18-file allowlist, depth<=1, zero symlinks/junk, and Layer A ceilings."""
    if not pkg_root.is_dir() or pkg_root.is_symlink():
        raise BuildValidationError(f"Package root must be a non-symlink directory: {pkg_root}")

    discovered_files: list[str] = []
    for dirpath, dirnames, filenames in os.walk(pkg_root, followlinks=False):
        dp = pathlib.Path(dirpath)
        rel_dir = dp.relative_to(pkg_root)
        depth = 0 if rel_dir == pathlib.Path(".") else len(rel_dir.parts)
        if depth > 1:
            raise BuildValidationError(f"Directory exceeds max depth 1: {rel_dir.as_posix()}")

        for dname in list(dirnames):
            dpath = dp / dname
            if dpath.is_symlink():
                raise BuildValidationError(f"Symlink directory forbidden inside package: {dpath}")
            if dname in FORBIDDEN_DIR_NAMES:
                raise BuildValidationError(f"Forbidden directory inside package: {dpath}")

        for fname in sorted(filenames):
            fpath = dp / fname
            if fpath.is_symlink():
                raise BuildValidationError(f"Symlink file forbidden inside package: {fpath}")
            if fname in FORBIDDEN_FILENAMES or fname.startswith(".env.") or fpath.suffix.lower() in FORBIDDEN_SUFFIXES:
                raise BuildValidationError(f"Forbidden file inside package: {fpath}")
            rel_path = fpath.relative_to(pkg_root).as_posix()
            raw = fpath.read_bytes()
            if len(raw) == 0:
                raise BuildValidationError(f"Empty file forbidden inside package: {rel_path}")
            discovered_files.append(rel_path)

    discovered_sorted = sorted(discovered_files)
    expected_sorted = list(PACKAGE_ALLOWLIST)
    if discovered_sorted != expected_sorted:
        extra = sorted(set(discovered_sorted) - set(expected_sorted))
        missing = sorted(set(expected_sorted) - set(discovered_sorted))
        raise BuildValidationError(
            f"Package allowlist mismatch (expected {len(expected_sorted)}, got {len(discovered_sorted)}): "
            f"missing={missing}, extra={extra}"
        )

    # Validate Layer A line/description ceilings
    layer_a_counts: dict[str, int] = {}
    total_layer_a_lines = 0
    skill_desc_len = 0
    for rel, stem in LAYER_A_ORDER:
        text = (pkg_root / rel).read_text(encoding="utf-8")
        lines = text.splitlines()
        count = len(lines)
        layer_a_counts[rel] = count
        total_layer_a_lines += count
        if stem == "SKILL":
            if count > SKILL_MAX_LINES:
                raise BuildValidationError(f"SKILL.md line count {count} exceeds ceiling {SKILL_MAX_LINES}")
            for ln in lines:
                if ln.startswith("description:"):
                    skill_desc_len = len(ln.split(":", 1)[1].strip())
                    break
            if skill_desc_len == 0 or skill_desc_len > SKILL_DESC_MAX_CHARS:
                raise BuildValidationError(
                    f"SKILL.md description length {skill_desc_len} out of bounds (1..{SKILL_DESC_MAX_CHARS})"
                )

    if total_layer_a_lines > LAYER_A_MAX_LINES:
        raise BuildValidationError(
            f"Layer A total lines {total_layer_a_lines} exceeds ceiling {LAYER_A_MAX_LINES} "
            "(silent truncation prohibited; apply approved Tier 1-4 policy manually)"
        )

    return {
        "package_file_count": len(discovered_sorted),
        "package_files": discovered_sorted,
        "layer_a_line_counts": layer_a_counts,
        "layer_a_total_lines": total_layer_a_lines,
        "skill_description_chars": skill_desc_len,
    }


def render_lite_bundle(pkg_root: pathlib.Path, tier: int) -> tuple[str, bytes, int]:
    """Render deterministic UTF-8 LF no-BOM lite bundle for the selected ratified tier."""
    if tier not in TIER_SPECS:
        raise BuildValidationError(f"Unsupported tier {tier}; must be 0..4")

    spec = TIER_SPECS[tier]
    omitted = list(spec["omitted"])  # type: ignore[arg-type]
    profile = str(spec["profile"])
    filename = str(spec["filename"])

    if tier == 4:
        selected = [("SKILL.md", "SKILL")]
    else:
        selected = [(rel, stem) for rel, stem in LAYER_A_ORDER if stem not in omitted]

    omitted_str = "none" if not omitted else ",".join(omitted)
    banner = (
        f"<!-- iconography-bundle: profile={profile}; files={len(selected)}; "
        f"scripts_included=false; omitted={omitted_str} -->"
    )
    spdx_header = "<!-- SPDX-License-Identifier: MIT -->\n<!-- Copyright (c) 2026 Aman Modi -->"

    parts: list[str] = [spdx_header]
    for idx, (rel, stem) in enumerate(selected):
        raw_text = (pkg_root / rel).read_bytes().decode("utf-8")
        if raw_text.startswith("\ufeff"):
            raw_text = raw_text.lstrip("\ufeff")
        norm = raw_text.replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")
        if idx == 0:
            parts.append(norm)
            parts.append(banner)
        else:
            parts.append(f"---\n\n<!-- [[doc-id:{stem}]] -->\n\n## [[{stem}]]\n\n{norm}")

    final_text = "\n\n".join(parts) + "\n"
    return filename, final_text.encode("utf-8"), len(selected)


def build_clean_zip(pkg_root: pathlib.Path, out_zip: pathlib.Path) -> list[str]:
    """Write reproducible ZIP archive with fixed 1980-01-01 timestamps and sorted entries."""
    written: list[str] = []
    with zipfile.ZipFile(out_zip, mode="w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel in PACKAGE_ALLOWLIST:
            src = pkg_root / rel
            data = src.read_bytes()
            arcname = f"iconography/{rel}"
            zi = zipfile.ZipInfo(filename=arcname, date_time=FIXED_ZIP_TIME)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.create_system = 3  # Unix external attribute baseline for cross-OS determinism
            mode = 0o755 if rel.endswith(".py") else 0o644
            zi.external_attr = (stat.S_IFREG | mode) << 16
            zf.writestr(zi, data)
            written.append(arcname)
    return written


def run_build(repo_root: pathlib.Path, out_dir: pathlib.Path, tier: int, check_only: bool) -> dict[str, object]:
    pkg_root = repo_root / "iconography"
    metrics = validate_package_tree(pkg_root)

    lite_name, lite_bytes, lite_file_count = render_lite_bundle(pkg_root, tier)
    if tier == 0:
        lite_lines = len(lite_bytes.decode("utf-8").splitlines())
        # Note: bundled text also adds divider/banner lines over raw Layer A lines (~40 lines)
        metrics["lite_bundle_lines"] = lite_lines

    if check_only:
        return {
            "status": "STATICALLY_CHECKED",
            "check_only": True,
            "tier": tier,
            "lite_target": lite_name,
            "lite_file_count": lite_file_count,
            "lite_sha256": sha256_bytes(lite_bytes),
            **metrics,
        }

    out_dir.mkdir(parents=True, exist_ok=True)
    artifacts: list[dict[str, object]] = []

    with tempfile.TemporaryDirectory(prefix="iconography_dist_") as tmp:
        stage_dir = pathlib.Path(tmp)
        stage_pkg = stage_dir / "iconography"
        stage_pkg.mkdir(parents=True, exist_ok=True)

        # Copy strictly allowlisted package files cleanly into staging dir
        for rel in PACKAGE_ALLOWLIST:
            dst = stage_pkg / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(pkg_root / rel, dst)

        staged_zip = stage_dir / "iconography.zip"
        zip_entries = build_clean_zip(stage_pkg, staged_zip)

        staged_lite = stage_dir / lite_name
        staged_lite.write_bytes(lite_bytes)

        # Atomic move into out_dir
        final_zip = out_dir / "iconography.zip"
        final_lite = out_dir / lite_name
        shutil.copyfile(staged_zip, final_zip)
        shutil.copyfile(staged_lite, final_lite)

        for p in sorted([final_zip, final_lite], key=lambda item: item.name):
            artifacts.append(
                {
                    "filename": p.name,
                    "bytes": p.stat().st_size,
                    "sha256": sha256_file(p),
                }
            )

        checksum_lines = [f"{a['sha256']}  {a['filename']}" for a in artifacts]
        checksum_path = out_dir / "CHECKSUMS.sha256"
        checksum_path.write_text("\n".join(checksum_lines) + "\n", encoding="utf-8", newline="\n")

        manifest = {
            "schema": "iconography.dist_manifest.v1",
            "tier": tier,
            "lite_filename": lite_name,
            "lite_included_files": lite_file_count,
            "zip_entries": zip_entries,
            "artifacts": artifacts,
            **metrics,
        }
        manifest_path = out_dir / "BUILD_MANIFEST.json"
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")

    return manifest


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build reproducible ICONOGRAPHY Layer C release bundles.")
    parser.add_argument(
        "--out-dir",
        default="dist",
        help="Output directory relative to repository root or explicit path (default: dist).",
    )
    parser.add_argument(
        "--tier",
        type=int,
        default=0,
        choices=[0, 1, 2, 3, 4],
        help="Ratified non-silent lite-bundle tier 0..4 (default: 0 full 13-file bundle).",
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Validate package hygiene and bundle rendering in memory without writing files.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    out_dir = pathlib.Path(args.out_dir)
    if not out_dir.is_absolute():
        out_dir = repo_root / out_dir

    try:
        result = run_build(repo_root, out_dir, args.tier, args.check_only)
    except BuildValidationError as exc:
        print(json.dumps({"status": "FAILED", "error": str(exc)}, indent=2), file=sys.stderr)
        return 2

    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
