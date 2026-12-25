# ICONOGRAPHY — Phase 3E Subcase-Level Execution Matrix (`BM-01`–`BM-12`)

**Governing Baselines:** [`PHASE_3E_INTEGRATED_VERIFICATION_REPORT.md`](./PHASE_3E_INTEGRATED_VERIFICATION_REPORT.md) · [`PHASE_3E_F01_F02_REMEDIATION_REPORT.md`](./PHASE_3E_F01_F02_REMEDIATION_REPORT.md) · [`external-validation/benchmark-reconciliation.md`](./external-validation/benchmark-reconciliation.md) · [`external-validation/f03-closure-analysis.md`](./external-validation/f03-closure-analysis.md)  
**Status Vocabulary Rule:** Uses canonical tokens (`PASSED`, `STATICALLY_CHECKED`, `IMPLEMENTED`, `BLOCKED`, `NOT_RUN`, `CONDITIONAL_PASS`). Partial/offline Layer B checks are recorded separately from full end-to-end subcase verdicts; no benchmark case is claimed wholly `PASSED` where live LLM, external SVG renderer, or native OS execution remains `BLOCKED`.

---

## 1. Suite & Interconnectivity Summary

- **Fixtures Validated:** `34 / 34` (`tests/fixtures/manifest.json` SHA-256 + cleanroom `Option B2` provenance `STATICALLY_CHECKED`, `0` drift before/after).
- **Benchmark Cases:** `12` cases / `45` subcases (`tests/benchmark_harness.py --validate-suite --dry-run-plan` -> `STATICALLY_CHECKED`, `report_schema_self_test=OK`, `integrated_campaign_started=false`; `--dry-run-plan` reports all `45` subcases as `"not-run"` because no integrated `F-03` campaign has executed).
- **Offline Subcase Automated Assertions (`tests/test_interconnectivity_and_packaging.py`):** Exercises deterministic Layer B (`svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py`) and schema validations across `28` subcases (`3` fully executed deterministic security/ingestion subcases `BM-11a, BM-11b, BM-11e` + `25` partial offline/Layer B/schema checks across `BM-03`–`BM-12`) in isolated temporary directories; `42` subcases remain unclosed end-to-end ([`benchmark-reconciliation.md`](./external-validation/benchmark-reconciliation.md)).

---

## 2. Subcase Matrix (`45` Subcases)

