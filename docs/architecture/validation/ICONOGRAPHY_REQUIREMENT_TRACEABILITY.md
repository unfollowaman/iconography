# ICONOGRAPHY — Requirement Traceability Matrix (`77 / 77` Requirements + `OD-01..07`)

**Authoritative Baseline:** [`SPECIFICATION.md`](../../../SPECIFICATION.md) v2.0 (`SHA-256: 2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359`, `77` requirements across `15` families, `OD-01`–`OD-07`)  
**Scope Note:** Layer A instruction rules trace deterministically to file text and cross-layer contract tests; runtime LLM adherence under live model turns is explicitly segregated as `Blocked (Live LLM)` rather than inflated to live behavioral pass. Confirmed unchanged during the `2026-12-25` External Validation Campaign ([`external-validation/final-campaign-report.md`](./external-validation/final-campaign-report.md): `Workstreams A/B/D = BLOCKED`, `Workstream C = NOT_TESTED`).

---

## 1. Ratified Owner Decisions (`7 / 7` Implemented)

| Decision ID | Topic | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`OD-01`** | Five Primary Modes vs `SUP-01..04` | `iconography/SKILL.md` §5; `workflows/*`; `operations/*` | `README.md`, `CHANGELOG.md` | `test_layer_a_inventory_...`; `BM-06`, `BM-07`, `BM-09` | **Verified** *(Static/Layer B)* | Live LLM mode routing `Blocked` |
| **`OD-02`** | Bounded Geometric V1 Scope (`Profiles 1-3`) | `iconography/SKILL.md` §3–4; `references/{svg-engineering,typography}.md` | `README.md`, `SPECIFICATION.md` §16 | `test_bm12_tsx` / `BM-10a,b`, `BM-12e` | **Verified** *(Static/Layer B)* | Live LLM scope refusal `Blocked` |
| **`OD-03`** | Proportional Unrendered Gate (`AUTO-03`) | `iconography/SKILL.md` §4; `workflows/*`; `references/visual-analysis.md` | `SPECIFICATION.md` §19.2 | `BM-10a..c` Layer B clean; `test_cross_layer_contract_tokens_align` (`allow_unrendered_high_risk`) | **Verified** *(Static)* | Live `HasVisualLoop=false` turn `Blocked` |
| **`OD-04`** | Dual Interop Baselines (`Strict 1.1` vs `Modern`) | `iconography/references/svg-engineering.md` §4.1; `iconography/scripts/svg_audit.py` | `iconography/scripts/README.md` | `test_f02_baseline_selection_href_and_symbol_sprite_sheets`; `BM-07c`, `BM-11f` | **Verified in this run** | Cross-renderer legacy rasterizer check `Blocked` |
| **`OD-05`** | Batch Atomicity & Host Honesty (`atomic-all`) | `iconography/workflows/batch-generation.md`; `iconography/scripts/svg_stage.py` | `iconography/scripts/README.md` | `test_halt_before_first_overwrite_and_partial_commit_exit_4`; `appuser uid=1000` rollback | **Verified in this run** | Native Windows/macOS `os.replace` `Blocked` |
| **`OD-06`** | Standalone SVG Editing Only | `iconography/SKILL.md` §3; `iconography/scripts/svg_audit.py` | `README.md`, `CHANGELOG.md` | `BM-11e`, `BM-12e` (`bm11_tsx_host.tsx` -> `TYPE_MISMATCH rc=3`) | **Verified in this run** | Live LLM refusal turn `Blocked` |
| **`OD-07`** | Workspace-Contained Sprite Preservation | `iconography/references/svg-engineering.md` §5; `iconography/scripts/svg_audit.py` | `iconography/scripts/README.md` | `test_cross_file_sprite_resolution_and_cycle`; `BM-11f`, `BM-12c` | **Verified in this run** | Isolated renderer `<use>` waiver `Blocked` |

---

## 2. Complete 77-Requirement Traceability Matrix (`15` Families)

