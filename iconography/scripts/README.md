# ICONOGRAPHY Layer B — Optional Python Execution Utilities

Layer B provides three standalone, offline, standard-library-only Python utilities that strengthen deterministic SVG security scanning, isolated preview sanitization, and controlled staging/commit workflows.

> **Optional by design:** Layer A (Universal Core Markdown instructions and workflows) remains conceptually and operationally independent of Python. If Python is unavailable or below the minimum version floor, agents fall back to Layer A manual inspection workflows with explicit capability-gap disclosure.

## Topology

This directory intentionally contains exactly three Python scripts plus this documentation file (zero external packages, zero network calls, zero fourth helper module):

| Script | Role | Writes Allowed |
|---|---|---|
| `svg_audit.py` | Read-only structural, security, engineering, diff, outline, and batch auditor (also hosts shared internal helpers) | **None** (strictly zero-write) |
| `svg_preview_sanitize.py` | Isolated OS-temp-only preview sanitizer with mandatory strict re-audit | Dedicated OS temp subdirectory only (source never mutated) |
| `svg_stage.py` | Controlled staging, preflight validation, same-dir `os.replace()` commit, compensating rollback, and sentinel-guarded cleanup | Stage directory & explicitly authorized workspace targets |

All three scripts set `sys.dont_write_bytecode = True` before importing sibling modules. Invoke them with `python3 -B` to prevent `__pycache__/` or `.pyc` artifacts.

## Runtime Floor & Capability Probing (`EXEC-01..03`)

- **Minimum runtime:** Python `>= 3.10.3` and Expat `>= 2.4.0`.
- **Zero third-party dependencies:** Standard library only; never run `pip install`.
- **Feature-guarded APIs:** `SetBillionLaughsAttackProtectionMaximumAmplification` and `os.path.isjunction` are probed dynamically via `hasattr`/`getattr`. When absent (for example, `isjunction` on Linux/macOS or older Python builds without Expat amplification controls), `svg_audit.py` records the actual runtime flags inside `context.runtime_capabilities`.

Quick read-only environment probe:

```bash
python3 -B -c "
import os, sys, tempfile, xml.parsers.expat as expat
p = expat.ParserCreate('UTF-8', ' ')
print({
    'python': '.'.join(map(str, sys.version_info[:3])),
    'expat': getattr(expat, 'EXPAT_VERSION', 'unknown'),
    'has_param_entity': hasattr(p, 'SetParamEntityParsing'),
    'has_billion_laughs': hasattr(p, 'SetBillionLaughsAttackProtectionMaximumAmplification'),
    'has_isjunction': callable(getattr(os.path, 'isjunction', None)),
    'tempdir': tempfile.gettempdir(),
})
"
```

## Exit Codes & Verdict Contract

| Exit Code | Meaning | Typical Trigger |
|---|---|---|
| `0` | OK / Advisory-only | `CLEAN` audit, benign SMIL or `LEGACY_BENIGN_CDATA` in `edit\|repair\|audit\|optimize`, clean sanitize/stage/commit/cleanup |
| `2` | Findings / Hazards | Structural defects, XML syntax errors, `SAFE-05` active hazards (including hostile SMIL XSS), `LEGACY_BENIGN_CDATA` in `create\|vary\|batch`, out-of-scope `diff` mutations |
| `3` | Blocked Precondition | `DTD_FORBIDDEN`, `TYPE_MISMATCH`, `RESOURCE_LIMIT_EXCEEDED`, `CYCLE_DETECTED`, `PATH_VIOLATION`, `HASH_MISMATCH`, `OVERWRITE_UNAUTHORIZED`, `PREVIEW_BLOCKED_UNSAFE`, `PREFLIGHT_ABORT` |
| `4` | Completed Partial | `svg_stage.py commit --policy commit-valid-with-ledger --confirm-partial-commit` committed `>= 1` valid item alongside failed/skipped items |
| `5` | I/O Commit Aborted | Mid-commit `OSError` triggered compensating rollback (`IO_COMMIT_ABORTED` or `ROLLBACK_FAILED`) |
| `64` | CLI Usage Error | Missing required flags or invalid argument choices |

`asset_audit_verdict` is strictly one of: `CLEAN`, `DEFECTS_FOUND`, `HAZARD_DETECTED`, `DEFECTS_AND_HAZARDS`, or `null` (for pre-audit halts where `exit_code == 3`).

## CLI Usage & Synthetic Examples

### 1. `svg_audit.py`

