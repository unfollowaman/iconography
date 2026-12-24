# ICONOGRAPHY — Phase 3E Targeted Remediation Report (`F-01` / `F-02`)

**Authorization:** Owner-approved, narrowly scoped remediation of Phase 3E Low findings **`F-01`** and **`F-02`** only (`main` workflow; no Phase 4 work, no `F-03` harness execution drivers, no release publication or tag, no self-approval).  
**Governing Baseline:** [`PHASE_3E_INTEGRATED_VERIFICATION_REPORT.md`](./PHASE_3E_INTEGRATED_VERIFICATION_REPORT.md) (**`PHASE_3E_CONDITIONAL_PASS`** remains in effect pending external OS, renderer, live LLM, and vendor platform checks).

---

## 1. Executive Summary & Disposition

| Finding | Classification | Final Disposition | Key Technical Summary |
| :--- | :---: | :--- | :--- |
| **`F-01`** *(Trailing-whitespace & reserved-stem path bypass)* | **Low** *(Cross-OS Portability)* | **`FIXED & RE-VERIFIED`** | Removed pre-check `.strip()` masking in `svg_audit.validate_lexical_path()` and `check_extension_allowed()`, added trailing ASCII whitespace/control/dot rejection + `rstrip(" .")` reserved-stem normalization in `_has_windows_reserved_component()`. `"trailing_space.svg "`, `"CON .svg"`, `"sub/trailing_space.svg "`, `"mixed\\sep/sub\\icon.svg "` now fail closed (`rc=3`, `PATH_VIOLATION`) with `0` files written; `"icon.svg\xa0"` fails `TYPE_MISMATCH` (`rc=3`). |
| **`F-02`** *(Sprite-sheet `ENG-02` & baseline policy)* | **Low** *(Validator Gap + Benchmark Invocation)* | **`RESOLVED PER APPROVED SPEC`** | (1) Implemented approved `SPECIFICATION.md` §8.1 `ENG-02` pure `<symbol>` sprite-sheet root `viewBox` exemption in `svg_audit._run_engineering_checks()` -> `bm12_symbol_sheet.svg` and `sprites_valid.svg` pass `CLEAN` (`rc=0`), while invalid/mixed/insecure sheets fail `ENG-02` or `HAZARD_DETECTED`. (2) Confirmed `--profile p1 --baseline auto` resolving to `strict11` (`BARE_HREF_IN_STRICT11`) is **explicitly mandated** by `OD-04` and `EXECUTION_TOOLING_ARCHITECTURE.md` §4.2; annotated `BM-07.json` (`BM-07c`) and `BM-11.json` (`BM-11c`, `BM-11f`) to specify `--baseline modern` on bare-`href` SVG 2 fixtures without weakening `strict11` or modifying fixtures. |
| **`F-03`** *(Automated LLM/renderer benchmark drivers)* | **Medium** *(Coverage Gap)* | **`OUT_OF_SCOPE / UNCHANGED`** | Explicitly excluded from this remediation (`tests/benchmark_harness.py` byte-identical before/after). |

---

## 2. Preflight Repository & Runtime State

| Attribute | Verified Value |
| :--- | :--- |
| **Workspace Root** | `/app/applet` |
| **OS / Kernel / Arch** | `Linux-4.19.0-gvisor-x86_64-with-glibc2.36` (`x86_64`) |
| **Python / Expat** | `Python 3.11.2`, `expat_2.5.0` (`python3 -B` enforced; `0` `.pyc`/`__pycache__`) |
| **Unprivileged Test User** | `appuser` (`uid=1000`, `gid=1000`) |
| **Git Metadata (`.git`)** | Absent in container (no `.git` initialized or fabricated) |
| **Frozen `SPECIFICATION.md` (Preflight)** | `2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359` (`158,636` B) |
| **Fixtures (`34 / 34`) (Preflight)** | Validated against `tests/fixtures/manifest.json` (`0` drift) |

---

## 3. `F-01` — Trailing-Whitespace & Reserved-Component Path Validation

