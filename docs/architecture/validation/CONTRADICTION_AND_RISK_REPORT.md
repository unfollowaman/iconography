# ICONOGRAPHY Phase 2 — Cross-Document Contradiction & Risk Report

| Field | Value |
| :--- | :--- |
| **Deliverable** | Stage E Cross-Specification Contradiction, Schema Drift & Residual Risk Report (Post-Stage-G.2 Final Sign-Off) |
| **Reviewer Role** | Independent Adversarial Architecture Reviewer (`@reviewer`) |
| **Scope** | Cross-audit across [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) v2.0, [`ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/ARCHITECTURE.md), [`ARCHITECTURE_MATRICES.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/ARCHITECTURE_MATRICES.md), [`TECHNICAL_DECISION_RECORD.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/TECHNICAL_DECISION_RECORD.md), [`WORKSTREAM_LEDGER.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/WORKSTREAM_LEDGER.md), all 6 specialist specs, and prototype suites |
| **Retired-Term Audit** | **PASS (`0` active leaks)** — Case-sensitive regex scan across all 10 Phase 2 root/spec/ledger docs confirmed `L1–L5`, `CAP-*`, `MODE-06`, `D-04`, `D-09`, `BA-01..08`, `TOOL-03`, `SE-45`, `QC-54`, `PIPE-01`, `QA-02`, `Critical/Minor/Note`, `Mode 6/7`, `Flagged`, `allow_dtd_strip`, `[[bundle-profile`, `diff_covers`, `diff_excludes`, and `QT-0*` appear zero times in normative clauses. |
| **Contradiction Status** | **`7/7` Contradictions Verified Closed (`CR-01`–`CR-07`: `0` Open Cross-Spec Contradictions)** |

---

## 1. Cross-Document Contradictions & Schema Mismatches

### `CR-01` — Invalid 5th `Asset Audit Verdict = "BLOCKED"` & `XML_SYNTAX_ERROR` Outcome/Verdict Conflation
- **Severity:** `Blocking` *(Initial)*
- **Affected Doc & Section:** [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) §5.1, §8.1 (`lines 297–307`); [`ARCHITECTURE_MATRICES.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/ARCHITECTURE_MATRICES.md) §7 (`lines 178–190`); [`QA_VERIFICATION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/QA_VERIFICATION_ARCHITECTURE.md) §4.3–4.4 (`lines 267–292`); `sec_prototype.py`
- **Phase 1 Req:** [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) §14.2 (`lines 735–760`), `RPT-01`, `SUP-02`
- **Reproduction / Evidence (Post-Stage G):** `ARCHITECTURE_MATRICES.md` §7 (`lines 178–190`), `SEC_` §8.1 (`line 297`), `QA_` §4.3–4.4 (`lines 267–291`), `EXECUTION_` (`line 125`), and `test_22` (`sec_prototype.py`) strictly use the 4 canonical `Asset Audit Verdict` values (`CLEAN`, `DEFECTS_FOUND`, `HAZARD_DETECTED`, `DEFECTS_AND_HAZARDS`) or `null` pre-audit; `XML_SYNTAX_ERROR` and `CIRCULAR_REFERENCE --unexpanded-ast-on-cycle` mappings match across all tables and copy-paste bleed on `RESOURCE_LIMIT_EXCEEDED` was removed (`QA_` line 290).
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

### `CR-02` — `TQ-05` Stripped Bundle Line-Count Divergence & Bundle Header Syntax Drift
- **Severity:** `Major` *(Initial)*
- **Affected Doc & Section:** [`CORE_LAYER_A_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/CORE_LAYER_A_ARCHITECTURE.md) §9.2 (`lines 438–442`); [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md) §6.2 (`lines 276–280`), §7 `PORT-DEC-05` (`line 333`); [`QA_VERIFICATION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/QA_VERIFICATION_ARCHITECTURE.md) (`line 441`)
- **Phase 1 Req:** `PORT-01`, `OUT-01`, `RPT-03`, `BUNDLE-01..03`, `TQ-05`
- **Reproduction / Evidence (Post-Stage G):** `PORTABILITY_` §6.2 Tier 1–4 estimates now match `CORE_` §9.1–9.2 arithmetic (`~2,350` / `~1,860` / `~1,580` / `~220` lines), and regex scan across all docs confirmed `0` hits for `[[bundle-profile` (canonical `<!-- iconography-bundle: ... -->` banner used everywhere).
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