```bash
# Audit from file with workspace containment
python3 -B iconography/scripts/svg_audit.py check assets/home.svg \
  --workspace-root . --profile p1 --baseline auto --mode audit --json

# Audit from stdin
printf '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="12" height="12"/></svg>' \
  | python3 -B iconography/scripts/svg_audit.py check --stdin --stdin-name sample.svg --json

# Compact AST outline
python3 -B iconography/scripts/svg_audit.py outline assets/home.svg --workspace-root . --json

# Structural AST, text, comment, and line diff with authorized change set
python3 -B iconography/scripts/svg_audit.py diff baseline.svg candidate.svg \
  --workspace-root . --change-set-targets label-node --json

# Bounded batch check (<= 100 files, <= 25 MiB)
python3 -B iconography/scripts/svg_audit.py batch-check a.svg b.svg --workspace-root . --json
```

Key flags:
- `--profile p1|p2|p3`, `--baseline auto|strict11|modern` (`auto` resolves to `strict11` for `p1`, `modern` for `p2|p3`).
- `--mode create|edit|vary|batch|repair|audit|optimize`.
- `--allow-w3c-doctype-strip`: opt-in stripping of closed-allowlist entity-free W3C SVG 1.0/1.1 DOCTYPE declarations only. Internal subsets and `<!ENTITY>` remain unconditionally blocked.
- `--unexpanded-ast-on-cycle`: reports `unexpanded_ast_only: true` and `cycle_chain` instead of aborting on reference cycles.

Key JSON envelope fields (`schema_version: "1.0.0"`):
- `tool`, `subcommand`, `status`, `error_code`, `exit_code`, `resolved_baseline`, `asset_audit_verdict`, `outcome_state`, `preview_quarantine_required`
- `file`, `input_sha256`, `dtd_stripped`, `encoding`, `context`, `ast_summary`, `unexpanded_ast_only`, `cycle_chain`
- `findings[]` (`id`, `severity`, `layer`, `rule_id`, `code`, `error_code`, `target`, `file`, `line`, `column`, `message`, `rendering_risk_flag`)
- `hazards[]` (`id`, `rule_id`, `vector`, `severity`, `target`, `file`, `line`, `column`, `message`, `quarantine_required`)
- `sprites_checked[]`, `checks_executed[]`, `checks_skipped[]`, `scope_note`

### 2. `svg_preview_sanitize.py`

Produces an isolated, sanitized copy strictly inside a dedicated OS temp subdirectory (never overlapping `--workspace-root`, never mutating the source SVG). Strips scripts, `<foreignObject>`, active elements, event handlers, SMIL animations, comments, processing instructions, CDATA wrappers, external/workspace sprite refs, CSS comments/escapes/`@import`/`cursor`/external `url()`, preserves verified benign `data:image/{png,jpeg,webp}` rasters, promotes `xlink:href` + `xmlns:xlink="http://www.w3.org/1999/xlink"`, and enforces a mandatory strict re-audit (`mode="audit"`) before returning the preview path.

```bash
# Produce isolated preview copy
python3 -B iconography/scripts/svg_preview_sanitize.py sanitize-preview assets/raw.svg \
  --workspace-root . --json

# Remove ephemeral preview directory (requires sentinel file)
python3 -B iconography/scripts/svg_preview_sanitize.py cleanup /tmp/iconography-preview-xxxxx \
  --workspace-root . --json
```

### 3. `svg_stage.py`

Staged write workflow with zero live touches during validation, explicit fail-closed overwrite authorization, TOCTOU SHA-256 verification, same-directory temp write + `fsync` + `os.replace()`, compensating rollback on mid-commit I/O errors, and sentinel-guarded cleanup.

Every commit response explicitly records:
`"commit_guarantee": "per-file-os-replace-only (no multi-file OS transaction)"`.

```bash
# Stage & validate (live_files_touched == 0)
python3 -B iconography/scripts/svg_stage.py stage-validate \
  --manifest manifest.json --workspace-root . --stage-dir /tmp/stage-01 --json

# Atomic-all commit (halts before first overwrite if any item fails preflight)
python3 -B iconography/scripts/svg_stage.py commit \
  --stage-dir /tmp/stage-01 --workspace-root . --policy atomic-all \
  --authorized-overwrite-targets assets/existing.svg --json

# Partial commit (returns exit 4 COMPLETED_PARTIAL when k >= 1 valid items commit)
python3 -B iconography/scripts/svg_stage.py commit \
  --stage-dir /tmp/stage-01 --workspace-root . --policy commit-valid-with-ledger \
  --confirm-partial-commit --json

# Sentinel-gated cleanup (requires _stage_receipt.json)
python3 -B iconography/scripts/svg_stage.py cleanup-stage /tmp/stage-01 --json
```