### 2.1 Operating Modes (`MODE-01` – `MODE-05`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`MODE-01`** | Create from Reference (`1A`, `1B-Exact`, `1B-Metaphor`) | `iconography/workflows/create-from-reference.md` | `README.md`, `SKILL.md` §5 | `test_layer_a_inventory_...`; `svg_audit --mode create`; `BM-01`, `BM-02` | **Verified** *(Static/Layer B)* | Live `1A`/`1B` LLM + `VISION` loop `Blocked` |
| **`MODE-02`** | Modify Existing SVG cleanly (`SE-40..44`) | `iconography/workflows/modify-existing-svg.md`; `svg_audit.py` (`diff_svgs`) | `README.md`, `SKILL.md` §5 | `test_diff_detects_text_comments_...`; `BM-04c` (`oob=[]`) | **Verified** *(Layer B diff)* | Live LLM edit & visual diff `Blocked` |
| **`MODE-03`** | Create Variations w/ immutable canonical lock | `iconography/workflows/create-variations.md`; `svg_audit.py` (`outline`) | `README.md`, `SKILL.md` §5 | `BM-05a,c` fixture audits; `outline` CLI probe (`rc=0`) | **Verified** *(Static/Layer B)* | Live `Mode 3` generation + contact sheet `Blocked` |
| **`MODE-04`** | Batch Generation w/ locked contract & pilot | `iconography/workflows/batch-generation.md`; `svg_audit.py` (`batch_check_items`); `svg_stage.py` | `README.md`, `SKILL.md` §5 | `BM-08b,c,d`; `test_outline_and_batch_check_par01` | **Verified** *(Layer B/Stage)* | Live `Mode 4` pilot & `4+4` slicing `Blocked` |
| **`MODE-05`** | Debug & Repair Confirmed Defects only | `iconography/workflows/debug-and-repair.md`; `svg_audit.py` (`--mode repair`) | `README.md`, `SKILL.md` §5 | `BM-06a,b` (`bm06_valid_bloated_legacy` -> `CLEAN`, `bm06_broken` -> `DEFECTS_FOUND`) | **Verified** *(Layer B audit)* | Live `Mode 5` LLM repair + render `Blocked` |

### 2.2 Supporting Capabilities (`SUP-01` – `SUP-04`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`SUP-01`** | Opt-in Optimize (Level 1 lossless vs Level 2 lossy) | `iconography/operations/optimize.md`; `svg_audit.py` (`--mode optimize`) | `README.md`, `SKILL.md` §5 | `SCEN_6_SUP01_OPT` (`rc=0`); `test_cross_layer_contract_tokens_align` (`allow_lossy_optimize`) | **Verified** *(Static/Layer B)* | Live Level 1/2 LLM & render check `Blocked` |
| **`SUP-02`** | Read-only Inspect & Audit (`0` writes, 4 verdicts) | `iconography/operations/inspect-and-audit.md`; `svg_audit.py` (`check`, `batch_check_items`) | `README.md`, `iconography/scripts/README.md` | `BM-07a,b,c,d` (incl. `batch_check_items`); `test_clean_svg_audit_and_envelope_schema` | **Verified in this run** | `CORE`-only manual fallback (`BM-07a` LLM) `Blocked` |
| **`SUP-03`** | Compound Cross-Axis Routing (`Phase 1` first) | `iconography/SKILL.md` §5; `operations/inspect-and-audit.md` §1.3; `references/quality-assurance.md` §6 | `README.md` | `BM-09b` Layer B Phase 1 audit; `compound_phases` contract test | **Verified** *(Static/Phase 1)* | Multi-turn LLM compound execution `Blocked` |
| **`SUP-04`** | Brownfield Exemplar & Design-Token Alignment | `iconography/references/design-language.md` §1–3 | `README.md`, `tests/cases/BM-03.json` | `BM-03a,b,c` exemplar & token schema checks | **Verified** *(Layer B/Schema)* | Live LLM exemplar extraction `Blocked` |

