# Changelog

All notable architecture, specification, implementation, and packaging changes for **ICONOGRAPHY** are documented here.

> [!NOTE]
> Versioning follows **Semantic Versioning (`SemVer 2.0.0`)**. Entries below record completed authoring, offline verification, packaging reproducibility checks, and targeted `F-01`/`F-02` remediations only; **no stable production release, release tag, or GitHub Release has been published**, and **external Phase 3E verification** (native Windows/macOS, external SVG renderers, live LLM behavioral evaluation, and live target-platform installations) remains **`BLOCKED` / `NOT_RUN`**.

---

## [Unreleased] — `2.0.0-dev` (Gate 5 Release Candidate Prepared; External Validation / Gate 6 Pending)

### Verified & Prepared — Gate 5 Release Candidate (`v2.0.0` Proposed)
- **End-to-End Completion & Traceability Deliverables:** Completed full repository, architecture, and security reconciliation under [`docs/architecture/validation/ICONOGRAPHY_COMPLETION_STATUS.md`](./docs/architecture/validation/ICONOGRAPHY_COMPLETION_STATUS.md), `77`-requirement / `7`-decision [`ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md`](./docs/architecture/validation/ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md), [`ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md`](./docs/architecture/validation/ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md), [`ICONOGRAPHY_RELEASE_MANIFEST.md`](./docs/architecture/validation/ICONOGRAPHY_RELEASE_MANIFEST.md), and [`ICONOGRAPHY_OWNER_HANDOFF.md`](./docs/architecture/validation/ICONOGRAPHY_OWNER_HANDOFF.md).
- **Deep Layer B Static SVG Engineering, Preview & Native `EACCES` Closure:**
  - **`svg_audit.py` (`98f96ebe...`, `251,140` B):** Upgraded with a complete 2D affine transform engine, SVG arc endpoint parameterization, shoelace signed polygon area & winding checks, point-in-polygon enclosing-box matching, CSS cascade inheritance, and deep `SPECIFICATION.md` Layer 2 engineering rules (`ENG-04..16`, `VIS-03`), elevating both `Blocking` and `Major` findings to `DEFECTS_FOUND` (`exit=2`) while preserving sprite `<symbol>` and `<tspan dy>` exemptions.
  - **`svg_preview_sanitize.py` (`d1c5238c...`, `36,095` B):** Updated re-audit invocation to profile-agnostic `--profile p3 --baseline modern` (`mode="audit"`) so valid Profile 2/3 `<filter>` and `<text>` SVGs sanitize cleanly into isolated OS temp previews while maintaining fail-closed security enforcement.
  - **Expanded Verification & Automated Offline Benchmark Runner:** Added `tests/test_engineering_depth_and_eacces.py` (`11` tests covering `ENG-04..16`, `VIS-03`, `bm06_broken_multi_defect`, P2/P3 preview sanitization, and unskipped native non-root `uid=1000` `0o555` `EACCES` + rollback checks) and upgraded `tests/benchmark_harness.py --run-offline-checks` (`pass: 28, fail: 0, blocked: 17` across all `45` subcases). Full suite: `88` tests (`74` passed, `0` failed, `14` skips = `12` native Windows/macOS skips + `2` legacy root-only-su skips).
- **Reproducible `dist/` Release Candidate Bundles (`tools/build_dist.py`):** Rebuilt gitignored `dist/` and confirmed bit-for-bit identical dual isolated `--tier 0` builds (`dist/iconography.zip`: `144,391` bytes, `SHA-256: e541e09ea297099759e10bd15017d9b419765649249c2559e1d92edbe107627c`; `dist/iconography-lite.md`: `109,182` bytes / `873` lines, `SHA-256: 0316696ad839bd3d497fcdde19b5d3542fb8343cbc17545aa4aaa2b133659275`), `dist/CHECKSUMS.sha256` (`e5684702...`), `dist/BUILD_MANIFEST.json` (`fe358cf1...`), Tiers `1..4` non-silent suffixes, and standalone ZIP extraction execution outside the repository with `0` `__pycache__`.
- **Integrated Linux/Offline Verification & Baseline Integrity:** Confirmed frozen `SPECIFICATION.md` integrity (`2d619ac6...`), `svg_stage.py` (`b26d38d6...`) and all Phase 3A protected unit test suites intact, updated `iconography/scripts/README.md` (`fdcd6cdb...`), Layer A neutrality and `784 / 2,890` line compliance, AST stdlib/zero-network check (`11` `.py` files), and `34 / 34` immutable B2 fixtures.
- **Targeted `F-01` & `F-02` Remediations:**
  - **`F-01` (Trailing-Whitespace & Reserved-Stem Path Validation):** Removed pre-check `.strip()` masking in `svg_audit.validate_lexical_path()` and `check_extension_allowed()`, and tightened `_has_windows_reserved_component()` so `"trailing_space.svg "` and `"CON .svg"` fail closed (`rc=3`, `PATH_VIOLATION`) with zero disk writes.
  - **`F-02` (`ENG-02` Pure `<symbol>` Sprite-Sheet Exemption & Benchmark Baseline Annotations):** Implemented `SPECIFICATION.md` §8.1 pure `<symbol>` sprite-sheet root `viewBox` exemption in `svg_audit.py` (`bm12_symbol_sheet.svg` -> `CLEAN`), preserved `OD-04` `--baseline auto -> strict11` behavior, and documented `--baseline modern` on `BM-07c`, `BM-11c`, and `BM-11f` (`PHASE_3E_F01_F02_REMEDIATION_REPORT.md`).
