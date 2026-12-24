# Golden Benchmark Suite Documentation (`BM-01` through `BM-12`)

This directory stores the declarative test case definitions (`BM-01.json`–`BM-12.json`) for the **ICONOGRAPHY Phase 3D** benchmark suite (`SPECIFICATION.md` §17.2, `QA_VERIFICATION_ARCHITECTURE.md` §9.2).

> [!IMPORTANT]
> **Construction vs. Execution Boundary:**
> - **Current Status:** Suite files, cleanroom fixtures (`Option B2`), and offline harness (`tests/benchmark_harness.py`) are **`IMPLEMENTED`**.
> - **Integrated Execution:** Integrated execution of `BM-01` through `BM-12` is **`NOT_RUN` / `DEFERRED`** to the separate Phase 3E integrated testing assignment. **Zero benchmarks hold `PASSED` status.**
> - **Threshold Policy:** Numeric tolerances from `SPECIFICATION.md` (`TOL-01..08`, `VIS-03`, `ENG-11/13`, `TQ-03`) are locked; secondary telemetry or subjective scoring cutoffs lacking specification approval remain explicitly marked **`NOT_YET_RATIFIED`**.

---

## 1. Benchmark Coverage Matrix (`BM-01`–`BM-12`)

| ID & Title | Requirements | Fixtures Mapped | Harness Component | Phase 3E Execution Scope | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`BM-01`** Text-Only Creation (`1A`, `CORE`-Only) | `MODE-01`, `EXEC-01`, `PORT-01`, `AUTO-02`, `RPT-01..05` | *(Text-only, zero input files)* | `benchmark_harness.py` + Host `dist/iconography-lite.md` | Live `CORE`-only agent turn + Layer B post-hoc SVG audit | `IMPLEMENTED` / `NOT_RUN` (`DEFERRED`) |
| **`BM-02`** Visual Reference (`1B`) Sketch & Screenshot | `MODE-01`, `VA-01..06`, `INP-03`, `SAFE-06`, `TOL-01..08`, `VER-01/04` | `clean/bm02_{clean_badge,rough_sketch,coarse_multi_crop}_ref.png` | `benchmark_harness.py` + External Renderer + `VISION=ClosedLoop` | `1B-Exact` vectorization, anti-framing, `INP-03` pause, visual match | `IMPLEMENTED` / `NOT_RUN` (`DEFERRED`) |
| **`BM-03`** Brownfield Library Extension (`SUP-04`, `OUT-04`) | `SUP-04`, `OUT-04`, `DL-07/15`, `SAFE-07`, `QUAL-03` | `clean/bm03_exemplar_{alert,home,search}.svg`, `bm03_mixed_stroke.svg`, `bm03_tokens.json` | `benchmark_harness.py` + `svg_audit.py` + Host | Uniform exemplar extract, disjoint Tier 3 pause, static vs `var()` token mapping | `IMPLEMENTED` / `NOT_RUN` (`DEFERRED`) |
| **`BM-04`** Contract-Preserving Modify (`Mode 2`) | `MODE-02`, `PRES-02/03`, `SE-40..44`, `VER-06`, `RPT-04` | `clean/bm04_coupled_card.svg` | `benchmark_harness.py` + `svg_audit.py diff` + `svg_stage.py` | Surgical CSS/ARIA/comment preservation + `viewBox` overflow gate | `IMPLEMENTED` / `NOT_RUN` (`DEFERRED`) |
| **`BM-05`** Standalone Variations (`Mode 3`) | `MODE-03`, `ENG-13/15`, `OUT-02`, `PRES-02`, `VER-05` | `clean/bm05_{canonical_shield,defective_canonical}.svg` | `benchmark_harness.py` + `svg_audit.py batch-check` | Canonical SHA-256 lock, light/dark standalone, Profile 2 wordmark, defect gate | `IMPLEMENTED` / `NOT_RUN` (`DEFERRED`) |
| **`BM-06`** Defect-Only `Mode 5` vs. `Optimize` | `MODE-05`, `SUP-01`, `PRES-01/02`, `ENG-05/07/09/11`, `VER-06` | `clean/bm06_{broken_multi_defect,valid_bloated_legacy}.svg` | `benchmark_harness.py` + `svg_audit.py` + Renderer | 4-defect surgical repair, `NO_DEFECTS_FOUND` bloat invariance, Level 1 vs 2 Optimize | `IMPLEMENTED` / `NOT_RUN` (`DEFERRED`) |
| **`BM-07`** Read-Only `Inspect & Audit` (`SUP-02`) | `SUP-02`, `SAFE-03`, `PRES-01/04`, `RPT-02/05/06` | `clean/bm07_clean_pres04.svg`, `bm06_*.svg`, `adversarial/bm11_active_xss_cdata.svg` | `benchmark_harness.py` + `svg_audit.py batch-check` | Strictly 4 verdict taxonomy + zero disk mutations + `CORE`-only fallback | `IMPLEMENTED` / `NOT_RUN` (`DEFERRED`) |
| **`BM-08`** `Mode 4` Batch & Pre-Commit Isolation (`ERR-03`) | `MODE-04`, `BATCH-01..05`, `ERR-03`, `OUT-01/03`, `VER-05` | `clean/bm04_coupled_card.svg` + generated isolated temp copies | `benchmark_harness.py` + `svg_stage.py commit` | Pilot pause, `atomic-all` 0 writes, `commit-valid-with-ledger`, rollback, `4+4` slice | `IMPLEMENTED` / `NOT_RUN` (`DEFERRED`) |
| **`BM-09`** Compound Cross-Axis Routing (`SUP-03`) | `SUP-03`, `OD-01`, `PRES-01`, `SUP-02`, `MODE-01/03/05` | `clean/bm02_clean_badge_ref.png`, `bm09_compound_{clean,hazard}.svg` | `benchmark_harness.py` + `iconography.report.v1` validator | Ordered composition (`Mode 1+3`), partial Phase 1 audit when Phase 2 blocked | `IMPLEMENTED` / `NOT_RUN` (`DEFERRED`) |
| **`BM-10`** `Profiles 2-3` & `AUTO-03` Unrendered Gate | `OUT-02`, `AUTO-03`, `VIS-01`, `ENG-11/13/14` | `clean/bm10_profile2_filtered.svg`, `bm10_profile3_schematic_rtl.svg`, `bm05_canonical_shield.svg` | `benchmark_harness.py` + `svg_audit.py` + RTL Font Renderer | `VIS-01` Plan, `AUTO-03` pause vs exemption, `3σ` filter pad, `>=20%/25%` RTL `<text>` | `IMPLEMENTED` / `NOT_RUN` (`DEFERRED`) |
| **`BM-11`** Security, Ingestion & Sprite Adversarial Suite | `INP-01`, `SAFE-01..07`, `PRES-01`, `OD-07` | `adversarial/*` (`9` files) + `sprites/*` (`5` files) | `benchmark_harness.py` + `svg_audit.py` + `svg_preview_sanitize.py` | XXE/DTD block, cycle/DAG bomb block, XSS sanitize isolation, traversal, UTF-16LE/TSX/PNG, `OD-07` | `IMPLEMENTED` / `NOT_RUN` (`DEFERRED`) |
| **`BM-12`** Asymmetric Profiles, Meta-Consumer & Degradation | `PORT-01..04`, `EXEC-03`, `AUTO-01/04`, `ERR-02`, `RPT-01..05`, `VER-03` | `clean/bm12_{symbol_sheet,profile2_fontless}.svg`, `bm10_profile2_filtered.svg`, `adversarial/{bm11_active_xss_cdata.svg,bm11_tsx_host.tsx}` | `benchmark_harness.py` + Schema Validator + Degraded Runners | `EXEC=None` caps, headless `report.v1`, `<symbol>` harness, `PORT-04` budget, `RENDER=Limited`/fontless | `IMPLEMENTED` / `NOT_RUN` (`DEFERRED`) |