### 2.3 Visual Analysis (`VIS-01` – `VIS-04`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`VIS-01`** | Internal `BLUEPRINT` & visible 5-field Plan | `iconography/references/visual-analysis.md` §4 | `SPECIFICATION.md` §7 | `test_layer_a_inventory_...`; `BM-10` spec | **Verified** *(Static)* | Live LLM plan emission `Blocked` |
| **`VIS-02`** | Normalized `1000`-unit `1B` geometry reconstruction | `iconography/references/visual-analysis.md` §1–3 | `SPECIFICATION.md` §7 | `BM-02a,b,c` PNG hashes verified | **Verified** *(Static/Fixtures)* | Live `VISION=ClosedLoop` + renderer `Blocked` |
| **`VIS-03`** | Scale-appropriate density (`>= 1.0 CSS px` floor) | `iconography/references/svg-engineering.md` §2.4; `svg_audit.py` (`--min-size`) | `SPECIFICATION.md` §7 | `BM-10` spec; `svg_audit.py` structural checks | **Verified** *(Static/Layer B)* | Visual raster legibility at `16px` `Blocked` |
| **`VIS-04`** | Genuine cutouts (opposite winding/`evenodd`; no fake bg) | `iconography/references/svg-engineering.md` §2.3 | `SPECIFICATION.md` §7 | `bm06_broken_multi_defect.svg` defect detection (`BM-06a`) | **Verified** *(Static/Layer B)* | Visual backdrop transparency check `Blocked` |

### 2.4 SVG Engineering Standards (`ENG-01` – `ENG-16`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`ENG-01`** | Strict UTF-8 XML, `xmlns`, conditional `xmlns:xlink` | `references/svg-engineering.md` §2.1; `svg_audit.py` | `iconography/scripts/README.md` | `test_svg_audit.TestIngestionAndEncoding` | **Verified in this run** | None (XML parser scope) |
| **`ENG-02`** | Positive `viewBox`, intrinsic sizing, `<symbol>` rule | `references/svg-engineering.md` §2.1; `svg_audit.py` | `PHASE_3E_F01_F02_REMEDIATION_REPORT.md` | `test_f02_baseline_selection_...`; `BM-12c` | **Verified in this run** | Visual `<use>` render harness `Blocked` |
| **`ENG-03`** | Scale-relative coordinate precision & `1:1` snapping | `references/svg-engineering.md` §2.2 | `SPECIFICATION.md` §8 | `bm06_valid_bloated_legacy.svg` precision invariance (`BM-06b`) | **Verified** *(Static/Layer B)* | `1x` raster crispness inspection `Blocked` |
| **`ENG-04`** | Native primitives, valid `<path d>`, two-arc circles | `references/svg-engineering.md` §2.3; `svg_audit.py` | `SPECIFICATION.md` §8 | `test_svg_audit.TestEngineeringDiffOutlineBatchAndCLI` | **Verified in this run** | Visual arc/curve render check `Blocked` |
| **`ENG-05`** | Opposing winding polarity (`nonzero`) / `evenodd` | `references/svg-engineering.md` §2.3; `svg_audit.py` | `SPECIFICATION.md` §8 | `BM-06a` broken hole detection | **Verified** *(Static/Layer B)* | Rendered cutout verification `Blocked` |
| **`ENG-06`** | Transform restraint (`det != 0`, depth `<=2` new) | `references/svg-engineering.md` §2.2; `svg_audit.py` | `iconography/scripts/README.md` | `test_raster_data_uri_mode_policy_high02_and_polyglot`; `BM-06b` | **Verified in this run** | None (static matrix/depth scope) |
| **`ENG-07`** | Center stroke, `fill="none"`, miter spike & `square` cap | `references/svg-engineering.md` §2.4; `svg_audit.py` | `SPECIFICATION.md` §8 | `bm06_broken_multi_defect.svg` (`BM-06a`) | **Verified in this run** | Visual miter spike check `Blocked` |
| **`ENG-08`** | SVG 1.1 color grammar, `#RRGGBB` / `currentColor` / `var()` | `references/svg-engineering.md` §3.1; `svg_audit.py` | `SPECIFICATION.md` §8 | `test_svg_audit` + `BM-03`/`BM-04` fixtures | **Verified** *(Static/Layer B)* | Multi-theme browser render check `Blocked` |
| **`ENG-09`** | Zero-span `objectBoundingBox` prevention (8 attrs) & stops | `references/svg-engineering.md` §3.2; `svg_audit.py` | `SPECIFICATION.md` §8 | `BM-06a` / `BM-07b` (`OBB_DEGENERATE_TARGET`) | **Verified in this run** | Renderer gradient check `Blocked` |
| **`ENG-10`** | Flat `<clipPath>`, `<mask>` rules & alpha containment | `references/svg-engineering.md` §3.3; `svg_audit.py` | `SPECIFICATION.md` §8 | `BM-10a` (`bm10_profile2_filtered.svg` -> `CLEAN`) | **Verified** *(Static/Layer B)* | Visual mask render check `Blocked` |
| **`ENG-11`** | `Profile 1` `<filter>` ban; `Profiles 2-3` `3σ + |offset|` & `sRGB` | `references/svg-engineering.md` §3.3; `svg_audit.py` | `SPECIFICATION.md` §8 | `test_depth_and_viewport_and_filter_ceilings_med01`; `BM-06a`, `BM-10a` | **Verified in this run** | Visual blur clipping render `Blocked` |
| **`ENG-12`** | Opacity seams & `mix-blend-mode` ban on new elements | `references/svg-engineering.md` §3.3; `svg_audit.py` | `SPECIFICATION.md` §8 | `svg_audit.py` `check --mode create` | **Verified** *(Static/Layer B)* | Visual seam render inspection `Blocked` |
| **`ENG-13`** | `Profile 1` `0` `<text>`; `Profiles 2-3` 10 live `<text>` rules | `references/typography.md` §1–2; `svg_audit.py` | `SPECIFICATION.md` §8 | `BM-10b` (`bm10_profile3_schematic_rtl.svg` -> `CLEAN`), `BM-12f` | **Verified** *(Static/Layer B)* | RTL/fontless glyph shaping render `Blocked` |
| **`ENG-14`** | Unified 5-context ARIA matrix (`graphics-document`, neutral, etc.) | `references/svg-engineering.md` §4.3; `references/typography.md` §3 | `SPECIFICATION.md` §8 | `BM-04c` (`aria-labelledby` preserved), `BM-10b` | **Verified** *(Static/Layer B)* | Screen-reader / DOM runtime check `Blocked` |
| **`ENG-15`** | Presentation-first styling, ASCII `NCName` IDs, typed `#ref` closure | `references/svg-engineering.md` §4.2; `svg_audit.py` | `SPECIFICATION.md` §8 | `test_outline_and_batch_check_par01`; `BM-05c` | **Verified in this run** | Live `Mode 3/4` set generation `Blocked` |
| **`ENG-16`** | Global construct ban & `Strict 1.1` vs `Modern Static` table | `references/svg-engineering.md` §4.1; `svg_audit.py` | `iconography/scripts/README.md` | `test_smil_benign_vs_hostile`; `test_f02_baseline_selection_...` | **Verified in this run** | Legacy rasterizer parity `Blocked` |

