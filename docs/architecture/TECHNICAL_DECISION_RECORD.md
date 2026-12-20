# ICONOGRAPHY — Phase 2 Technical Decision Record (`TQ-01`–`TQ-09`)

**Role:** Consolidated Technical Decision Record (Deliverable D, §6.D)  
**Authoritative Spec:** [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) (v2.0, `OD-01`–`OD-07` Ratified) · **Master Architecture:** [`ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/ARCHITECTURE.md)  
**Prototype Evidence Runs (Python `3.14.10` / `expat_2.9.0`):**
- Security Prototype Suite: [`test_sec_prototype.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/security/test_sec_prototype.py) — **`23/23 PASSED` (`2.431s`)**
- Tooling Prototype Suite: [`run_tooling_prototypes.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/run_tooling_prototypes.py) — **`116/116 PASSED` (`3291.91 ms`)**

---

## Summary Index (`TQ-01`–`TQ-09` + Core Cross-Cutting Decisions)

| Record ID | Mandatory Topic | Decision Summary | Primary Supporting Spec |
| :--- | :--- | :--- | :--- |
| **`TDR-01`** | **`TQ-01` — XML Parser Hardening** | Direct `xml.parsers.expat.ParserCreate("UTF-8", " ")` (`namespace_prefixes=True`, 8 fail-closed DTD/entity callbacks, `SetParamEntityParsing`, `SetBillionLaughs*`, prolog scanner + closed-allowlist W3C DOCTYPE literal strip); bans naive `ElementTree` for security parsing. | `SEC_INGESTION_ARCHITECTURE` §4; `EXECUTION_TOOLING_ARCHITECTURE` §2.1 |
| **`TDR-02`** | **`TQ-02` — Resource & Amplification Ceilings** | Calibrated finite ceilings (`5 MiB` input, `2 MiB`/`16`/`4`/`8 MiB` sprites, `64` depth, `10k` AST, `50k` `O(V+E)` marker-weighted DAG DP, `16` ref depth, `128` attrs, `256 KiB` attr / `1 MiB` `data:`, `4 MiB` text, `8192 px` axis, `16.77 MP`, `256` blur, `64` prims, `16×` filter area, `5s`/`15s` timeouts, `100` files / `25 MiB` batch). | `SEC_INGESTION_ARCHITECTURE` §4.3; `EXECUTION_TOOLING_ARCHITECTURE` §6.1 |
| **`TDR-03`** | **`TQ-03` — Bounded Refinement Budget (`PORT-04`)** | Hierarchical caps: `MAX_VISUAL_RETRIES_PER_ASSET` (`3` single/`N<=4`; `2` `N>4`), `MAX_CONSECUTIVE_IDENTICAL_FAILURES = 2`, `MAX_SESSION_REFINEMENT_PASSES` (`3` / `min(3N,8)` / `min(2N,10)+1`), Geometric Priority Guard, live write-withholding on `REFINEMENT_LIMIT_REACHED`. | `QA_VERIFICATION_ARCHITECTURE` §6 |
| **`TDR-04`** | **`TQ-04` — Dual-Density `RPT-05` & Meta-Consumer Envelope** | `Mode A` plain-English 3-field summary (`Outcome (<OUTCOME_STATE>):`) for routine human runs; `Mode B` full structured ledger for audits/batches/failures; fenced `iconography.report.v1` JSON + `iconography_meta_invocation` for Meta-Consumers. | `QA_VERIFICATION_ARCHITECTURE` §7; `PORTABILITY_DISTRIBUTION_ARCHITECTURE` §1.2 |
| **`TDR-05`** | **`TQ-05` — Lite Bundle Size Budget & Degradation** | Projected 13-file Layer A (`~2,460` lines / `~24.5k` tokens / `~144 KB`, cap `2,890` lines) fits Tier 0 `dist/iconography-lite.md`; backed by non-silent 5-tier stripping ladder with `<!-- iconography-bundle: ...; omitted=... -->` header. | `CORE_LAYER_A_ARCHITECTURE` §9; `PORTABILITY_DISTRIBUTION_ARCHITECTURE` §6 |
| **`TDR-06`** | **`TQ-06` — Calibrated Numerical Tolerances (§17.1 #4)** | Audited & grounded `TOL-01..09`; retired `QA-21` (`128/1024px`) and `QC-61` (`15%`); split `QT-03` (`0°` cardinal, `<=3°/5°`); clamped `TOL-02/04/06/08` behind `VIS-03 >= 1.0 CSS px`, `ENG-11`, & `QUAL-02` WCAG contrast. | `QA_VERIFICATION_ARCHITECTURE` §8 |
| **`TDR-07`** | **`TQ-07` — Orthogonal `Analysis Depth (0–2)`** | Renamed legacy `"Analysis tiers"` to internal-only `Analysis Depth (Depth 0–2)` inside `[[visual-analysis]]`; proved strictly orthogonal to `Asset Profile (1–3)` and `Autonomy Tier (1–4)`—never overrides `VIS-01` or `AUTO-03`. | `CORE_LAYER_A_ARCHITECTURE` §4 |
| **`TDR-08`** | **`TQ-08` — Live Platform Verification (`2026-12-15`)** | Re-verified `agentskills.io`, Claude.ai/API/Code, Codex, Antigravity, and Gemini Apps Skills/Gems live on `2026-12-15` (discovering Google Skills transition & `workflows/`/`operations/` spec validity); all targets remain strictly `Not Tested` until Phase 3. | `PORTABILITY_DISTRIBUTION_ARCHITECTURE` §2–§3 |
| **`TDR-09`** | **`TQ-09` — Ingestion, Junction & `OD-07` Sprite Contracts** | Byte/magic-byte sniff (`TYPE_MISMATCH`), UTF-8/UTF-16 BOM decode, ancestor `os.lstat()` `isjunction` + `FILE_ATTRIBUTE_REPARSE_POINT` blocking Windows `mklink /J`, `OD-07` transitive sprite DAG/cycle check, mode-scoped benign legacy CSS CDATA (`Advisory` in `repair|audit`). | `SEC_INGESTION_ARCHITECTURE` §4, §7; `EXECUTION_TOOLING_ARCHITECTURE` §4–§6 |
| **`TDR-10`** | **Pipeline Security Ordering (`CF-06`) & Preview Quarantine (`SAFE-03`)** | Phase A Pre-Render Security Gate unconditionally precedes any existing-SVG render/preview; `PRES-01` hazard previews require out-of-workspace `svg_preview_sanitize.py` (`[sanitized-copy]`) or abort (`PREVIEW_BLOCKED_UNSAFE`). | `SEC_INGESTION_ARCHITECTURE` §3, §6; `QA_VERIFICATION_ARCHITECTURE` §2.4 |
| **`TDR-11`** | **3-Script Zero-4th-Module Layer B & `EXDEV`-Safe Staging (`OD-S0-03`, `OD-05`)** | `svg_audit.py` serves CLI + zero-write Python helper (`sys.dont_write_bytecode=True`, zero `__pycache__/`); `svg_stage.py` isolates `--staging-dir`, swaps via same-dir temp + `os.replace()`, attempts backward compensating rollback, and stamps `per-file-os-replace-only`. | `EXECUTION_TOOLING_ARCHITECTURE` §1–§6, §9 |
| **`TDR-12`** | **Unified Quality Model, `OD-04` Baselines & `typography.md` Scope** | Retires `L1–L5`/`QA-02`/`D-04`/`SE-45` in favor of 4 Quality Layers + 5 Outcomes + 7 Claims + `PRES-03`; scopes SVG baselines via `OD-04` (`Strict 1.1` vs `Modern Static`); keeps `ENG-14` ARIA in `svg-engineering.md` and `ENG-13` `Profiles 2–3` text in `typography.md`. | `QA_VERIFICATION_ARCHITECTURE` §1.4; `SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE` §8 |

---

## Detailed 9-Field Decision Records

### `TDR-01` — `TQ-01`: Hardened `xml.parsers.expat` vs. `ElementTree` & Regex
1. **Problem:** Python stdlib `xml.etree.ElementTree.fromstring()` cannot satisfy `SAFE-01`/`02`/`05` safely, while `defusedxml` violates Principle B zero-install dependencies.
2. **Phase 1 Req:** `SAFE-01`, `SAFE-02`, `SAFE-05`, `PORT-01`, `EXEC-04`.
3. **Options:** (a) `ElementTree.fromstring()` + regex; (b) `defusedxml`; (c) Direct stdlib `xml.parsers.expat.ParserCreate("UTF-8", " ")` (`namespace_prefixes=True`) + comment-aware prolog guard + closed W3C DOCTYPE literal strip (`--allow-w3c-doctype-strip`).
4. **Technical Reasoning:** Empirical `test_14` on Python `3.14.10` (`expat_2.9.0`) proved `ET.fromstring()` silently accepts plain `<!DOCTYPE>`, expands a 5-level `10^5` Billion Laughs payload to `300,000` characters, drops `<?xml-stylesheet?>`, and erases `<![CDATA[...]]>` spans. Direct `expat` intercepts `StartDoctypeDeclHandler` *before* parsing the internal `[...]` subset, preserves PIs/CDATA/namespace URIs (defeating `xmlns:x` prefix aliasing), and fixes the UTF-16 XML-declaration decoder trap (`ParserCreate("UTF-8", " ")` + `XmlDeclHandler` validation on BOM-decoded text).
5. **Selection:** Option (c).
6. **Trade-Offs:** ~120 lines of explicit Expat callbacks instead of 1-line `ET.fromstring()`; non-W3C entity-free vendor DOCTYPEs require external pre-cleaning.
7. **Failure Conditions:** Calling `ET.fromstring()` or `ParserCreate(None)` on UTF-8 bytes with `encoding="UTF-16"`, or loosening `--allow-w3c-doctype-strip` to permit `[...]` internal subsets.
8. **Verification:** `probe_expat.py`, `probe_expat_deep.py`, `test_04`/`test_05`/`test_14` (`23/23` security tests), `run_tooling_prototypes.py` (`116/116`).
9. **Residual Limits:** `EXEC=None` environments lack Expat and degrade to manual checks + `SECURITY_UNVERIFIED_NO_PARSER`.

### `TDR-02` — `TQ-02`: Resource, Viewport, Filter & Amplification Ceilings
1. **Problem:** Sub-2 KiB `<use>`/`<marker>`/`<feImage>` diamond DAGs (`4^10`), `50000×50000` viewBoxes, and `stdDeviation="5000"` filters trigger OOM/CPU hangs without DTDs.
2. **Phase 1 Req:** `SAFE-02`, `OD-07`, `§17.1 #4`.
3. **Options:** (a) Byte limit only; (b) Materialized DOM cap; (c) Bounded intake/AST/viewport/filter caps + `O(V+E)` `direct_nodes` & marker-vertex-weighted DAG DP (`<= 50,000` expanded nodes, `MAX_REF_DEPTH = 16`, shared across `OD-07` sprites).
4. **Technical Reasoning:** Linear `O(V+E)` DAG DP catches `3^10` `<use>` bombs in `~1.64 ms` and `298`-vertex `<marker>` × `200`-node bombs (`60,494 > 50,000`) without materializing trees. Ceilings (`5 MiB` input, `2 MiB`/`16`/`4`/`8 MiB` sprites, `64` depth, `10k` AST, `128` attrs, `256 KiB` attr / `1 MiB` raster `data:`, `4 MiB` text, `8192 px` axis, `16,777,216 px²` [`64 MiB` RGBA8], `256` blur, `64` filter prims, `16×` filter area, `5s`/`15s` timeouts, `100` files / `25 MiB` batch) yield >40× headroom over realistic `Profile 1–3` vectors (observed historically at `~232` elements in `E:\New\svgs\` diagnostics, covered by synthetic cleanroom benchmarks in Phase 3 per `PROD-08`).
5. **Selection:** Option (c).
6. **Trade-Offs:** Extremely dense schematics >`10k` elements or >`16 MP` fail closed (`RESOURCE_LIMIT_EXCEEDED`).
7. **Failure Conditions:** Ignoring `<marker>` vertex multipliers, `style="filter:url(...)"` edges, `<style>` selector `marker-*` fanout, or cross-file sprite instance sums.
8. **Verification:** Security `test_09/10/11/18/19/20` and Tooling Group C + Group I PoCs (all passing in `< 5 ms` per bomb).
9. **Residual Limits:** Static `<style>` class/element `marker-*` selectors are now weighted in Layer B (`sec_prototype.py` / `proto_svg_audit.py`), leaving only runtime script DOM mutations (blocked separately under `SAFE-05`) or `EXEC=None` manual fallback outside AST visibility.

### `TDR-03` — `TQ-03`: Finite `PORT-04` Refinement Retry Policy & Write-Withholding
1. **Problem:** Unbounded or flat per-defect retry loops thrash context in `Mode 4` batches and corrupt crisp `ENG-03` grid alignment; legacy `LOOP-02` still wrote best-effort failing files.
2. **Phase 1 Req:** `PORT-04`, `§14.2`, `§19.1 #4`.
3. **Options:** (a) Unlimited loops; (b) Uncapped `3` per defect; (c) Hierarchical caps (`MAX_VISUAL_RETRIES_PER_ASSET` = `3` for `N<=4` / `2` for `N>4`; `MAX_CONSECUTIVE_IDENTICAL_FAILURES = 2` [resets to `0` upon Set Style Contract revision `DL-31` while `MAX_SESSION_REFINEMENT_PASSES` decrements monotonically]; `MAX_SESSION_REFINEMENT_PASSES` = `3` single / `min(3N,8)` small / `min(2N,10)+1` batch) + Shared-Contract Short-Circuit + Deterministic Geometric Priority Guard + strict write-withholding on `REFINEMENT_LIMIT_REACHED`.
4. **Technical Reasoning:** Convergent vector fixes resolve within 1–2 structural passes + 1 visual polish pass; 2 identical defect signatures prove non-convergence; pre-checking geometric invariants prevents VLM oscillation from breaking grid alignment.
5. **Selection:** Option (c).
6. **Trade-Offs:** Large batches (`N>5`) share a 10-pass corrective pool, surfacing flawed contracts earlier via `REFINEMENT_LIMIT_REACHED`.
7. **Failure Conditions:** Mutating live `FS` targets after `REFINEMENT_LIMIT_REACHED` or letting subjective visual fixes violate `ENG-03`/`VIS-03`.
8. **Verification:** Golden Benchmarks `BM-02` and `BM-12d` (`PORT-04` non-mutation check).
9. **Residual Limits:** `Profile 3` batches under `HasVisualLoop` should stay `<= 8` items per sub-batch (`ERR-03`).

### `TDR-04` — `TQ-04`: Dual-Density `RPT-05` Human Summary & `iconography.report.v1` Meta-Consumer Contract
1. **Problem:** Legacy §11.1 forced verbose 10-line checklists on routine tasks without giving Meta-Consumer orchestrations deterministic machine schemas.
2. **Phase 1 Req:** `§4.1`, `AUTO-01`, `OUT-03`, `OUT-04`, `RPT-01..06`.
3. **Options:** (a) Always emit JSON; (b) Hidden HTML comments; (c) Three deterministic reporting views: `Mode A` plain-English 3-field (`Outcome (<OUTCOME_STATE>):`, `Unverified / Not Run:`, `Asset & Assumptions:`) for routine human single-asset runs; `Mode B` full structured ledger for audits/batches/failures/complex edits; and fenced `iconography.report.v1` JSON (`compound_phases[]`, `required_authorizations[]`, `manifest[]`, `findings[]`) strictly when `caller_mode: meta-consumer` / CI flags apply.
4. **Technical Reasoning:** Preserves spotless 3-field plain-English UX for human designers (`RPT-05`) while providing deterministic regex/JSON extraction and fail-closed `BLOCKED_PRECONDITION` signals for CI/multi-agent pipelines (`AUTO-01`).
5. **Selection:** Option (c) aligned with `svg_audit.py`/`svg_stage.py` `schema_version: "1.0.0"`.
6. **Trade-Offs:** Requires deterministic `Mode A` vs `Mode B` vs `Meta-Consumer` trigger rules in `SKILL.md`/`quality-assurance.md`.
7. **Failure Conditions:** Leaking raw JSON blocks into routine single-icon human chats or omitting `Outcome State` / `Asset Audit Verdict`.
8. **Verification:** Golden Benchmarks `BM-01`, `BM-04a`, `BM-07`, `BM-08`, `BM-12d`.
9. **Residual Limits:** Unannounced automated callers that omit `caller_mode: meta-consumer` on routine `Mode 1` tasks rely on regex extraction of `Outcome (<OUTCOME_STATE>):`.

### `TDR-05` — `TQ-05`: Layer A Size Budget & Non-Silent Lite-Bundle Degradation
1. **Problem:** Expanding Layer A from 11 to 13 Markdown files covering 77 requirements must still fit platform skill limits and single-file lite bundles without silent rule loss.
2. **Phase 1 Req:** `PORT-01`, `OUT-01`, `RPT-03`, `BUNDLE-01..03`.
3. **Options:** (a) Unbounded multi-file expansion; (b) Truncate security/core rules silently to hit fixed lines; (c) Strict zero-duplication SSOT budgets (`SKILL.md <= 250` lines / `<= 450`-char `description`; total Layer A target `2,460` lines / `~24.5k` tokens / `~144 KB`, hard cap `2,890` lines) fitting Tier 0 `dist/iconography-lite.md`, plus a 5-tier suffixed stripping ladder with `<!-- iconography-bundle: profile=...; omitted=... -->`.
4. **Technical Reasoning:** Live `2026-12-15` vendor checks prove `2,460` lines (`~144 KB`) fits `100 MB` Gemini Skills / Gem Knowledge, `30 MB` Claude API/Projects, and `128k+` chats with `> 4×` context margin; when tiny `<32k` chat boxes force stripping, explicit `omitted:` banners force `RPT-03` disclosure or `BLOCKED_PRECONDITION` instead of silent failure.
5. **Selection:** Option (c).
6. **Trade-Offs:** Phase 3 authoring must enforce file line ceilings strictly via CI checks (`AC-LA-06`).
7. **Failure Conditions:** Silently dropping files under `dist/iconography-lite.md` or stripping `SAFE-*`/`ENG-*`/`AUTO-*`/`RPT-*` floors.
8. **Verification:** Phase 3 line/token counter & `BUNDLE-02` cross-OS SHA-256 build check.
9. **Residual Limits:** Exact final line count awaits Phase 3 Markdown authoring (`OD-P2-01` fallback ready if >`2,890` lines).

### `TDR-06` — `TQ-06`: Audited, Justified & Clamped Numerical Tolerances (`§17.1 #4`)
1. **Problem:** Legacy `E:\New\quality-assurance.md` listed ungrounded heuristic constants (`QT-01..08`), contradictory slack (`QC-61` `15%`), obsolete render sizes (`QA-21` `128/1024px`), and unconstrained `QT-04` stroke tolerances that could collapse below `1.0 CSS px`.
2. **Phase 1 Req:** `§17.1 #4`, `VIS-03`, `ENG-11`, `ENG-13`, `QUAL-02`, `RPT-04`.
3. **Options:** (a) Copy `QT-01..08` verbatim; (b) Eliminate all numeric tolerances; (c) Retire `QA-21`/`QC-61`, split `QT-03` (`0°` cardinal, `<=3°/5°` arbitrary), clamp `TOL-02` (`0%` circles/squares), `TOL-04` (`VIS-03 >= 1.0 CSS px` hard floor, `0%` on Set Style Contracts), `TOL-06` (`0%` hex tokens, `16/255` screen + sRGB `max-min<=4` / `C*ab<=~2–3` neutrality + WCAG `3:1`/`4.5:1`), `TOL-08` (`0%` SVG sources, `<=25%` raster clamped by `ENG-11 >= 3σ+|offset|`), documenting exact geometric/perceptual derivations for every constant.
4. **Technical Reasoning:** Grounded ratios align directly with `24×24` `0.5`-unit grid quantization, Weber proportion JNDs (`5%/8%`), oblique-effect tilt sensitivity, cross-OS glyph metric drift (`20%/25%`), and `16px` UI icon legibility.
5. **Selection:** Option (c) (`TOL-01..09`).
6. **Trade-Offs:** Zero tolerance allowed on deterministic Set Contracts or hex tokens; visual confirmation remains mandatory (`RPT-04`).
7. **Failure Conditions:** Using `TOL-01..08` to excuse `< 1.0 CSS px` strokes, out-of-contrast colors, or `Mode 2/5` out-of-scope drift.
8. **Verification:** Static bounds/contrast tests + Golden Benchmarks `BM-02`, `BM-03`, `BM-06`, `BM-10`.
9. **Residual Limits:** Heuristic raster screening tolerances never replace `VER-04` visual observation.

### `TDR-07` — `TQ-07`: Strict Orthogonality & Renaming of `Analysis Depth (0–2)`
1. **Problem:** `E:\New\visual-analysis.md` `"Analysis tiers 0–2"` collided in name with `Autonomy Tier 1–4` and risked suppressing `VIS-01` or `AUTO-03` on simple-count schematics.
2. **Phase 1 Req:** `OUT-02`, `VIS-01`, `AUTO-01`, `AUTO-03` (`OD-03`).
3. **Options:** (a) Merge Analysis Depth into Profiles 1–3; (b) Keep `"Analysis tiers"` term; (c) Rename to internal-only `Analysis Depth (Depth 0, Depth 1, Depth 2)` inside `[[visual-analysis]]`, formally prove `Emit_VIS01` and `Trigger_AUTO03` are independent of `AnalysisDepth`, and bound `Depth 2` to `Section 16` canonical shapes.
4. **Technical Reasoning:** A 2-box `Profile 3` schematic (`Depth 0`) MUST emit `VIS-01` and trigger `AUTO-03` unrendered gate, whereas a 6-primitive flat `Profile 1` mark (`Depth 1`) MUST stay exempt—impossible if Depth were conflated with Profile or Autonomy.
5. **Selection:** Option (c).
6. **Trade-Offs:** Adds one clear orthogonality table in `CORE_LAYER_A_ARCHITECTURE` / `visual-analysis.md`.
7. **Failure Conditions:** Exposing `Depth 0–2` in `SKILL.md` user prompts or skipping `VIS-01`/`AUTO-03` on `Depth 0` `Profile 3`.
8. **Verification:** `AC-LA-10` and Benchmark `BM-10` matrix tests.
9. **Residual Limits:** None (`Depth 0–2` remains strictly an internal observation pass count).

### `TDR-08` — `TQ-08`: Live Platform Verification & `Not Tested` Discipline (`2026-12-15`)
1. **Problem:** `E:\New\ARCHITECTURE.md` relied on stale `2026-11-05` platform notes (uncertain Antigravity paths, Gems-only Gemini assumption, unverified Agent Skills custom dir rules).
2. **Phase 1 Req:** `PORT-01..02`, `RPT-02..04`, `PLAT-01..05`.
3. **Options:** (a) Reuse `2026-11-05` table; (b) Re-verify live official vendor docs on `2026-12-15`, separate `Documented` vs `Reported` vs `Unverified` vs `Not Tested`, and plan Phase 3 live ZIP/folder validation gates.
4. **Technical Reasoning:** Live `search_web` checks (`2026-12-15`) uncovered major 2026 shifts: `agentskills.io` explicitly permits custom depth-1 directories (`workflows/`, `operations/`), Google rolled out Gemini Apps Skills (`SKILL.md` root upload `<100 MB` / `<=100` files, zero `__pycache__`), Claude Code added `.agents/skills/` and `2%`/`16k` char listing budgets (`~250`-char snippet truncation), and Antigravity's `.agents/skills/` + `~/.gemini/config/skills/` hierarchy resolved path variance.
5. **Selection:** Option (b).
6. **Trade-Offs:** Zero platforms can claim `"supported"` or `"compatible"` in Phase 2 (`Not Tested` across all rows per `PLAT-02`).
7. **Failure Conditions:** Copying `2026-11-05` entries unverified or claiming ZIP validation passed before Phase 3 execution.
8. **Verification:** Canonical URL audit log (`PORTABILITY_DISTRIBUTION_ARCHITECTURE` §2.2, accessed `2026-12-15`) + Phase 3 live upload tests.
9. **Residual Limits:** Live web ZIP validators for `Claude.ai` and `Gemini Apps Skills` regarding `workflows/`/`operations/` subdirectories remain `Unverified / Not Tested` until Phase 3 (with Layer C contingency documented).

### `TDR-09` — `TQ-09`: Ingestion (`INP-01`), Windows Junctions (`SAFE-07`) & `OD-07` Sprites
1. **Problem:** Naively parsing `.svg` fails on UTF-16 BOM declarations, binary/`.tsx` masquerades, Windows `mklink /J` NTFS junctions (`os.path.islink() == False`), transitive hostile sprites, and benign legacy `<style><![CDATA[...]]></style>` (historically observed in `E:\New\svgs\english-svg.svg`; benchmarked cleanly in Phase 3 via synthetic cleanroom fixtures per `PROD-08`).
2. **Phase 1 Req:** `INP-01`, `OD-06`, `OD-07`, `SAFE-05`, `SAFE-07`, `MODE-05`, `PRES-01`.
3. **Options:** (a) Simple extension + `islink()` + blanket CDATA/relative-link rejection; (b) Bounded magic-byte & strict BOM decoder (`ParserCreate("UTF-8"," ")` fix for UTF-16 decls), ancestor `os.lstat()` checking `isjunction()` + `FILE_ATTRIBUTE_REPARSE_POINT` + `realpath()`, transitive `OD-07` sprite cycle/DAG closure, and mode-scoped benign CSS CDATA (`Advisory` in `repair|audit|edit|optimize`, `Blocking` in `create|vary|batch` or on HTML5 `<`/`on*` breakouts).
4. **Technical Reasoning:** Directly verified on Windows Python `3.14.10`: `mklink /J` bypassed `islink()` while `isjunction()` + reparse flags caught it; `english-svg.svg` passed `--mode repair` cleanly as `NO_DEFECTS_FOUND` instead of false-failing; transitive sprite cycles reported exact `cycle_chain` in `repair` and failed closed in `create`.
5. **Selection:** Option (b).
6. **Trade-Offs:** Under `EXEC=None`, OS junction/reparse tags and raw BOM bytes cannot be observed, requiring explicit host-`FS` disclosure.
7. **Failure Conditions:** Trusting MIME headers without magic-byte verification, omitting ancestor `lstat` checks, or crashing on valid UTF-16 SVGs.
8. **Verification:** Security `test_01..23` (`23/23 PASSED`) and Tooling `run_tooling_prototypes.py` (`116/116 PASSED`, `0` failures).
9. **Residual Limits:** Kernel-level TOCTOU between `lstat()` and `open()` cannot be 100% eliminated in stdlib Windows Python; mitigated by pre-`os.replace()` re-checks in `svg_stage.py`.

---

### Cross-Cutting Architectural Decisions (`TDR-10`–`TDR-12`)

- **`TDR-10` (Pre-Render Security Ordering & `SAFE-03` Quarantine, `CF-06`):** Enforces Phase A (`SAFE-07` -> `INP-01` -> `SAFE-01` -> `SAFE-02/05/OD-07` -> `SAFE-03`) before any existing-SVG render/preview, and isolates `PRES-01` previews into `svg_preview_sanitize.py` out-of-workspace temp files (`[sanitized-copy]` cap at `VERIFIED_WITH_CAPABILITY_GAPS`), banning manual LLM sanitization under `EXEC=None` (`PREVIEW_BLOCKED_UNSAFE`).
- **`TDR-11` (3-Script Zero-4th-Module Layer B & `EXDEV`-Safe Staging, `OD-S0-03`, `OD-05`):** Eliminates a 4th shared helper file by letting `svg_audit.py` expose zero-write parsing/security helpers imported under `sys.dont_write_bytecode = True`; stages inside isolated `--staging-dir` (`Halt-Before-First-Overwrite`) and commits via same-directory hidden temp + `fsync` + `os.replace()` (`EXDEV`-immune across `C:`/`E:` drives), recording backward compensating rollback honestly with `"commit_guarantee": "per-file-os-replace-only (no multi-file OS transaction)"`.
- **`TDR-12` (Unified Reporting, `OD-04` Baselines & `typography.md` Scope):** Retires `L1–L5`, `QA-02`/`D-04`, and `SE-45` completely; preserves all valid `E:\New` formulas (`0.5523r`, `3σ+offset`, `objectBoundingBox`, `DL-07..09`, `SE-40..44`, `§2.1–2.2`/`§5.1` evidence distinctions) inside Phase 1 v2.0's unified model; keeps `ENG-14` unified in `svg-engineering.md` and `ENG-13` `Profiles 2–3` live `<text>` cleanly isolated in `typography.md` without invented rules.
- **`TDR-13` (Phase 2.1 General-Purpose, Local-First & Open-Source Alignment, `PROD-01`–`PROD-08`):** Confirms the 3-layer (`A/B/C`) architecture requires **zero structural rewrite** for public open-source distribution: ICONOGRAPHY has zero Horizon runtime dependencies, zero accounts/backends/telemetry, zero GitHub auth or `git` CLI requirements for end users, strict separation between developer repo tooling (`OD-P2-03`) and end-user packages + UX (`§4.G`), explicit distinction between skill-controlled offline execution and host-platform cloud retention (`Gate 5`), **synthetic cleanroom fixtures as Phase 3 default (`OD-P2-02`)**, and `PENDING_OWNER_DECISION` preservation on open-source licensing (`OD-P2-04`) across [`docs/architecture/product-alignment/`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/product-alignment/PRODUCT_ARCHITECTURE_ALIGNMENT.md).
