# ICONOGRAPHY — Phase 3 External Validation Campaign & Preparation Hub

**Campaign Timestamp:** `2026-12-25` (`America/Los_Angeles`)  
**Frozen Spec (`SPECIFICATION.md` v2.0):** `2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359` (`158,636` B — unchanged)  
**Exclusions Enforced:** Zero `.git` initialization, zero commits/tags/GitHub Releases, zero Phase 4 work, zero fabricated external runs, zero edits to frozen `SPECIFICATION.md`, protected Phase 3A code/tests/README, Layer A docs, `tools/build_dist.py`, or the `34/34` `tests/fixtures/` golden corpus.

---

## 1. Workstream Outcomes (`2026-12-25`)

| Workstream | Local Readiness | External Execution Status | Authoritative Directory / Package |
| :--- | :---: | :---: | :--- |
| **Preflight & Local Regression** | **`COMPLETED`** | N/A *(local verified)* | [`environment-inventory.md`](./environment-inventory.md) |
| **Workstream 1 — Benchmark & `F-03` Reconciliation** | **`COMPLETED`** | **`BLOCKED`** *(`42` unclosed)* | [`benchmark-reconciliation.md`](./benchmark-reconciliation.md) · [`f03-closure-analysis.md`](./f03-closure-analysis.md) |
| **Workstream 2 — Live Model Validation Package** | **`COMPLETED`** | **`BLOCKED`** | [`live-model-validation/README.md`](./live-model-validation/README.md) · [`MODEL_TEST_CATALOGUE.md`](./live-model-validation/MODEL_TEST_CATALOGUE.md) |
| **Workstream 3 — Qualified SVG Renderer Package** | **`COMPLETED`** | **`BLOCKED`** *(`convert rc=1`)* | [`renderer-validation/README.md`](./renderer-validation/README.md) · [`FIXTURE_COVERAGE_MATRIX.md`](./renderer-validation/FIXTURE_COVERAGE_MATRIX.md) |
| **Workstream 4 — Native Windows & macOS Package** | **`COMPLETED`** | **`NOT_TESTED`** | [`native-os-validation/README.md`](./native-os-validation/README.md) · [`windows-native-guide.md`](./native-os-validation/windows-native-guide.md) · [`macos-native-guide.md`](./native-os-validation/macos-native-guide.md) |
| **Workstream 5 — Platform Compatibility & Install Guides** | **`COMPLETED`** | **`BLOCKED_ACCESS`** *(`0` tested)* | [`platform-compatibility/README.md`](./platform-compatibility/README.md) · [`PLATFORM_COMPATIBILITY_MATRIX.md`](./platform-compatibility/PLATFORM_COMPATIBILITY_MATRIX.md) |

---

## 2. File & Package Index

- [`campaign-manifest.json`](./campaign-manifest.json) — Machine-readable snapshot hashes, reconciled counts, environment inventory, and `EXT-01..EXT-05` external tasks.
- [`environment-inventory.md`](./environment-inventory.md) — Verified container hardware/OS/Python/font inventory and live probe logs (`convert rc=1`, `appuser`, ZIP extraction).
- [`benchmark-reconciliation.md`](./benchmark-reconciliation.md) — Authoritative 9-column reconciliation of all `45` subcases (`3` closed + `25` partial + `17` blocked = `45`; `42` unclosed).
- [`f03-closure-analysis.md`](./f03-closure-analysis.md) — `F-03` decomposition and exact closure criteria.
- [`live-model-validation/`](./live-model-validation/README.md) — Manual UI/CLI scenario catalogue (`36` scenarios), `se_40_44_sample.svg`, and evidence templates.
- [`renderer-validation/`](./renderer-validation/README.md) — `18`-dimension SVG matrix (`34` golden + `7` supplemental cleanroom SVGs), renderer qualification protocol, and `5` focused protocols.
- [`native-os-validation/`](./native-os-validation/README.md) — Skipped test inventory (`4` protected + `8` supplemental in `tests/test_native_os_validation.py`), gap analysis, and Windows/macOS native guides.
- [`platform-compatibility/`](./platform-compatibility/README.md) — D1 target vs Validation Infrastructure classification, `2026-12-25` doc re-verification, and `8` 10-section install & smoke guides.
- [`final-campaign-report.md`](./final-campaign-report.md) — Consolidated executive & handoff report (`EXT-01`..`EXT-05`).