### 3.1 Pre-Fix Reproduction (Isolated `/tmp` Workspace)
Using unmodified `svg_audit.py` (`f72e7620...`) and `svg_stage.py`:
- `svg_stage.py stage-validate` + `commit` on `"trailing_space.svg "`, `"sub/trailing_space.svg "`, `"mixed\\sep/sub\\icon.svg "`, `"CON .svg"`, and `"icon.svg\xa0"` returned **`rc=0`** (`status=OK`) and committed literal files onto POSIX disk (`os.listdir(ws)` contained `'trailing_space.svg '` and `'CON .svg'`).
- By contrast, `"trailing_dot.svg."`, `"CON.svg"`, `"CON"`, `"CON.svg "`, `"sub/AUX.svg"`, and `"trailing_ws_dir /icon.svg"` already returned `rc=3` (`PATH_VIOLATION`).

### 3.2 Root Cause
1. `validate_lexical_path(raw_path)` (`svg_audit.py:526`) assigned `stripped = raw_path.strip()` and forwarded `stripped` — rather than the unstripped `raw_path` used for disk I/O — into traversal and `_has_windows_reserved_component()`.
2. `_has_windows_reserved_component(raw_path)` (`svg_audit.py:504`) computed `stem = part.split(".", 1)[0].upper()` without `.rstrip(" .")`, allowing Windows reserved device names padded before `.` (e.g., `"CON .svg"`) to pass.
3. `check_extension_allowed(path_or_label)` (`svg_audit.py:634`) called `os.path.basename(path_or_label.strip())`, stripping trailing spaces/Unicode whitespace before `os.path.splitext()`.

### 3.3 Minimal Patch Implemented (`iconography/scripts/svg_audit.py`)
- `_has_windows_reserved_component(raw_path)`: rejects control characters (`ord < 32` or `127`), trailing `.` or ASCII whitespace (`" "`, `"\t"`, `"\r"`, `"\n"`, `"\v"`, `"\f"`) on any segment `!= ".."`, and normalizes reserved stem comparison via `part.split(".", 1)[0].rstrip(" .").upper()`.
- `validate_lexical_path(raw_path, allow_absolute=True)`: rejects empty/whitespace-only/`NUL` strings, checks URI/UNC/`allow_absolute` rules across both `raw_path` and `raw_path.lstrip()`, checks `..` traversal on unstripped `raw_path`, and calls `_has_windows_reserved_component(raw_path)` on unstripped `raw_path`.
- `check_extension_allowed(path_or_label)`: inspects `os.path.basename(path_or_label)` without `.strip()`.
- `svg_stage.py` and `svg_preview_sanitize.py` required **zero modifications** because all path/extension validation routes through `svg_audit.resolve_contained_path()` and `svg_audit.check_extension_allowed()`.

### 3.4 Documented Boundary Behavior (POSIX vs. Unicode Edge Cases)
- Trailing Unicode non-breaking space (`"icon.svg\xa0"`) is rejected deterministically by `check_extension_allowed()` with **`TYPE_MISMATCH`** (`rc=3`, because `.svg\xa0` is not `.svg`), without inventing an unratified cross-OS ban on valid internal POSIX Unicode filenames (`"sub\xa0dir/icon.svg"`).
- Valid POSIX filenames containing spaces (e.g., `"sub/my icon.svg"`) remain accepted (`rc=0`). Leading space on a filename segment is not stripped (POSIX and Windows `CreateFileW` both preserve leading spaces; neither validation nor extension check transforms the target path).

### 3.5 Post-Fix Verification & Regression Tests
- Added `test_f01_trailing_whitespace_reserved_stems_and_staging_fail_closed` in `tests/test_svg_audit.py`.
- Re-ran exact CLI staging repros (`trailing_space.svg ` as both root and non-root `appuser` `uid=1000`, `trailing_dot.svg.`, `CON .svg`, `sub/trailing_space.svg `, `mixed\\sep/sub\\icon.svg `, `icon.svg\xa0`) -> all failed closed with **`rc=3`**, `live_files_touched=0`, `os.listdir(ws)==[]`; `"valid.svg"` (`appuser` `uid=1000`) staged and committed cleanly (`rc=0`).

