# ICONOGRAPHY — Finding `F-03` Investigation & Exact Closure Criteria

**Finding Origin:** `PHASE_3E_INTEGRATED_VERIFICATION_REPORT.md` §15 (`Medium` — Verification Coverage Gap)  
**Target Artifact:** `tests/benchmark_harness.py` & Phase 3E execution environment  
**Current Disposition:** **`BLOCKED`** *(Explicitly excluded from offline remediation; requires external validation execution and/or Owner authorization)*

---

## 1. What `F-03` Actually Represents

During Phase 3D, `tests/benchmark_harness.py` was intentionally constructed as an **offline deterministic validator and dry-run planner**:
- It validates SHA-256 checksums and cleanroom `Option B2` provenance for all `34` golden fixtures (`tests/fixtures/manifest.json`).
- It validates schemas for all `12` benchmark files (`BM-01`–`BM-12`, `45` subcases) and `iconography.report.v1` envelopes (`validate_report_envelope()`).
- `--dry-run-plan` marks all `45` subcases `"not-run"` with `"integrated_campaign_started": false`.

Because the offline container has no live LLM endpoints/CLIs, no qualified SVG rasterizers, and no Windows/macOS hosts, an integrated `BM-01`–`BM-12` behavioral/visual campaign never ran through the harness — creating `F-03`.

> **Clarification on Legacy Text (`PHASE_3E_INTEGRATED_VERIFICATION_REPORT.md:226`):** The older report line mentioning `"29/45"` was a rough pre-reconciliation estimate of LLM/renderer-dependent subcases. Under the canonical reconciliation ([`benchmark-reconciliation.md`](./benchmark-reconciliation.md)), **`3`** deterministic security/ingestion subcases are `COMPLETED` (`BM-11a`, `BM-11b`, `BM-11e`), and **`42`** subcases remain unclosed end-to-end (`25` `COMPLETED_PARTIAL` + `17` `BLOCKED`).

---

## 2. Clean Boundary Decomposition (`45` Subcases Across Execution Layers)

| Verification Layer | Subcases Covered | Current Local Status | Why It Cannot Fully Close Locally |
| :--- | :--- | :--- | :--- |
| **1. Local Deterministic Script / Schema / Linux ACL Checks** | Full: `BM-11a,b,e` (`3`)<br>Partial: `BM-03a..c`, `BM-04c`, `BM-05a,c`, `BM-06a,b`, `BM-07a..d`, `BM-08b..d`, `BM-09b`, `BM-10a..c`, `BM-11c,d,f`, `BM-12c,e,f` (`25`) | **`COMPLETED`** *(local scope)* | Proves Layer B parser/sanitizer/staging/diff logic and JSON schemas deterministically on Linux `x86_64`, **not** live agent reasoning or pixel rendering. |
| **2. Live Model Behavioral Turns (`CORE`-only, `FS`/`EXEC`, `VISION`, `Meta-Consumer`)** | `BM-01a,b`, `BM-02a..d`, `BM-03a..c`, `BM-04a..d`, `BM-05a..c`, `BM-06a..c`, `BM-07a..d`, `BM-08a..e`, `BM-09a,b`, `BM-10a..c`, `BM-11c,f`, `BM-12a,b,d,e,f` | **`BLOCKED`** | Container lacks model API keys, `claude`/`codex`/`gemini`/`agy` CLIs, and SDK packages; self-simulation is forbidden. |
| **3. Qualified External SVG Renderers (`resvg`, `rsvg-convert`, `inkscape`, `chromium`)** | `BM-02a,b,d`, `BM-03a`, `BM-04c`, `BM-05a,b`, `BM-06a,c`, `BM-09a`, `BM-10a,b`, `BM-11f`, `BM-12b,c,f` | **`BLOCKED`** | Zero `SpecCompliant` renderers installed; ImageMagick `6.9.11-60` failed SVG decode (`rc=1`). |
| **4. Native Windows (`nt`) & macOS (`darwin`) Filesystems / Packagers** | `BM-08d`, `BM-11d` + `tools/build_dist.py` cross-OS parity + `4` skipped baseline tests + extended native OS suite | **`NOT_TESTED`** | Container runs Linux `x86_64` only; NTFS junctions, Windows reserved stems/ACLs, and macOS APFS `/var` behavior are untested live. |
| **5. Automated Harness Driver Gap (`tests/benchmark_harness.py`)** | All `45` `--dry-run-plan` entries (`integrated_campaign_started: false`) | **`BLOCKED`** *(Out of offline scope)* | Harness has no automated LLM-host or renderer subprocess drivers; locked against unapproved modification. |

