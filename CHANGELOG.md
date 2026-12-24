# Changelog

All notable architecture, specification, implementation, and packaging changes for **ICONOGRAPHY** are documented here.

> [!NOTE]
> Versioning follows **Semantic Versioning (`SemVer 2.0.0`)**. Entries below record completed authoring and suite-construction work only; **no stable production release or GitHub Release has been published**, and **integrated Phase 3E testing across `BM-01`–`BM-12` and live target platforms remains `NOT_RUN`**.

---

## [Unreleased] — `2.0.0-dev` (Phase 3B + 3C + 3D Unified Implementation)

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
- Built stdlib-only offline benchmark runner and schema validator `tests/benchmark_harness.py` (`iconography.report.v1` envelope check, fixture integrity check, isolated temp execution dirs, dry-run planning). Integrated execution remains **`NOT_RUN` / `DEFERRED`** to Phase 3E.

---

## Pre-Release Foundation Milestones (Prior Phases)

### Phase 3A — Layer B Tooling & Unit Tests (Owner-Accepted Baseline)
- Implemented Python `>= 3.10.3` stdlib-only scripts in `iconography/scripts/` (`README.md`, `svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py`) and verified `186/186` unit tests in `tests/test_*.py`. *(Untouched in Phase 3B–3D.)*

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