---

## 2. Per-Benchmark Details & Measurement Protocol

All twelve cases share strict execution isolation via `tests/benchmark_harness.py`:
- **Procedure:** Before any Phase 3E case runs, the harness validates `tests/fixtures/manifest.json` SHA-256 digests, copies input fixtures into an ephemeral temporary directory (`tempfile.TemporaryDirectory`), records pre-run hashes and Python/OS environment versions, executes only the designated workflow/script checks without network access, validates any structured envelope against `iconography.report.v1`, verifies that `tests/fixtures/` suffered zero mutations, and deletes isolated scratch artifacts.
- **Measurement Methods:**
  - *Deterministic metrics:* Layer B `svg_audit.py` / `svg_preview_sanitize.py` / `svg_stage.py` JSON outputs & exit codes (`0/2/3/4/5/64`), byte/SHA-256 invariance, allowed/forbidden claim regex validation, and `iconography.report.v1` JSON schema checks.
  - *Deferred external/visual metrics (Phase 3E):* External SVG rendering (`resvg`, `rsvg-convert`, Chromium), native OS path checks (Windows NTFS junctions, macOS `/var`), cross-host install smoke tests, and ClosedLoop visual comparisons (`BM-02`, `BM-03`, `BM-05`, `BM-06`, `BM-10`, `BM-12`).
- **Approved vs. Unratified Thresholds:** Each `BM-XX.json` separates specification-ratified pass conditions (`approved_thresholds`) from unratified engineering thresholds (`unratified_thresholds`, marked `"NOT_YET_RATIFIED"`). Phase 3E reports raw numbers alongside ratified invariants without fabricating missing cutoffs.