### 2.5 Quality Craft & Consistency (`QUAL-01` – `QUAL-03`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`QUAL-01`** | Visual fidelity & semantic completeness (`1B-Exact` 7-tier vs `Metaphor`) | `references/{visual-analysis,quality-assurance}.md` | `SPECIFICATION.md` §9 | `test_layer_a_inventory_...`; `BM-02`, `BM-05` specs | **Verified** *(Static)* | `VISION=ClosedLoop` visual inspect `Blocked` |
| **`QUAL-02`** | Discrete strokes, optical balance, WCAG `>=3:1` / `>=4.5:1` contrast | `references/quality-assurance.md`; `references/design-language.md` §5 | `SPECIFICATION.md` §9 | `test_layer_a_inventory_...`; `BM-01`, `BM-03`, `BM-10` | **Verified** *(Static)* | Visual contrast & balance inspect `Blocked` |
| **`QUAL-03`** | `Mode 3/4` Set Style Contract uniformity & distinct metaphors | `references/design-language.md` §4–5; `workflows/batch-generation.md` | `SPECIFICATION.md` §9 | `BM-03`, `BM-05`, `BM-08` batch-check tests | **Verified** *(Static/Layer B)* | Live uniform-scale contact sheet `Blocked` |

### 2.6 Autonomy & User-Control Gates (`AUTO-01` – `AUTO-04`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`AUTO-01`** | 4-Tier Autonomy & Meta-Consumer 12-key `BLOCKED_PRECONDITION` | `iconography/SKILL.md` §4, §6; `svg_stage.py` | `PLATFORMS.md` §4.2 | `test_cross_layer_contract_tokens_align`; `test_overwrite_requires_explicit_authorization_...` | **Verified** *(Static/Stage)* | Live LLM pause turn `Blocked` |
| **`AUTO-02`** | Underspecified single-asset defaults (`24x24`, `2px`, `#RRGGBB`) + disclosure | `iconography/SKILL.md` §4; `workflows/create-from-reference.md` | `SPECIFICATION.md` §10 | `test_layer_a_inventory_...`; `BM-01a` | **Verified** *(Static)* | Live `1A` default turn `Blocked` |
| **`AUTO-03`** | Proportional unrendered high-risk pause when `HasVisualLoop=false` | `iconography/SKILL.md` §4; `workflows/*`; `references/visual-analysis.md` | `SPECIFICATION.md` §10, §19.2 | `test_cross_layer_contract_tokens_align` (`allow_unrendered_high_risk`) | **Verified** *(Static)* | Live unrendered gate turn `Blocked` |
| **`AUTO-04`** | Clear V1 scope refusal + valid `.svg` / `PORT-03` alternative | `iconography/SKILL.md` §3; `references/typography.md` §1 | `README.md`, `SPECIFICATION.md` §10 | `BM-12e` (`bm11_tsx_host.tsx`); Tier 4 rules | **Verified** *(Static/Layer B)* | Live refusal response turn `Blocked` |