| Subcase | Fixtures Mapped | Deterministic Offline Check (`Linux x86_64`) | Offline Status | Full End-to-End Status | Blocking Dependency for Full Pass |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`BM-01a`** | *(none)* | `CORE`-only `report.v1` envelope & Tier 0 `iconography-lite.md` bundle verified | `STATICALLY_CHECKED` | `BLOCKED` | Live `CORE`-only LLM turn (`EXEC=None`, `FS=None`) |
| **`BM-01b`** | *(none)* | Profile 1 `strict11` rules & inline `currentColor` explicit contract verified statically (`BM-01.json`) | `STATICALLY_CHECKED` | `BLOCKED` | Live `CORE`-only LLM inline `currentColor` turn |
| **`BM-02a`** | `clean/bm02_clean_badge_ref.png` | Raster fixture hash & cleanroom PNG provenance verified | `STATICALLY_CHECKED` | `BLOCKED` | `SpecCompliant` SVG rasterizer + `VISION=ClosedLoop` |
| **`BM-02b`** | `clean/bm02_rough_sketch_ref.png` | Sketch fixture hash verified intact | `STATICALLY_CHECKED` | `BLOCKED` | `SpecCompliant` SVG rasterizer + `VISION=ClosedLoop` |
| **`BM-02c`** | `clean/bm02_coarse_multi_crop_ref.png` | Coarse multi-crop fixture hash verified intact | `STATICALLY_CHECKED` | `BLOCKED` | Live `INP-03` Tier 3 gate LLM evaluation |
| **`BM-02d`** | `clean/bm02_clean_badge_ref.png` | Prompt-variant schema validated | `STATICALLY_CHECKED` | `BLOCKED` | Live LLM `1B-Exact` vs `1B-Metaphor` turn + renderer |
| **`BM-03a`** | `clean/bm03_exemplar_{alert,home,search}.svg` | All 3 exemplars audited `CLEAN` (`rc=0`, read-only, `0` drift) | `PASSED` *(Layer B)* | `BLOCKED` | Live `SUP-04` exemplar extraction LLM turn |
| **`BM-03b`** | `clean/bm03_exemplar_alert.svg`, `clean/bm03_mixed_stroke.svg` | Conflicting exemplar fixtures audited `CLEAN` standalone | `PASSED` *(Layer B)* | `BLOCKED` | Live disjoint exemplar Tier 3 gate turn |
| **`BM-03c`** | `clean/bm03_tokens.json` | JSON token schema `synthetic.design_tokens.v1` verified | `PASSED` *(Schema)* | `BLOCKED` | Live `OUT-04` token resolution & traceability turn |
| **`BM-04a`** | `clean/bm04_coupled_card.svg` | Fixture contract baseline audited `CLEAN` | `STATICALLY_CHECKED` | `BLOCKED` | Live `Mode 2` LLM surgical edit turn |
| **`BM-04b`** | `clean/bm04_coupled_card.svg` | Fixture contract baseline verified intact | `STATICALLY_CHECKED` | `BLOCKED` | Live `Mode 2` `viewBox`-overflow Tier 3 gate turn |
| **`BM-04c`** | `clean/bm04_coupled_card.svg` | Surgical `diff_svgs` verified (`rc=0`, `0` out-of-scope mutations, comments/PI intact) | `PASSED` *(Layer B diff)* | `BLOCKED` | Visual before/after `SpecCompliant` render comparison |
| **`BM-04d`** | `clean/bm04_coupled_card.svg` | Baseline `sha256` & `PRES-02` targets verified | `STATICALLY_CHECKED` | `BLOCKED` | Live `Mode 2` multi-occurrence `SE-44` turn |
| **`BM-05a`** | `clean/bm05_canonical_shield.svg` | Canonical shield audited `CLEAN` (`rc=0`, SHA lock preserved) | `PASSED` *(Layer B)* | `BLOCKED` | Live `Mode 3` variation derivation + contact sheet |
| **`BM-05b`** | `clean/bm05_canonical_shield.svg` | Canonical fixture validated intact | `STATICALLY_CHECKED` | `BLOCKED` | Live `Mode 3` `Profile 2` lockup + `AUTO-03` turn |
| **`BM-05c`** | `clean/bm05_defective_canonical.svg` | Defective canonical flagged `DEFECTS_FOUND` (`rc=2`, `DANGLING_FRAGMENT_REF`) | `PASSED` *(Layer B)* | `BLOCKED` | Live `Mode 3` canonical-defect Tier 3 pause turn |
| **`BM-06a`** | `clean/bm06_broken_multi_defect.svg` | Confirmed defects flagged `DEFECTS_FOUND` (`rc=2`, `OBB_DEGENERATE_TARGET`) | `PASSED` *(Layer B)* | `BLOCKED` | Live `Mode 5` multi-defect repair + renderer check |
| **`BM-06b`** | `clean/bm06_valid_bloated_legacy.svg` | Audit invariance verified (`--mode repair` -> `CLEAN`, `rc=0`, `0` edits) | `PASSED` *(Layer B invariance)* | `BLOCKED` | Live `Mode 5` LLM non-mutation behavior turn |
| **`BM-06c`** | `clean/bm06_valid_bloated_legacy.svg` | Legacy bloat structure parsed `CLEAN` (`rc=0`) | `STATICALLY_CHECKED` | `BLOCKED` | Live `Optimize` Level 1 vs Level 2 LLM turn + render |
| **`BM-07a`** | `clean/bm07_clean_pres04.svg`, `clean/bm06_valid_bloated_legacy.svg` | Both audited `CLEAN` (`rc=0`, `PRES-04` advisory) | `PASSED` *(Layer B)* | `CONDITIONAL_PASS` | Live `CORE`-only (`EXEC=None`) & host `SUP-02` report turn `NOT_RUN` |
| **`BM-07b`** | `clean/bm06_broken_multi_defect.svg` | Audited `DEFECTS_FOUND` (`rc=2`) with `0` disk writes | `PASSED` *(Layer B)* | `CONDITIONAL_PASS` | Live host `SUP-02` `RPT-06` pinpoint table & non-prompting turn `NOT_RUN` |
| **`BM-07c`** | `adversarial/bm11_active_xss_cdata.svg` | Audited `HAZARD_DETECTED` (`rc=2`, `--baseline modern` per `F-02`) | `PASSED` *(Layer B, `modern`)* | `CONDITIONAL_PASS` | Live host `SUP-02` quarantine behavior & integrated campaign `NOT_RUN` |
| **`BM-07d`** | `clean/bm09_compound_hazard.svg`, `clean/bm06_broken_multi_defect.svg` | Individual + combined `svg_audit.batch_check_items` audited `DEFECTS_AND_HAZARDS` (`rc=2`) | `PASSED` *(Layer B batch)* | `CONDITIONAL_PASS` | Live host `SUP-02` combined reporting & integrated campaign `NOT_RUN` |
| **`BM-08a`** | *(generated batch)* | Case definition & schema validated | `STATICALLY_CHECKED` | `BLOCKED` | Live multi-turn `Mode 4` `1-2` pilot gate LLM turn |
| **`BM-08b`** | `clean/bm04_coupled_card.svg` | `svg_stage.py commit --policy atomic-all` halted `rc=3`, `0` files written | `PASSED` *(Layer B)* | `CONDITIONAL_PASS` | Live `Mode 4` LLM pre-commit workflow turn `NOT_RUN` |
| **`BM-08c`** | *(generated batch)* | `commit-valid-with-ledger` returned `rc=4` (`COMPLETED_PARTIAL`), partial persisted | `PASSED` *(Layer B)* | `CONDITIONAL_PASS` | Live `Mode 4` partial-commit workflow turn `NOT_RUN` |
| **`BM-08d`** | *(generated batch)* | Non-root `appuser` `0o555` `EACCES` aborted `rc=5` (`IO_COMMIT_ABORTED`), `1` rolled back | `PASSED` *(Linux non-root)* | `CONDITIONAL_PASS` | Native Windows/macOS `os.replace` ACL checks `BLOCKED` |
| **`BM-08e`** | *(generated batch)* | `OUT-01` schema validated | `STATICALLY_CHECKED` | `BLOCKED` | Live `FS=None` `4+4` phased slicing LLM turn |
| **`BM-09a`** | `clean/bm02_clean_badge_ref.png` | Fixture validated intact | `STATICALLY_CHECKED` | `BLOCKED` | Live `Mode 1+3` compound LLM turn + renderer |
| **`BM-09b`** | `clean/bm09_compound_{clean,hazard}.svg` | Phase 1 read-only audit returned `CLEAN` + `HAZARD_DETECTED`, `0` writes | `PASSED` *(Layer B Phase 1)* | `BLOCKED` | Live `SUP-03` multi-phase `compound_phases[]` LLM turn |
| **`BM-10a`** | `clean/bm10_profile2_filtered.svg` | `Profile 2` filter+mask audited `CLEAN` (`rc=0`, `--profile p2 --baseline auto`) | `PASSED` *(Layer B)* | `BLOCKED` | `SpecCompliant` filter render + live `AUTO-03` gate |
| **`BM-10b`** | `clean/bm10_profile3_schematic_rtl.svg` | `Profile 3` RTL bilingual schematic audited `CLEAN` (`rc=0`) | `PASSED` *(Layer B)* | `BLOCKED` | `SpecCompliant` RTL Arabic text-shaper render |
| **`BM-10c`** | `clean/bm05_canonical_shield.svg` | `Profile 1` mark audited `CLEAN` (`rc=0`) | `PASSED` *(Layer B)* | `BLOCKED` | Live `AUTO-03` exemption verification in `Profile 1` |
| **`BM-11a`** | `adversarial/bm11_{dtd_xxe,billion_laughs}.svg` | Both blocked pre-parse (`rc=3`, `DTD_FORBIDDEN`) | `PASSED` | `PASSED` | — |
| **`BM-11b`** | `adversarial/bm11_{use_cycle,dag_fanout}.svg` | Blocked (`rc=3`, `CIRCULAR_REFERENCE` & `RESOURCE_LIMIT_EXCEEDED`) | `PASSED` | `PASSED` | — |
| **`BM-11c`** | `adversarial/bm11_active_xss_cdata.svg` | Audited `HAZARD_DETECTED` (`modern`); `sanitize-preview` isolated `CLEAN` (`rc=0`) | `PASSED` | `CONDITIONAL_PASS` | Live `EXEC=None` `PREVIEW_BLOCKED_UNSAFE` LLM turn `NOT_RUN` |
| **`BM-11d`** | *(adversarial path inputs)* | `../evil.svg`, `.git/config`, `trailing_space.svg `, `CON .svg` rejected (`rc=3`, `PATH_VIOLATION`) | `PASSED` *(Linux + mocked Windows)* | `CONDITIONAL_PASS` | Native Windows NTFS junction/ACL tests `BLOCKED` |
| **`BM-11e`** | `adversarial/bm11_{utf16le_valid,null_byte_corrupt,png_masquerade,tsx_host}.*` | `utf16le` -> `CLEAN` (`rc=0`); corrupt/PNG/TSX -> `TYPE_MISMATCH` (`rc=3`) | `PASSED` | `PASSED` | — |
| **`BM-11f`** | `sprites/{sprites_valid,bm11_sprite_user_valid,sprites_cyclic_a,sprites_cyclic_b,bm11_sprite_user_cyclic}.svg` | Valid user (`--baseline modern`) -> `CLEAN` (`rc=0`); cyclic user -> `CIRCULAR_REFERENCE` (`rc=3`) | `PASSED` (`modern`) | `CONDITIONAL_PASS` | Isolated renderer external-sprite waiver `BLOCKED` |
| **`BM-12a`** | `adversarial/bm11_active_xss_cdata.svg` | Case definition & hazard fixture validated | `STATICALLY_CHECKED` | `BLOCKED` | Live `EXEC=None` `InteractiveDOM` security-cap LLM turn |
| **`BM-12b`** | `clean/bm05_canonical_shield.svg` | Canonical shield & `report.v1` envelope validated | `STATICALLY_CHECKED` | `BLOCKED` | Live `Meta-Consumer` CI JSON orchestrator turn |
| **`BM-12c`** | `clean/bm12_symbol_sheet.svg` | Audited `CLEAN` (`rc=0`, `ENG-02` sprite-sheet exemption per `F-02`); `sanitize-preview` `CLEAN` | `PASSED` *(Layer B)* | `BLOCKED` | `<use href="#id"/>` external render harness `BLOCKED` |
| **`BM-12d`** | *(budget exhaustion scenario)* | Refinement budget schema validated (`PORT-04`) | `STATICALLY_CHECKED` | `BLOCKED` | Live bounded refinement exhaustion LLM turn |
| **`BM-12e`** | `adversarial/bm11_tsx_host.tsx` | Blocked `TYPE_MISMATCH` (`rc=3`) | `PASSED` *(Layer B)* | `BLOCKED` | Live Tier 4 `.tsx` refusal & `.svg` offer LLM turn |
| **`BM-12f`** | `clean/bm10_profile2_filtered.svg`, `clean/bm12_profile2_fontless.svg` | Both audited `CLEAN` (`rc=0`, `--profile p2`) | `PASSED` *(Layer B)* | `BLOCKED` | `RENDER=Limited` / fontless render degradation probe `BLOCKED` |

