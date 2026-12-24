# ICONOGRAPHY — Owner Handoff & Gate 6 Action Register

> **Status:** **`ENGINEERING COMPLETE — EXTERNAL VALIDATION / OWNER ACTION PENDING`**  
> **Scope:** Strictly items that genuinely require **Owner decisions, protected-file authorization, external platform/OS/renderer access, or GitHub publication approval (`Gate 6` → `Gate 7`)**. All engineering, security verification, offline benchmark checks, and reproducible Release Candidate builds executable inside this environment are complete.

---

## 1. Decisions Requiring Explicit Owner Input (`Gate 6`)

### 1.1 Approve `v2.0.0` Release Candidate & Publication Posture
- **Context:** Proposed version `v2.0.0` builds cleanly (`dist/iconography.zip` `130,434` B / `45edbedccc...`, `dist/iconography-lite.md` `109,182` B / `0316696ad8...`) and passes all `65/65` offline runnable unittests, Layer A checks, clean-install tests, and deterministic `BM-03..12` checks.
- **Decision Required:** Confirm whether to:
  - **Option A (Full Release Gate):** Complete the targeted external checks in Section 2 first, promote verified platform rows in `PLATFORMS.md` from `Not Tested` -> `Tested`, and then publish **`v2.0.0`**; or
  - **Option B (Pre-Release / Beta Tag):** Publish **`v2.0.0-rc.1`** now via GitHub Releases UI explicitly disclosing untested external targets (`Windows`, `macOS`, live renderers, live LLM hosts, vendor uploads).

### 1.2 Protected File Authorization — Minor Text Update in `iconography/scripts/README.md`
- **Context:** [`iconography/scripts/README.md`](../../../iconography/scripts/README.md) is a protected Phase 3A baseline file (`SHA-256: d07f55ddb321fa41ed25b7b98e476c1fd89913437f8d193fed780431f8f34ffb`, preserved untouched per baseline lock). Two non-functional documentation lines lag the current skill state:
  1. **Line 54:** Lists `"INCONCLUSIVE"` instead of `"COMPLETED_PARTIAL"` in the `outcome_state` enumeration example.
  2. **Line 211:** States the Phase 3A total (`59` tests: `55` passed, `4` skipped) rather than the current suite total (`69` tests: `65` passed, `4` skipped, including `test_interconnectivity_and_packaging.py`).
- **Decision Required:** Explicitly authorize updating Lines 54 and 211 of `iconography/scripts/README.md` (and rebuilding `dist/iconography.zip` checksums afterward), **or** keep the Phase 3A file byte-identical for `v2.0.0`.

### 1.3 Optional Benchmark Calibration Decisions (`BM-11f` & Secondary Cutoffs)
- **Context:**
  - `BM-11f` (`tests/fixtures/sprites/bm11_sprite_user_valid.svg`) uses SVG 2 bare `href` (`--baseline modern` documented under `F-02`).
  - `tests/cases/BM-01.json`, `BM-02.json`, and `BM-06.json` keep secondary thresholds (`latency_ms`, `token_overhead`, `pixel_ssim_cutoff`, `optimize_level1_min_byte_reduction_pct`) as `NOT_YET_RATIFIED`.
- **Decision Required:** Confirm keeping bare-`href` + `--baseline modern` on `BM-11f` (or request an added `strict11` `xlink:href` variant) and either supply numeric secondary cutoffs or retain `NOT_YET_RATIFIED` for `v2.0.0`.

---

## 2. Targeted External Environment Verification *(Blocked in Container)*

Each item below could not execute in the sandbox (`Linux x86_64` container without Windows/macOS kernels, SVG rasterizers, live LLM endpoints, vendor UI accounts, or `.git`/GitHub access). Execute only the rows corresponding to environments you intend to support at release:

### 2.1 Native Windows (`nt`) Validation *(Unblocks `2` Skipped Tests + Cross-OS SHA Parity)*
- **Prerequisites:** Windows 10/11 host with `Python >= 3.10.3` and extracted repository source.
- **Verification Steps:**
  1. Run the existing Windows test suite (`python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v`) to verify `test_native_windows_junction_and_reserved_name` and `test_native_windows_stage_reserved_and_junction_blocked` pass (target: `67/69` or `69/69` depending on platform, `0` failures).
  2. Rebuild bundles via `tools/build_dist.py` and confirm `dist/iconography.zip` SHA-256 equals `45edbedccc36f25b3ccb6adbcc02646c0c596669cac1b48dfab6b8bc79c42039` and `dist/iconography-lite.md` SHA-256 equals `0316696ad839bd3d497fcdde19b5d3542fb8343cbc17545aa4aaa2b133659275`.

### 2.2 Native macOS (`darwin`) Validation *(Unblocks `2` Skipped Tests + APFS `/var` Parity)*
- **Prerequisites:** macOS host (`APFS`) with `Python >= 3.10.3`.
- **Verification Steps:**
  1. Run the existing test suite (`python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v`) so `test_native_macos_var_symlink_canonicalization` and `test_native_macos_stage_canonicalization_and_cleanup` execute and pass.
  2. Confirm `tools/build_dist.py` emits identical SHA-256 checksums (`45edbedccc...` and `0316696ad8...`).

