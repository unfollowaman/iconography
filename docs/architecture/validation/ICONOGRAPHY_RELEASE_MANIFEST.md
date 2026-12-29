# ICONOGRAPHY — Release Candidate Manifest (`v2.0.0` Proposed)

| Field | Value |
| :--- | :--- |
| **Package / Skill Name** | `iconography` (`ICONOGRAPHY`) |
| **Proposed Release Version** | **`v2.0.0`** *(Gate 5 Release Candidate built from `SPECIFICATION.md` v2.0; public release awaits Gate 6 Owner approval)* |
| **Repository** | `https://github.com/unfollowaman/iconography` |
| **Owner / Copyright** | Aman Modi (`Copyright (c) 2026 Aman Modi`) |
| **License** | `MIT` ([`../../../LICENSE`](../../../LICENSE) & [`../../../iconography/LICENSE.txt`](../../../iconography/LICENSE.txt)) |
| **Current Gate Status** | **Gate 5 Passed (`ENGINEERING COMPLETE — EXTERNAL VALIDATION / OWNER ACTION PENDING`)** |

---

## 1. Release Candidate Artifacts (`dist/`)

> Generated deterministically on Linux `x86_64` (`Python 3.11.2`, `python3 -B tools/build_dist.py`) after final `F-01`/`F-02` closure and verified reproducible across two independent isolated builds (`repro_match = True`). `dist/` is excluded from tracked source via `.gitignore` and is intended strictly for GitHub Release asset attachment.

| Artifact (`dist/`) | Format & Contents | Exact Bytes | SHA-256 Digest | Build Status |
| :--- | :--- | :---: | :--- | :---: |
| **`iconography.zip`** | Canonical skill archive containing single top-level `iconography/` root and exact `18` allowlisted files (`0` `__pycache__`, `0` `.pyc`, `0` symlinks, `0` secrets) | `144,391` | `e541e09ea297099759e10bd15017d9b419765649249c2559e1d92edbe107627c` | `Verified in this run` |
| **`iconography-lite.md`** | Tier 0 Full Lite Markdown concatenation (`873` lines, LF UTF-8 without BOM, MIT SPDX header, `<!-- iconography-bundle: profile=tier-0-full; files=13; scripts_included=false; omitted=none -->`, all `13` Layer A files) | `109,182` | `0316696ad839bd3d497fcdde19b5d3542fb8343cbc17545aa4aaa2b133659275` | `Verified in this run` |
| **`CHECKSUMS.sha256`** | Standard SHA-256 checksum manifest (`iconography-lite.md` + `iconography.zip`) | `168` | `e568470226e0ac7f89e0d4ac0f2c2da8a4d931f06808292e35ae331b8558a406` | `Verified in this run` |
| **`BUILD_MANIFEST.json`** | Structured JSON build manifest (`iconography.dist_manifest.v1`: sorted `18` ZIP entries, byte/SHA-256 metadata, exact Layer A line counts `784`, `description` chars `328`, lite lines `873`) | `2,597` | `fe358cf11ccfc1a672e28fec8f239ba848864c9b37164814078143e4e86d3841` | `Verified in this run` |

### Non-Silent Suffix Variants (`tools/build_dist.py --tier 1..4`, Built On Demand)
Verified non-empty and distinct in clean staging builds (`Verified in this run`):
- `--tier 1` -> `dist/iconography-lite-no-opt.md` (`12` Layer A files; drops `operations/optimize.md`)
- `--tier 2` -> `dist/iconography-lite-single.md` (`9` Layer A files; single-asset `Modes 1, 2, 5` + `Inspect & Audit`)
- `--tier 3` -> `dist/iconography-lite-p1.md` (`7` Layer A files; `Profile 1` icon & repair core)
- `--tier 4` -> `dist/iconography-lite-skill-only.md` (`1` Layer A file; emergency `SKILL.md` core)

---

## 2. Build Provenance & Source-to-Artifact Traceability

- **Builder:** [`tools/build_dist.py`](../../../tools/build_dist.py) (`Python 3.11.2`, stdlib-only, `sys.dont_write_bytecode = True`).
- **Determinism Settings:** Sorted entries, fixed ZIP timestamp `(1980, 1, 1, 0, 0, 0)`, normalized permissions (`0o755` directories, `0o644` regular files), UTF-8 LF normalization without BOM.
- **Independent Rebuild Proof:** Two fresh isolated builds produced byte-identical SHA-256 digests across all 4 files (`iconography.zip`, `iconography-lite.md`, `CHECKSUMS.sha256`, `BUILD_MANIFEST.json`).
- **Negative Packaging Guards Verified (`tests/test_interconnectivity_and_packaging.py`):** Rejects forbidden files (`.env`, `__pycache__/`, `*.pyc`), missing `LICENSE.txt`, symlinks inside `iconography/`, oversized Layer A files (`> 250` lines in `SKILL.md` / `> 2,890` total), and `.` / `..` path escapes.
- **Layer A Total Line Budget (`784 / 2,890` lines):**
  - `SKILL.md`: `74` (`<= 250` cap; frontmatter `description`: `328` chars `<= 450` cap)
  - `workflows/`: `create-from-reference.md` (`48`), `modify-existing-svg.md` (`44`), `create-variations.md` (`35`), `batch-generation.md` (`32`), `debug-and-repair.md` (`44`) = `203`
  - `operations/`: `optimize.md` (`26`), `inspect-and-audit.md` (`38`) = `64`
  - `references/`: `visual-analysis.md` (`98`), `design-language.md` (`86`), `svg-engineering.md` (`102`), `typography.md` (`62`), `quality-assurance.md` (`95`) = `443`
