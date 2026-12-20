# ICONOGRAPHY Phase 2 — Adversarial Security Review Report

| Field | Value |
| :--- | :--- |
| **Deliverable** | Stage E Independent Security Validation Report (Post-Stage-G.2 Final Sign-Off) |
| **Reviewer Role** | Independent Adversarial Architecture Reviewer (`@reviewer`) |
| **Targets Inspected** | [`ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/ARCHITECTURE.md) (§5–§6) · [`ARCHITECTURE_MATRICES.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/ARCHITECTURE_MATRICES.md) (§6, §7, §9) · [`TECHNICAL_DECISION_RECORD.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/TECHNICAL_DECISION_RECORD.md) (`TDR-01`, `TDR-02`, `TDR-09`, `TDR-10`) · [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) · [`EXECUTION_TOOLING_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md) · Python `3.14.10` (`expat_2.9.0`) Prototype Suites ([`sec_prototype.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/security/sec_prototype.py), [`proto_svg_audit.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/proto_svg_audit.py), [`proto_svg_preview_sanitize.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/proto_svg_preview_sanitize.py), [`proto_svg_stage.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/proto_svg_stage.py)) |
| **Authoritative Spec** | [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) v2.0 (`INP-01..03`, `SAFE-01..07`, `PRES-01..04`, `ERR-01..03`, `OD-05`, `OD-06`, `OD-07`, `TQ-01`, `TQ-02`, `TQ-09`) |
| **Overall Security Verdict** | **APPROVED — `10/10` Findings Verified Closed (`7` Blocking, `2` Major, `1` Advisory)** |

---

## 1. Executive Security Re-Verification Summary

Independent post-Stage-G.2 re-execution on **Python `3.14.10` (`expat_2.9.0`, Windows `win32`)** verified that **100% (`10/10`) of security findings (`SEC-REV-01`–`SEC-REV-10`) are now empirically closed across both prototype suites and all Phase 2 architecture documents**:
- `python -B -m unittest discover ... test_sec_prototype.py -v`: **`Ran 23 tests in 2.554s — OK`** (`sec_pycache=False`, `SEC_RC=0`).
- `python -B run_tooling_prototypes.py`: **`116/116 PASSED in 3812.8 ms`** (`tool_pycache=False`, `TOOL_RC=0`).
- `verify_sec_bypass.py` (`PoC 1a..4g`) and `verify_tooling_bypass.py` (`PoC A1..D3`): **100% of initial Stage E exploit PoCs fail closed / block as specified**.
- **Round-2 Adversarial Probe (`verify_stage_g_bypasses.py`):** Nested CSS comments (`/* outer /* inner */ */`), CSS hex+space escapes (`\000040im/*q*/port`, `\72 l`), `cursor`/`mask` URLs, PNG `IHDR` / WebP `VP8` / JPEG marker magic-byte polyglots (`\x89PNG\r\n\x1a\n<svg...>`, `RIFF....WEBP<svg...>`, `\xff\xd8\xff<svg...>`), comma implicit-`L` path & `<polyline>` marker bombs, tag-selector `<style>path{marker-mid:...}</style>`, `width="100in"`, `1e4`, `viewBox="0 0 1e5 1e5"`, `stdDeviation="1 NaN"` / `"inf"`, unified SMIL XSS exit parity (`[smil_ws_attr_values]` & `[script_tag_audit]` both `exit=2, error_code=None` in `check`/`audit`, `exit=0` on `[smil_benign_repair]`), outside-temp `--out-dir` (`PREVIEW_BLOCKED_UNSAFE`), and `--authorized-overwrite-targets ""` (`AUTHORIZATION_REQUIRED` `rc=3`) were **all caught identically by both suites**.

---

## 2. Adversarial Security Findings Register