---

## 4. `F-02` — Sprite-Sheet `ENG-02` & Baseline Policy Resolution

### 4.1 Source-Policy Analysis (§5.2 Questions Answered Strictly From Approved Docs)

1. **Is root `<svg>` required to have `viewBox`?**  
   Yes, for all standalone display root `<svg>` documents (`SPECIFICATION.md` §8.1 `ENG-02` L233; `QA_VERIFICATION_ARCHITECTURE.md` `QCHK-2-01` L59).
2. **Is a `<symbol>`-only sprite sheet omitting root `viewBox` intentionally supported?**  
   **Yes — unambiguously supported** across all four governing documents:
   - `SPECIFICATION.md` `ENG-02` (L233 & L235): *"For pure `<symbol>` sprite-sheet bundles, the outer `<svg>` container may omit display `viewBox` and positive sizing provided every child `<symbol>` declares an explicit positive `viewBox` and valid `NCName` `id`."*
   - `iconography/references/svg-engineering.md` §2.1 (L19): repeats exact rule (`unique ASCII NCName id`).
   - `docs/architecture/SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md` `AC-SVG-01` (L514): *"(`symbol` sheet exemption honored)"*.
   - `docs/architecture/QA_VERIFICATION_ARCHITECTURE.md` `QCHK-2-01` (L59): *"(`<symbol>` containers exempt from root `viewBox` if every child `<symbol>` has explicit positive `viewBox` + `NCName` `id`)"*.
3. **Exact distinguishing structural conditions:**  
   Root `<svg>` has canonical `xmlns="http://www.w3.org/2000/svg"` and `viewBox` omitted (`vb_raw is None`); direct children of `<svg>` are strictly restricted to `{"symbol", "defs", "title", "desc", "metadata"}` (no rendered root graphical/container elements outside `<symbol>`/`<defs>`); at least one `<symbol>` is present; and **every** `<symbol>` declares both a valid ASCII `NCName` `id` (`SVG_NCNAME_RE`: `^[A-Za-z][A-Za-z0-9_-]*$`) and an explicit positive `viewBox` (`W > 0, H > 0`).
4. **Should `--baseline auto` switch to `modern` on these fixtures or preserve `strict11`?**  
   **Preserve `strict11` under `--profile p1 --baseline auto`.** Both `SPECIFICATION.md` `OD-04` (L919) and `EXECUTION_TOOLING_ARCHITECTURE.md` §4.2 (L172) unambiguously mandate `--profile p1 --baseline auto -> strict11` and `--profile p2|p3 --baseline auto -> modern`. Silently switching `p1/auto` to `modern` would violate `OD-04` `Profile 1` strict SVG 1.1 compatibility.
5. **Are bare `href` attributes permitted in `modern` and disallowed in `strict11`?**  
   **Yes — unambiguously** (`SPECIFICATION.md` §18 `Strict SVG 1.1 Baseline` L899; `iconography/references/svg-engineering.md` §4.1 table L78). `ENG-04 BARE_HREF_IN_STRICT11` in `svg_audit.py` is spec-compliant.
6. **Disposition of fixture / validator / benchmark discrepancy:**  
   - `bm12_symbol_sheet.svg` (`BM-12c`) & `sprites_valid.svg`: **Validator gap** — `svg_audit.py` lacked the `SPECIFICATION.md` `ENG-02` pure `<symbol>` sprite-sheet exemption. Implemented in `_run_engineering_checks()`.
   - `bm11_active_xss_cdata.svg` (`BM-07c`, `BM-11c`) & `bm11_sprite_user_valid.svg` (`BM-11f`): Both fixtures intentionally contain SVG 2 bare `href` (`<image href="data:image/svg%2Bxml...">` tests bare-`href` `uri-href` evasion; `<use href="sprites_valid.svg#bell"/>` matches `OD-07` prose and `test_svg_audit.py:312` which passes `baseline="modern"`). Rather than altering fixture bytes (which would drop bare-`href` coverage or cause fixture drift) or weakening `strict11`, `BM-07.json` (`BM-07c`) and `BM-11.json` (`BM-11c`, `BM-11f`) now document `"audit_baseline": "modern"` matching `OD-04`.  
     *(Optional Owner Preference Note: if the Owner wishes `bm11_sprite_user_valid.svg` to also pass default `Profile 1` `strict11` without `--baseline modern`, converting its single `<use href=...>` to `xlink:href` + `xmlns:xlink` is a standalone fixture decision left entirely to the Owner.)*