- **Layer B Total Package Scripts (`4` files inside `iconography/scripts/`):**
  - `README.md` (`19,724` B, `fdcd6cdb...` — updated with deep `ENG-04..16`/`VIS-03`, profile-agnostic preview re-audit, and 88-test/offline benchmark documentation)
  - `svg_audit.py` (`251,140` B, `98f96ebe...` — 2D transform engine, arc parameterization, winding/cascade/`ENG-04..16`/`VIS-03` checks, `Major` -> `DEFECTS_FOUND` `exit=2`, plus `F-01`/`F-02` remediated)
  - `svg_preview_sanitize.py` (`36,095` B, `d1c5238c...` — profile-agnostic `p3`/`modern` preview re-audit)
  - `svg_stage.py` (`69,424` B, `b26d38d6...` — untouched Phase 3A protected hash)
- **Package License (`1` file):** `iconography/LICENSE.txt` (`1,066` B, MIT `Copyright (c) 2026 Aman Modi`).

---

## 3. Clean-Install Verification Summary (`Verified in this run`)

Extracted `dist/iconography.zip` into a clean temporary directory outside the repository (`/tmp`) and executed a cold user flow:
1. Verified single top-level `iconography/` root containing exact `18` allowlisted files and `LICENSE.txt`.
2. Located `iconography/SKILL.md` (`74` lines) and confirmed all `12` `[[doc-id]]` workflow/operation/reference targets resolve inside the extracted directory.
3. Confirmed Layer A instructions require zero GitHub access, zero Python runtime, and zero `pip` packages.
4. Verified optional Layer B scripts run cleanly from the extracted package (`python3 -B`):
   - `svg_audit.py check --profile p1 --mode create` -> `exit=0`, `status="CLEAN"`
   - `svg_audit.py outline` -> `exit=0`, `status="CLEAN"`
   - `svg_preview_sanitize.py sanitize-preview` + `cleanup` -> `exit=0`, isolated temp cleanup confirmed
   - `svg_stage.py stage-validate` + `commit` + `cleanup-stage` -> `exit=0`, atomic file write + sentinel-gated cleanup confirmed
   - Confirmed `0` `__pycache__` directories created inside extracted `iconography/`.

---

## 4. End-User Installation Instructions *(No GitHub Auth, `git` CLI, Node, or `pip` Required)*

1. **Agent Skills Folder (`iconography/`):** Copy the extracted `iconography/` folder directly into the target host's skills discovery path (e.g., `.claude/skills/iconography/`, `.agents/skills/iconography/`, `~/.gemini/config/skills/iconography/`). Verify `SKILL.md` sits directly at depth 1 inside `iconography/`.
2. **Release Archive (`iconography.zip`):** Upload `iconography.zip` directly in hosts supporting skill ZIP uploads (such as Claude.ai Web/Desktop Custom Skills or Claude Platform `/v1/skills`). For Gemini Apps Skills, extract `iconography.zip` first and upload the resulting `iconography/` folder.
3. **Single-File Lite Bundle (`iconography-lite.md`):** Attach or paste `iconography-lite.md` directly into hosts with file-count limits or zero filesystem access (`FS = None`, e.g., Gemini Legacy/Workspace Gems, ChatGPT instructions/chat, Claude Mobile). Core workflows execute manually with honest capability scoping.
4. **Optional Layer B Check (`Python >= 3.10.3` available):** Invoke read-only audit with `python3 -B iconography/scripts/svg_audit.py check <file.svg> --profile p1 --mode inspect`.

---

## 5. Platform Support & Honest Verification Matrix (`PLAT-01` / `PLAT-02`)

> **Zero vendor platforms claim `Tested` live compatibility yet.** End-to-end runtime verification across external hosts, native Windows/macOS filesystems, and external SVG renderers awaits Owner/external execution (`Gate 6` / `Gate 7` prerequisite).