---

## 3. Manual Validation Packages vs Harness Driver Requirement

1. **Can manual live-session runs close the `42` individual subcase requirements?**  
   **Yes.** Using [`live-model-validation/`](./live-model-validation/README.md), [`renderer-validation/`](./renderer-validation/README.md), [`native-os-validation/`](./native-os-validation/README.md), and [`platform-compatibility/`](./platform-compatibility/README.md), a maintainer can execute every subcase in standard vendor UI chats/CLIs, native Windows/macOS terminals, and external SVG renderers without needing API keys or modifying Layer A—recording full verbatim transcripts, `iconography.report.v1` outputs validated via `benchmark_harness.validate_report_envelope()`, `svg_audit.py` JSON outputs, SHA-256 checksums, and raster screenshots.
2. **Does manual execution alone resolve `F-03` as a harness finding?**  
   **Partially / conditional on Owner governance:**
   - **Option 1 (Manual Evidence + Owner Waiver — Local-First Compliant):** Maintain `tests/benchmark_harness.py` as an offline schema/fixture validator (`PORT-01` zero external runtime deps), execute the `42` subcases via the manual external validation packages, archive signed evidence folders under `external-validation/`, and have the **Owner explicitly waive** automated LLM-API harness orchestration for `v2.0.0`.
   - **Option 2 (Automated Driver Extension — Requires Owner Authorization):** Under explicit Owner approval (outside current read/freeze boundaries), extend `tests/benchmark_harness.py` (or add a companion runner) to ingest recorded transcripts/rendered PNGs or drive local CLIs + `resvg`/`chromium`, producing non-dry-run `iconography.harness_run.v1` pass logs across all `45` subcases.

---

## 4. Exact Closure Criteria for `F-03` & Remaining `42` Subcases

`F-03` and the `42` unclosed subcases cannot be marked `COMPLETED` / `PASSED` until **all** of the following hold:
1. **Live Model Package Executed:** All scenarios `LM-M1-A..F`, `LM-M2-A..C`, `LM-M3-A..C`, `LM-M4-A..D`, `LM-4P4`, `LM-M5-A..B`, `LM-SUP01`, `LM-SUP02-A..D`, `LM-CMP-01..02`, `LM-SUP04-A..C`, `LM-SE40..44`, `LM-AUTO03-A..C`, `LM-SEC-01..02`, `LM-REF`, `LM-T4-REF`, and `LM-JSON` executed on at least one approved host profile with verbatim transcripts + SHA-256 verified outputs and zero `validate_report_envelope()` errors.
2. **Renderer Package Executed:** At least one qualified `SpecCompliant` SVG renderer (recommended: `resvg` + `chromium` + `rsvg-convert`) renders all golden B2 + 18-feature gap fixtures cleanly, and all 5 focused protocols (`filter-margins`, `rtl-arabic`, `use-href`, `alpha`, `strict11-vs-modern`) pass visual & pixel-integrity checks (`BM-02` `pixel_ssim_cutoff` either ratified by Owner or evaluated visually cleanly with zero clipping/corruption).
3. **Native OS Package Executed:** Both Windows (`nt`) and macOS (`darwin`) pass `python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v` (zero OS-specific skips for that OS, zero failures) AND produce identical `dist/iconography.zip` (`e541e09ea2...`) & `dist/iconography-lite.md` (`0316696ad8...`) SHA-256 checksums.
4. **Governance Disposition Selected:** Owner either ratifies Option 1 (manual evidence ledger accepted for `F-03` closure) or authorizes Option 2 (harness ingestion/driver update), and updates subcase statuses from verified evidence records.