Manifest schema (`items[]`):
- `item_id`: must match `^[A-Za-z0-9_-]{1,64}$`
- `target_path`: workspace-contained `.svg` path (or `.png`/`.webp` when `--allow-companion-raster` is passed)
- Exactly one of `candidate_bytes` (UTF-8 string, or base64 with `"candidate_encoding": "base64"`) or `candidate_path`
- Optional: `expected_baseline_sha256`, `mode`, `profile`, `is_companion_raster`

## Resource Ceilings

| Ceiling | Limit |
|---|---|
| Single SVG input | `5 MiB` |
| Single sprite file / cumulative sprites | `2 MiB` / `8 MiB` |
| Sprite files / hop depth | `16` / `4` |
| XML nesting depth | `64` |
| Raw AST elements / expanded DAG elements | `10,000` / `50,000` |
| Reference nesting depth | `16` |
| Attributes per element | `128` |
| Attribute value / `data:` href attribute | `256 KiB` / `1 MiB` |
| Total text + comment bytes | `4 MiB` |
| Root viewport axis / area | `8,192 px` / `16,777,216 px^2` |
| Filter `stdDeviation` / primitives / area multiplier | `256.0` / `64` / `16.0x` |
| Batch file count / cumulative bytes | `100` / `25 MiB` |
| Parse timeout / documented render timeout | `5,000 ms` / `15,000 ms` |

## Security Boundaries & Limitations

- **XML / DTD hardening:** Prolog-scoped DTD scan plus fail-closed Expat handlers reject `<!DOCTYPE>`, `<!ENTITY>`, parameter entities, external entities, and entity-amplification attacks before AST construction.
- **No dynamic evaluation or network access:** Scripts never execute embedded JS, CSS expressions, shell commands from SVG content, or network fetches.
- **Legacy CDATA parity (`LEGACY_BENIGN_CDATA`):** Raw CDATA inside `<style>` is first checked for HTML5 breakout tokens (`</style`, `<script`, `<iframe`, `<foreignObject`). After iterative CSS comment stripping, benign legacy wrappers emit `LEGACY_BENIGN_CDATA` as `Blocking` (`SAFE-04`, exit `2`) in `create|vary|batch` and as `Advisory` (`PRES-01`, exit `0`) in `edit|repair|audit|optimize`.
- **Static analysis scope:** Layer B does not perform pixel rasterization, cross-browser layout comparison, font-shaping verification, or animated SMIL playback verification. Always check `checks_skipped[]`.
- **Platform reparse-point caveat:** On POSIX (Linux/macOS), symlinks are detected via `os.lstat` / `S_ISLNK`. On Windows, NTFS junctions and reparse points are detected via `os.path.isjunction` (when available) and `st_file_attributes & 0x0400` / `st_reparse_tag`; native Windows verification should be run directly on Windows hosts.
- **Multi-file commit atomicity:** Each file swap uses same-directory temp write + `fsync` + `os.replace()`. Multi-file batches rely on preflight halt and backward compensating rollback, not an OS-level multi-file filesystem transaction.

## Optional External Renderer Smoke & Companion Export Recipes (`SAFE-03` / `PORT-03`)

External rasterizers (`resvg`, `rsvg-convert`, `inkscape`, headless Chromium) are **optional** and are never invoked automatically by Layer B scripts. When installed locally, always:

1. Sanitize untrusted SVGs into an isolated temp directory with `svg_preview_sanitize.py`.
2. Enforce `RENDER_TIMEOUT_MS=15000`, disable network access, disable JavaScript, and pass explicit input/output paths.
3. Verify the generated PNG output using the four smoke qualification probes (availability, non-zero exit handling, timeout enforcement, and non-empty valid PNG header/IHDR check):

```bash
# Stdlib-only PNG non-empty header & dimension probe (zero external image libs)
python3 -B -c "
import struct, sys, zlib
data = open(sys.argv[1], 'rb').read()
assert data.startswith(b'\x89PNG\r\n\x1a\n') and data[12:16] == b'IHDR', 'Invalid PNG'
w, h = struct.unpack('>II', data[16:24])
assert w > 0 and h > 0 and b'IDAT' in data and b'IEND' in data, 'Empty PNG'
print(f'OK PNG {w}x{h} ({len(data)} bytes)')
" preview.png
```

Example isolated CLI invocations (run manually only after sanitization):
- `resvg --skip-system-fonts preview.sanitized.svg preview.png`
- `rsvg-convert --format=png --output=preview.png preview.sanitized.svg`
- `chromium --headless=new --disable-gpu --no-sandbox --disable-javascript --screenshot=preview.png file:///tmp/iconography-preview-xxx/preview.sanitized.svg`

Companion `.png`/`.webp` exports staged via `svg_stage.py --allow-companion-raster` are verified by strict container magic bytes before staging.

## Running the Test Suite

Run all synthetic-cleanroom unit, security, regression, and parity tests without creating bytecode caches:

```bash
python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v
```