| Target Environment / Platform | Form | Packaging / Local Check | Live Host Status (`PLAT-01`) |
| :--- | :--- | :--- | :---: |
| **Linux `x86_64` (`Python 3.11.2`, `Expat 2.5.0`)** | Folder + ZIP + Lite | `74/74` runnable unittests pass (`88` collected, `0` fail), `appuser` `EACCES` rollback pass, clean ZIP install pass | **Layer B & Packaging Verified Offline** *(Live LLM/renderer `Blocked`)* |
| **Native Windows (`nt`)** | Folder + ZIP + Lite | Packaging rules compatible | **`Not Tested`** (`6` OS tests skipped on Linux) |
| **Native macOS (`darwin`)** | Folder + ZIP + Lite | Packaging rules compatible | **`Not Tested`** (`6` OS tests skipped on Linux) |
| **Claude.ai (Web & Desktop) / Claude API** | `iconography.zip` | Single `iconography/` ZIP root `< 200 MB` verified (`144,391` B) | **`Not Tested`** *(Confirm depth-1 `workflows/` & `operations/` UI validation)* |
| **Claude Code CLI / IDE** | `iconography/` | `SKILL.md` (`74` lines) + `250`-char front-loaded `description` (`328` chars total) verified | **`Not Tested`** |
| **OpenAI Codex CLI / IDE** | `iconography/` | Folder layout & optional post-install `PLAT-05` documented | **`Not Tested`** |
| **ChatGPT Web & Mobile / Claude Mobile** | `iconography-lite.md` | LF UTF-8 single-file `873`-line Markdown bundle verified | **`Not Tested`** |
| **Google Antigravity (IDE / App / `agy`)** | `iconography/` | `1`-level subdirs & `SKILL.md` frontmatter compliant | **`Not Tested`** |
| **Google Gemini Apps (Skills & Gems)** | `iconography/` *(extracted)* / `iconography-lite.md` | `0` `__pycache__`, `0` network imports, `<= 100` files (`18`), `1`-file Gem bundle verified | **`Not Tested`** *(Confirm `workflows/` & `operations/` folder upload)* |
| **Headless Meta-Consumer CI** | Any + `svg_audit.py` | `iconography_meta_invocation` (`12` keys), `iconography.report.v1`, exit codes `0/2/3/4/5/64` verified offline | **CLI Contract Verified Offline** *(Full LLM E2E `Not Tested`)* |

---

## 6. Draft Release Notes (`v2.0.0` Candidate — For Owner Review)

> Intended for publication **only after Gate 6 approval and external verification milestones are satisfied or explicitly accepted by the Owner**.

```markdown
## ICONOGRAPHY v2.0.0 (Candidate)

**ICONOGRAPHY** is a local-first, dependency-free agentic SVG engineering skill implementing a three-layer architecture:
- **Layer A (Universal Core):** 13 tool-neutral Markdown specifications (`784` total lines; `SKILL.md` `74` lines) supporting 5 primary modes (`Create from Reference`, `Modify Existing SVG`, `Create Variations`, `Batch Generation`, `Debug & Repair`) and 4 supporting capabilities (`SUP-01` Optimize, `SUP-02` Inspect & Audit, `SUP-03` Compound Routing, `SUP-04` Design-Token Alignment). Zero runtime, Python, or network dependencies.
- **Layer B (Optional Stdlib Tooling):** Offline Python `>= 3.10.3` standard-library helpers (`svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py`) providing fail-closed Expat XML/security validation, CSS evasion hardening, isolated temp preview sanitization, and atomic rollback-capable staging (`F-01` path validation and `F-02` `<symbol>` sprite-sheet `viewBox` fixes verified).
- **Layer C (Distribution & Adapters):** Platform installation guides (`PLATFORMS.md`), MIT licensing (`LICENSE`, `iconography/LICENSE.txt`), and bit-for-bit reproducible bundles built via `tools/build_dist.py`.

### Included Release Assets
- `iconography.zip` (`144,391` bytes) — Canonical 18-file skill archive (`SHA-256: e541e09ea297099759e10bd15017d9b419765649249c2559e1d92edbe107627c`)
- `iconography-lite.md` (`109,182` bytes) — Single-file 13-doc Markdown bundle (`SHA-256: 0316696ad839bd3d497fcdde19b5d3542fb8343cbc17545aa4aaa2b133659275`)
- `CHECKSUMS.sha256` & `BUILD_MANIFEST.json` — Checksum and manifest verification files

### Known Limitations at Candidate Build
- External checks on native Windows (`nt`), native macOS (`darwin`), qualified SVG rasterizers (`resvg`/`rsvg-convert`/Chromium), live LLM behavioral evaluations, and live vendor skill uploads have not yet been executed in an external target host.
```

---

## 7. Protected Baseline & Validation Cross-Links

- **Frozen `SPECIFICATION.md` SHA-256:** `2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359` (`158,636` B — intact).
- **Untouched Phase 3A Core & Protected Tests:** `svg_stage.py` (`b26d38d6...`), `test_svg_audit.py`, `test_svg_preview_sanitize.py`, `test_svg_stage.py` remain bit-for-bit intact; `svg_audit.py` (`98f96ebe...`), `svg_preview_sanitize.py` (`d1c5238c...`), and `iconography/scripts/README.md` (`fdcd6cdb...`) hold the verified engineering-depth and preview enhancements.
- **Companion Deliverables:**
  - [`ICONOGRAPHY_COMPLETION_STATUS.md`](./ICONOGRAPHY_COMPLETION_STATUS.md)
  - [`ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md`](./ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md)
  - [`ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md`](./ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md)
  - [`ICONOGRAPHY_OWNER_HANDOFF.md`](./ICONOGRAPHY_OWNER_HANDOFF.md)