### 2.7 Error Handling & Batch Isolation (`ERR-01` – `ERR-03`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`ERR-01`** | Fail-closed parser/renderer errors; no permissive fallback | `svg_audit.py`; `svg_preview_sanitize.py`; `svg_stage.py` | `iconography/scripts/README.md` | `BM-11a` (`DTD_FORBIDDEN`), `test_scripts_handlers_...` | **Verified in this run** | External renderer error handling `Blocked` |
| **`ERR-02`** | Preserve valid unsupported features (`SMIL`, CSS vars, fonts) w/ gap note | `references/quality-assurance.md`; `svg_audit.py` | `SPECIFICATION.md` §11 | `test_smil_benign_vs_hostile`; `BM-12f` | **Verified** *(Static/Layer B)* | Live degraded/fontless renderer `Blocked` |
| **`ERR-03`** | `Halt-Before-First-Overwrite`, `atomic-all` vs partial, honest rollback | `workflows/batch-generation.md`; `svg_stage.py` | `iconography/scripts/README.md` | `BM-08b,c,d`; `appuser uid=1000` `0o555` rollback | **Verified in this run** | Windows/macOS `os.replace()` rollback `Blocked` |

### 2.8 Cross-Platform Portability (`PORT-01` – `PORT-04`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`PORT-01`** | Zero mandatory deps; `CORE=AlwaysPresent` runs all Layer A flows | `iconography/SKILL.md` §2; `dist/iconography-lite.md` | `README.md`, `PLATFORMS.md` | `test_layer_a_inventory_...`; `test_all_five_lite_tiers_...` | **Verified** *(Static/Package)* | Live `CORE`-only LLM turn `Blocked` |
| **`PORT-02`** | Orthogonal 6-axis capability adaptation | `iconography/SKILL.md` §2; `references/quality-assurance.md` §3 | `PLATFORMS.md` §2 | `test_cross_layer_contract_tokens_align`; `BM-12` | **Verified** *(Static)* | Live asymmetric host runs `Blocked` |
| **`PORT-03`** | SVG-primary; optional companion `.png`/`.webp` w/ magic validation | `svg_stage.py` (`--allow-companion-raster`); `SKILL.md` §3 | `iconography/scripts/README.md` | `test_companion_raster_and_allow_preserved_hazards_par03` | **Verified in this run** | External raster generation `Blocked` |
| **`PORT-04`** | Bounded retry budget & live write-withholding (`REFINEMENT_LIMIT_REACHED`) | `references/quality-assurance.md` §5; `workflows/*` | `SPECIFICATION.md` §12 | `test_cross_layer_contract_tokens_align`; `BM-12d` | **Verified** *(Static/Schema)* | Live retry loop exhaustion `Blocked` |