### `SEC-REV-01` — `svg_stage.py` Overwrite-Target Gate Bypass, `item_id` Path Traversal, Receipt-Path Trust & Arbitrary `cleanup-stage` Deletion
- **Severity:** `Blocking` *(Initial)*
- **Affected Doc & Section:** [`EXECUTION_TOOLING_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md) §3.2, §4.4, §6.2–6.3; [`ARCHITECTURE_MATRICES.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/ARCHITECTURE_MATRICES.md) §6, §9 (`lines 221–223`); [`proto_svg_stage.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/proto_svg_stage.py)
- **Phase 1 Req:** `SAFE-07`, `PRES-03`, `ERR-03`, `AUTO-01`
- **Technical Explanation:** Empty `--authorized-overwrite-targets` bypassed commit-time target authorization; unvalidated `item_id` allowed writing outside `--staging-dir`; `commit` read unverified `staged_file` receipt paths; `cleanup_stage` recursively deleted non-staging directories lacking `_stage_receipt.json`.
- **Reproduction / Evidence:**
  - *Initial:* `A1 rc=0 mutated=True`; `A2 wrote outside staging_dir=True`; `A3 deleted unrelated dir=True`.
  - *Post-Stage G:* `verify_tooling_bypass.py`: `A1 commit WITHOUT --authorized-overwrite-targets rc=3 mutated=False` (`AUTHORIZATION_REQUIRED`); `A2 wrote outside staging_dir=False`; `A3 cleanup_stage BLOCKED: PATH_VIOLATION still_exists=True`. Round-2 `[stage_empty_auth_flag]` (`--authorized-overwrite-targets ""`): `rc=3 live_intact=True`. `run_tooling_prototypes.py` `PoC A3a` verified tampered `staged_file` rejection (`PATH_VIOLATION`).
- **Required Correction:** Enforce `^[A-Za-z0-9_-]{1,64}$` `item_id`, fail-closed `--authorized-overwrite-targets`, `stage_real`-contained `staged_file` verification, and `_stage_receipt.json` sentinel in `cleanup_stage`.
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

### `SEC-REV-02` — `SAFE-03` Preview Sanitization Leaks SSRF/CSS Escapes, Breaks `xmlns:x`, Unescapes `<style>`, & Passes Failed Re-Audits
- **Severity:** `Blocking` *(Initial)*
- **Affected Doc & Section:** [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) §6.2 (`lines 251–256`); [`EXECUTION_TOOLING_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md) §4.3 (`lines 192–205`); [`sec_prototype.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/security/sec_prototype.py); [`proto_svg_preview_sanitize.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/proto_svg_preview_sanitize.py)
- **Phase 1 Req:** `SAFE-03`, `SAFE-05`, `ERR-01`, `ENG-01`
- **Technical Explanation:** Presentation-attribute SSRF `url(...)`, CSS comments/escapes, child `xmlns:x` namespaces, unescaped `<style>` text, and failed `re_audit` passes leaked through ephemeral preview generation.
- **Reproduction / Evidence:**
  - *Post-Stage G:* `verify_sec_bypass.py`: `1a re_audit_verdict: CLEAN` (SSRF attrs stripped); `1b re_audit_verdict: CLEAN` (`xmlns:xlink="http://www.w3.org/1999/xlink"` promoted cleanly onto `<svg>`). `verify_tooling_bypass.py`: `B1b preview re_audit_verdict=CLEAN has_evil=False`. Round-2 `[preview_out_non_temp]`: `TOOL_ABORTED=PREVIEW_BLOCKED_UNSAFE`, `SEC_ABORTED=SecurityAbort`; `test_16` passed workspace `--out-dir` -> `PATH_VIOLATION` and `cleanup` -> `removed_dir`.
- **Required Correction:** Strip CSS comments iteratively + decode escapes across `<style>`, `style=""`, and presentation attrs (`cursor` included), promote `xmlns:xlink`, enforce `--out-dir` containment, and delete/abort if strict re-audit fails.
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

### `SEC-REV-03` — CSS Comment/Escape & Raster `data:` Magic-Byte Smuggling Bypasses in `proto_svg_audit.py`
- **Severity:** `Blocking` *(Initial)*
- **Affected Doc & Section:** [`EXECUTION_TOOLING_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md) §2.1, §8.2; [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) §5.2 (`lines 227–229`); [`proto_svg_audit.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/proto_svg_audit.py)
- **Phase 1 Req:** `SAFE-05`, `INP-01`, `PRES-01`
- **Technical Explanation:** `proto_svg_audit.py` previously lacked `/*...*/` CSS comment stripping, `cursor`/presentation-attribute CSS escape decoding, non-Base64 `data:image/png` checks, and decoded PNG/JPEG/WebP magic-byte verification.
- **Reproduction / Evidence:**
  - *Post-Stage G:* `verify_tooling_bypass.py`: `B1 CSS comment + presentation CSS-escape: status=HAZARD_DETECTED exit=2` (`4` hazards); `B2a non-base64 data:image/png status=HAZARD_DETECTED exit=2`; `B2b >96B-offset base64 data:image/png status=HAZARD_DETECTED exit=2`. Round-2 `[nested_css_comment_hex]`, `[css_unescaped_@import]`, `[png_invalid_b64]`, and `[png_mime_svg_suffix]` all returned `HAZARD_DETECTED` (`exit=2`) in both `SEC` and `TOOL`.