### 2.3 Qualified External SVG Renderer Validation *(Unblocks `BM-02`, `BM-03`, `BM-05`, `BM-06`, `BM-10`, `BM-12c/f` Visual Checks)*
- **Prerequisites:** Host with at least one `SpecCompliant` renderer (`resvg`, `rsvg-convert`, `inkscape`, or headless `chromium`). *(Note: ImageMagick `6.9.11-60` in this container lacked `rsvg-convert` and failed `rc=1`.)*
- **Verification Steps:**
  1. Render representative fixtures (`tests/fixtures/clean/bm05_canonical_shield.svg`, `tests/fixtures/clean/bm06_valid_bloated_legacy.svg`, `tests/fixtures/sprites/bm12_symbol_sheet.svg`) and a sanitized preview emitted by `svg_preview_sanitize.py` to PNG.
  2. Visually inspect rendered output (zero clipped filters, zero broken text boxes, preserved geometry before/after optimization).
  3. Record renderer name, exact version, and observed result in [`PHASE_3E_SUBCASE_EXECUTION_MATRIX.md`](./PHASE_3E_SUBCASE_EXECUTION_MATRIX.md).

### 2.4 Live Vendor Platform Uploads & Interactive Skill Turns *(Unblocks `PLATFORMS.md` `Not Tested` Rows & Live `BM-01..10`, `BM-12`)*
- **Prerequisites:** Active user accounts/apps for the target surfaces in [`PLATFORMS.md`](../../../PLATFORMS.md).
- **Platform-Specific Checks (Focus on `RSK-02` Custom Subdirectory Acceptance):**
  1. **Claude.ai (Web / Desktop):** Open *Settings > Capabilities* (enable Code Execution) -> *Customize > Skills > `+` > Create skill > Upload a skill*, upload **`dist/iconography.zip`**, and confirm acceptance of depth-1 `workflows/` and `operations/` directories inside the archive. Test one creation (`Mode 1`) and one read-only audit (`SUP-02`) prompt.
  2. **Google Gemini Apps (Skills):** Extract `dist/iconography.zip`, open *Customize > Skills > Upload*, upload the extracted **`iconography/`** folder (`SKILL.md` at uploaded root), confirm `workflows/` and `operations/` acceptance, and verify zero cache/network rejections.
  3. **Google Gemini Apps (Legacy / Workspace Gems):** Upload **`dist/iconography-lite.md`** as single Knowledge file (`1` file `<< 10`-file limit) and verify `SUP-02` honest `SECURITY_UNVERIFIED_NO_PARSER` reporting (`EXEC=None`).
  4. **Claude Code / OpenAI Codex / Google Antigravity:** Copy `iconography/` into the host skills folder listed in `PLATFORMS.md` §2, invoke a skill-triggering SVG prompt (covering `BM-01`–`BM-10` and `Meta-Consumer` `BM-12`), and record pass/fail outcomes.
  5. Promote **only** genuinely verified platforms from `Not Tested` to `Tested` inside `PLATFORMS.md`.

---

## 3. GitHub Repository Sync & Publication Workflow (`Gate 7`, UI-Based)

Because `.git/` and remote GitHub credentials are unavailable in this container (and `.gitignore` intentionally excludes generated `dist/` bundles from tracked source), handle repository sync and Release publication via your GitHub web/app workflow **after Gate 6 sign-off**:

1. **Sync Source Changes to `main`:**
   - Ensure tracked source includes all current repository files while keeping `dist/` ignored per `.gitignore` and keeping `SPECIFICATION.md` (`2d619ac6...`) and the 5 untouched Phase 3A files unchanged.
   - Verify no `__pycache__/`, `*.pyc`, `.DS_Store`, or temporary artifacts enter tracked history.
2. **Create Release via GitHub Releases Web UI:**
   - Navigate to `https://github.com/unfollowaman/iconography/releases/new`.
   - Select or create tag **`v2.0.0`** targeting `main` (or `v2.0.0-rc.1` if choosing Option B pre-release).
   - Paste the release notes from [`ICONOGRAPHY_RELEASE_MANIFEST.md`](./ICONOGRAPHY_RELEASE_MANIFEST.md) §6 (updating the limitation/platform section if external checks were completed).
   - Attach the **4 verified release assets** from `dist/`:
     1. `iconography.zip` (`130,434` B, SHA-256 `45edbedccc36f25b3ccb6adbcc02646c0c596669cac1b48dfab6b8bc79c42039`)
     2. `iconography-lite.md` (`109,182` B, SHA-256 `0316696ad839bd3d497fcdde19b5d3542fb8343cbc17545aa4aaa2b133659275`)
     3. `CHECKSUMS.sha256` (`168` B, SHA-256 `767c2887cefe6e945a90d8c48a9a684a7ac8c33fffe4213ca1e29c881ad25814`)
     4. `BUILD_MANIFEST.json` (`2,597` B, SHA-256 `096b7c3671a06f95debf411277bc9a24c830db735566c91432fed418606619db`)
3. **Post-Publication Gate 7 Check:**
   - Download the published `iconography.zip` and `iconography-lite.md` from the live GitHub Release page, confirm their SHA-256 checksums match `CHECKSUMS.sha256`, and verify extraction installs cleanly without cloning the repository.