### `CR-03` — Meta-Consumer `pre_authorizations` Flag-Name Drift & Missing Tier 3 Keys
- **Severity:** `Major` *(Initial)*
- **Affected Doc & Section:** [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) §8.1 (`line 309`); [`CORE_LAYER_A_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/CORE_LAYER_A_ARCHITECTURE.md) §2.1 (`lines 130–139`); [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md) §1.2.B (`lines 72–85`); [`QA_VERIFICATION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/QA_VERIFICATION_ARCHITECTURE.md) §7.2
- **Phase 1 Req:** `AUTO-01` (§4.1, §10.1 items 1–9), `MODE-01`, `MODE-03`, `SAFE-01`
- **Reproduction / Evidence (Post-Stage G):** Regex scan confirmed `0` hits for `allow_dtd_strip`; all 4 specs enforce the exact ratified 12-key `pre_authorizations` contract (`10` booleans including `include_machine_report` + `canonical_defect_policy` + `mode_1b_interpretation`).
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

### `CR-04` — `RPT-06` Severity & Classification Conflicts (`ENG-11`, `ENG-12`, `PRES-01` Benign SMIL)
- **Severity:** `Major` *(Initial)*
- **Affected Doc & Section:** [`SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md) §7.1 (`lines 396, 404–406`); [`QA_VERIFICATION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/QA_VERIFICATION_ARCHITECTURE.md) §5.1 (`lines 320–322`); [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) §5.1 (`line 220`); [`ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/ARCHITECTURE.md) §7.1 (`lines 224–226`)
- **Phase 1 Req:** `ENG-11`, `ENG-12`, `PRES-01`, `RPT-06`, `MODE-05`
- **Reproduction / Evidence (Post-Stage G):** Reconciled cleanly across `SVG_`, `QA_`, `SEC_`, `EXECUTION_`, `ARCHITECTURE.md`, and prototypes: `ENG-11` (`<2σ+|offset|` = `Blocking`, `2σ..3σ+|offset|` = `Major`); `ENG-12` `mix-blend-mode` (new=`Blocking`, pre-existing=`Advisory` `PRES-01`); benign visual-only SMIL in existing SVGs (`Advisory` `PRES-01`, `rendering_risk_flag: true`, `quarantine_required: true`, `exit=0`). *(Note: active SMIL XSS CLI `exit=2` vs `exit=3` divergence introduced in Stage G is tracked separately under `CR-07` below.)*
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`** *(active SMIL XSS exit-code split tracked in `CR-07`)*

---

### `CR-05` — `iconography.report.v1` JSON Envelope vs Layer B Script Schema Key & Enum Drift
- **Severity:** `Major` *(Initial)*
- **Affected Doc & Section:** [`QA_VERIFICATION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/QA_VERIFICATION_ARCHITECTURE.md) §7.5; [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md) §1.2.B (`line 90`); [`EXECUTION_TOOLING_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md) §4; [`ARCHITECTURE_MATRICES.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/ARCHITECTURE_MATRICES.md) §9 (`lines 215–223`)
- **Phase 1 Req:** `VER-06`, `RPT-05`, `RPT-06`, `TQ-04`
- **Reproduction / Evidence (Post-Stage G):** Regex scan confirmed `0` occurrences of `diff_covers`, `diff_excludes`, `removed_staging_dir`, `candidate_bytes_or_path`, and `"metrics"`. `diff_mode` includes `"structural-ast-and-line-diff"` everywhere; `scope_covers[]`/`scope_excludes[]`, `ast_summary{}`, 12-key `findings[]`, 9-key `hazards[]`, `removed_dir`, `PORTABILITY_` §1.2.B envelope summary, and `svg_preview_sanitize` re-audit semantics match. *(Non-blocking Phase 3 implementation note: ensure production `iconography/scripts/svg_audit.py` exposes the superset keys `"asset_audit_verdict"`, `"outcome_state"`, `"resolved_baseline"`, `"preview_quarantine_required"`, and `"hazards"[].severity` aligned cleanly between `sec_prototype.py` and `proto_svg_audit.py`, matching `INTEGRATION_AND_COVERAGE_REPORT.md` `ADV-01`.)*
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

### `CR-06` — `Mode 3` Light/Dark CSS Adaptive Option Under `Strict SVG 1.1` vs `Modern Static`
- **Severity:** `Advisory` *(Initial)*
- **Affected Doc & Section:** [`CORE_LAYER_A_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/CORE_LAYER_A_ARCHITECTURE.md) §2.3 (`line 154`); [`SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md) (`L174, L196`); [`ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/ARCHITECTURE.md) §7.1 (`line 224`)
- **Phase 1 Req:** `MODE-03`, `OD-04`, `ENG-08`
- **Reproduction / Evidence (Post-Stage G):** Explicitly adds the Tier 3 interoperability gate requiring two `Strict 1.1` files vs `Profile 2` `Modern Static` upgrade whenever CSS `@media` adaptive light/dark is requested on `Profile 1`.
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

### `CR-07` — Active SMIL XSS Exit Code (`exit 2`) & `error_code` Parity
- **Severity:** `Major` *(Stage G Finding -> Resolved in Stage G.2)*
- **Affected Doc & Section:** [`ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/ARCHITECTURE.md) §7.1 (`line 225`); [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) §5.1 (`line 218`), §5.2 (`line 230`), §8.2 (`line 318`); [`SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md) §7.1 (`line 396`); [`EXECUTION_TOOLING_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md) §5 (`line 254`); [`QA_VERIFICATION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/QA_VERIFICATION_ARCHITECTURE.md) §4.4 (`lines 303–305`); [`ARCHITECTURE_MATRICES.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/ARCHITECTURE_MATRICES.md) §7 & §9 (`line 215`); [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md) §1.2.B (`lines 93–94`); both prototypes
- **Phase 1 Req:** `SAFE-05`, `SUP-02`, `RPT-01`, `TQ-04`
- **Technical Explanation:** Stage G.2 aligned `ARCHITECTURE.md:225`, `SEC_` §5.1/§5.2/§8.2, `SVG_` §7.1 `L396`, and `sec_prototype.py` (`test_08`, `test_21`) with `EXECUTION_` §5 (`L254`), `QA_` §4.4, `MATRICES`, `PORTABILITY_`, and `proto_svg_audit.py`: ALL `SAFE-05` audit hazards (including active SMIL URI/event/accessKey XSS and `<script>`) return **`exit_code = 2`**, **`error_code = None`**, `asset_audit_verdict = "HAZARD_DETECTED"` (or `"DEFECTS_AND_HAZARDS"`) in `svg_audit.py check`, while `svg_stage.py` and `svg_preview_sanitize.py` fail closed at `exit_code = 3`.
- **Reproduction / Evidence (Post-Stage G.2):** Empirically verified on `python -B` via `verify_stage_g_bypasses.py`:
  - `[smil_ws_attr_values] SEC(verdict=HAZARD_DETECTED, exit=2, err=None, haz=2, est=4) | TOOL(status=HAZARD_DETECTED exit=2 err=None haz=2 est=4)`
  - `[script_tag_audit] SEC(verdict=HAZARD_DETECTED, exit=2, err=None, haz=1, est=3) | TOOL(status=HAZARD_DETECTED exit=2 err=None haz=1 est=3)`
- **Required Correction:** Standardize `exit 2, error_code=None` across specs and prototypes for `svg_audit.py check` active SMIL XSS.
- **Re-review Result:** **`RESOLVED — VERIFIED CLOSED`**

---

## 2. Residual Technical Risk Register

| Risk ID | Risk Description | Likelihood / Impact | Owner | Phase 2 / Phase 3 Mitigation |
| :---: | :--- | :---: | :--- | :--- |
| **RSK-01** | Prototype-to-production parity drift when porting `sec_prototype.py` + `proto_svg_*.py` into `iconography/scripts/*.py` | Low / High *(Mitigated in Stage G.2)* | `@security`, `@tooling` | Closed all `SEC-REV-01..10`, `ARCH-REV-01`, and `CR-07` across both suites (`23/23` + `116/116`); Phase 3 porting will unify the superset JSON keys (`outcome_state`, `asset_audit_verdict`, `resolved_baseline`, `preview_quarantine_required`, `hazards[].severity`) per `ADV-01`. |
| **RSK-02** | Custom depth-1 `iconography/` subdirectories (`workflows/`, `operations/`) rejected by closed third-party web `.zip` validators (`Claude.ai` / `Gemini Apps`) despite `agentskills.io` allowance | Medium / Medium | `@portability` | Preserved honest `Not Tested` status; documented Layer C flattening contingency cleanly in `PORT-DEC-01` pending Phase 3 live tests. |
| **RSK-03** | Windows `EXEC=None` host `FS` read/write paths relying on host OS sandbox for NTFS junctions/BOMs | Medium / Medium | `@security`, `@qa-arch` | Enforced explicit lexical `SAFE-07` check + mandatory `SECURITY_UNVERIFIED_NO_PARSER` + host-`FS` disclosure (`VERIFIED_WITH_CAPABILITY_GAPS` cap). |
| **RSK-04** | Layer A token/line creep during Phase 3 authoring exceeding `2,890`-line Lite Bundle cap | Medium / Medium | `@core-arch`, `@portability` | `AC-LA-06` + `PORT-AC-02` automated line/token CI check + reconciled `~2,350`/`~1,860`/`~1,580` Tier 1–4 fallback (`OD-P2-01`). |
| **RSK-05** | `E:\New\svgs\` or Horizon brownfield candidate assets leaking internal paths/metadata if copied unredacted into `tests/fixtures/` (`PRES-04`) | Low / Medium | `@qa-arch`, `@svg-eng` | Enforced strict Phase 3 fixture-selection & `PRES-04` privacy review (`OD-P2-02`) prior to copying external assets. |