- **Required Correction:** Iterative CSS comment stripping, CSS hex-escape decoding across style/presentation attrs + `cursor`, and full bounded raster magic-byte validation.
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`** *(see `SEC-REV-10` Advisory for PNG `IHDR` chunk polyglot hardening)*

---

### `SEC-REV-04` — `<marker>` Implicit-`L` Vertex & `<style>` Selector DAG Amplification Bypasses
- **Severity:** `Blocking` *(Initial)*
- **Affected Doc & Section:** [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) §4.3; [`EXECUTION_TOOLING_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md) §6.1; [`TECHNICAL_DECISION_RECORD.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/TECHNICAL_DECISION_RECORD.md) `TDR-02` (`lines 50–52`); both prototypes
- **Phase 1 Req:** `SAFE-02`, `TQ-02`
- **Technical Explanation:** Implicit-`L` path vertices (`M x0 y0 x1 y1...`) and `<style>` selector `marker-*` bindings bypassed the `50,000` expanded-node ceiling in both prototypes.
- **Reproduction / Evidence:**
  - *Post-Stage G:* `verify_sec_bypass.py` (`3a`, `3b`) and `verify_tooling_bypass.py` (`C1`, `C2`) aborted with `RESOURCE_LIMIT_EXCEEDED` (`exit=3`). Round-2 `[path_comma_implicit_l]`, `[polyline_marker_bomb]`, and `[style_tag_selector_marker]` aborted with `RESOURCE_LIMIT_EXCEEDED` (`exit=3`) across both `SEC` and `TOOL`.
- **Required Correction:** Command-arity coordinate vertex counting (`<path>`, `<polyline>`, `<polygon>`) plus static `<style>` selector `marker-*` fanout weighting.
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

### `SEC-REV-05` — `OD-07` Multi-Hop Sprite Multiplication Bypass, Sprite CSS Blindness, & Un-ID'd `<svg>` Root Drop
- **Severity:** `Blocking` *(Initial)*
- **Affected Doc & Section:** [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) §7.2 (`line 284`); [`EXECUTION_TOOLING_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md) §6.1; both prototypes
- **Phase 1 Req:** `OD-07`, `SAFE-02`, `SAFE-05`, `ERR-01`
- **Technical Explanation:** Un-ID'd root `<svg>` DAG edges were dropped, multi-hop sprite `<use>` calls added file costs once instead of multiplying by instance count, and `_parse_sprite_file` skipped `<style>`/`style=""` scans.
- **Reproduction / Evidence:**
  - *Post-Stage G:* `verify_sec_bypass.py` (`2a`, `2b`) and `verify_tooling_bypass.py` (`C4a`) aborted with `RESOURCE_LIMIT_EXCEEDED`; `C4b sprite CSS @import + style url` returned `HAZARD_DETECTED` (`3` hazards). `test_19` verified `a#x -> b#y -> a#z` cross-file cycle -> `CIRCULAR_REFERENCE`.
- **Required Correction:** Unified `(file_key, node_id)` cross-file DAG DP sharing the `50,000` ceiling and full `SAFE-01..05` CSS/URI scanning inside `OD-07` sprite parsing.
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