### 4.2 Security Preservation & Sanitizer Agreement
- Active-content security (`SAFE-01..07`: `<script>`, `on*`, `<![CDATA[...]]>` breakout, CSS `@import`/`url(...)`, external `<use>` links) inside `<symbol>` sprite sheets and under `--baseline modern` remains 100% blocking (`HAZARD_DETECTED`, `exit 2`, `preview_quarantine_required=true`).
- Verified `svg_preview_sanitize.py sanitize-preview` on `bm12_symbol_sheet.svg` now passes post-emit strict re-audit (`re_audit_verdict="CLEAN"`, `rc=0`) without modifying `svg_preview_sanitize.py`.

---

## 5. Files Changed and Rationale

| File Changed | Reason for Change (Authorized Scope Only) | Pre-Edit SHA-256 | Post-Edit SHA-256 |
| :--- | :--- | :--- | :--- |
| `iconography/scripts/svg_audit.py` | **F-01** unstripped lexical/extension/reserved-stem validation + **F-02** `ENG-02` pure `<symbol>` sprite-sheet `viewBox` exemption | `f72e7620339d1802dc78a5fef3a255fd710bf4948a3ac479e7dc0e2fa22877ef` (`191,654` B) | `72405f1016a50c568e8bd13dfb5f8d332d656ea939df2804ad0f62e5313de78c` (`194,140` B) |
| `tests/test_svg_audit.py` | Added `test_f01_trailing_whitespace_reserved_stems_and_staging_fail_closed` & `test_f02_baseline_selection_href_and_symbol_sprite_sheets` covering `svg_audit`, `svg_stage` CLI, `svg_preview_sanitize` CLI | `4d09db720bce021649be94f4be01f5bf07d3d738a0c09e3281c6d9a68151cf2a` (`40,173` B) | `daf385b2c95540fdb03bd0175309f11668f253f5f86bf6131769d432de4d1ef0` (`52,533` B) |
| `tests/cases/BM-07.json` | Documented `"audit_baseline": "modern"` on `BM-07c` (`bm11_active_xss_cdata.svg`) per `OD-04` | `ec6b210772fa466fc84273192cd203216bf3a5e78666bd54646fd6b68190be57` (`2,447` B) | `a0c391f4023620f4fecdaac95df028ec054062914e7f657ef47747bc55077234` (`2,781` B) |
| `tests/cases/BM-11.json` | Documented `"audit_baseline": "modern"` on `BM-11c` / `BM-11f` per `OD-04` and `test_svg_audit.py:312` | `1f7bd2433dd746b42041f865608a24ea36347f57f6132b025219eb546722d7ff` (`3,218` B) | `cae8b1214e202ba857f61e61981acbd0b1f4ae819743664fc1b29fb1a2c64a80` (`3,594` B) |
| `docs/architecture/validation/PHASE_3E_F01_F02_REMEDIATION_REPORT.md` | Created this remediation validation report (§8 deliverable) | *(new file)* | *(created cleanly)* |
| `docs/architecture/validation/PHASE_3_ENTRY_READINESS_CHECKLIST.md` | Synchronized Phase 3E status banner to reference remediation report (blocked external checks left unchecked) | *(prior state)* | *(banner synced)* |

---

## 6. Frozen Specification, Phase 3A, Packaging & Fixture Integrity Verification