- **Cross-Layer Interconnectivity, Clean-Install & Subcase Matrix:** `tests/test_interconnectivity_and_packaging.py` verifies Layer A `[[doc-id]]`/slot/contract parity, standalone ZIP clean-install execution outside the repository, `benchmark_harness.py` contract checks, and offline `BM-03`–`BM-12` fixture + `BM-07d` combined `batch_check_items` assertions. Reconciled `docs/architecture/validation/PHASE_3E_SUBCASE_EXECUTION_MATRIX.md` to `3` fully executed (`BM-11a,b,e`) + `25` partial offline checks (`= 28` `Offline Status = PASSED*` rows) + `17` blocked/statically checked (`= 45` total; `--dry-run-plan` marks `45` `"not-run"`, while `--run-offline-checks` executes `28 pass, 0 fail, 17 blocked`).
- **Remaining External Blockers (`Gate 6` Owner Handoff):** Live LLM turns, qualified SVG renderers (`resvg`/`rsvg-convert`/Chromium), native Windows, native macOS, live platform uploads (`0` `Tested`), and `.git`/GitHub publication remain **`BLOCKED` / `OWNER ACTION REQUIRED`** (see `ICONOGRAPHY_OWNER_HANDOFF.md`).

### Added — Layer A Universal Core (Phase 3B)
- Authored all **13** dependency-free, tool-neutral Markdown files under `iconography/`:
  - `iconography/SKILL.md` (`74` lines `<= 250` cap; front-loaded `328`-char `description <= 450` chars; `license: MIT`; 6-axis `EXEC-01` capability discovery; Routing Tuple; `Profile 1–3` & `Tier 1–4` gates; authoritative `Load Map`; single lazy Layer B hook; irreducible `RPT-01..05` honesty floor).
  - `iconography/references/`: `visual-analysis.md` (`98` lines), `design-language.md` (`86` lines), `svg-engineering.md` (`102` lines), `typography.md` (`62` lines), `quality-assurance.md` (`95` lines).
  - `iconography/workflows/`: `create-from-reference.md` (`48` lines), `modify-existing-svg.md` (`44` lines), `create-variations.md` (`35` lines), `batch-generation.md` (`32` lines), `debug-and-repair.md` (`44` lines).
  - `iconography/operations/`: `optimize.md` (`26` lines), `inspect-and-audit.md` (`38` lines).
- Verified Layer A totals **`784 / 2,890`** lines with zero external vendor/tool references, zero CLI flag leaks, and 100% `[[doc-id]]` cross-reference resolution.