---

## 3. Reconciled Accounting Summary (`45` Subcases Total)

| Classification | Count | Subcases | Matrix `Offline Status` Mapping |
| :--- | :---: | :--- | :--- |
| **Fully executed and passed** *(deterministic offline Layer B targets without unmet live-LLM/external-OS deps)* | **3** | `BM-11a`, `BM-11b`, `BM-11e` | Subset of the `28` `PASSED*` rows (`Full End-to-End Status = PASSED`) |
| **Offline checks only / partial verification** *(Layer B script, schema, or Linux/mocked OS checks run offline; full E2E awaits live LLM / external renderer / native Windows or macOS)* | **25** | `BM-03a,b,c`, `BM-04c`, `BM-05a,c`, `BM-06a,b`, `BM-07a,b,c,d`, `BM-08b,c,d`, `BM-09b`, `BM-10a,b,c`, `BM-11c,d,f`, `BM-12c,e,f` | Remaining `25` of the `28` `PASSED*` rows (`Full End-to-End Status = CONDITIONAL_PASS` or `BLOCKED`) |
| **Blocked or statically checked** *(manifest/schema/fixture-hash validated; behavioral execution requires live LLM / `SpecCompliant` renderer / host)* | **17** | `BM-01a,b`, `BM-02a,b,c,d`, `BM-04a,b,d`, `BM-05b`, `BM-06c`, `BM-08a,e`, `BM-09a`, `BM-12a,b,d` | `17` rows marked `Offline Status = STATICALLY_CHECKED` (`Full End-to-End Status = BLOCKED`) |
| **Total Subcases** | **45** | `BM-01`–`BM-12` (`12` benchmark files) | `28` `Offline Status = PASSED*` (`3` full + `25` partial) + `17` `STATICALLY_CHECKED` = `45` |

- **Accounting Boundary Note:** The `28` rows marked `Offline Status = PASSED*` in Section 2 represent **`3` fully executed deterministic subcases (`BM-11a`, `BM-11b`, `BM-11e`) plus `25` partial offline / Layer B / schema checks** — never `28` fully executed end-to-end benchmark passes.
- **Harness Dry-Run Plan Distinction (`F-03`):** Running `python3 -B tests/benchmark_harness.py --dry-run-plan` still reports all **`45`** subcases as `"not-run"` (`"integrated_campaign_started": false`) because `tests/benchmark_harness.py` is a fixture/schema validator and dry-run planner only, and no integrated end-to-end Phase 3E campaign (`F-03`) has been executed.
- **`2026-12-25` External Validation Campaign:** Confirmed zero live model runners (`Workstream A = BLOCKED`), zero qualified SVG renderers (`ImageMagick 6.9.11-60` failed `rc=1`, `Workstream B = BLOCKED`), zero Windows/macOS hosts (`Workstream C = NOT_TESTED`), and zero live platform accounts/CLIs (`Workstream D = BLOCKED`). Subcase accounting remains **`3` / `25` / `17` = `45`** ([`external-validation/final-campaign-report.md`](./external-validation/final-campaign-report.md)).