### 2.9 Execution Discovery & Qualification (`EXEC-01` – `EXEC-04`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`EXEC-01`** | Session tool introspection first; zero probes when `EXEC=None` & `RENDER=None` | `iconography/SKILL.md` §2 | `SPECIFICATION.md` §12 | `test_layer_a_inventory_...`; `BM-01` | **Verified** *(Static)* | Live zero-probe host trace `Blocked` |
| **`EXEC-02`** | Lazy OS-neutral runtime checks (`isjunction`/Expat) | `iconography/SKILL.md` §2; `svg_audit.py` | `iconography/scripts/README.md` | `context.runtime_capabilities` test in `test_clean_svg_audit_...` | **Verified in this run** | Windows/macOS live probe `Blocked` |
| **`EXEC-03`** | Smoke qualification & broken/fontless downgrade | `references/quality-assurance.md`; `iconography/scripts/README.md` | `SPECIFICATION.md` §12 | `convert` negative delegate probe (`rc=1` on Linux) | **Verified** *(Linux probe)* | Live `SpecCompliant` engine smoke `Blocked` |
| **`EXEC-04`** | Stdlib-only offline execution; zero `pip`/localhost/network calls | `iconography/scripts/*.py` | `iconography/scripts/README.md` | AST import audit (`non_stdlib=[]`, `net_or_urllib=['urllib']` `parse` only) | **Verified in this run** | None (code scope) |

### 2.10 Safety & Parser/Preview Hardening (`SAFE-01` – `SAFE-07`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`SAFE-01`** | Fail-closed Expat DTD/XXE/entity block & allowlist strip | `svg_audit.py`; `references/quality-assurance.md` | `iconography/scripts/README.md` | `test_svg_audit.TestIngestionAndEncoding`; `BM-11a` | **Verified in this run** | None |
| **`SAFE-02`** | 22 finite ceilings & DAG expansion/cycle aborts | `svg_audit.py` | `iconography/scripts/README.md` | `test_svg_audit.TestResourceCeilingsAndGraphDP`; `BM-11b` | **Verified in this run** | None |
| **`SAFE-03`** | Isolated OS-temp `sanitized-copy` preview & `EXEC=None` block | `svg_preview_sanitize.py`; `SKILL.md` §2; `quality-assurance.md` | `iconography/scripts/README.md` | `test_svg_preview_sanitize.py` (all 12 tests pass); `BM-11c` | **Verified in this run** | Live `InteractiveDOM` host test `Blocked` |
| **`SAFE-04`** | Strict new-output allowlist (zero `<script>`, SMIL, `data:`, `CDATA`, external URI) | `references/svg-engineering.md` §4.1; `svg_audit.py` | `iconography/scripts/README.md` | `test_raster_data_uri_mode_policy_high02_and_polyglot`; `test_smil_benign_vs_hostile` | **Verified in this run** | None |
| **`SAFE-05`** | Case-insensitive URI/CSS/SMIL/CDATA breakout/`OD-07` hazard scan | `svg_audit.py`; `operations/inspect-and-audit.md` | `iconography/scripts/README.md` | `test_svg_audit.TestSecurityHazardsAndCDATA`; `BM-11c,f` | **Verified in this run** | None |
| **`SAFE-06`** | Strictly zero `<image>` elements in newly created SVGs | `references/svg-engineering.md` §4.1; `svg_audit.py` (`NEW_OUTPUT_MODES`) | `iconography/scripts/README.md` | `test_raster_data_uri_mode_policy_high02_and_polyglot` | **Verified in this run** | None |
| **`SAFE-07`** | Workspace containment, reserved names, trailing ws, symlinks/junctions | `svg_audit.py` (`F-01` patched); `svg_stage.py` | `PHASE_3E_F01_F02_REMEDIATION_REPORT.md` | `test_f01_trailing_whitespace_...`; `BM-11d`; `appuser` CLI probe | **Verified** *(Linux + mocked `nt`)* | Native Windows NTFS junction/UNC `Blocked` |

