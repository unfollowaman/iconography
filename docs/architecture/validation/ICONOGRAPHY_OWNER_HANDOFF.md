# ICONOGRAPHY — Owner Handoff & Gate 6 Action Register

> **Status:** **`ENGINEERING COMPLETE — EXTERNAL VALIDATION / OWNER ACTION PENDING`**  
> **Scope:** Strictly items that genuinely require **Owner decisions, protected-file authorization, external platform/OS/renderer access, or GitHub publication approval (`Gate 6` → `Gate 7`)**. All engineering, security verification, offline benchmark checks, and reproducible Release Candidate builds executable inside this environment are complete.

---

## 1. Decisions Requiring Explicit Owner Input (`Gate 6`)

### 1.1 Approve `v2.0.0` Release Candidate & Publication Posture
- **Context:** Proposed version `v2.0.0` builds cleanly (`dist/iconography.zip` `130,433` B / `cefe75fb61...`, `dist/iconography-lite.md` `109,182` B / `0316696ad8...`) and passes all `65/65` offline runnable unittests, Layer A checks, clean-install tests, and offline `BM-03..12` checks (`3` full + `25` partial offline + `17` blocked/static = `45` subcases).
- **Decision Required:** Confirm whether to:
  - **Option A (Full Release Gate):** Complete the targeted external checks in Section 2 first, promote verified platform rows in `PLATFORMS.md` from `Not Tested` -> `Tested`, and then publish **`v2.0.0`**; or
  - **Option B (Pre-Release / Beta Tag):** Publish **`v2.0.0-rc.1`** now via GitHub Releases UI explicitly disclosing untested external targets (`Windows`, `macOS`, live renderers, live LLM hosts, vendor uploads).

### 1.2 Completed Owner Authorization — `iconography/scripts/README.md` (`L54` & `L211`)
- **Status:** **`COMPLETED`** — Owner authorization was granted and applied exclusively to Line 54 (`INCONCLUSIVE` -> `COMPLETED_PARTIAL`) and Line 211 (`59` -> `69` tests: `65` passed, `4` skipped, `0` failed), yielding `19,043` B / `SHA-256: ebe853f7c2f5f0aacd370c3c2e104325d8fde92c8dfa3131a88fbf82570f2d12`, and `dist/` bundles were rebuilt cleanly. No further action required.

### 1.3 Optional Benchmark Calibration Decisions (`BM-11f` & Secondary Cutoffs)
- **Context:**
  - `BM-11f` (`tests/fixtures/sprites/bm11_sprite_user_valid.svg`) uses SVG 2 bare `href` (`--baseline modern` documented under `F-02`).
  - `tests/cases/BM-01.json`, `BM-02.json`, and `BM-06.json` keep secondary thresholds (`latency_ms`, `token_overhead`, `pixel_ssim_cutoff`, `optimize_level1_min_byte_reduction_pct`) as `NOT_YET_RATIFIED`.
- **Decision Required:** Confirm keeping bare-`href` + `--baseline modern` on `BM-11f` (or request an added `strict11` `xlink:href` variant) and either supply numeric secondary cutoffs or retain `NOT_YET_RATIFIED` for `v2.0.0`.

### 1.4 Confirm Platform Target Priorities (`D1` Scope & `2026-12-25` Campaign Evidence)
- **Context:** [`PLATFORMS.md`](../../../PLATFORMS.md) §2.1 classifies candidate surfaces after the `2026-12-25` External Validation Campaign ([`external-validation/final-campaign-report.md`](./external-validation/final-campaign-report.md)): `Workstreams A/B/D` are `BLOCKED` and `Workstream C` (`Windows`/`macOS`) is `NOT_TESTED` in the offline Linux container. `Claude Mobile App` and `Google Gemini Mobile App` have undocumented/sync-only upload routes (`REQUIRES_OWNER_DECISION`).
- **Decision Required:** Confirm whether mobile surfaces remain `NOT_IN_SCOPE` / sync-only for `v2.0.0`, and supply external credentials/hosts for the remaining targeted surfaces before claiming `TESTED_COMPATIBLE`.

---

## 2. Targeted External Environment Verification *(Blocked in Container — `EXT-01`..`EXT-05`)*

Complete self-contained preparation packages (`Workstreams 1–5`) are now organized under [`external-validation/`](./external-validation/README.md) with full task specs (`ID`, `what is needed`, `why AI Studio cannot run it`, `environment`, `exact procedure`, `expected evidence`, `acceptance criteria`, `blocking scope`) in [`external-validation/final-campaign-report.md`](./external-validation/final-campaign-report.md) §C:

| External Task | Primary Execution Package | Key Verification Objective | Blocks Phase 3? | Blocks Limited Release? | Blocks Broad Compatibility? |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **`EXT-01`** *(Live Models)* | [`external-validation/live-model-validation/`](./external-validation/live-model-validation/README.md) (`36` manual UI/CLI scenarios + templates) | Verify `Modes 1–5`, `SUP-01..04`, `SE-40..44`, `AUTO-03`, `4+4` slicing, `REFINEMENT_LIMIT_REACHED`, Tier 4 refusals, `iconography.report.v1` | **Yes** | No | **Yes** |
| **`EXT-02`** *(SVG Renderers)* | [`external-validation/renderer-validation/`](./external-validation/renderer-validation/README.md) (`34` golden + `7` gap SVGs + `5` protocols) | Qualify `resvg`/`rsvg-convert`/`inkscape`/`chromium` across `18` SVG dimensions (`3σ` filters, RTL Arabic, `<use>`, alpha, `Strict 1.1` vs `Modern`) | **Yes** | No | **Yes** |
| **`EXT-03`** *(Native Windows)* | [`external-validation/native-os-validation/windows-native-guide.md`](./external-validation/native-os-validation/windows-native-guide.md) | Execute `6` Windows OS-gated tests (`2` baseline + `4` in `tests/test_native_os_validation.py`), `mklink /J` & `COM1 .svg` probes, ZIP parity | **Yes** | No | **Yes** |
| **`EXT-04`** *(Native macOS)* | [`external-validation/native-os-validation/macos-native-guide.md`](./external-validation/native-os-validation/macos-native-guide.md) | Execute `6` macOS OS-gated tests (`2` baseline + `4` in `tests/test_native_os_validation.py`), `/var -> /private/var` APFS, non-root `0o555` rollback, ZIP parity | **Yes** | No | **Yes** |
| **`EXT-05`** *(Live Platforms + Gate 6)* | [`external-validation/platform-compatibility/`](./external-validation/platform-compatibility/README.md) (`8` install/smoke guides) + [`benchmark-reconciliation.md`](./external-validation/benchmark-reconciliation.md) | Confirm live installs/recognition (`workflows/` & `operations/` uploads), promote `PLATFORMS.md` only from real evidence, ratify `F-03` & Gate 6 | **Yes** | **Yes** *(Gate 6)* | **Yes** |

---

## 3. GitHub Repository Sync & Publication Workflow (`Gate 7`, UI-Based)

Because `.git/` and remote GitHub credentials are unavailable in this container (and `.gitignore` intentionally excludes generated `dist/` bundles from tracked source), handle repository sync and Release publication via your GitHub web/app workflow **after Gate 6 sign-off**:

1. **Sync Source Changes to `main`:**
   - Ensure tracked source includes all current repository files while keeping `dist/` ignored per `.gitignore` and keeping `SPECIFICATION.md` (`2d619ac6...`) and the 4 remaining untouched Phase 3A files unchanged (`iconography/scripts/README.md` holds only the owner-approved L54 & L211 update, `ebe853f7...`).
   - Verify no `__pycache__/`, `*.pyc`, `.DS_Store`, or temporary artifacts enter tracked history.
2. **Create Release via GitHub Releases Web UI:**
   - Navigate to `https://github.com/unfollowaman/iconography/releases/new`.
   - Select or create tag **`v2.0.0`** targeting `main` (or `v2.0.0-rc.1` if choosing Option B pre-release).
   - Paste the release notes from [`ICONOGRAPHY_RELEASE_MANIFEST.md`](./ICONOGRAPHY_RELEASE_MANIFEST.md) §6 (updating the limitation/platform section if external checks were completed).
   - Attach the **4 verified release assets** from `dist/`:
     1. `iconography.zip` (`130,433` B, SHA-256 `cefe75fb61b7d66ee2a426c95deddf9c7d663e80bb1fc8c82a025ccda9bac5d4`)
     2. `iconography-lite.md` (`109,182` B, SHA-256 `0316696ad839bd3d497fcdde19b5d3542fb8343cbc17545aa4aaa2b133659275`)
     3. `CHECKSUMS.sha256` (`168` B, SHA-256 `91de47c1ce52f9453490d1d01646176a48fe7db77473418b181bb7368b1fb092`)
     4. `BUILD_MANIFEST.json` (`2,597` B, SHA-256 `1f8a787fdf2478f23c72fd5fadd8b998d0ca362cd12932d9ada9375272b5204c`)
3. **Post-Publication Gate 7 Check:**
   - Download the published `iconography.zip` and `iconography-lite.md` from the live GitHub Release page, confirm their SHA-256 checksums match `CHECKSUMS.sha256`, and verify extraction installs cleanly without cloning the repository.