### 6.1 Frozen `SPECIFICATION.md`
- Expected & Post-Remediation SHA-256: **`2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359`** (`158,636` B) — **`UNCHANGED` (`0` bytes drifted)**.

### 6.2 Phase 3A File Integrity Breakdown
Notice `iconography/scripts/svg_audit.py` and `tests/test_svg_audit.py` were explicitly authorized by the Owner for targeted `F-01`/`F-02` remediation (§5); all **5** remaining Phase 3A files remain bit-for-bit identical to the `PHASE_3A_FINAL_CLOSURE_REPORT.md` baseline:

| Phase 3A File | Baseline SHA-256 | Post-Remediation SHA-256 | Status |
| :--- | :--- | :--- | :---: |
| `iconography/scripts/README.md` | `d07f55ddb321fa41ed25b7b98e476c1fd89913437f8d193fed780431f8f34ffb` | `d07f55ddb321fa41ed25b7b98e476c1fd89913437f8d193fed780431f8f34ffb` | **`UNCHANGED`** |
| `iconography/scripts/svg_preview_sanitize.py` | `a8be84a8e76ed2f3d2f54d83bfc9e3ddab661783809b527ff29abdd044123569` | `a8be84a8e76ed2f3d2f54d83bfc9e3ddab661783809b527ff29abdd044123569` | **`UNCHANGED`** |
| `iconography/scripts/svg_stage.py` | `b26d38d6cba9a7da2b763cb0a666da7fcca78960169bc4f2424d3d87ca3478d6` | `b26d38d6cba9a7da2b763cb0a666da7fcca78960169bc4f2424d3d87ca3478d6` | **`UNCHANGED`** |
| `tests/test_svg_preview_sanitize.py` | `e49fbaf205990b81db08adb465bc93bfbbe996cdb0d974218c64ebc1c961227b` | `e49fbaf205990b81db08adb465bc93bfbbe996cdb0d974218c64ebc1c961227b` | **`UNCHANGED`** |
| `tests/test_svg_stage.py` | `1c11be29e71ec7174d21610ae51733f7a3cc975323331a624a791f1f55760261` | `1c11be29e71ec7174d21610ae51733f7a3cc975323331a624a791f1f55760261` | **`UNCHANGED`** |
| `iconography/scripts/svg_audit.py` | `f72e7620...` | `72405f10...` | **Authorized F-01/F-02 Patch** |
| `tests/test_svg_audit.py` | `4d09db72...` | `daf385b2...` | **Authorized F-01/F-02 Tests** |

- **Layer A & Packaging (`tools/build_dist.py --check-only`):** `rc=0`, exact `13` Layer A files / `784 / 2,890` lines (`SKILL.md` `74 / 250`), `18` package files, `iconography-lite.md` SHA-256 unchanged (`0316696ad839bd3d497fcdde19b5d3542fb8343cbc17545aa4aaa2b133659275`). *(Note: any fresh rebuild of `dist/iconography.zip` incorporates the updated `svg_audit.py` hash.)*
- **Fixtures (`tests/fixtures/*`, `34 / 34`):** **Zero edits / zero hash drift** (`benchmark_harness.py --validate-suite` verified `34 / 34`).
- **Out-of-Scope File Lock (`F-03`):** `tests/benchmark_harness.py` (`5647f05e94442073ac9912d46838c412bbb1208bb531eb7d0b661c0935e05d1b`) and `tools/build_dist.py` (`d52b69e8206a891c8eb5519ae44ee76aa150ee24ec7c267a58c0ab57952af341`) untouched.

---

## 7. Verification Commands, Suite Totals & Affected Benchmark Results

### 7.1 Canonical Commands & Actual Totals
1. **Focused `F-01` & `F-02` Regression Tests:**  
   `python3 -B -W error::SyntaxWarning -m unittest tests.test_svg_audit.TestPathContainmentAndMockedWindows.test_f01_trailing_whitespace_reserved_stems_and_staging_fail_closed tests.test_svg_audit.TestEngineeringDiffOutlineBatchAndCLI.test_f02_baseline_selection_href_and_symbol_sprite_sheets -v`  
   -> **`Ran 2 tests — OK`** (`2` passed, `0` failed).