### Added — Layer C Distribution, Licensing & Reproducible Packaging (Phase 3C)
- Added `LICENSE` (root MIT License, `Copyright (c) 2026 Aman Modi`) and `iconography/LICENSE.txt` (`18`th canonical depth-1 file inside the distributable skill package, aligned with owner ratification of `OD-P2-04`).
- Added `.gitignore` excluding `__pycache__/`, `*.pyc`, OS junk, `.env*`, and generated `dist/` outputs.
- Added `README.md` documenting local-first offline operation, 5 primary modes (`MODE-01`–`05`), 4 supporting capabilities (`SUP-01`–`04`), 3-layer architecture, zero GitHub/git end-user install model, and explicit V1 exclusions.
- Added `PLATFORMS.md` recording `2026-12-15` verified vendor routes/constraints with **`0` platforms claimed as `Tested`** (`Not Tested` honesty per `PLAT-01`/`PLAT-02`), Meta-Consumer `iconography_meta_invocation` 12-key contract, Layer B CI exit codes (`0/2/3/4/5/64`), 5-tier non-silent lite-bundle policy, and cross-OS packaging recipes.
- Added `tools/build_dist.py` (stdlib-only, `dont_write_bytecode`, clean temp staging, strict `18`-file depth-1 allowlist validation, fixed `(1980, 1, 1, 0, 0, 0)` ZIP timestamps, deterministic `dist/iconography.zip`, `dist/iconography-lite.md`, explicit Tier 1–4 policy support, `dist/CHECKSUMS.sha256`, and `dist/BUILD_MANIFEST.json`).

### Added — Golden Benchmark Suite `BM-01` through `BM-12` (Phase 3D Construction Only)
- Constructed pure synthetic cleanroom (`Option B2`) positive, negative, edge-case, and adversarial fixtures under `tests/fixtures/{clean,sprites,adversarial}/` with SHA-256 provenance manifest in `tests/fixtures/README.md` (zero third-party `Horizon`, `#freepik--*`, `Storyset`, `Icons8`, or `RealFaviconGenerator` assets).
- Authored declarative benchmark definitions `tests/cases/BM-01.json` through `tests/cases/BM-12.json` and `tests/cases/README.md` preserving approved vs `NOT_YET_RATIFIED` thresholds.
- Built stdlib-only offline benchmark runner and schema validator `tests/benchmark_harness.py` (`iconography.report.v1` envelope check, fixture integrity check, isolated temp execution dirs, dry-run planning).

---

## Pre-Release Foundation Milestones (Prior Phases)

### Phase 3A — Layer B Tooling & Unit Tests (Owner-Accepted Baseline)
- Implemented Python `>= 3.10.3` stdlib-only scripts in `iconography/scripts/` (`README.md`, `svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py`) and verified `59` unittest cases (`55` passed, `4` native Windows/macOS skips) in `tests/test_*.py`. *(Untouched in Phase 3B–3D; `svg_audit.py` & `tests/test_svg_audit.py` later received authorized `F-01`/`F-02` fixes.)*

### Phase 2 / 2.1 — Architecture, Open-Source Alignment & `OD-S0-01`–`03` / `OD-P2-01`–`04`
- Established 3-layer separation (`Layer A` / `Layer B` / `Layer C`), depth-1 `operations/` split (`OD-S0-02`), 3-script Layer B consolidation (`OD-S0-03`), 5-tier non-silent lite-bundle ladder (`OD-P2-01`), cleanroom fixture default (`OD-P2-02`), GitHub dev vs auth-free user split (`OD-P2-03`), and MIT + `LICENSE.txt` (`OD-P2-04`).

### Phase 1 — `SPECIFICATION.md` v2.0 Migration & Retired Identifiers (`CF-01`–`24`, `EXT-01`)
- Consolidated `SPECIFICATION(1).md` -> frozen `SPECIFICATION.md` v2.0 (`SHA-256: 2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`).
- Retired legacy v1.x identifiers cleanly into canonical v2.0 IDs:
  - `L1`–`L5` capability levels -> 6-axis Capability Context (`FS`, `EXEC`, `RENDER`, `VISION`, `PREVIEW`, `CORE`)
  - `CAP-01`–`CAP-03` -> `EXEC-01`–`04`
  - `MODE-06` -> `SUP-02` (`Inspect & Audit`)
  - `D-04` -> `OD-04` (`Strict SVG 1.1` vs `Modern Static`); `D-09` -> `AUTO-03`
  - `BA-01`–`BA-08` -> `BATCH-01`–`05` + `OUT-01`/`OUT-03`
  - `TOOL-03` -> `PORT-04` (`REFINEMENT_LIMIT_REACHED`); `SE-45` -> `PRES-04`
  - `QC-54`/`QC-61` -> `VER-05`/`VER-06`; `QA-21`/`OPT-01..` -> `SUP-01`/`PRES-01..04`; `QA-02` -> `QCHK-2`; `QT-01`–`09` -> `QCHK-1`–`4`; `PIPE-01` -> `VER-01`–`06`
  - Binary `Critical` / `Minor` severities -> canonical 3-tier `RPT-06` (`Blocking`, `Major`, `Advisory`)