### `SEC-REV-06` — Viewport Axis/Area, CSS Unit, `filterUnits`, & IEEE-754 `NaN` Amplification Bypasses
- **Severity:** `Blocking` *(Initial)*
- **Affected Doc & Section:** [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) §4.3; [`EXECUTION_TOOLING_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md) §6.1; both prototypes
- **Phase 1 Req:** `SAFE-02`, `TQ-02`, `ENG-04`
- **Technical Explanation:** Non-`px` length units, scientific notation, `viewBox` area bounds, unitless `<filter width="50">`, `userSpaceOnUse` filter bounds, and `NaN`/`inf` bypasses escaped `RESOURCE_LIMIT_EXCEEDED`.
- **Reproduction / Evidence:**
  - *Post-Stage G:* `verify_sec_bypass.py` (`4a..4e`) and `verify_tooling_bypass.py` (`C3` all 6 cases) aborted with `RESOURCE_LIMIT_EXCEEDED` (`exit=3`). Round-2 `[width_100in]`, `[width_1e4]`, `[viewbox_1e5]`, `[blur_1_nan]`, and `[blur_inf]` all aborted with `RESOURCE_LIMIT_EXCEEDED` across both `SEC` and `TOOL`.
- **Required Correction:** Enforce CSS length conversion (`px/pt/pc/in/cm/mm/Q`), sci-notation parsing, `math.isfinite()`, effective `viewBox` area/axis bounds, and both `objectBoundingBox`/`userSpaceOnUse` `<filter>` bounds.
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

### `SEC-REV-07` — SMIL `x:href` XSS Misclassification, Benign SMIL False `exit=2`, & Active-SMIL `exit=2` Parity
- **Severity:** `Blocking` *(Initial)* / `Major` *(Stage G)*
- **Affected Doc & Section:** [`ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/ARCHITECTURE.md) §7.1 (`line 225`); [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) §5.1 (`line 218`), §5.2 (`line 230`), §8.2 (`line 318`); [`SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md) §7.1 (`line 396`); [`EXECUTION_TOOLING_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md) §5 (`line 254`); [`QA_VERIFICATION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/QA_VERIFICATION_ARCHITECTURE.md) §4.4 (`line 304`); both prototypes
- **Phase 1 Req:** `SAFE-05`, `PRES-01`, `ERR-02`, `MODE-05`, `RPT-05`
- **Technical Explanation:** Both `sec_prototype.py` and `proto_svg_audit.py` detect `<set attributeName="x:href" to="javascript:..."/>` (`Blocking` `SAFE-05`) and keep benign visual-only SMIL (`opacity`) in `repair`/`audit` (`Advisory` `PRES-01`, `exit=0`). Stage G.2 unified all `SAFE-05` audit hazards (including active SMIL XSS) to return `exit_code = 2`, `error_code = None` in `svg_audit.py check` across `ARCHITECTURE.md:225`, `SEC_` §5.1/§5.2/§8.2, `SVG_` §7.1 `L396`, `EXECUTION_` §5 `L254`, `sec_prototype.py`, and `proto_svg_audit.py` (while `svg_stage.py` / `svg_preview_sanitize.py` fail closed at `exit 3`).
- **Reproduction / Evidence (Post-Stage G.2):**
  - `verify_stage_g_bypasses.py`:
    - `[smil_ws_attr_values] SEC(verdict=HAZARD_DETECTED, exit=2, err=None, haz=2, est=4) | TOOL(status=HAZARD_DETECTED exit=2 err=None haz=2 est=4)`
    - `[script_tag_audit] SEC(verdict=HAZARD_DETECTED, exit=2, err=None, haz=1, est=3) | TOOL(status=HAZARD_DETECTED exit=2 err=None haz=1 est=3)`
    - `[smil_benign_repair] SEC(verdict=CLEAN, exit=0, err=None, haz=0, est=3) | TOOL(status=OK exit=0 err=None haz=0 est=3)`
  - `verify_sec_bypass.py`: `4f_smil_aliased_x_href_tab_js` & `4g_smil_href_tab_js_val` -> `verdict=HAZARD_DETECTED exit=2 err=None`.
- **Required Correction:** Standardize active SMIL XSS in `svg_audit.py check` at `exit 2, error_code=None` cleanly alongside `<script>`/`on*`.
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

### `SEC-REV-08` — `batch_check_items` Omits `MAX_BATCH_TOTAL_BYTES`, `sec_prototype` Cross-Drive Crash & Expat Config Drift
- **Severity:** `Major` *(Initial)*
- **Affected Doc & Section:** [`EXECUTION_TOOLING_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md) §4.2 (`line 190`); [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) §4.2, §6.2, §7.1 (`line 272`); both prototypes
- **Phase 1 Req:** `SAFE-01`, `SAFE-02`, `SAFE-07`, `TQ-02`
- **Technical Explanation:** `batch_check_items` lacked cumulative `25 MiB` / `100`-file checks; `sec_prototype.py` used unguarded `os.path.relpath`; Expat BillionLaughs limits and `cleanup` temp confinement differed across `SEC` and `TOOL`.
- **Reproduction / Evidence:**
  - *Post-Stage G:* `verify_tooling_bypass.py`: `D3 aborted: RESOURCE_LIMIT_EXCEEDED` (`~30 MB > 25 MiB`). `test_22` verified `101`-file limit (`RESOURCE_LIMIT_EXCEEDED`) and cross-drive `Z:\` path (`PATH_VIOLATION`); `SEC_` §4.2 harmonized to `(2.0, 10_000)` and §6.2 documents `cleanup` `sys_tmp` guard.
- **Required Correction:** Enforce batch caps, cross-drive `commonpath` safety, and aligned Expat/cleanup configuration.
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

### `SEC-REV-09` — Invalid 5th `Asset Audit Verdict = "BLOCKED"` in Security Taxonomy & `sec_prototype.py`
- **Severity:** `Major` *(Initial)*
- **Affected Doc & Section:** [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) §5.1 (`line 217`), §8.1 (`lines 297–307`); [`ARCHITECTURE_MATRICES.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/ARCHITECTURE_MATRICES.md) §7 (`lines 178–190`); `sec_prototype.py`
- **Phase 1 Req:** `SPECIFICATION.md` §14.2 (`RPT-01`, `SUP-02`)
- **Technical Explanation:** `Asset Audit Verdict` previously invented `"BLOCKED"` as a 5th verdict outside `{CLEAN, DEFECTS_FOUND, HAZARD_DETECTED, DEFECTS_AND_HAZARDS}`.
- **Reproduction / Evidence:**
  - *Post-Stage G:* `test_22` verified `None` verdict on pre-audit `BLOCKED_PRECONDITION`; `SEC_` §8.1 (`line 297`) & `ARCHITECTURE_MATRICES.md` §7 (`lines 178–190`) enforce strictly 4 verdict values or `null` pre-audit (`0` occurrences of `Asset Audit Verdict = BLOCKED`).