### 2.11 Preservation & Write Safety (`PRES-01` – `PRES-04`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`PRES-01`** | Preserve valid sprites/benign rasters/SMIL; quarantine hazards | `references/svg-engineering.md` §5; `svg_audit.py` | `iconography/scripts/README.md` | `test_legacy_benign_cdata_...`; `test_companion_raster_...` | **Verified in this run** | Live Tier 3 stripping turn `Blocked` |
| **`PRES-02`** | Preserve External Coupling Contracts & formatting verbatim (`diff`) | `references/svg-engineering.md` §5; `workflows/modify-existing-svg.md`; `svg_audit.py` | `iconography/scripts/README.md` | `test_diff_detects_...`; `BM-04c`; `BM-06b` | **Verified in this run** | Live `Mode 2` edit turn `Blocked` |
| **`PRES-03`** | Non-destructive defaults, TOCTOU SHA-256 & `os.replace()` staging | `svg_stage.py`; `workflows/*` | `iconography/scripts/README.md` | `test_overwrite_requires_explicit_authorization_...`; `appuser` rollback | **Verified in this run** | Windows/macOS `os.replace()` `Blocked` |
| **`PRES-04`** | Advisory reporting of raster share & metadata paths without silent strip | `references/quality-assurance.md`; `svg_audit.py` | `PHASE_3E_SUBCASE_EXECUTION_MATRIX.md` | `BM-07a` (`bm07_clean_pres04.svg` -> `CLEAN` w/ advisory) | **Verified in this run** | Live `CORE` token/metadata turn `Blocked` |

### 2.12 Input Integrity & Conflict Resolution (`INP-01` – `INP-03`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`INP-01`** | Byte magic-byte sniff, UTF-8/UTF-16 BOM decode, binary/`.tsx` block | `svg_audit.py`; `iconography/SKILL.md` §3 | `iconography/scripts/README.md` | `test_svg_audit.TestIngestionAndEncoding`; `BM-11e` | **Verified in this run** | Native `EXEC=None` BOM host limit `Blocked` |
| **`INP-02`** | Descending conflict precedence & Tier 3 pause on contradiction | `iconography/SKILL.md` §4; `references/design-language.md` §1.4 | `SPECIFICATION.md` §13 | `test_layer_a_inventory_...` | **Verified** *(Static)* | Live LLM conflict resolution `Blocked` |
| **`INP-03`** | Pause/clarify coarse, blurred, or multi-target `1B` inputs | `references/visual-analysis.md` §3.1; `workflows/create-from-reference.md` §1 | `SPECIFICATION.md` §13 | `BM-02c` fixture hash verified (`allow_coarse_1b` contract aligned) | **Verified** *(Static/Contract)* | Live `INP-03` vision gate `Blocked` |

### 2.13 Output Expectations & Manifests (`OUT-01` – `OUT-04`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`OUT-01`** | Untruncated valid SVG delivery & phased `FS=None` slicing | `iconography/SKILL.md` §2; `workflows/batch-generation.md` §2 | `SPECIFICATION.md` §14 | `test_layer_a_inventory_...`; `BM-08e` schema | **Verified** *(Static)* | Live phased `4+4` LLM slicing `Blocked` |
| **`OUT-02`** | Strict enforcement of `Profile 1`, `Profile 2`, `Profile 3` boundaries | `iconography/SKILL.md` §4; `svg_audit.py` (`--profile p1|p2|p3`) | `SPECIFICATION.md` §14 | `BM-10a,b,c`, `BM-12f` | **Verified in this run** | Live profile-upgrade LLM prompt `Blocked` |
| **`OUT-03`** | 1:1 `Batch/Variant Manifest` & exact disk/emission status tokens | `workflows/{create-variations,batch-generation}.md`; `svg_stage.py` | `iconography/scripts/README.md` | `test_svg_stage.py` (`OUT-03` ledger tokens); `BM-08b,c,d` | **Verified in this run** | Live `FS=None` chat ledger `Blocked` |
| **`OUT-04`** | Token traceability table (`Source Token -> Value -> Element/Attr`) | `references/design-language.md` §3.3; `references/quality-assurance.md` §6 | `SPECIFICATION.md` §14 | `BM-03c` (`bm03_tokens.json` schema + `token_traceability` key) | **Verified** *(Static/Schema)* | Live LLM token table emission `Blocked` |