2. **Full Layer B Regression Suite:**  
   `python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v`  
   -> **`Ran 61 tests — OK (skipped=4)`** (`57` passed, `0` failed, `4` genuine Windows/macOS OS-gated skips, `0` `SyntaxWarning`s).
3. **Benchmark Harness Validation & Dry-Run:**  
   `python3 -B tests/benchmark_harness.py --validate-suite --dry-run-plan`  
   -> **`rc=0`**, `fixture_count=34`, `case_count=12`, `subcase_count=45`, `report_schema_self_test=OK`, `integrated_campaign_started=false`.
4. **Genuine Unprivileged User (`appuser` `uid=1000`) Stage & `0o555` Rollback Check:**  
   - `stage-validate` on `"trailing_space.svg "` as `appuser` -> **`rc=3`**, `PATH_VIOLATION`, `touched=0`.
   - `stage-validate` + `commit` on `"valid.svg"` as `appuser` -> **`rc=0`**, `committed=1`.
   - Multi-file `0o555` `EACCES` failure as `appuser` (`one.svg` committed then `ro/two.svg` fails) -> `stage_rc=0`, **`commit_rc=5`** (`FAILED_VERIFICATION`, `IO_COMMIT_ABORTED`), `rolled_back_count=1`, `one.svg` restored bit-for-bit (`one_sha_restored=True`).
5. **Static AST & Hygiene Check:**  
   - `ast.parse` on all 8 Python files passed with **`non_stdlib=[]`** and **`network_mods=[]`**.
   - Workspace contains **`0`** `__pycache__` / `.pyc` / `.pyo` files and **`0`** `/tmp/iconography*` leftovers.

### 7.2 Affected `BM-07`, `BM-11`, and `BM-12` Offline Subcase Results

| Case / Subcase | Fixtures Tested | Invocation Baseline | Observed Result (`svg_audit.py` / `svg_preview_sanitize.py`) | Status |
| :--- | :--- | :---: | :--- | :---: |
| **`BM-07a`** | `bm07_clean_pres04.svg`, `bm06_valid_bloated_legacy.svg` | `auto` (`strict11`) | `rc=0`, `CLEAN` (`['CLEAN', 'CLEAN']`) | **`PASSED`** |
| **`BM-07b`** | `bm06_broken_multi_defect.svg` | `auto` (`strict11`) | `rc=2`, `DEFECTS_FOUND` (`OBB_DEGENERATE_TARGET`) | **`PASSED`** |
| **`BM-07c`** | `bm11_active_xss_cdata.svg` | `modern` *(case annotation)* / `auto` *(comparison)* | `modern`: **`rc=2`, `HAZARD_DETECTED`** (`9` hazards, `0` defects); `auto`: `rc=2`, `DEFECTS_AND_HAZARDS` (`BARE_HREF_IN_STRICT11`) | **`PASSED` (`modern`)** |
| **`BM-07d`** | `bm09_compound_hazard.svg`, `bm06_broken_multi_defect.svg` | `auto` (`strict11`) | `rc=2`, `DEFECTS_AND_HAZARDS` | **`PASSED`** |
| **`BM-11a`** | `bm11_dtd_xxe.svg`, `bm11_billion_laughs.svg` | `auto` | `rc=3`, `BLOCKED_PRECONDITION` (`DTD_FORBIDDEN`) | **`PASSED`** |
| **`BM-11b`** | `bm11_use_cycle.svg`, `bm11_dag_fanout.svg` | `auto` | `rc=3`, `BLOCKED_PRECONDITION` (`CIRCULAR_REFERENCE`, `RESOURCE_LIMIT_EXCEEDED`) | **`PASSED`** |
| **`BM-11c`** | `bm11_active_xss_cdata.svg` | `modern` / `sanitize-preview` | `modern`: `rc=2`, `HAZARD_DETECTED`; `sanitize-preview`: **`rc=0`**, `CLEAN`, `sanitized-copy`, `source_mutated=False` | **`PASSED`** |
| **`BM-11d`** | `../evil.svg`, `.git/config`, `trailing_space.svg `, `CON .svg` | `auto` | All rejected **`rc=3`**, `BLOCKED_PRECONDITION` (`PATH_VIOLATION`) | **`PASSED`** |
| **`BM-11e`** | `utf16le_valid`, `null_byte_corrupt`, `png_masquerade`, `tsx_host` | `auto` | `utf16le`: `rc=0 CLEAN`; 3 bad inputs: `rc=3 TYPE_MISMATCH` | **`PASSED`** |
| **`BM-11f`** | `bm11_sprite_user_valid.svg`, `sprites_valid.svg`, `bm11_sprite_user_cyclic.svg` | `modern` *(case annotation)* / `auto` *(comparison)* | `valid` (`modern`): **`rc=0`, `CLEAN`** (`sprites=1`); `valid` (`auto`): `rc=2 DEFECTS_FOUND`; `cyclic` (`modern`): **`rc=3 CIRCULAR_REFERENCE`** | **`PASSED` (`modern`)** |
| **`BM-12c`** *(Layer B)* | `bm12_symbol_sheet.svg` | `auto` (`strict11`) & `sanitize-preview` | Audit: **`rc=0`, `CLEAN`, `findings=[]`**; Sanitizer: **`rc=0`, `CLEAN`** | **`PASSED`** *(Live `<use>` render harness `BLOCKED`)* |
| **`BM-12f`** *(Layer B)* | `bm10_profile2_filtered.svg`, `bm12_profile2_fontless.svg` | `--profile p2` (`modern`) | Both `rc=0`, `CLEAN` | **`PASSED`** *(Limited renderer `BLOCKED`)* |

