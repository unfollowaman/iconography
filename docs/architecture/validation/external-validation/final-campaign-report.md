# ICONOGRAPHY — Phase 3 External Validation Preparation & Campaign Handoff Report

**Campaign Timestamp:** `2026-12-25` (`America/Los_Angeles`)  
**Frozen Spec (`SPECIFICATION.md` v2.0):** `2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359` (`158,636` B — verified intact pre/post)  
**Overall Phase 3 Assessment:** **`Partially complete`**

---

## A. Executive Summary (`Workstreams 1–7`)

| Workstream | Local Readiness | External State | Controlling Artifact(s) |
| :--- | :---: | :---: | :--- |
| **Preflight & Local Engineering QA** | **`COMPLETED`** | N/A | `88` tests collected (`74` pass, `14` skips = `12` OS + `2` root-only-su, `0` fail); `--run-offline-checks` (`28` pass / `0` fail / `17` blocked); `34/34` fixtures intact; `dist/` deterministic parity verified |
| **1. Benchmark & `F-03` Reconciliation** | **`COMPLETED`** | **`BLOCKED`** *(`42` unclosed)* | [`benchmark-reconciliation.md`](./benchmark-reconciliation.md) · [`f03-closure-analysis.md`](./f03-closure-analysis.md) |
| **2. Live Model Validation Package** | **`COMPLETED`** | **`BLOCKED`** | [`live-model-validation/MODEL_TEST_CATALOGUE.md`](./live-model-validation/MODEL_TEST_CATALOGUE.md) |
| **3. Qualified SVG Renderer Package** | **`COMPLETED`** | **`BLOCKED`** *(`convert rc=1`)* | [`renderer-validation/RENDERER_TEST_PROTOCOL.md`](./renderer-validation/RENDERER_TEST_PROTOCOL.md) |
| **4. Native Windows & macOS Package** | **`COMPLETED`** | **`NOT_TESTED`** | [`native-os-validation/README.md`](./native-os-validation/README.md) · `tests/test_native_os_validation.py` |
| **5. Platform Compatibility & Install Guides** | **`COMPLETED`** | **`BLOCKED_ACCESS`** *(`0` tested)* | [`platform-compatibility/PLATFORM_COMPATIBILITY_MATRIX.md`](./platform-compatibility/PLATFORM_COMPATIBILITY_MATRIX.md) |
| **6–7. Local QA, Clean Dist & Consolidation** | **`COMPLETED`** | Gate 6 Pending | This report + [`../ICONOGRAPHY_OWNER_HANDOFF.md`](../ICONOGRAPHY_OWNER_HANDOFF.md) |

---

## B. Reconciled Benchmark & `F-03` Accounting

- **`45` Subcases Reconciled (`3 / 25 / 17`):**
  - `3` **`COMPLETED`** (`BM-11a`, `BM-11b`, `BM-11e`).
  - `25` **`COMPLETED_PARTIAL`** (offline Layer B / schema / Linux `appuser` ACL checks pass locally; behavioral/renderer/OS closure blocked).
  - `17` **`BLOCKED`** (schema/fixture-hash validated statically; execution blocked externally).
  - `42` = exact arithmetic complement (`25 + 17 = 45 - 3`) of subcases lacking full end-to-end closure (resolving prior `"28 PASSED*"`, `"45/45 not-run"`, and legacy `"29/45"` text in [`benchmark-reconciliation.md`](./benchmark-reconciliation.md)).
- **`BM-01b` Copy Drift Resolved:** Updated `PHASE_3E_SUBCASE_EXECUTION_MATRIX.md` line 21 to match `tests/cases/BM-01.json` (*"Explicit inline CSS `currentColor` icon under `CORE`-only session"*).
- **`F-03` Closure Path:** Documented in [`f03-closure-analysis.md`](./f03-closure-analysis.md) — manual execution using Workstreams 2–5 closes all `42` individual requirements, while `F-03` specifically requires either Owner ratification of manual Phase 3E evidence or Owner-authorized harness runner integration.

---

## C. External Environment Tasks Required (`EXT-01` – `EXT-05`)