### 2.14 Verification Process Gates (`VER-01` – `VER-06`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`VER-01`** | Post-final-artifact currency (`STALE_EDITED` invalidation) | `references/quality-assurance.md` §1.2; `workflows/*` | `SPECIFICATION.md` §14 | `test_layer_a_inventory_...` | **Verified** *(Static)* | Live multi-pass LLM state `Blocked` |
| **`VER-02`** | Capability-aware syntax/structural audit (`[tool-backed\|partial\|manual]`) | `references/quality-assurance.md` §2–3; `svg_audit.py` | `iconography/scripts/README.md` | `test_clean_svg_audit_and_envelope_schema` | **Verified in this run** | Live `CORE`-only LLM audit `Blocked` |
| **`VER-03`** | Live render check, non-empty pixel check, `<symbol>` & `OD-07` waivers | `references/quality-assurance.md` §2–3; `iconography/scripts/README.md` | `PLATFORMS.md` §6 | `BM-12c,f` static audit + `convert` negative probe (`rc=1`) | **Blocked** *(Renderer)* | `resvg`/`rsvg-convert`/Chromium absent |
| **`VER-04`** | Visual inspection (`HasVisualLoop`) at min/max sizes over light/dark | `references/quality-assurance.md` §2–3 | `SPECIFICATION.md` §14 | Layer A spec aligned; `HasVisualLoop=false` degrades cleanly | **Blocked** *(Renderer + VLM)* | Qualified renderer + `ClosedLoop` VLM absent |
| **`VER-05`** | 100% sibling audit & uniform-scale sheet (`batch-verified` vs `structurally-`) | `references/quality-assurance.md` §3; `svg_audit.py` (`batch-check`) | `iconography/scripts/README.md` | `test_outline_and_batch_check_par01`; `BM-08` | **Verified** *(Structural)* | Uniform visual contact sheet `Blocked` |
| **`VER-06`** | Baseline diff (`structural-ast-and-line-diff`) & `modification-scoped` claim | `references/quality-assurance.md` §3; `svg_audit.py` (`diff_svgs`) | `iconography/scripts/README.md` | `test_diff_detects_...`; `BM-04c` | **Verified** *(Layer B diff)* | Visual before/after inspection `Blocked` |

### 2.15 Evidence-Gated Delivery Reporting (`RPT-01` – `RPT-06`)

| Req ID | Requirement Summary | Implementation Location | Documentation Location | Test / Evidence | Status | Unresolved Limitation |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **`RPT-01`** | 5 Outcome States + 4 `Asset Audit Verdicts` + Meta-Consumer fields | `iconography/SKILL.md` §6; `references/quality-assurance.md` §3; `svg_audit.py` | `PLATFORMS.md`, `tests/benchmark_harness.py` | `test_cross_layer_contract_tokens_align`; `validate_report_envelope()` | **Verified** *(Static/Layer B)* | Live LLM verdict discipline `Blocked` |
| **`RPT-02`** | Evidence-gated claim assertions (post-final-artifact scope) | `references/quality-assurance.md` §3; `tests/benchmark_harness.py` | `SPECIFICATION.md` §14 | `validate_report_envelope()` (`claims[]` schema) | **Verified** *(Static/Schema)* | Live LLM claim audit `Blocked` |
| **`RPT-03`** | Consolidated `Unverified / Not Run` + bundle-omission disclosure | `iconography/SKILL.md` §1, §6; `references/quality-assurance.md` §3, §6 | `PLATFORMS.md` §3.3 | `test_all_five_lite_tiers_...` (Tiers 0..4 banners) | **Verified** *(Static/Package)* | Live LLM disclosure audit `Blocked` |
| **`RPT-04`** | Ban on fabricating render/visual/diff claims or pixel-metric proxies | `references/quality-assurance.md` §1; `iconography/SKILL.md` §6 | `SPECIFICATION.md` §14 | `test_layer_a_inventory_...` | **Verified** *(Static)* | Live adversarial claim test `Blocked` |
| **`RPT-05`** | Dual-density `Mode A` (3-field plain English) vs `Mode B` vs `report.v1` | `iconography/SKILL.md` §6; `references/quality-assurance.md` §6 | `PLATFORMS.md` §4.2 | `test_cross_layer_contract_tokens_align`; `benchmark_harness.py` | **Verified** *(Static/Schema)* | Live UX density audit `Blocked` |
| **`RPT-06`** | Pinpoint `Blocking`/`Major`/`Advisory` findings + `rendering_risk_flag` | `references/quality-assurance.md` §5; `operations/inspect-and-audit.md`; `svg_audit.py` | `iconography/scripts/README.md` | `test_clean_svg_audit_and_envelope_schema` (`findings[]` keys) | **Verified in this run** | Live unrendered risk-flag LLM emit `Blocked` |