- **Required Correction:** Use `null` for `Asset Audit Verdict` whenever `Outcome State = BLOCKED_PRECONDITION`.
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

### `SEC-REV-10` — PNG/WebP/JPEG Magic-Byte Prefix Polyglot (`\x89PNG\r\n\x1a\n<svg...>`) Container Framing Check
- **Severity:** `Advisory` *(New Round-2 Finding)*
- **Affected Doc & Section:** [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) §5.2 (`line 228`); [`EXECUTION_TOOLING_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md); [`proto_svg_audit.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/proto_svg_audit.py); [`sec_prototype.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/security/sec_prototype.py)
- **Phase 1 Req:** `SAFE-05`, `INP-01`
- **Technical Explanation:** Previously both prototypes checked only initial magic prefixes (`\x89PNG\r\n\x1a\n`, `\xff\xd8\xff`, `RIFF....WEBP`), accepting magic-byte-prepended polyglots such as `\x89PNG\r\n\x1a\n<svg><script>...</script></svg>`. Stage G.2 added strict container-framing validation in both `sec_prototype.py` (`test_17`) and `proto_svg_audit.py` (`run_tooling_prototypes.py` `PoC B2c`) plus `SEC_` §5.2 (`L228`): PNG requires `len >= 24` & `raw[8:16] == b"\x00\x00\x00\rIHDR"` / `[12:16] == b"IHDR"`, JPEG requires `len >= 4` & `0xC0 <= raw[3] <= 0xFE`, and WebP requires `len >= 16` & `VP8 ` / `VP8L` / `VP8X`.
- **Reproduction / Evidence (Post-Stage G.2):** Observed in `verify_stage_g_bypasses.py`:
  - `[png_magic_polyglot_b64] SEC(verdict=HAZARD_DETECTED, exit=2, err=None, haz=1, est=2) | TOOL(status=HAZARD_DETECTED exit=2 err=None haz=1 est=2)`
  - `[webp_magic_polyglot_b64] SEC(verdict=HAZARD_DETECTED, exit=2, err=None, haz=1, est=2) | TOOL(status=HAZARD_DETECTED exit=2 err=None haz=1 est=2)`
  - `[jpeg_magic_polyglot_b64] SEC(verdict=HAZARD_DETECTED, exit=2, err=None, haz=1, est=2) | TOOL(status=HAZARD_DETECTED exit=2 err=None haz=1 est=2)`
- **Required Correction:** Verify strict PNG `IHDR`, JPEG marker, and WebP `VP8*` framing on decoded `data:image/*` raster `<image>` payloads.
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**