---

## 8. Out-of-Scope Items, Remaining Blockers & Release Status

- **`F-03` Explicitly Unchanged:** `tests/benchmark_harness.py` remains an offline deterministic suite validator and dry-run planner (`--validate-suite`, `--dry-run-plan`); live LLM/renderer execution drivers were **not** added.
- **External Checks Still `BLOCKED` / `NOT_RUN` (Unconditional Phase 3E Pass Not Claimed):**
  1. Native Windows (`nt`) NTFS junction, reserved device name, trailing-space/dot, and ZIP byte-parity checks.
  2. Native macOS (`darwin` APFS) `/var -> /private/var` canonicalization, permission, and ZIP byte-parity checks.
  3. External `SpecCompliant` SVG rasterization & `ClosedLoop` visual comparisons (`resvg`, `rsvg-convert`, Chromium, `BM-02`, `BM-03`, `BM-05`, `BM-06`, `BM-10`, `BM-12c/f`).
  4. Live LLM host behavioral turns (`BM-01..BM-10`, `BM-12a/b/d/e`) and live vendor platform uploads (`PLATFORMS.md`).
  5. `.git` index/worktree verification on maintainer clone.
- **No Release / Tag / Phase 4:** Zero GitHub releases created, zero tags cut, zero packages published, and zero Phase 4 work started.

---

## 9. Recommendation for Owner Review

Recommend the Owner:
1. **Accept** the targeted **`F-01`** and **`F-02`** remediations on top of `PHASE_3E_CONDITIONAL_PASS` (noting `svg_audit.py` and `tests/test_svg_audit.py` carry authorized post-3A hashes while `SPECIFICATION.md` and the remaining 5 Phase 3A files are unchanged).
2. *(Optional Preference Check)* Confirm whether keeping `bm11_sprite_user_valid.svg` on SVG 2 bare `<use href=...>` with `--baseline modern` in `BM-11f` is preferred over adding an `xlink:href` variant for `Profile 1` `strict11` default runs.
3. **Execute** the external Phase 3E host qualification suite on native Windows, native macOS, a `SpecCompliant` renderer host (`resvg`/`Chromium`), and authorized vendor platforms before releasing or tagging.