| Task ID | What Is Needed | Why AI Studio Cannot Execute | Required Environment | Exact Procedure | Expected Evidence Artifacts | Acceptance Criteria | Blocks Phase 3? | Blocks Limited Release? | Blocks Broad Compatibility? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| **`EXT-01`** | Live model execution (`LM-M1-A..F`, `M2-A..C`, `M3-A..C`, `M4-A..D`, `4P4`, `M5-A..B`, `SUP01..04`, `SE40..44`, `AUTO03-A..C`, `SEC01..02`, `REF`, `T4-REF`, `JSON`) | Zero API keys, zero CLIs (`claude`/`codex`/`gemini`/`agy`), zero SDKs in container | Standard vendor chat UIs or CLIs across `CORE`-only, `FS/EXEC`, `VISION`, `Meta-Consumer` | Run scenarios per [`MODEL_TEST_CATALOGUE.md`](./live-model-validation/MODEL_TEST_CATALOGUE.md); validate outputs via `svg_audit.py` & `validate_report_envelope()` | Filled `environment-record.json`, verbatim `transcript.md`, `artifact-hash.json`, `test-result.md` | All scenarios pass routing, zero fabricated claims, `SE-40..44` preserved, `AUTO-03` gates honored, `report.v1` `ERRORS: []` | **Yes** | No *(if disclosed as static/Layer B beta)* | **Yes** |
| **`EXT-02`** | Qualified external SVG rasterization & 5 focused protocols (`filter-margins`, `rtl-arabic`, `use-href`, `alpha`, `strict11-vs-modern`) | `resvg`/`rsvg-convert`/`inkscape`/`chromium`/`cairosvg` absent; `/usr/bin/convert` `rc=1` disqualified | Host with `resvg`, `rsvg-convert`, `inkscape`, and/or offline headless `chromium` | Render golden `34` + supplemental `7` gap SVGs per [`RENDERER_TEST_PROTOCOL.md`](./renderer-validation/RENDERER_TEST_PROTOCOL.md) & `protocols/01..05` | Versioned renderer log, transparent/light/dark PNG outputs, Arabic font check, `EXEC-03` verdict table | Zero clipped `3σ` blurs, joined RTL Arabic glyphs, working `<use>` harness, transparent alpha holes (`BM-02` `pixel_ssim_cutoff` left observational unless ratified) | **Yes** | No *(if `RENDER` untested disclosed)* | **Yes** |
| **`EXT-03`** | Native Windows (`nt`) test suite, NTFS security & bundle SHA parity | Container kernel is Linux `x86_64` | Windows 10/11 local NTFS volume with `Python >= 3.10.3` | Follow [`windows-native-guide.md`](./native-os-validation/windows-native-guide.md): run `unittest discover`, `TestNativeWindowsValidation`, `mklink /J` CLI probe, `tools/build_dist.py` | `win_env_record.json`, `unittest_windows_full.txt`, `windows_build_hashes.txt`, `windows_cli_security_probes.txt` | `0` failures, all `6` Windows tests pass (`0` Win skips), exact `iconography.zip` (`e541e09ea2...`) & `iconography-lite.md` (`0316696ad8...`) SHA match | **Yes** | No *(if Win `NOT_TESTED` disclosed)* | **Yes** |
| **`EXT-04`** | Native macOS (`darwin`) test suite, APFS `/var` symlink & bundle SHA parity | Container kernel is Linux `x86_64` | macOS 13+ local APFS volume (non-root user) with `Python >= 3.10.3` | Follow [`macos-native-guide.md`](./native-os-validation/macos-native-guide.md): run `unittest discover`, `TestNativeMacOSValidation`, `/tmp` symlink/preview probes, `tools/build_dist.py` | `mac_env_record.json`, `mac_unittest_full.txt`, `mac_build_hashes.txt`, `mac_cli_security_probes.txt` | `0` failures, all `6` macOS tests pass (`0` Mac skips), `/var -> /private/var` `CLEAN`, exact bundle SHA match | **Yes** | No *(if Mac `NOT_TESTED` disclosed)* | **Yes** |
| **`EXT-05`** | Live platform installs/smoke tests + Owner Gate 6 decisions (`F-03` disposition, mobile scope, threshold ratification, GitHub Release UI) | Zero live vendor accounts/CLIs & `.git`/GitHub remote absent | Target accounts (`Claude Code`, `Codex`, `Claude.ai`, `Antigravity`, optional `Claude API`/`Gemini`) + Owner GitHub UI | Execute [`guides/*.md`](./platform-compatibility/guides/); promote verified rows only; Owner completes Gate 6 & UI release | Discovery captures, smoke transcripts, updated `PLATFORMS.md`, signed release notes + live release SHA verify | Target platforms achieve `TESTED_COMPATIBLE`; `workflows/`+`operations/` zip/folder acceptance resolved; Owner approves release tag | **Yes** | **Yes** *(Owner Gate 6 required)* | **Yes** |

---

## D. Integrity Verification Note (`Completed Post-Edit`)

All `7` new supplemental renderer SVGs and `1` supplemental live-model fixture live strictly inside `external-validation/` (preserving `tests/fixtures/` `34/34` SHA-256 locks intact). Automated local QA re-verified `88/88` unit tests (`74` pass, `14` skipped, `0` fail — preserving `69` protected/integration + `8` OS-gated + `11` deep engineering & native `appuser` `EACCES` tests in `tests/test_engineering_depth_and_eacces.py`), `SPECIFICATION.md` (`2d619ac6...`), protected `svg_stage.py` (`b26d38d6...`), updated `svg_audit.py` (`98f96ebe...`) / `svg_preview_sanitize.py` (`d1c5238c...`) / `iconography/scripts/README.md` (`fdcd6cdb...`), AST stdlib/offline checks, `dist/` byte-identical build parity, Markdown link closure, and clean zero-cache workspace hygiene.
