# ICONOGRAPHY — Phase 2: Quality Assurance & Verification Architecture

**Document Role:** Specialist Architecture Specification — Agent 4 (`@qa-arch`)  
**Authoritative Product Baseline:** [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) — Version 2.0 (`OD-01`–`OD-07` Ratified, SHA-256 `2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`)  
**Shared Contract:** [`WORKSTREAM_LEDGER.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/WORKSTREAM_LEDGER.md)  
**Stage 0 Audit Traceability:** [`PHASE_2_CONFLICT_AND_DECISION_REGISTER.md`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_CONFLICT_AND_DECISION_REGISTER.md) (`CF-03`, `CF-06`, `CF-08`, `CF-14`, `CF-15`, `CF-17`, `CF-18`, `CF-19`–`CF-22`, `TQ-03`, `TQ-04`, `TQ-06`)  
**Reconciled Read-Only Sources:** [`E:\New\quality-assurance.md`](file:///E:/New/quality-assurance.md), [`E:\New\design-language.md`](file:///E:/New/design-language.md)  
**Governs Downstream Deliverables:** `iconography/references/quality-assurance.md`, QA/reporting routing in `iconography/SKILL.md`, `iconography/operations/{inspect-and-audit,optimize}.md`, verification gates in `iconography/workflows/*.md`, Layer B verification schemas (`scripts/*`), and `tests/{fixtures,cases}/` (§17.2).

---

## Executive Architecture Summary

This document defines the unified Quality Assurance, Verification State Machine, Evidence-Gated Claiming, Outcome/Verdict Classification, Defect Severity, Refinement Budget (`TQ-03`), Dual-Density & Meta-Consumer Reporting (`TQ-04`), Calibrated Tolerance (`TQ-06`), and 12-Benchmark Test Architecture (`§17.2`) for ICONOGRAPHY V1.

It resolves four blocking Stage 0 defects in the recovered v1.x corpus:
1. **`CF-19` Dual-System Elimination:** Retires obsolete `L1–L5` linear levels, the old 5-dimension split, and `QA-02` / `D-04` ("no aggregate status"), consolidating all verification into Phase 1 v2.0's **4 Quality Layers** (`§9.1`), **5 Mutually Exclusive Delivery Outcome States**, **Asset Audit Verdict**, and **7 Semantic Claim Categories** (`§14.2`), while preserving all underlying evidence distinctions (`E:\New\quality-assurance.md` §2.1–2.2, §5.1, §8.3).
2. **`CF-06` Pre-Render Security Ordering Fix:** Eliminates the recovered Stage 6/7 inversion where rendering preceded parsing; mandates **Phase A Pre-Render Input Intake & Security Gate** (`INP-01`, `SAFE-01..05`, `SAFE-07`, `SAFE-03` preview isolation) before any existing SVG is rendered or previewed, and enforces strict **Phase B Post-Final-Artifact** ordering (`Parse/Audit -> Safe Render -> Visual Inspect -> Baseline Diff -> Bounded Refinement -> Stage/Deliver`) with immediate `VER-01` currency invalidation on any edit.
3. **`CF-20` / `TQ-03` / `TQ-06` Calibration:** Replaces uncalibrated constants (`128px/1024px` renders, `15%` text slack, ungrounded `QT-01..08` thresholds) with geometrically, perceptually, and design-system-justified tolerances clamped behind `VIS-03 >= 1.0 CSS px`, `ENG-02/07/11/13`, and `QUAL-02`; establishes deterministic finite per-asset and per-session `PORT-04` retry counters with strict live-write withholding upon `REFINEMENT_LIMIT_REACHED`.
4. **`CF-21` / `TQ-04` Proportional Reporting & Meta-Consumer Envelope:** Separates concise 3-field plain-English human summaries for routine single-asset runs from full itemized `RPT-06` / `OUT-03` ledgers for complex/audit/batch/failure runs, while preserving deterministic Meta-Consumer extraction and an explicit `iconography.report.v1` JSON envelope without polluting human output.

---

## 1. QA Architecture: Four Quality Layers & §17.1 #4 Compliance

### 1.1 Foundational QA Invariants (Preserved Evidence Rules)

The following foundational invariants from [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) and [`E:\New\quality-assurance.md`](file:///E:/New/quality-assurance.md) (§1, §2.1–2.3, §5.1, §8.3, §11.2) govern every check in ICONOGRAPHY:

1. **Independence of Evidence (`QUAL-01`–`QUAL-03`, `VER-02`–`VER-06`, `RPT-04`):** Passing one Quality Layer or verification check never proves another. Well-formed XML (Layer 1) does not prove unclipped geometry (Layer 2), visual fidelity (Layer 3), or contract preservation (Layer 4). Reading source never proves parser validity; rendering never proves visual inspection.
2. **In-Session Final-Artifact Currency (`VER-01`):** Every claim requires evidence collected in the current session against the **exact final SVG artifact bytes**. Any edit (including ID re-scoping, attribute edits, or whitespace cleanup) invalidates prior evidence for affected dimensions until re-verified.
3. **Request & Preservation Precedence (`INP-02`, `PRES-01`, `PRES-02`, `MODE-05`):** Request constraints and untouched External Coupling Contracts outrank polish or simplification. A repair that breaks preservation rules, drops requested objects, or distorts geometry to satisfy a check is invalid.
4. **Intentional Variation vs. Confirmed Defect (`MODE-01`, `MODE-03`, `SUP-04`, `RPT-06`):** A difference from a baseline or exemplar is intentional if explicitly requested, directly observed in a `1B-Exact` reference (`[O]`), recorded in a locked Set Style Contract (`Mode 4`), or explicitly disclosed as a Tier 2/variation rule (`AUTO-02`, `MODE-03`). Unintentional departures and specification violations are defects.
5. **Pre-Selected Tolerances (`§17.1 #4`, Section 8):** Any applicable numeric tolerance is fixed before evaluation based on task mode, reference resolution, and minimum display scale, and is **never** loosened after a check fails.
6. **Capability-Honest Scope Attribution (`RPT-01`–`RPT-03`):** Every verification claim names exact scope: target files, checks executed, parser/renderer/browser engine, display sizes, contrasting backdrops, diff coverage, and explicit `Unverified / Not Run` gaps with reasons.
7. **Non-Inflation of External/User Checks (`RPT-02`, `RPT-04`):** Documented feature support (`OD-04`) is not tested compatibility; user-reported visual observations (`"user-reported: ..."`) stay strictly separated from agent verification claims; design-editor compatibility and skill/platform-level tests are never claimed for a delivered SVG.

### 1.2 Four-Layer Quality Model (`§9.1`)

ICONOGRAPHY evaluates SVG quality strictly across **four ordered dependency layers**—failure at a lower layer invalidates assumptions at higher layers:

| Quality Layer | Name | Governing Phase 1 Rules | What Passing Proves | Greenfield vs. Existing-Asset Scoping (`§9.1`, `PRES-01..02`, `MODE-05`) |
| :--- | :--- | :--- | :--- | :--- |
| **Quality Layer 1** | **Well-Formedness & Structural Integrity** | `INP-01`, `ENG-01`, `ENG-02`, `ENG-15`, `SAFE-01`, `SAFE-02`, `SAFE-04`, `SAFE-05`, `SAFE-06`, `SAFE-07` | Asset is valid, non-disguised UTF-8/UTF-16 SVG XML, workspace-contained, DTD-free, resource-bounded, free of unauthorized active hazards, and holds acyclic typed `#ref` closure. | **New (`Modes 1, 4`) & New Elements (`Modes 2, 3`, `Optimize`):** Full `ENG-01`, `ENG-15`, `SAFE-04`/`06` allowlist.<br>**Existing Untouched (`Modes 2, 3, 5`, `Inspect & Audit`):** `INP-01`, `SAFE-01..02`, `SAFE-05`, `OD-07` sprites, `PRES-01` hazard classification. Valid unoptimized markup (`unused <defs>`, redundant `xmlns:xlink`, valid `transform` nesting `> 2`) is **never** a defect in `Mode 5` or `Inspect & Audit`. |
| **Quality Layer 2** | **Geometric & Technical Soundness** | `VIS-01`, `ENG-02`–`ENG-13`, `VIS-03` | `VIS-01` Pre-Flight plan aligns with markup; `viewBox`/bounds contain strokes (`square`-cap `√2`, miter spikes) & `3σ + offset` filter regions; primitives/paths/winding/transforms are non-degenerate; zero-span `objectBoundingBox` servers do not collapse; `<text>` declares generic fallback stacks and `>= 20%` H / `>= 25%` V clearances; `>= 1.0 CSS px` stroke/aperture legibility floor holds. | **New & Modified Elements:** Full `ENG-02..13` + `VIS-03` + `VIS-01`.<br>**Existing Untouched (`Modes 2, 3, 5`, `Inspect & Audit`):** Audit strictly for Confirmed Defects (broken syntax, missing `fill="none"` causing black fills, clipped `viewBox`/filters, `objectBoundingBox` collapse, inverted cutouts, `<text>` overlap). Never flag legacy non-defective style preferences as defects. |
| **Quality Layer 3** | **Aesthetic & Functional Craft** | `VIS-02`, `VIS-04`, `QUAL-01`, `QUAL-02` | Delivered pixels depict every requested symbol/relationship faithfully (`1B-Exact` vs `1B-Metaphor`), preserve genuine alpha transparency (`VIS-04`), uphold discrete stroke tiers, symmetry, concentric gaps, optical centering, and figure-ground contrast (`>= 3:1` icons, `>= 4.5:1` schematic text), and hold at min/max target sizes over light/dark surfaces. | **Static proxy:** `QUAL-02` symmetry, concentric offsets, discrete stroke tiers, and concrete `#RRGGBB` contrast ratios are partially auditable in Layer 2/source.<br>**Full Layer 3 sign-off** (`visually-inspected`, `reference-matched`) strictly requires `HasVisualLoop` (`VER-04`). |
| **Quality Layer 4** | **Contextual & Preservation Quality** | `QUAL-02`, `QUAL-03`, `PRES-01`–`PRES-04`, `VER-06`, `ENG-14`, `ENG-16`, `OUT-04` | Asset preserves untouched codebase External Coupling Contracts (`id`, `class`, `data-*`, `aria-*`, metadata, editor NS, animations, `OD-07` sprites), conforms to locked Set Style Contract (`Modes 3, 4`) with uniform optical weight, applies context-accurate `ENG-14` ARIA semantics, traces `SUP-04` tokens (`OUT-04`), and obeys `OD-04` interoperability baseline (`Strict SVG 1.1` vs `Modern Static`). | **`Modes 2, 5`, `Optimize`:** `VER-06` baseline diff (`Change Set` confinement) + `PRES-01..04`.<br>**`Modes 3, 4`, multi-file `Inspect & Audit`:** `VER-05` 100% set uniformity (`QUAL-03`) + canonical `sha256` immutability (`Mode 3`). |

### 1.3 §17.1 #4 Normative Quality Check Catalog (`QCHK-1..4`)

Per `SPECIFICATION.md` §17.1 #4, every downstream Phase 2 check states **ID & Quality Layer**, **Applicability Scope**, **Observable Invariant**, **Verification Method**, **Falsification Condition & Severity**, and **Capability Degradation Rule**:

| Check ID & Layer | Phase 1 Rule(s) | Applicability Scope | Observable Invariant | Verification Method | Falsification Condition & Severity (`RPT-06`) | Capability Degradation Rule |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`QCHK-1-01`**<br>*(Layer 1)* | `INP-01`, `SAFE-07` | All file/snippet inputs & `OD-07` sprites; all file writes | Valid UTF-8 or BOM-declared UTF-16 text; zero binary magic bytes, `U+0000`, invalid surrogates, or disallowed XML 1.0 controls; `<svg>` root (no `.tsx`/`.vue`/`.html`); relative paths contained within workspace root (not `.git/`, symlink, or Windows NTFS junction/reparse-point escape). | `EXEC != None`: `svg_audit.py` binary/BOM/XML-control pre-scan + `os.path.realpath`, `os.path.isjunction()`, & `os.lstat()` `FILE_ATTRIBUTE_REPARSE_POINT` ancestor check.<br>`EXEC = None`: Lexical path + XML header inspection. | Binary masquerade / `.tsx`/`.vue` / `U+0000` -> `TYPE_MISMATCH` (`Blocking`). Traversal / symlink / NTFS junction escape -> `PATH_VIOLATION` (`Blocking`). | Under `EXEC = None`: bytes/BOM/OS symlinks/junctions unobservable when host `FS` pre-decodes text; disclose host `FS` reliance in `Unverified / Not Run` (`SAFE-07`). |
| **`QCHK-1-02`**<br>*(Layer 1)* | `SAFE-01`, `ENG-01` | All XML inputs, outputs & `OD-07` sprites | Strictly well-formed UTF-8 SVG XML; valid `xmlns="http://www.w3.org/2000/svg"`; `xmlns:xlink` present iff `xlink:*` emitted in new markup; zero HTML named entities, `--` in comments, `<?xml-stylesheet?>`, `<!DOCTYPE>`, or `<!ENTITY>` (unless entity-free W3C header literal-strip explicitly authorized via `--allow-w3c-doctype-strip`); zero `<?xml ...?>` on inline HTML snippets. | `EXEC != None`: Hardened `xml.parsers.expat` (`StartDoctypeDeclHandler` / `EntityDeclHandler` / `ExternalEntityRefHandler`) with pre-parse DTD/entity abort.<br>`InteractiveDOM`: Strict `image/svg+xml` DOM parse.<br>`CORE`: Manual lexical read. | Any `<!DOCTYPE>`/`<!ENTITY>` -> `DTD_FORBIDDEN` (`Blocking`). Malformed XML / unbound prefix / missing `xmlns` -> `XML_SYNTAX_ERROR` (`Blocking`). | `EXEC=None + InteractiveDOM` yields `XML/parser-checked` for XML syntax ONLY (no AST security). `EXEC=None` w/o `InteractiveDOM` caps at `source-syntax-reviewed`. |
| **`QCHK-1-03`**<br>*(Layer 1)* | `SAFE-02`, `ENG-15` | All SVGs & `OD-07` transitive sprites | Input bytes, XML nesting depth, attributes/element, expanded `<use>`/`<marker>`/`<feImage>`/`<pattern>`/`<clipPath>`/`<mask>`/gradient node count, render viewport pixels, and filter dimensions lie within finite ceilings; `#ref` graph is acyclic and type-compatible (`gradient->fill/stroke`, `filter->filter`, etc.); new/re-scoped IDs unique and `^[A-Za-z][A-Za-z0-9_-]*$`. | `EXEC != None`: `svg_audit.py check` (`--unexpanded-ast-on-cycle` permitted in `Mode 5`/`Inspect & Audit`) bounded DAG expansion + typed `#ref` table.<br>`CORE`: Manual ID & `#ref` traversal. | Cycle -> `CIRCULAR_REFERENCE` (`Blocking`; unexpanded AST diagnostic in `Mode 5`/`Inspect & Audit`). Amplification/size breach -> `RESOURCE_LIMIT_EXCEEDED` (`Blocking`). Dangling/type-mismatched `#ref` -> `Blocking`. Non-`NCName` new ID -> `Major`. | `EXEC=None`: deep `<use>`/`<feImage>` trees cannot be deterministically expanded -> emit `SECURITY_UNVERIFIED_NO_PARSER`, block `InteractiveDOM` (`PREVIEW_BLOCKED_UNSAFE`). |
| **`QCHK-1-04`**<br>*(Layer 1)* | `SAFE-03`, `SAFE-04`, `SAFE-05`, `SAFE-06`, `PRES-01` | New outputs: `SAFE-04`/`06`. Existing inputs: `SAFE-05`/`PRES-01`. | **New/added elements (`--mode create\|vary\|batch`):** Allowlisted static SVG tags/attrs only; zero `<script>`, `on*`, `<foreignObject>`, `<![CDATA[...]]>`, `data:` URIs, `<image>`, SMIL (`<animate*>`, `<set>`, `<mpath>`, `<discard>`), `<handler>`/`<listener>`, or external schemes.<br>**Existing inputs (`--mode repair\|audit\|edit\|optimize`):** Case-insensitive & obfuscation-aware scan (`href`/`xlink:href`, CSS `url()`/`@import`, `data:image/svg+xml`, SMIL URI/event target attrs `href`/`xlink:href`/`on*`/CSS `url()` in `attributeName`/`from`/`to`/`values`/`by`, `<discard>`, `<handler>`, `<![CDATA[...]]>`, `OD-07` transitive sprites); valid workspace sprites preserved; active/dynamic vectors quarantined per `SAFE-03`; benign visual-only SMIL & benign CSS `<style><![CDATA[...]]></style>` (zero `<`, zero CSS hazards) treated non-destructively. | `EXEC != None`: `svg_audit.py check` AST allowlist/hazard scan (+ `svg_preview_sanitize.py` for preview).<br>`CORE`: Manual source hazard scan. | Unauthorized active vector, SMIL, `<image>`/`data:`, or `<![CDATA[>` in new/added output -> `Blocking` (`SAFE-04`/`SAFE-06`/`ENG-16`). Hostile SMIL URI/event target, HTML5-breakout `<![CDATA[` (`</style>`, `<script`, `on*=`), or active/external hazard in existing SVG -> `Blocking` (`SAFE-05`, `HAZARD_DETECTED`; exit `3` when blocked/quarantined, exit `2` in audit; quarantined per `SAFE-03`/`PRES-01`). Benign visual-only SMIL in existing SVG -> `Advisory` (`PRES-01`, `rendering_risk_flag: true`, `quarantine_required: true`, exit `0`; `SAFE-03` preview requires `[sanitized-copy]`). Benign CSS-only `<![CDATA[` in existing SVG -> `Advisory` ONLY (zero defect in `Mode 5`/`Inspect & Audit`). | `EXEC=None`: **Never** claim XSS-safe sanitization clearance; emit `SECURITY_UNVERIFIED_NO_PARSER` on untrusted inputs and block unisolated `InteractiveDOM`/`PassiveArtifact` (`PREVIEW_BLOCKED_UNSAFE`). |
| **`QCHK-2-01`**<br>*(Layer 2)* | `VIS-01`, `ENG-02`, `ENG-07`, `ENG-11` | All standalone display SVGs (`<symbol>` containers exempt from root `viewBox` if every child `<symbol>` has explicit positive `viewBox` + `NCName` `id`) | Root `viewBox="minX minY W H"` with `W>0, H>0`; zero root `x`/`y`; positive aspect-matched `width`/`height` (unless fluid sizing requested); `VIS-01` plan matches `viewBox`/palette/components/text posture; artwork + `stroke-width/2` + `square`-cap `√2` + miter spikes (`θ >= 2·arcsin(1/M)` -> `half_w / sin(θ/2)`, else `<= half_w`) + `Profiles 2–3` filter regions (`pad >= 3σ + \|offset\|`) fit within `viewBox`. | `EXEC != None`: `svg_audit.py check` conservative bbox + miter/filter math.<br>`HasVisualLoop`: Visual edge/cutoff check (`VER-04`).<br>`CORE`: Arithmetic bounds review. | Missing/non-positive `viewBox`, complete primary clipping / zero-span crop, or new-output filter padding `< 2σ + \|offset\|` -> `Blocking`. New-output filter padding `2σ <= pad < 3σ + \|offset\|`, partial edge overhang, or `VIS-01` plan drift -> `Major` (existing untouched `< 3σ + \|offset\|` causing visible clip = `Major`/`Blocking`; unclipped borderline = `Advisory`). | Without `HasVisualLoop`: static conservative hulls pass Layer 2 structurally; subtle Bezier/filter edge clipping flagged `Advisory` (`RPT-06`) & visual appearance put in `Unverified / Not Run`. |
| **`QCHK-2-02`**<br>*(Layer 2)* | `ENG-03`, `ENG-04`, `ENG-05`, `ENG-06` | All geometries (new elements: full rules; existing untouched: Confirmed Defects only) | Positive primitive dimensions (`w,h,r,rx,ry > 0`, `rx <= w/2`, `ry <= h/2`); even `<polygon>`/`<polyline>` pairs (`>=3` / `>=2`); valid `<path d>` (`M` start/post-`Z`, separated `0/1` arc flags, no single-arc `360°` circles, no `NaN`/zero-len/coincident vertices); filled closed (`Z`), open stroked `fill="none"`; opposing winding (`nonzero`) or explicit `evenodd` for cutouts; invertible transforms (`\|det\| > 1e-9`), no CSS `transform`, new nesting `<= 2` (unless documented pivot); scale-relative precision `<= 0.1px` / `<= 0.1%` & `1:1` integer/`.5` alignment. | `EXEC != None`: `svg_audit.py check` path tokenizer, winding parity & determinant audit.<br>`HasVisualLoop`: Cutout/curve render check.<br>`CORE`: Manual path/winding check. | Unparseable `<path>`, `NaN`, zero-dim primitive, missing `fill="none"` causing black fill, inverted `nonzero` hole hiding primary void, non-invertible transform -> `Blocking`. Suboptimal primitive choice/precision noise in new SVG -> `Major` (if requested grid violated) or `Advisory`. **Untouched valid `transform` nesting `> 2` in `Mode 5`/`Inspect & Audit` -> NOT a defect (`0` finding).** | Without `HasVisualLoop`: subtle rough Bezier inflection or rendering seam unverified visually (`Unverified / Not Run`). |
| **`QCHK-2-03`**<br>*(Layer 2)* | `ENG-08`, `ENG-09`, `ENG-10`, `ENG-12`, `VIS-03` | All paint, gradients, clips, masks, opacity & scales | SVG 1.1 safe concrete `#RGB`/`#RRGGBB`/`rgb(r,g,b)` (+ `currentColor` or `var(--tok,#hex)` ONLY when authorized inline/Modern Static per `--embed-context`); zero CSS Color 4/`rgba()`/`stop-color="none"`; zero `mix-blend-mode` in newly authored/added elements; zero `objectBoundingBox` server (`gradientUnits`, `pattern*`, `filterUnits`, `primitiveUnits`, `clipPathUnits`, default `maskUnits`, `maskContentUnits`) bound to pre-transform local `width==0` or `height==0` geometry; non-decreasing stops `0..1`; `(fx-cx)²+(fy-cy)² < r²`; flat single-path `<clipPath clip-rule>` (no `<g>` in SVG 1.1); unified `opacity` on non-overlapping translucency; **strokes & separating apertures `>= 1.0 CSS px` at min target display size (`--min-size`, `16px` UI floor)**. | `EXEC != None`: `svg_audit.py check --min-size --embed-context` local pre-transform bbox check + token regex + `VIS-03` ratio calc.<br>`HasVisualLoop`: Multi-scale min/max render inspection.<br>`CORE`: Manual arithmetic & attribute audit. | Zero-span `objectBoundingBox` collapse, invalid gradient stops/focal bounds, `Profile 1` `<filter>`, or `mix-blend-mode` in new/added output -> `Blocking` (pre-existing `mix-blend-mode` in `audit`/`edit`/`repair` -> `Advisory` `PRES-01` unless compositing defect). `VIS-03 < 1.0 CSS px` dropout risk, `<clipPath>` `<g>` wrapper in `Strict 1.1`, `currentColor`/`var()` in standalone `.svg`, missing `color-interpolation-filters="sRGB"` on brand-matched filters -> `Major`. | Without `HasVisualLoop`: `VIS-03` analytical check flags `< 1.0 CSS px`; optical hairline/aliasing mud and opacity overlap seams stay `Unverified / Not Run`. |
| **`QCHK-2-04`**<br>*(Layer 2)* | `ENG-13`, `OUT-02` | `Profile 1`: zero `<text>` (`1–3` char geometric monogram). `Profiles 2–3`: live `<text>`/`<tspan>`. | `Profile 1` contains zero `<text>`; `Profiles 2–3` live `<text>` uses cross-platform font stack ending in generic family (`sans-serif`/`serif`/`monospace`), zero external font URLs, unitless `font-size`, trimmed single-line text, explicit `<tspan x y\|dy>`, `text-anchor`, calibrated `dy` (`~0.35em`) **without** `dominant-baseline`, avoids `textLength` (`ENG-13` `Avoid`, NOT a hard `ENG-16` global ban), and maintains `>= 20%` horizontal & `>= 25%` vertical `font-size` clearance (with RTL/CJK buffer). | `EXEC != None`: `svg_audit.py check` text attribute + clearance heuristic.<br>`HasVisualLoop`: Actual rendered glyph bounding/collision inspection.<br>`CORE`: Manual text audit. | `<text>` inside `Profile 1`, illegible/truncated text, severe overlap -> `Blocking`. Missing generic fallback stack, `dominant-baseline` + `dy` collision, glyph-distorting `textLength` (`ENG-13` `Avoid`), untrimmed centering whitespace, `< 20%` H / `< 25%` V clearance -> `Major`. | Without `HasRenderEngine` (or under `EXEC-03` fontless container): actual glyph widths and text fit are **unverified** (`Unverified / Not Run`); flag live `<text>` as `RPT-06` `Advisory` rendering-risk item. |
| **`QCHK-3-01`**<br>*(Layer 3)* | `VIS-02`, `VIS-04`, `QUAL-01`, `QUAL-02` | All visual deliverables (`Modes 1–5`, `Optimize` lossy, `Inspect & Audit`) | Requested subjects, states, topology, counts, and hierarchy complete (`1B-Exact` 7-tier priority vs `1B-Metaphor` grammar); zero screenshot chrome/raster wobble; true alpha transparency cutouts (`VIS-04`, no fake canvas `<rect>`/checkerboard/bg-color hole); discrete stroke tiers, symmetry, concentric gaps (`R_out = R_in + gap`), optical centering; contrast `>= 3:1` (non-text) / `>= 4.5:1` (schematic text) across light/dark surfaces where concrete colors declared. | **Static proxy:** `svg_audit.py` symmetry, full-canvas `<rect>`, stroke-tier count, concrete `#RRGGBB` WCAG luminance contrast.<br>**Full Layer 3:** `HasVisualLoop` (`VER-04`) across min/max scales & light/dark backdrops + side-by-side reference view. | Missing primary object, wrong requested text, visual `1B` semantic mismatch -> `Blocking`. Visually confirmed out-of-tolerance `TOL-01..08`, fake canvas backdrop, contrast `< 3:1`/`< 4.5:1`, optical imbalance, halo/seam artifact -> `Major`. Unconfirmed raster-estimated `TOL-*` warning when unrendered -> `Advisory` candidate. | When `VISION != ClosedLoop`: **NEVER** claim `visually-inspected` or `reference-matched`; report static contrast/symmetry results as `[tool-backed]`/`[manual]` structural checks only, with visual craft in `Unverified / Not Run`. |
| **`QCHK-4-01`**<br>*(Layer 4)* | `PRES-01`, `PRES-02`, `PRES-04`, `VER-06` | `Modes 2, 3, 5`, `Optimize`, `Inspect & Audit` | Zero unrequested mutations outside authorized `Change Set` + disclosed dependents; External Coupling Contracts (`id`, `class`, `data-*`, `aria-*`, `<title>`, `<desc>`, CSS custom properties, comments, editor NS, animations, validated `OD-07` sprites) preserved verbatim; `Mode 3` canonical source byte-identical (`sha256` match); `PRES-04` embedded raster share & local metadata paths disclosed. | `EXEC != None`: `svg_audit.py diff` (`structural-ast-and-line-diff` covering elements, attributes, text, comments, whitespace, attribute formatting, editor NS) + `sha256` equality.<br>`HasVisualLoop`: Before/after visual diff (`VER-06`).<br>`CORE`: Manual located/line diff. | Out-of-scope contract mutation, canonical source modified in `Mode 3`, silent `Mode 5` optimization -> `Blocking`. Unlisted dependent change inside Change Set -> `Major`. `PRES-04` benign raster/metadata privacy note or valid bloat in `Inspect & Audit` -> `Advisory`. | Without `HasVisualLoop`: claim caps at `structurally-modification-scoped`. Without any diff run: NO `Modification Scoped` claim; disclose `"untouched by construction; not diff-verified"`. |
| **`QCHK-4-02`**<br>*(Layer 4)* | `QUAL-03`, `ENG-14`, `ENG-16`, `OD-04`, `SUP-04`, `OUT-04`, `VER-05` | Multi-asset (`Modes 3, 4`, multi-file `Inspect & Audit`), `SUP-04` tokens, all context-declared assets | 100% of sibling items obey locked Set Style Contract (`Mode 4`) or unvaried axes (`Mode 3`), global `NCName` ID uniqueness, & uniform optical weight (`VER-05`); `OD-04` baseline (`Strict SVG 1.1` mandatory `Profile 1` / opt-in `2–3` vs `Modern Static` `2–3`) obeyed; zero prohibited constructs (`<meshgradient>`, `conic-gradient()`, `context-*`); `ENG-14` 5-context ARIA matches embedding role; `OUT-04` token map accurate. | `EXEC != None`: `svg_audit.py batch-check` + baseline scan.<br>`HasVisualLoop`: Uniform-scale composite contact sheet (`VER-05`).<br>`CORE`: Full item-by-item manual audit. | Cross-file ID collision or prohibited construct (`<meshgradient>`, `context-*`) -> `Blocking`. `Strict 1.1` violation (`href`, `feDropShadow`, `paint-order`, `vector-effect`), `Mode 3` style bleed, Set Style Contract drift, wrong `ENG-14` ARIA binding (`<desc>` in `aria-labelledby`, `role="img"` hiding `Profile 3` labels), `OUT-04` mismatch -> `Major`. | Without `HasVisualLoop`: claim caps at `structurally-batch-checked` (if 100% items audited structurally); optical weight harmony placed in `Unverified / Not Run`. |

### 1.4 Retirement & Evidence-Preservation Reconciliation (`TDR-QV-01`)

| Field | Decision Specification (`TDR-QV-01`: Unification on Phase 1 v2.0 Model & Retirement of `L1–L5` / `QA-02`) |
| :--- | :--- |
| **Problem** | [`E:\New\quality-assurance.md`](file:///E:/New/quality-assurance.md) uses linear verification levels (`L1`–`L5`), five custom quality dimensions (§1.1), `QA-02` / `D-04` ("no aggregate status"), `Critical/Minor/Note` severities, `QC-54` ("never overwrite"), `QC-61` (`15%` text slack), `QA-21` (`128px/1024px`), and `BA-01..08`, and legacy `CAP-*` predicates (`CF-18`), directly contradicting [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) (`CF-15`, `CF-18`, `CF-19`, `CF-20`, `CF-21`). Maintaining both systems creates contradictory gates and reporting drift. |
| **Phase 1 Requirement** | `§9.1` (4 Quality Layers), `§14.1–14.3` (`VER-01..06`, `RPT-01..06`, 5 Outcome States, `Asset Audit Verdict`, 7 Claim Categories), `§17.1 #4`, `§17.2`, `PRES-03`, `ENG-13`, `VIS-03`. |
| **Options Considered** | (A) Keep `L1–L5` inside `quality-assurance.md` and translate only in `SKILL.md`; (B) Retire `L1–L5`, `QA-02`/`D-04`, and conflicting legacy IDs completely while preserving every valid underlying evidence distinction from `E:\New\quality-assurance.md` §2.1–2.2, §5.1, and §8.3 inside Phase 1 v2.0's 4 Layers + 7 Claims + 5 Outcome States + `RPT-06`. |
| **Reasoning** | Option A creates two competing reporting taxonomies (prohibited by `CF-19`), conflates browser rendering with host compatibility (`L5`), and encourages `QA-02` refusal of deterministic Outcome States required by Meta-Consumers (`RPT-01`). Option B eliminates dual vocabularies while retaining 100% of the hard-won anti-inflation and diff-evidence precision of `E:\New`. |
| **Selection** | **Option B** — Complete taxonomy migration to Phase 1 v2.0 vocabulary with explicit legacy retirement mapping below. |
| **Trade-offs** | Requires updating `references/quality-assurance.md` and `references/design-language.md` (§8 `DQ-*` wording) during Phase 3 rather than copying `E:\New` verbatim; adds brief migration notes in `CHANGELOG.md`. |
| **Failure Conditions** | Any retired v1.x token (`L1–L5`, `CAP-*`, `MODE-06`, `D-04`, `D-09`, `BA-01..08`, `TOOL-03`, `SE-45`, `QC-54`, `PIPE-01`, `QA-02`) leaking into Phase 3 `iconography/` normative specs or JSON outputs. |
| **Verification Method** | Automated banned-term regex audit across `docs/architecture/` normative sections and all `iconography/` files (`@integrator` Stage F check). |
| **Residual Limits** | Legacy `E:\New\*.md` files remain immutable read-only historical references and retain old tokens untouched outside the package. |

#### Legacy Evidence Preservation & Retirement Crosswalk

| Retired v1.x Term / Rule | Preserved Evidence Distinction (Retained in Substance) | Canonical Phase 1 v2.0 Replacement |
| :--- | :--- | :--- |
| `L1 Generated / Source-reviewed` | Reading markup establishes syntax/rule adherence *by inspection*, never validity, rendering, or appearance (`QA-01`, `QA-03`). | `Syntax Checked` (`source-syntax-reviewed`) + `Structurally Audited` (`[manual]`) + Quality Layers 1–2 partial -> `VERIFIED_WITH_CAPABILITY_GAPS` |
| `L2 Structurally validated` | Parser acceptance + ID/ref checks prove parseability, never rendering or text fit (`§2.1`). | `Syntax Checked` (`XML/parser-checked` via `svg_audit.py` or `InteractiveDOM`) + `Structurally Audited` (`[tool-backed]`) + `SAFE-01..05` AST clearance |
| `L3 Rendered` | Non-error raster output proves renderer acceptance, never visual quality or cross-renderer parity (`§2.1–2.2`). | `Rendered` (`rendered`, gated on `HasRenderEngine` + zero errors + confirmed non-empty output; caveats `sanitized-copy`, `RENDER=Limited`, `OD-07`) |
| `L4 Visually inspected` | Direct observation of rendered output within named scope (engine, sizes, backdrops, reference), never untested scales/renderers (`§2.1–2.2`). | `Visually Inspected` (`visually-inspected`) + `Reference Matched` (`reference-matched`) + `Batch Verified` (`batch-verified`) via `HasVisualLoop` (`VER-04`, `VER-05`) |
| `L5 Browser-tested` & `D-09` | Viewed capture in a named browser engine supports render+visual for *that browser only*, never all browsers or design editors (`QA-12`, `QA-40–41`). | `Rendered` + `Visually Inspected` sourced from `PREVIEW = InteractiveDOM` (naming browser engine), plus explicit `RPT-02`/`RPT-04` ban on untested browser/editor claims |
| `§5.1` Diff Evidence Tiers | Structural AST diff (excludes comments/whitespace) vs. line diff (covers formatting) vs. manual located diff vs. unverified `"by construction"` (`QA-30–31`). | `Modification Scoped` (`modification-scoped` with `HasVisualLoop`, else `structurally-modification-scoped [structural-ast-and-line-diff \| structural-ast-diff \| line-text-diff \| manual-located-diff]`) or omitted (`Unverified / Not Run`, `VER-06`) |
| `QA-02` & `D-04` | No false aggregate `"fully verified"` badge masking capability gaps. | **5 Outcome States** (`VERIFIED_COMPLETE` strictly gated; capability gaps force `VERIFIED_WITH_CAPABILITY_GAPS`) + `Asset Audit Verdict` (`RPT-01`) |
| `Critical / Major / Minor / Note` | `Minor`/`Note` are non-blocking; `Critical`/`Major` require fix or explicit disclosure. | **`RPT-06` Severities:** `Blocking` (replaces `Critical`), `Major` (retained), `Advisory` (replaces `Minor` + `Note`) |
| `QC-54`, `QC-61 (15%)`, `QA-21 (128/1024px)`, `LOOP-02`, `BA-01..08` | Preservation of untouched targets, fallback font margin, multi-scale renders, finite loop, golden suite. | `PRES-03`, `ENG-13` (`>=20%` H / `>=25%` V), `VIS-03`/`VER-04` (min/max + `16px` UI floor), `PORT-04` (`TQ-03`), `§17.2` 12 Benchmarks |

---

## 2. Verification State Model & Corrected Pipeline Order (`CF-06`, `VER-01..06`)

### 2.1 Two-Phase Verification Pipeline (Fixing Stage 6/7 Security Inversion)

Every execution must enforce a strict temporal boundary between **Phase A (Pre-Render Input Intake & Security Gate)** and **Phase B (Post-Final-Artifact Verification Loop)**:

```
[EXISTING INPUTS / OD-07 SPRITES]
       │
       ▼
═══════════════════════════════════════════════════════════════════════════
PHASE A — PRE-RENDER INPUT INTAKE & SECURITY GATE (Mandatory BEFORE Render)
═══════════════════════════════════════════════════════════════════════════
  Step A1 (INP-01): Binary magic-byte check, UTF-8/UTF-16 BOM decode,
                    U+0000 / XML control char check, <svg> root (.tsx/.vue -> TYPE_MISMATCH)
  Step A2 (SAFE-07/01/02): Path/symlink containment (PATH_VIOLATION),
                    fail-closed DTD/entity block (DTD_FORBIDDEN),
                    byte/depth/DAG expansion ceilings (RESOURCE_LIMIT_EXCEEDED / CIRCULAR_REFERENCE)
                    [Mode 5 / Inspect & Audit may run bounded unexpanded AST pass]
  Step A3 (SAFE-05/PRES-01/SAFE-03): Multi-vector hazard scan incl. OD-07 sprites.
                    ├─ EXEC=None & untrusted/PRES-01 -> SECURITY_UNVERIFIED_NO_PARSER
                    │  & abort InteractiveDOM/PassiveArtifact (PREVIEW_BLOCKED_UNSAFE)
                    └─ EXEC!=None & PRES-01 active hazards -> require svg_preview_sanitize.py
                       ephemeral sanitized-copy (zero source mutation), else PREVIEW_BLOCKED_UNSAFE
       │
       ▼ (Optional Pre-Edit Diagnostic Symptom Render ONLY after A1–A3 clear; 0 claim credit)
[ANALYSIS, PRE-FLIGHT DESIGN PLAN (VIS-01), AUTHORING / EDIT / VARIATION / REPAIR / BATCH]
       │  (Mode 4: Halt-Before-First-Overwrite preflight across ALL N items per ERR-03)
       ▼
═══════════════════════════════════════════════════════════════════════════
PHASE B — POST-FINAL-ARTIFACT VERIFICATION STATE MACHINE (VER-01..06)
═══════════════════════════════════════════════════════════════════════════
  Stage B1 [PARSE & AUDIT — VER-02]:
     svg_audit.py check (EXEC!=None) OR InteractiveDOM strict XML parse + CORE manual
     OR CORE manual review. Checks Layer 1–2 + SAFE-04/06 allowlist + OD-04 baseline.
     (Fatal XML/security/ceiling failure -> abort render! Enter B5 or FAIL/BLOCK.)
       │
       ▼ (Only if Stage B1 clears security/bounds AND HasRenderEngine AND SAFE-03 clear)
  Stage B2 [SAFE LIVE RENDER — VER-03]:
     Execute qualified renderer (or svg_preview_sanitize.py copy if PRES-01 retained;
     or <symbol> <use href="#..."/> harness). Confirm zero errors + non-empty output
     (via VISION=ClosedLoop, programmatic pixel check, or DOM getBBox()/canvas readback).
       │
       ▼ (Only if Stage B2 succeeded AND HasVisualLoop)
  Stage B3 [VISUAL INSPECT & SET/REF COMPARISON — VER-04, VER-05]:
     Observe renders at min & max target display scales (16px UI floor) over light & dark
     surfaces; inspect containment, winding, seams, text fit, contrast, 1B reference match,
     and 100% uniform-scale contact sheet (Modes 3, 4, multi-file SUP-02).
       │
       ▼ (Required for Modes 2, 5, Optimize out-of-scope, compound edits)
  Stage B4 [BASELINE DIFF & MODIFICATION SCOPE — VER-06]:
     Run svg_audit.py diff (or line/manual diff) + before/after visual comparison (if HasVisualLoop)
     verifying 100% confinement to Change Set + listed dependents (PRES-02).
       │
       ▼
  ┌── Defect found in B1–B4? ── YES ──▶ Stage B5 [BOUNDED REFINEMENT — PORT-04]
  │                                       ├─ Within budget (TQ-03) & respects ENG-*/PRES-*?
  │                                       │    YES -> Apply root-cause fix -> INVALIDATE VER-01
  │                                       │           (state -> STALE_EDITED) -> Loop back to Stage B1!
  │                                       │    NO  -> REFINEMENT_LIMIT_REACHED -> FAILED_VERIFICATION
  │                                       │           (Withhold live FS writes across Modes 1–5!)
  NO
  ▼
  Stage B6 [CURRENCY LOCK & DELIVERY — VER-01, PRES-03, ERR-03, RPT-01..06]:
     Confirm zero edits since Stage B1–B4 (`CURRENT_VERIFIED`); stage/commit (svg_stage.py or
     validated host FS write + read-back diff) or emit XML/ledger; render RPT-05 output.
```

### 2.2 Artifact Verification State Machine & `VER-01` Currency Invalidation

Each asset under evaluation carries an explicit per-artifact verification state:

| State | Meaning | Permitted Claim Categories | Valid Transitions |
| :--- | :--- | :--- | :--- |
| `UNVERIFIED` | Created, edited, or freshly loaded; zero Phase B checks run on current bytes. | None | `-> INTAKE_BLOCKED` (Phase A fail), `-> AST_CHECKED` (Stage B1 pass) |
| `INTAKE_BLOCKED` | Halted in Phase A (`TYPE_MISMATCH`, `DTD_FORBIDDEN`, `RESOURCE_LIMIT_EXCEEDED`, `PATH_VIOLATION`, unrepairable `CIRCULAR_REFERENCE`, Tier 3/4 block). | None (diagnostics only) | Terminal -> `BLOCKED_PRECONDITION` |
| `AST_CHECKED` | Passed Stage B1 (`VER-02`) on current `sha256` (zero subsequent edits). | `Syntax Checked`, `Structurally Audited` (plus `structurally-modification-scoped` / `structurally-batch-checked` if diff/batch static checks ran) | `-> RENDERED` (Stage B2 pass), `-> DIFF_SCOPED`, `-> CURRENT_VERIFIED` (if no further capabilities exist), `-> STALE_EDITED` |
| `RENDERED` | Passed Stage B1 + Stage B2 (`VER-03`) on current bytes with confirmed non-empty output. | Above + `Rendered` (with caveats if `sanitized-copy`/`Limited`/`OD-07`) | `-> VISUALLY_INSPECTED` (Stage B3 pass), `-> DIFF_SCOPED`, `-> CURRENT_VERIFIED` (if `VISION != ClosedLoop`), `-> STALE_EDITED` |
| `VISUALLY_INSPECTED` | Passed Stage B1–B3 (`VER-04`/`VER-05`) on current bytes across required scales/backdrops/siblings. | Above + `Visually Inspected` + `Reference Matched` / `Batch Verified` (if executed) | `-> DIFF_SCOPED` (Stage B4 pass), `-> CURRENT_VERIFIED`, `-> STALE_EDITED` |
| `DIFF_SCOPED` | Passed Stage B4 (`VER-06`) confirming `Change Set` confinement on current bytes. | Above + `Modification Scoped` (`modification-scoped` or `structurally-modification-scoped`) | `-> CURRENT_VERIFIED`, `-> STALE_EDITED` |
| `CURRENT_VERIFIED` | All runnable checks in host Capability Context finished on **exact final artifact bytes** with zero unresolved `Blocking` defects. | All verified claims locked for current `sha256` | `-> VERIFIED_COMPLETE` or `-> VERIFIED_WITH_CAPABILITY_GAPS` or `-> COMPLETED_PARTIAL` (phased/partial batch) |
| `STALE_EDITED` | **Triggered immediately by ANY modification** to the SVG (geometry, ID re-scoping, attribute order, precision, formatting, or `<defs>` cleanup). | **ZERO** — clears all prior `AST_CHECKED`..`DIFF_SCOPED` claims for that asset (and invalidates `Batch Verified` across the parent batch set!). | Must transition `-> UNVERIFIED -> Stage B1` before delivery. |
| `REFINEMENT_EXHAUSTED` | `PORT-04` budget hit zero with unresolved defects (`REFINEMENT_LIMIT_REACHED`). | Diagnostic findings only; **live writes withheld** | Terminal -> `FAILED_VERIFICATION` |

### 2.3 Verification Profiles by Operating Mode & Operation

| Mode / Operation | Phase A Required? | Stage B1–B4 Verification Scope | Special Currency / Scoping Rules |
| :--- | :--- | :--- | :--- |
| **`Mode 1` (`1A`/`1B`)** | Raster `INP-01`/`03` (for `1B`); `SUP-04` exemplars if any | Full B1 + B2 + B3 (`1B` adds `Reference Matched` + `TOL-*` if `1B-Exact`) | Routine `Profile 1` exempt from `VIS-01`/`AUTO-03`; `Profile 2` w/ filter/mask/layered gradients & `Profile 3` emit `VIS-01` plan checked against final XML in B1. |
| **`Mode 2` (Modify)** | **Mandatory** (`A1–A3` before any diagnostic render) | **Simple single-string/attr edit:** B1 (`ENG-01/13/15`, `SAFE-04`, `Change Set` bounds) + B4 (`VER-06` diff) + B2/B3 if `HasRenderEngine`/`HasVisualLoop`.<br>**Complex/structural edit:** Full B1–B4. | Must check CSS cascade (`style=""` / `<style>`) and `viewBox` overflow (`Tier 3` gate). Pre-existing `PRES-01` hazards trigger `SAFE-03` quarantine. |
| **`Mode 3` (Variations)** | **Mandatory** on canonical source + `OD-07` sprites | Full B1–B4 per derived variant + **canonical-defect gate** + canonical `sha256` invariance + B3 (`VER-05` side-by-side vs Style Source) | Any variant edit invalidates both variant claims and cross-set `Batch Verified` until re-checked. Default static `SAFE-04` outputs unless retention authorized. |
| **`Mode 4` (Batch)** | On `SUP-04` exemplars/sprites if any | **All *N* items individually** through B1–B2 + Set Style Contract & global ID uniqueness + B3 (`VER-05` 100% contact sheet) | **Strict `ERR-03` gate:** B1–B4 preflight MUST complete across **all *N* items** (`Halt-Before-First-Overwrite`) prior to live disk commit. |
| **`Mode 5` (Repair)** | **Mandatory** (`A1–A3`, allowing bounded unexpanded AST for cycle triage) | Defect checks + B1 (`Mode 5` Confirmed Defect rules ONLY) + B2/B3 (if `HasRenderEngine`/`HasVisualLoop`) + B4 (`VER-06`) | **Zero silent optimize:** Valid bloat (`unused <defs>`, wrapper `<g>`, `.0`, `transform` nesting `> 2`) emits `0` defects -> returns `NO_DEFECTS_FOUND` if clean with zero edits. |
| **`SUP-01` (`Optimize`)** | **Mandatory** | Level 1 (Hook-Safe Lossless): B1 + B4 (`VER-06` hooks/comments/editor NS verbatim) + B2/B3 + size delta.<br>Level 2 (Lossy): Tier 3 consent + B1–B4 visual equivalence (`VER-04`). | Without `HasVisualLoop`, Level 2 lossy equivalence is explicitly `Unverified / Not Run` (`VERIFIED_WITH_CAPABILITY_GAPS`). |
| **`SUP-02` (`Inspect & Audit`)** | **Mandatory** (`A1–A3`, 0 writes) | Read-only B1 + B2 (`SAFE-03`-compliant preview only) + B3 (`VER-04`/`VER-05` if multi-file). Output: `Asset Audit Verdict` + `Outcome State`. | Zero file mutations (`1..N -> 0`). Never pauses for repair consent; reports findings + remediation advisories immediately. |
| **`SUP-03` (Compound)** | Union of active phases | Union of all active phase gates (`INP-01`, `VER-02..06`, `ERR-03`). | If Phase 1 (`Inspect & Audit`) finishes and Phase 2 pauses at Tier 3, deliver Phase 1 findings immediately alongside Phase 2 `BLOCKED_PRECONDITION`. |

### 2.4 `TDR-QV-02`: Mandatory Pre-Render Security Gate & Stage B1–B4 Ordering

| Field | Decision Specification (`TDR-QV-02`: Reversing Recovered Stage 6/7 Render-Before-Validate Inversion) |
| :--- | :--- |
| **Problem** | Recovered [`E:\New\ARCHITECTURE.md`](file:///E:/New/ARCHITECTURE.md) §9.2 and [`E:\New\quality-assurance.md`](file:///E:/New/quality-assurance.md) §9 execute rendering and visual inspection (Stage 6) *before* XML parsing and structural/security checks (Stage 7), exposing renderers and browser DOM previews to XXE, amplification bombs, SSRF, and stored XSS (`CF-06`). |
| **Phase 1 Requirement** | `INP-01`, `SAFE-01..03`, `SAFE-05`, `SAFE-07`, `ERR-01`, `VER-01..06`. |
| **Options Considered** | (A) Keep render-first with heuristic LLM glance; (B) Strictly enforce Phase A (`INP-01` -> `SAFE-07/01/02/05` -> `SAFE-03`) before any existing-SVG render, and Phase B (`Stage B1 Parse/AST -> B2 Safe Render -> B3 Visual Inspect -> B4 Baseline Diff -> B5 Refine + VER-01 Invalidate`) for all deliverables. |
| **Reasoning** | Rendering or mounting unvalidated XML allows `<!DOCTYPE>` entity expansion, `<use>`/`<feImage>` memory bombs, `<script>` execution, and UNC/network leaks before safety filters ever inspect the DOM. Even newly generated SVGs can accidentally contain degenerate infinite loops or `<filter>` bounds blowing raster memory unless Stage B1 checks bounds/syntax first. |
| **Selection** | **Option B** — Mandatory Parse/Security-Before-Render in both Phase A and Phase B. |
| **Trade-offs** | Adds one fast deterministic `svg_audit.py check` (or manual scan) step before rendering; diagnostic pre-edit symptom renders in `Mode 5` must wait for Phase A clearance and sanitize active vectors (`SAFE-03`). |
| **Failure Conditions** | Any workflow invoking `RENDER` or `InteractiveDOM`/`PassiveArtifact` on an unparsed/unsanitized SVG, or retaining pre-edit diagnostic claims after editing (`VER-01` violation). |
| **Verification Method** | Benchmark Cat 11 (`XXE`/`<use>`-bomb/`<script>`) verifying zero renderer/DOM invocation on Phase A reject, and Cat 2/6 edit-after-render tests verifying `VER-01` re-execution. |
| **Residual Limits** | Under `EXEC = None`, Phase A cannot run deterministic XML AST checks, so untrusted pre-existing inputs remain `SECURITY_UNVERIFIED_NO_PARSER` and preview is blocked unless host enforces `SAFE-03` clause (b) CSP sandbox. |

---

## 3. Evidence-Gated Claim Matrix (7 Semantic Claim Categories)

### 3.1 Anti-Inflation Invariants (`RPT-04`)

The following claim inflations and metric substitutions are strictly **prohibited** across all modes, human summaries, and Meta-Consumer envelopes:
1. **Source != Parser:** Manual XML reading (`CORE`) MUST NEVER emit `XML/parser-checked` (`VER-02`).
2. **Parser != Render:** Deterministic XML/AST checks (`svg_audit.py`) MUST NEVER assert `rendered` or `"renders cleanly"` (`VER-03`, `RPT-04`).
3. **Render != Visual Inspection:** Headless `RENDER != None` exit code `0`, non-blank pixel counts, `getBBox() > 0`, and automated pixel-diff metrics (**SSIM, RMSE, PSNR, perceptual hash**) MUST NEVER assert `visually-inspected` or `reference-matched` when `VISION != ClosedLoop` (`RPT-04`).
4. **Greenfield `InteractiveDOM` != `EXEC` Security Clearance:** Browser DOM parsing + visual inspection under `EXEC = None` yields `XML/parser-checked` (XML parse) + `rendered` + `visually-inspected`, **NOT** `structurally-audited [tool-backed]` or parser AST security clearance (`RPT-01`).
5. **Sanitized Preview != Full Asset Verification:** Rendering an `svg_preview_sanitize.py` copy proves visual behavior of the static layer ONLY; preserved `<script>`/SMIL/`<foreignObject>` behavior stays unverified (`VER-01`, `SAFE-03`).
6. **Single Frame != Motion:** Viewing one rendered frame of a `PRES-01`-preserved animated SVG NEVER verifies animation timing or motion (`SE-50..58` distinction).
7. **One Browser != All Renderers or Design Editors:** Browser `InteractiveDOM` inspection proves behavior in that named engine at inspected scales only; never claim cross-browser or vector-editor compatibility (`RPT-02`).
8. **User Observation != Agent Verification:** Keep `"user-reported: <what>"` strictly separate from agent claim arrays (`E:\New\quality-assurance.md` §2.2).

### 3.2 Canonical Seven-Category Claim Matrix

Per `SPECIFICATION.md` §14.2, items 6 (`Batch Verified`) and 7 (`Modification Scoped`) embed their visual-vs-structural distinction directly in their canonical claim label without appending duplicate provenance suffixes:

| # | Claim Category | Canonical Claim Token(s) & Required Qualifiers | Minimum Objective Post-Final-Artifact Evidence | Capability Preconditions | Establishes | Explicitly Does NOT Establish | If Unattainable (`Unverified / Not Run`) |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Syntax Checked** | `XML/parser-checked` *(names parser)*<br>**OR**<br>`source-syntax-reviewed` *(manual fallback)* | **`XML/parser-checked`:** Deterministic strict XML parse with DTD disabled (`svg_audit.py` OR `InteractiveDOM` strict `image/svg+xml` DOM parse) returned zero syntax errors on exact final bytes.<br>**`source-syntax-reviewed`:** Full manual lexical read of exact final SVG source confirming well-formedness & root `xmlns`. | Parser: `EXEC != None` OR `PREVIEW = InteractiveDOM`.<br>Manual: `CORE`. | Parser: XML engine accepted well-formed UTF-8/16 SVG XML.<br>Manual: Agent read source and observed no XML syntax flaws. | Visual rendering, text fit, geometry containment, cross-renderer parity, or (for DOM parse/`CORE`) `EXEC` AST security clearance. | Always reachable at `source-syntax-reviewed` if source was read; if XML was not inspected in full, state `"syntax not checked"`. |
| **2** | **Structurally Audited** | `structurally-audited [tool-backed]`<br>**OR**<br>`structurally-audited [partial: <tool>; <manual>]`<br>**OR**<br>`structurally-audited [manual]` | **`[tool-backed]`:** `svg_audit.py check` executed post-final-artifact over Layer 1–2 geometry/bounds/`NCName`/`#ref`/baseline/`SAFE-01..07`/`OD-07` sprites.<br>**`[partial: ...]`:** Deterministic XML/DOM parse or bounded unexpanded AST + manual Layer 1–2 review.<br>**`[manual]`:** Complete manual `CORE` Layer 1–2 source audit naming checks inspected. | `[tool-backed]`: `EXEC != None`.<br>`[partial]`: `InteractiveDOM` or partial `EXEC` + `CORE`.<br>`[manual]`: `CORE`. | Audited structural/engineering/security rules in source & DOM AST match declared scope (`OD-04`, `ENG-*`, `SAFE-*`). | Visual appearance, clip/mask/filter compositing pixels, actual fallback text width/overlap, or XSS clearance when `[manual]`/`InteractiveDOM`-only. | If `EXEC = None` on existing untrusted SVGs, attach `SECURITY_UNVERIFIED_NO_PARSER` + disclose missing AST checks. |
| **3** | **Rendered** | `rendered` *(with engine name; mandatory caveats if applicable: `[sanitized-copy]`, `[RENDER=Limited: <features>]`, `[OD-07 external-sprite-waived]`, `[<symbol>-harness]`)* | Qualified `HasRenderEngine` executed on exact final bytes (or `svg_preview_sanitize.py` copy per `SAFE-03`, or `<use href="#id"/>` `<symbol>` harness) with **zero fatal parse/CSS/render errors** **AND** **non-empty output confirmed objectively** via: (a) `VISION = ClosedLoop`, OR (b) `EXEC` programmatic raster non-empty pixel check, OR (c) `InteractiveDOM` `getBBox()` (`w>0, h>0`) / canvas pixel readback. | `HasRenderEngine` (`RENDER != None` or `PREVIEW = InteractiveDOM`), `SAFE-03` clear, Stage B1 pass, plus objective non-empty confirmation. | Named engine parsed and rasterized the SVG (or static sanitized layer) without fatal error into non-empty pixels/geometry. | **Visual correctness**, absence of clipping/overlap/seams, reference match, text legibility, behavior of stripped active hazards, or parity in other engines. | Omit `rendered`; disclose `"rendering not executed"` (and reason: `RENDER=None`, `PREVIEW_BLOCKED_UNSAFE`, or non-empty pixel check missing). |
| **4** | **Visually Inspected** | `visually-inspected` *(scope: engine, min/max display sizes, light/dark backdrops; `[sanitized-copy]` if `SAFE-03`)* | `HasVisualLoop` (`HasRenderEngine` + `VISION = ClosedLoop` qualified via `EXEC-03`) directly observed rendered image(s) of **exact final artifact** at required min/max scales (`VIS-03` `16px` check floor) and contrasting light/dark backdrops (`VER-04`), checking containment, winding, opacity seams, text fit, craft & contrast (`QUAL-01..02`). | `HasVisualLoop` AND Stage B2 `rendered` satisfied on final bytes. | Observed rendered image matches checked Layers 2–4 visual criteria within named engine, sizes, and backdrops. | Untested sizes, untested engines/browsers/OS fonts, design editors, motion across animation frames, or hazards stripped in `[sanitized-copy]`. | Omit `visually-inspected`; disclose `"visual appearance / multi-scale legibility not inspected"` + reason (`VISION != ClosedLoop` / `RENDER=None` / `PREVIEW_BLOCKED_UNSAFE`). |
| **5** | **Reference Matched** | `reference-matched` *(mode: `1B-Exact` \| `1B-Metaphor` \| `Mode 3 Style Source`; scope)* | Category 4 (`Visually Inspected`) satisfied **PLUS** `VISION` observed user visual reference / Style Source and executed transform-aware side-by-side comparison of final rendered output across `QUAL-01` hierarchy (7-tier priority for `1B-Exact`, grammar match for `1B-Metaphor`, or `Mode 3` style transfer with delta exemptions). | `HasVisualLoop` + visual reference/Style Source viewed (`VISION = ClosedLoop` covers both). | Rendered output corresponds visually to reference/Style Source within selected `TOL-*` / conceptual contract for inspected scope. | Exactness of `[R]` reconstructed occluded details or pixel equality beyond calibrated tolerances. | Omit `reference-matched`; disclose `"reference fidelity visually unverified"` (even if source coordinates matched `TOL-*` statically). |
| **6** | **Batch Verified** | `batch-verified` *(full set visual + structural)*<br>**OR**<br>`structurally-batch-checked` *(structural only)* | **`batch-verified`:** 100% of items audited structurally against `QUAL-03` & global `NCName` IDs **AND** `HasVisualLoop` inspected **100% of rendered siblings side-by-side at uniform scale** (ephemeral SVG contact sheet or sequential uniform-scale renders, `VER-05`).<br>**`structurally-batch-checked`:** 100% of items audited structurally (`svg_audit.py batch-check` or full `CORE` audit) without full-set visual inspection. | `batch-verified`: `HasVisualLoop` + 100% set.<br>`structurally-batch-checked`: `CORE` or `EXEC` + 100% set. | `batch-verified`: Full set satisfies Set Style Contract & optical weight harmony.<br>`structurally-batch-checked`: Structural attributes/IDs uniform across 100% of set. | `structurally-batch-checked` does NOT establish matched perceived optical weight or visual harmony. Spot-checking `< 100%` earns **neither** claim! | If `< 100%` items inspected or visual contact sheet unexecuted, disclose exact item coverage and missing visual set parity. |
| **7** | **Modification Scoped** | `modification-scoped` *(diff + visual before/after)*<br>**OR**<br>`structurally-modification-scoped` *(diff only; tag: `structural-ast-and-line-diff` \| `structural-ast-diff` \| `line-text-diff` \| `manual-located-diff`)* | **`modification-scoped`:** Baseline-to-final diff confirmed `Change Set` confinement (`PRES-02`) **AND** `HasVisualLoop` compared before/after renderings at same engine/scale confirming visual changes match target scope (`VER-06`).<br>**`structurally-modification-scoped`:** Diff ran without visual before/after (`[structural-ast-and-line-diff]` from `svg_audit.py diff` covers `ast_elements`, `attributes`, `ids`, `tree_order`, `text_nodes`, `comments`, `whitespace`, `attribute_formatting`, `editor_namespaces`; `[structural-ast-diff]` covers AST excluding formatting/comments; `[line-text-diff]` covers exact line/text bytes; `[manual-located-diff]` covers read-only inspected regions only). | `modification-scoped`: `HasVisualLoop` + diff.<br>`structurally-modification-scoped`: `EXEC` (`svg_audit.py diff`) or `CORE` line/located diff. | Unintended regressions outside authorized `Change Set` (and visual appearance for `modification-scoped`) did not occur within diff's stated coverage. | `[structural-ast-and-line-diff]` excludes `visual_rendered_appearance`; `[structural-ast-diff]` does not verify comments/whitespace unless `[line-text-diff]` or combined mode ran; `[manual-located-diff]` covers unread regions ONLY if stated `"not verified"`. | If **no diff** ran at all: emit **neither** claim; write `"unrelated elements left untouched by construction; not diff-verified"` under `Unverified / Not Run`. |

---

## 4. Delivery Outcome States, `Inspect & Audit` Verdicts & Operational Tokens

### 4.1 Five Mutually Exclusive Delivery Outcome States (`§14.2`, `RPT-01`)

Every execution assigns **exactly one** Delivery Outcome State evaluated strictly in descending precedence (`1 -> 5`):

| Precedence | Outcome State | Exact Entry Criteria | Write / Output Contract |
| :---: | :--- | :--- | :--- |
| **1** | **`BLOCKED_PRECONDITION`** | Execution halted with **zero** deliverable SVGs emitted or persisted due to: `TYPE_MISMATCH`, `DTD_FORBIDDEN`, `RESOURCE_LIMIT_EXCEEDED`, evaluation-blocking `CIRCULAR_REFERENCE`, `PATH_VIOLATION`, `HASH_MISMATCH`, unresolved Autonomy Tier 3 gate (`AUTO-01`, `AUTO-03`, `MODE-02` `viewBox` overflow, `MODE-03` canonical defect, `MODE-04` pilot gate, `SUP-01` lossy consent, `PRES-01` script/hazard strip consent, `SUP-04` conflicting exemplars, `1B` ownership/ambiguity), Tier 4 non-goal refusal (`AUTO-04`), `Mode 4` `atomic-all` preflight halt on item `k`, `PREVIEW_BLOCKED_UNSAFE` when live preview was the sole requested task, or `SECURITY_UNVERIFIED_NO_PARSER` when parser security clearance was explicitly required. | **Zero live writes**, **zero deliverable SVGs emitted** (except completed read-only Phase 1 `Inspect & Audit` findings in `SUP-03` compound pause, §4.3). Surface exact blocking token + options/diagnostics. |
| **2** | **`FAILED_VERIFICATION`** | Execution ran and failed deliverable verification: unresolved `Blocking` defect (or unaccepted confirmed `Major` defect in `Modes 1–5`/`Optimize`), `PORT-04` retry exhaustion (`REFINEMENT_LIMIT_REACHED`), `atomic-all` batch abort on mid-commit sequential host `FS` I/O error (`ERR-03`), authorized `commit-valid-with-ledger` batch persisting **`0`** verified items, or any non-`commit-valid-with-ledger` run achieving zero clean persistence post-failure. | **Withhold live workspace writes/overwrites** (`PORT-04`); report exact per-file disk state in `OUT-03` Ledger on mid-commit I/O abort; output diagnostic SVG/diff only as non-live text. |
| **3** | **`COMPLETED_PARTIAL`** | (a) `FS = None \| ReadOnly` phased batch turn emitted verified slice `1..k` (`1 <= k < N`, zero blocking defects on slice, `OUT-01`: `"Emitted k of N; Pending N-k"`), **OR** (b) Explicitly authorized `commit-valid-with-ledger` batch persisted/emitted `k >= 1` preflight-verified items while isolating blocked/failed/single-target-I/O-aborted items in `OUT-03` Ledger (takes batch-level precedence over individual item blocks/failures whenever `k >= 1` clean items persist!). | Persist/emit ONLY verified items; record every isolated/failed/aborted item `1:1` in `OUT-03` Status Ledger with exact reason and disk state. |
| **4** | **`VERIFIED_WITH_CAPABILITY_GAPS`** | 100% of checks runnable under the host Capability Context passed post-final-artifact with zero unresolved `Blocking` defects (and `NO_DEFECTS_FOUND` if `Mode 5` clean), **AND at least one verification layer did not run or carried a capability caveat**: `EXEC = None` (even if `InteractiveDOM + ClosedLoop` ran!), `HasRenderEngine = False`, `RENDER = Limited` dropping asset constructs (`ERR-02`), `VISION != ClosedLoop`, `PREVIEW_BLOCKED_UNSAFE` (edit/audit succeeded safely while preview aborted), `EXEC-03` fontless `<text>` substitution, `OD-07` external workspace sprite render gap, `SAFE-03` `[sanitized-copy]` preview of `PRES-01` hazards, or `SUP-01` Level 2 lossy without `HasVisualLoop`. | Complete deliverable emitted/persisted (`PRES-03`); mandatory `Unverified / Not Run` disclosure (`RPT-03`) naming all unexecuted layers/caveats. |
| **5** | **`VERIFIED_COMPLETE`** | 100% of applicable layers executed post-final-artifact with zero unresolved `Blocking` defects and zero capability caveats: `XML/parser-checked` + `EXEC != None` parser-backed AST security clearance (`no SECURITY_UNVERIFIED_NO_PARSER`) + `RENDER = SpecCompliant` (or full-support `InteractiveDOM` without `sanitized-copy`/fontless/`OD-07` gaps for asset constructs) + `VISION = ClosedLoop` across required `VER-04` scales/backdrops (+ `VER-05` contact sheet if multi-asset; + `VER-06` diff & visual before/after if edit/repair/optimize). | Full deliverable persisted/emitted alongside verified evidence scope (`RPT-01`, `RPT-02`). |

### 4.2 Capability-Context Outcome Ceiling Truth Table (`CF-18` Orthogonal 6-Axis Model)

| Host Capability Profile (6-Axis) | Max Reachable `Outcome State` | Claims Permitted (When Passed Post-Final-Artifact) | Mandatory `Unverified / Not Run` Disclosure |
| :--- | :--- | :--- | :--- |
| `CORE` only (`FS=None\|RW`, `EXEC=None`, `RENDER=None`, `VISION=None`, `PREVIEW=None\|PassiveArtifact`) | **`VERIFIED_WITH_CAPABILITY_GAPS`** | `source-syntax-reviewed`, `structurally-audited [manual]`, `structurally-batch-checked`, `structurally-modification-scoped` *(if diff ran)* | Deterministic XML/AST security parsing (`SECURITY_UNVERIFIED_NO_PARSER` on untrusted SVGs), rendering, visual inspection, OS symlink verification (if `FS!=None`). |
| `EXEC=None, PREVIEW=InteractiveDOM, VISION=ClosedLoop` *(Greenfield `Mode 1`)* | **`VERIFIED_WITH_CAPABILITY_GAPS`** *(Strict `RPT-01` cap!)* | `XML/parser-checked` *(InteractiveDOM)*, `structurally-audited [partial: InteractiveDOM XML; CORE manual]`, `rendered`, `visually-inspected`, `reference-matched`, `batch-verified`, `modification-scoped` | Deterministic `EXEC` parser-backed AST security/amplification verification (`RPT-01`, §14.2 #4–5). |
| `EXEC=None, PREVIEW=InteractiveDOM, VISION=ClosedLoop` *(Existing untrusted/`PRES-01` SVG)* | **`VERIFIED_WITH_CAPABILITY_GAPS`** *(or `BLOCKED_PRECONDITION` if preview was sole goal)* | `source-syntax-reviewed`, `structurally-audited [manual]`, `structurally-modification-scoped` *(if diff ran)* | `PREVIEW_BLOCKED_UNSAFE` + `SECURITY_UNVERIFIED_NO_PARSER` (raw untrusted SVG blocked from DOM per `SAFE-03` unless host enforces CSP sandbox). |
| `EXEC!=None, RENDER=SpecCompliant, VISION=None` *(Headless CI / Meta-Consumer)* | **`VERIFIED_WITH_CAPABILITY_GAPS`** | `XML/parser-checked`, `structurally-audited [tool-backed]`, `rendered` *(with programmatic pixel check)*, `structurally-batch-checked`, `structurally-modification-scoped` | Visual inspection, aesthetic craft, multi-scale optical balance, reference matching (`VISION = None`). |
| `EXEC!=None, RENDER=SpecCompliant, VISION=ClosedLoop` *(Clean static asset)* | **`VERIFIED_COMPLETE`** | All 7 applicable Claim Categories (`XML/parser-checked`, `[tool-backed]`, `rendered`, `visually-inspected`, etc.) | None (unless `OD-07` external sprite render blocked or fontless `<text>` container triggers gap -> caps at `VERIFIED_WITH_CAPABILITY_GAPS`). |
| `EXEC!=None, RENDER=SpecCompliant, VISION=ClosedLoop` *(`PRES-01` active hazard -> `sanitized-copy`)* | **`VERIFIED_WITH_CAPABILITY_GAPS`** | `XML/parser-checked`, `structurally-audited [tool-backed]`, `rendered [sanitized-copy]`, `visually-inspected [sanitized-copy]`, `structurally-modification-scoped` *(or `modification-scoped [sanitized-copy]`)* | Runtime behavior and unstripped pixels of preserved active hazards (`<script>`/SMIL/`<foreignObject>`/external refs) per `VER-01` & `SAFE-03`. |

### 4.3 `Inspect & Audit` Dual Classification (`Outcome State` × `Asset Audit Verdict`) & Compound `SUP-03` Rules

For read-only `Inspect & Audit` (`SUP-02`), `Outcome State` reflects **audit execution completeness** (whether all verification layers ran), paired orthogonally with **`Asset Audit Verdict`**, which holds **strictly four canonical values** (`CLEAN` | `DEFECTS_FOUND` | `HAZARD_DETECTED` | `DEFECTS_AND_HAZARDS`), or `null` when execution halted at `Outcome State = BLOCKED_PRECONDITION` prior to auditing the asset (never invent a fifth `"BLOCKED"` verdict):

| Confirmed Defects (`Blocking` or `Major`) Found? | Active / External Security Hazards (`SAFE-05` / `SAFE-01..02`) Found? | `Asset Audit Verdict` | Audit Execution `Outcome State` (`RPT-01`, `§14.2`) |
| :---: | :---: | :--- | :--- |
| No *(0 defects; `Advisory`-only findings allowed, incl. benign visual-only SMIL `PRES-01` & benign existing CSS `<![CDATA[`)* | No *(0 `SAFE-05` hostile/external hazards in executed layers)* | **`CLEAN`** *(append mandatory `SAFE-03` preview-quarantine disclosure if benign `PRES-01` SMIL present)* | `VERIFIED_COMPLETE` *(only if `EXEC!=None` AST + `RENDER=SpecCompliant` + `VISION=ClosedLoop` all ran without `sanitized-copy` caveats)* **OR** `VERIFIED_WITH_CAPABILITY_GAPS` *(certifying zero findings within executed layers ONLY; never implies XSS/visual clearance under `EXEC=None`/`RENDER=None` or `[sanitized-copy]` preview)*. |
| Yes *(>= 1 `Blocking` or `Major` defect, incl. malformed XML or `--unexpanded-ast-on-cycle`)* | No | **`DEFECTS_FOUND`** | `VERIFIED_COMPLETE` or `VERIFIED_WITH_CAPABILITY_GAPS` *(audit succeeded in detecting defects across runnable layers — incl. `XML_SYNTAX_ERROR` & `--unexpanded-ast-on-cycle`; `0` file writes)*; if pre-audit blocked (`TYPE_MISMATCH`/`DTD_FORBIDDEN`/`PATH_VIOLATION`), `Outcome State = BLOCKED_PRECONDITION` with `Asset Audit Verdict = null`. |
| No | Yes *(>= 1 `SAFE-05` hostile/external hazard or unverified `OD-07` external failure)* | **`HAZARD_DETECTED`** | `VERIFIED_COMPLETE` *(only if sanitized preview inspected without gaps—otherwise `VERIFIED_WITH_CAPABILITY_GAPS` for `PREVIEW_BLOCKED_UNSAFE`, `sanitized-copy`, or `SECURITY_UNVERIFIED_NO_PARSER`)*; `Outcome State = BLOCKED_PRECONDITION` with `Asset Audit Verdict = null` if pre-audit aborted (`DTD_FORBIDDEN`). |
| Yes | Yes | **`DEFECTS_AND_HAZARDS`** | Same audit-completeness rule (`VERIFIED_WITH_CAPABILITY_GAPS` / `VERIFIED_COMPLETE` when AST+bounded diagnostics ran; `BLOCKED_PRECONDITION` + `Asset Audit Verdict = null` on pre-audit abort). |

**Compound `SUP-03` Partial-Phase Handoff (`Inspect & Audit + Mutating Phase`):**
- If `Inspect & Audit` (Phase 1) completes and `Mode 2` / `Mode 5` / `Optimize` (Phase 2) hits a Tier 3 gate (`PRES-01` hazard strip consent, `Optimize` lossy consent, bulk `>= 2` overwrite consent):
  - **Top-level `outcome_state`:** `BLOCKED_PRECONDITION` (zero mutations committed, honoring Precedence #1).
  - **Embedded Phase 1 payload (`compound_phases[0]`):** Carries completed `phase_outcome: VERIFIED_COMPLETE | VERIFIED_WITH_CAPABILITY_GAPS`, exact `asset_audit_verdict`, and full `RPT-06` findings delivered **immediately in the same response** alongside Phase 2's Tier 3 options / `AUTHORIZATION_REQUIRED`.
- If a conditional compound request (`"Audit and repair if broken"`) finds `Asset Audit Verdict = CLEAN`: Phase 2 `Mode 5` returns `NO_DEFECTS_FOUND` with zero edits, and top-level `outcome_state` resolves to `VERIFIED_COMPLETE` or `VERIFIED_WITH_CAPABILITY_GAPS`.

### 4.4 Canonical Operational Status Token & `OUT-03` Disposition Registry

| Token | Category | Trigger Condition | Mapped `Outcome State` | Required Action / Write Rule |
| :--- | :--- | :--- | :--- | :--- |
| `NO_DEFECTS_FOUND` | Operational Status | `Mode 5` finds zero Confirmed Defects (valid bloat, benign visual-only SMIL `PRES-01`, & benign CSS `<![CDATA[` untouched). | `VERIFIED_COMPLETE` *(if all `RPT-01` layers ran)* else `VERIFIED_WITH_CAPABILITY_GAPS` | **Zero file writes** (`1 -> 0`). State executed-layer qualification. |
| `XML_SYNTAX_ERROR` | Parse Error | Strict `expat` XML parser or `InteractiveDOM` rejects malformed syntax, unbound prefix, or invalid UTF encoding (`ENG-01`). | `BLOCKED_PRECONDITION` *(pre-edit Phase A intake abort on existing input; `asset_audit_verdict: null`)*; `FAILED_VERIFICATION` *(Phase B post-edit/authoring final-artifact XML failure)*; `VERIFIED_WITH_CAPABILITY_GAPS` *(read-only `Inspect & Audit` completes reporting `Asset Audit Verdict = DEFECTS_FOUND`, exit `2`)* | Abort render (`SAFE-03`). Surface line/col (+ byte offset). |
| `TYPE_MISMATCH` | Ingestion Error | Binary magic bytes, invalid UTF-8/16, `U+0000`/XML controls, `.tsx`/`.vue`/`.html`, corrupt raster. | `BLOCKED_PRECONDITION` *(`asset_audit_verdict: null`)* | Zero XML parse / zero writes. Report line/col + byte offset (`EXEC!=None`). |
| `DTD_FORBIDDEN` | Security Error | Any `<!DOCTYPE>` or `<!ENTITY>` detected (`SAFE-01`, without `--allow-w3c-doctype-strip` entity-free strip auth). | `BLOCKED_PRECONDITION` *(`asset_audit_verdict: null`)* | Fail closed pre-expansion. Require DTD-free input or explicit strip auth. |
| `RESOURCE_LIMIT_EXCEEDED` | DoS / Ceiling Error | Input bytes, XML depth, DAG expansion count, viewport px, filter bounds, or timeout exceeded (`SAFE-02`). | `BLOCKED_PRECONDITION` *(`asset_audit_verdict: null`)* | Abort expansion/rendering cleanly. Never claim safe. |
| `CIRCULAR_REFERENCE` | Graph Error | Cyclic `#ref` internally or across `OD-07` sprites (`SAFE-02`). | `BLOCKED_PRECONDITION` *(when rendering/eval required or ambiguous; `asset_audit_verdict: null`)*; `VERIFIED_WITH_CAPABILITY_GAPS` + `Asset Audit Verdict = DEFECTS_FOUND` *(or `DEFECTS_AND_HAZARDS` if hazards also found)* in `Inspect & Audit` with `--unexpanded-ast-on-cycle` (exit `2`); bounded unexpanded AST repair allowed in `Mode 5`. | Abort expansion/render. In `Mode 5`, repair unambiguous cycle or pause Tier 3. |
| `PREVIEW_BLOCKED_UNSAFE` | Preview Isolation | `SAFE-03` blocks `InteractiveDOM`/`PassiveArtifact` on untrusted/`PRES-01` input without sanitization or CSP sandbox, or `sanitize-preview` fails post-emit re-audit / outside temp dir. | `VERIFIED_WITH_CAPABILITY_GAPS` *(if safe edit/audit completed)*; `BLOCKED_PRECONDITION` *(if live preview was sole goal or `sanitize-preview` CLI aborted, exit `3`)*. | Abort preview mounting only; delete failed temp preview; never craft manual regex preview under `EXEC=None`. |
| `SECURITY_UNVERIFIED_NO_PARSER` | Security Gap | `EXEC=None` inspects untrusted pre-existing SVG or unverified `OD-07` sprites (`SAFE-05`). | Attaches to `VERIFIED_WITH_CAPABILITY_GAPS` *(or `BLOCKED_PRECONDITION` if AST security clearance required)*. | Prohibit XSS-safe claims; block unisolated DOM/artifact mounting. |
| `REFINEMENT_LIMIT_REACHED` | Loop Exhaustion | `PORT-04` per-asset, consecutive-defect, or per-session retry cap reached with unresolved defects (`TQ-03`). | **`FAILED_VERIFICATION`** | **Withhold all live `FS` writes/overwrites** across `Modes 1–5`; emit diagnostic XML/diff only. |
| `PATH_VIOLATION` | Containment Error | `../`, protocol scheme in local path, `.git/` target, symlink, Windows NTFS junction escape, or `sanitize-preview --out-dir` overlapping workspace (`SAFE-07`). | `BLOCKED_PRECONDITION` *(`asset_audit_verdict: null`)* | Zero filesystem I/O. Disclose host symlink reliance under `EXEC=None`. |
| `HASH_MISMATCH` | Tooling / Concurrency | Target file changed on disk between baseline read and `svg_stage.py commit` or staged file tampered (`PRES-03`). | `BLOCKED_PRECONDITION` | Abort commit prior to `os.replace()`; re-read & re-verify baseline. |
| `AUTHORIZATION_REQUIRED` | Autonomy Tier 3 | Tier 3 gate triggered for non-interactive Meta-Consumer without pre-authorization (`AUTO-01`), or existing target omitted from non-empty `--authorized-overwrite-targets`. | `BLOCKED_PRECONDITION` | Fail closed cleanly with missing authorization parameters; zero interactive stalls. |
| `IO_COMMIT_ABORTED` | Commit Error | Mid-commit `os.replace()` or sequential host `FS` I/O failure (`ERR-03`, `svg_stage.py` exit `5`). | `FAILED_VERIFICATION` *(under `atomic-all`)* or `COMPLETED_PARTIAL` *(if `k>=1` persisted under `commit-valid-with-ledger`)* | Halt immediately; execute compensating rollback; emit exact disk state in `OUT-03` Ledger. |
| `IO_ROLLBACK_FAILED` | Rollback Error | Compensating baseline restore failed after mid-commit I/O abort (`ERR-03`, `svg_stage.py` exit `5`, `rollback_incomplete: true`). | `FAILED_VERIFICATION` *(under `atomic-all`)* or `COMPLETED_PARTIAL` *(if authorized `commit-valid-with-ledger` persisted prior items while aborted target failed restore)* | Mark failed restore target(s) `ROLLBACK_FAILED` in `OUT-03` Ledger; never claim clean rollback. |
| `COMMITTED` \| `STAGED_ROLLED_BACK` \| `ROLLBACK_FAILED` \| `SKIPPED_BLOCKED` \| `SKIPPED_FAILED` \| `SKIPPED_IO_ABORTED` \| `IO_ABORTED` \| `UNTOUCHED` \| `EMITTED` \| `PENDING` | `OUT-03` Per-Item Disposition | Complete 10-token `OUT-03` disk or phased emission disposition (`ERR-03`, `OUT-01`, `svg_stage.py`). | Rolled up into `COMPLETED_PARTIAL` (`k>=1` valid), `FAILED_VERIFICATION`, or `BLOCKED_PRECONDITION`. | Record exact 1:1 per-item truth in `OUT-03` Status Ledger (never promise OS multi-file crash atomicity). |

**Layer B Exit Code Mapping (Aligned with `@tooling` & `@security`):**
- `0` = Clean pass (`NO_DEFECTS_FOUND` / verified)
- `2` = Audit/verification findings detected (`DEFECTS_FOUND` / `HAZARD_DETECTED` / `DEFECTS_AND_HAZARDS` / `FAILED_VERIFICATION`)
- `3` = Fail-closed precondition block (`BLOCKED_PRECONDITION`: `TYPE_MISMATCH`, `DTD_FORBIDDEN`, `RESOURCE_LIMIT_EXCEEDED`, `CIRCULAR_REFERENCE`, `PATH_VIOLATION`, `HASH_MISMATCH`, `PREVIEW_BLOCKED_UNSAFE`, `AUTHORIZATION_REQUIRED`)
- `4` = Authorized partial batch commit (`COMPLETED_PARTIAL` with `k >= 1` verified items persisted)
- `5` = Mid-commit I/O failure (`IO_COMMIT_ABORTED` -> `FAILED_VERIFICATION`)
- `64` = CLI invocation / argument usage error (`BLOCKED_PRECONDITION` / tooling fix needed)

---

## 5. Defect Severity Model (`RPT-06`) & Root-Cause Correction Order

### 5.1 Three-Tier Pinpoint Severity Model (`Blocking` | `Major` | `Advisory`)

Retires `Critical` / `Minor` / `Note` (`E:\New\quality-assurance.md` §8.2) completely in favor of `SPECIFICATION.md` `RPT-06`:

| Severity | Definition | Canonical Examples | Disposition in Creation / Edit / Repair (`Modes 1–5`, `Optimize`) | Disposition in Read-Only `Inspect & Audit` (`SUP-02`) |
| :--- | :--- | :--- | :--- | :--- |
| **`Blocking`** | Asset is unparseable, security-unsafe, unusable, breaks an inviolable `SAFE-*`/`PRES-*`/`OUT-02` invariant, loses primary requested content, or suffers visual collapse. | Malformed XML; missing `xmlns`/`viewBox`; `TYPE_MISMATCH` / `DTD_FORBIDDEN` / `RESOURCE_LIMIT_EXCEEDED` / `CIRCULAR_REFERENCE` / `PATH_VIOLATION`; unauthorized `<script>`/`on*`/`data:`/`<![CDATA[>`/`<image>`, hostile SMIL (`href`/`xlink:href`/`on*`/CSS `url()` in `attributeName`/`from`/`to`/`values`/`by`, `<discard>`), or ANY SMIL / `mix-blend-mode` in newly authored/added outputs (`Modes 1, 3, 4`); dangling or type-incompatible `#ref`; `objectBoundingBox` zero-span collapse (`ENG-09`); `<text>` or `<filter>` in `Profile 1`; new-output filter padding `< 2σ + \|offset\|` (`ENG-11`); unparseable `<path>`, `NaN`, or inverted `nonzero` cutout hiding primary holes; empty render; missing primary object or wrong requested text; regression outside `Change Set` (`PRES-02`); canonical file mutated (`Mode 3`). | **Must resolve before delivery/commit.** Triggers `PORT-04` refinement; if unresolved -> `FAILED_VERIFICATION` (`REFINEMENT_LIMIT_REACHED` if loop exhausted, **withholding writes**) or `BLOCKED_PRECONDITION` (if preflight/safety). | Sets `Asset Audit Verdict = DEFECTS_FOUND` / `HAZARD_DETECTED` / `DEFECTS_AND_HAZARDS` (or `null` if pre-audit `BLOCKED_PRECONDITION`); `0` writes; advises exact root-cause fix (`Mode 5`) or quarantine (`PRES-01`). |
| **`Major`** | Confirmed Defect materially degrading fidelity, legibility, contrast, accessibility semantics, or `OD-04` interoperability baseline without making the SVG unparseable or blank. | `VIS-03` stroke or separating gap `< 1.0 CSS px` at min display size; new-output filter padding `2σ <= pad < 3σ + \|offset\|` (`ENG-11`) or partial edge overhang (`ENG-07`); `currentColor` or `var()` emitted in standalone `.svg`; missing `color-interpolation-filters="sRGB"` for brand-matched filter; `ENG-13` missing generic fallback stack, `dominant-baseline`+`dy`, glyph-distorting `textLength` (`ENG-13` `Avoid`), untrimmed centering whitespace, or `< 20%` H / `< 25%` V clearance (escalates to `Blocking` if text clips/illegible); `OD-04` `Strict 1.1` violation (`href`, `feDropShadow`, `paint-order`, `vector-effect`, `mask-type="alpha"`); non-`NCName` new ID; visually confirmed `TOL-01..08` breach; `QUAL-02` contrast `< 3:1` (icon) / `< 4.5:1` (schematic text); full-canvas backdrop / opaque hole where transparency applies (`VIS-04`); `ENG-14` wrong ARIA role/binding; `Mode 3` style bleed; `Mode 4` Set Style Contract drift; unlisted dependent Change Set edit. | **Targeted for repair in `PORT-04` loop.** If repaired -> resolved! If confirmed unresolved when `PORT-04` exhausts -> `FAILED_VERIFICATION` (`REFINEMENT_LIMIT_REACHED`, **withholding writes**). If strictly an unconfirmable static heuristic when `HasVisualLoop=false` or an `ERR-02` engine feature gap -> surfaces under `RPT-06` limitations/gaps under `VERIFIED_WITH_CAPABILITY_GAPS`. | Sets `Asset Audit Verdict = DEFECTS_FOUND` (for Confirmed Defects); `0` writes; reported with element/attribute pinpoint target. |
| **`Advisory`** | Non-blocking observation, unrendered rendering-risk flag, preserved benign dynamic feature, privacy/weight advisory, or capability limitation. | `RPT-06` rendering-sensitive flags when unrendered (`<filter>`, live `<text>`, `<mask>`, tight margin, `currentColor`, `OD-07` external sprite); benign visual-only SMIL (`PRES-01`, `rendering_risk_flag: true`, `quarantine_required: true`, exit `0`) and existing untouched `mix-blend-mode` (`PRES-01` unless compositing defect); benign existing CSS `<![CDATA[` (`audit`/`edit`/`repair`); `PRES-04` benign embedded raster payload share & unreferenced editor metadata paths; valid unoptimized markup (`unused <defs>`, wrapper `<g>`, trailing `.0`, redundant `xmlns:xlink`, valid `transform` nesting `> 2`, unnamed groups — **emits `0` defects in `Mode 5`!**); font substitution / `ERR-02` cross-renderer variance; `[R]` reconstruction disclosure; `Unverified / Not Run` gaps. | **Never blocks delivery or changes Outcome State** (`exit 0` in `Mode 5` repair); attaches cleanly to `VERIFIED_*` / `COMPLETED_PARTIAL` (`SAFE-03` preview still isolates benign SMIL via `[sanitized-copy]`). Never triggers edits in `Mode 5`. | Leaves `Asset Audit Verdict = CLEAN` (if zero `Blocking`/`Major` defects and zero `SAFE-05` hazards; appends mandatory `SAFE-03` preview-quarantine disclosure for benign SMIL). Offers opt-in `SUP-01` (`Optimize`) or `PRES-04` cleanup without pushing unsolicited mutations. |

**Mandatory `RPT-06` Pinpoint Finding Schema:** Every `Blocking`, `Major`, and `Advisory` item (except collapsed routine Mode A summary notes) must record:
`{ id, severity: "Blocking"|"Major"|"Advisory", layer: 1..4, rule_id, code, error_code, target, file, line, column, message, rendering_risk_flag: bool }`. *(Where `code` identifies the semantic defect/rule condition such as `"DEFECT_ZERO_SPAN_OBB"` and `error_code` carries `str|null` matching canonical operational/status tokens when applicable.)*

### 5.2 `RPT-06` Priority Unrendered Rendering-Risk Flagging

Whenever `HasVisualLoop = false`, QA must scan deliverables for rendering-sensitive constructs and attach explicit `Advisory` (`rendering_risk_flag: true`) items naming the exact element ID/selector for downstream human or CI visual verification:
- `<filter>` (blur/shadow bounds, `sRGB` interpolation, `Limited` engine drop risk),
- Live `<text>` / `<tspan>` (cross-OS fallback width, `0.35em` `dy` vertical centering, RTL/CJK spacing),
- `<mask>` (luminance vs `mask-type="alpha"` cross-engine divergence),
- Tight boundary margin (`<= 1px` or `<= 5%` of `viewBox` with active strokes/caps/miters),
- `currentColor` or `var(--token, #hex)` (standalone `<img>` vs inline host inheritance),
- Semi-transparent sibling overlaps (`opacity` / `fill-opacity` seam risk),
- `OD-07` relative external `<use href="sprites.svg#id">` links.

### 5.3 Root-Cause Dependency Correction Order & Subject Re-Verification (`QA-60..62` Preserved)

1. **Severity Priority:** Correct `Blocking` -> `Major` -> `Advisory` (never fixing `Advisory` bloat in `Mode 5`).
2. **Causal Dependency Sequence (Fix Causes Before Symptoms):**
   1. Ingestion, Security & XML Well-Formedness (`INP-01`, `SAFE-01..07`, `ENG-01`) — parse faults mask all downstream structure.
   2. Root Framing & `viewBox` Bounds (`ENG-02`) — coordinate scale dictates stroke, filter, and text clearance math.
   3. IDs, `<defs>`, `objectBoundingBox` Units & Typed `#ref` Closure (`ENG-09`, `ENG-15`) — collapsed servers or dangling refs cause missing/black geometry.
   4. Geometry, Primitives, Winding & Transforms (`ENG-04..07`) — inverted cutouts or miter spikes alter silhouettes and bounds.
   5. Paint, Color, Contrast, Opacity, Clips, Masks & Filters (`ENG-08`, `ENG-10..12`, `VIS-04`, `QUAL-02`).
   6. Live Typography & Context Accessibility (`ENG-13`, `ENG-14`).
   7. Layer 3–4 Fidelity & Set Consistency (`QUAL-01..03`, `PRES-02`).
3. **Group Single-Cause Fixes & Apply Smallest Effective Delta:** Defects sharing one root cause (e.g., an inherited `fill` or bad `viewBox`) are fixed once together. Never delete requested geometry, strip `PRES-01/02` contracts, break `ENG-*` coordinate grids, or widen tolerances to pass a check (`PORT-04`).
4. **Subject-to-Check Re-Verification Matrix (Enforcing `VER-01`):** Every edit transitions state to `STALE_EDITED` and mandates re-running:

| Subject Modified by Fix | Mandatory Re-Verification Checks (Plus Full Stage B1 `VER-02` Currency) |
| :--- | :--- |
| `<defs>`, IDs, or `#ref` links | `QCHK-1-03` (typed `#ref` closure, cycles), `QCHK-2-03` (`objectBoundingBox` units), `QCHK-4-02` (`Mode 3/4` global ID collision). |
| Path/primitive geometry or `transform` | `QCHK-2-01` (`viewBox` containment), `QCHK-2-02` (path grammar, winding, determinant), `QCHK-2-03` (`VIS-03 >= 1.0 CSS px`), `QCHK-3-01` (if `HasVisualLoop`). |
| `viewBox`, `width`/`height`, or scale | `QCHK-2-01` (bounds + `ENG-07` overhang + `ENG-11` `3σ`), `QCHK-2-02` (`ENG-03` precision), `QCHK-2-03` (`VIS-03`), `QCHK-2-04` (`ENG-13` clearances), `QCHK-3-01`. |
| Colors, stops, opacity, or filters | `QCHK-2-01` (filter `3σ`), `QCHK-2-03` (SVG 1.1 color grammar, stops, opacity seams), `QCHK-3-01` (WCAG contrast + multi-backdrop visual inspection). |
| `<text>` or `<tspan>` | `QCHK-2-04` (`ENG-13` fallbacks, clearances, `dy`), `QCHK-3-01` (rendered text contrast & collision), `QCHK-4-02` (`ENG-14` `graphics-document` / labels). |
| Any visual attribute (`Modes 2, 5`, `Optimize`) | **All Stage B1–B4 checks (`VER-02..06`)** including fresh baseline `diff` (`VER-06`) and before/after visual comparison (`HasVisualLoop`). |
| Any sibling item in `Mode 3` / `Mode 4` | Item checks + **`QCHK-4-02` (`VER-05`) across 100% of siblings** (cross-set `Batch Verified` invalidated until re-verified). |

---

## 6. Retry & Bounded Visual Refinement Policy (`TQ-03`, `PORT-04`)

### 6.1 `TDR-QV-03`: Finite Per-Asset, Per-Defect & Per-Session Calibration (`TQ-03`)

| Field | Decision Specification (`TDR-QV-03`: Calibration of `PORT-04` Closed-Loop Refinement Budget) |
| :--- | :--- |
| **Problem** | `E:\New\quality-assurance.md` specified `3` attempts per defect (`LOOP-02`) and still delivered best-effort files on exhaustion (§8.4). Phase 1 `PORT-04` mandates an empirically calibrated finite *per-session* and *per-asset* retry budget that prevents VLM visual-critique oscillation in multi-icon batches, enforces deterministic geometric priority, and **withholds live file writes** across `FS = ReadWrite` (`Modes 1–5`) upon `REFINEMENT_LIMIT_REACHED`. |
| **Phase 1 Requirement** | `PORT-04`, `§14.2` (`FAILED_VERIFICATION` / `REFINEMENT_LIMIT_REACHED`), `§19.1 #4`, `ERR-03`. |
| **Options Considered** | (A) Unlimited retries until pass; (B) Fixed `3` retries per defect with no session cap (allows `N=20` batch to burn `60+` render/critique turns); (C) Hierarchical finite caps: `MAX_VISUAL_RETRIES_PER_ASSET` (`3` single/`N<=4`, `2` when `N>4`) + `MAX_CONSECUTIVE_IDENTICAL_FAILURES` (`2`) + `MAX_SESSION_REFINEMENT_PASSES` (`min(2*N, 10) + 1` batch set-harmony pass) + Set-Contract early abort + Geometric Priority Guard. |
| **Reasoning** | Empirical closed-loop VLM SVG refinement converges within 1–2 structural/bounds passes plus 1 polish pass (`3` max); identical consecutive failures after `2` targeted fixes indicate a non-convergent constraint or missing engine capability, making a 3rd blind retry wasteful. Capping batch sessions at `min(2*N, 10) + 1` prevents `N`-asset runs from exploding context/latency while allowing critical fixes where needed, and short-circuiting shared contract failures stops burning per-item retries on a flawed Set Style Contract. |
| **Selection** | **Option C** — Hierarchical Per-Defect / Per-Asset / Per-Session Bounded Refinement with Geometric Priority Guard and Write-Withholding. |
| **Trade-offs** | In batches with `N > 5`, not every icon can consume `3` independent retries if multiple items have severe defects simultaneously; forces clean earlier escalation (`REFINEMENT_LIMIT_REACHED` or Tier 3 contract adjustment) instead of silent thrashing. |
| **Failure Conditions** | Any edit-render loop running `> 3` passes on one asset, exceeding session budget, corrupting deterministic `ENG-*` grid math for subjective visual polish, or committing unverified live files after `REFINEMENT_LIMIT_REACHED`. |
| **Verification Method** | Golden Benchmark Cat 2 & Cat 12 (`PORT-04` unresolvable defect injection, geometric-oscillation trap, `FS=ReadWrite` non-mutation check on `REFINEMENT_LIMIT_REACHED`). |
| **Residual Limits** | Multi-batch sessions exceeding 10 items share the 10-pass corrective pool; complex `Profile 3` batches under `HasVisualLoop` should keep sub-batch sizes `<= 8` items per `ERR-03`. |

### 6.2 Exact Budget Counters & Geometric Priority Guard

1. **Counter Definitions (Pass 0 = Initial Authoring/Edit + Stage B1–B4 Evaluation; never counts against retries):**
   - **`MAX_VISUAL_RETRIES_PER_ASSET`:**
     - **`3`** corrective edit+re-verify cycles for single-asset runs (`Modes 1, 2, 5`, `Optimize`) and small multi-asset sets (`N <= 4`).
     - **`2`** corrective cycles per individual item when `N > 4` (`Mode 3`, `Mode 4`, compound `Batch x Mode 5`).
   - **`MAX_CONSECUTIVE_IDENTICAL_FAILURES = 2`:** If the identical `(target_element_or_region, rule_id)` defect signature reproduces after **2 consecutive corrective attempts** on that target, terminate refinement immediately for that asset (prevents burning Pass 3 on non-convergent flaws).
   - **`MAX_SESSION_REFINEMENT_PASSES`:**
     - Single-asset (`N = 1`): **`3`**.
     - Small multi-asset (`2 <= N <= 4`): **`min(3 * N, 8)`**.
     - Large batch / variation set (`N > 4`): **`min(2 * N, 10)`** item passes **plus at most `1`** batch-wide set-harmony reconciliation pass after `VER-05` contact-sheet inspection.
   - **Shared-Contract Short-Circuit & Counter Reset Rule (`Mode 4` / `Mode 3`):** If `>= 2` items fail the identical Set Style Contract parameter (e.g., `viewBox` margin too tight for contract stroke width), **halt item retries immediately** (do not burn per-item loops on shared contract flaws). If `Mode 4` preflight updates and re-locks the Set Style Contract (`DL-31`), **`MAX_CONSECUTIVE_IDENTICAL_FAILURES` resets cleanly to `0`** for the revised contract, while **`MAX_SESSION_REFINEMENT_PASSES` (`<= min(2*N, 10) + 1`) continues decrementing monotonically** (never resetting session budgets, preventing unbounded contract-revision cycles). If no contract revision resolves it or session budget hits `0`, terminate with `FAILED_VERIFICATION` (`REFINEMENT_LIMIT_REACHED`).
2. **Deterministic Geometric Priority Guard (`PORT-04`):**
   - Before applying any visual adjustment suggested by `VISION = ClosedLoop`, check that the candidate edit preserves:
     - Layer 1 XML/security invariants (`SAFE-01..07`),
     - `ENG-03` grid alignment (`1:1` integer / `.5` stroke centers, minimal decimal precision),
     - `VIS-03 >= 1.0 CSS px` stroke/aperture floor,
     - `ENG-04..07` primitive exactness, winding, invertible transforms, and miter/cap containment,
     - `PRES-01`/`PRES-02` untouched External Coupling Contracts.
   - Any candidate visual tweak that would break these deterministic invariants is **rejected pre-application** and counts as an unresolvable oscillation (`-> REFINEMENT_LIMIT_REACHED` if no invariant-safe repair exists).

### 6.3 `REFINEMENT_LIMIT_REACHED` Exhaustion & Write-Withholding Protocol

When any budget counter hits `0` with unresolved `Blocking` (or unaccepted confirmed `Major`) defects:
1. **Halt Immediately:** Transition artifact state to `REFINEMENT_EXHAUSTED` and overall `Outcome State` to **`FAILED_VERIFICATION`** with operational token **`REFINEMENT_LIMIT_REACHED`**.
2. **Withhold All Live `FS` Writes/Overwrites (`PORT-04`):** Across `FS = ReadWrite` (`Modes 1–5` and `Optimize`), **zero live files may be written or overwritten**. Original target files on disk must retain their exact pre-session `sha256`. (In `Mode 4` batches, `atomic-all` aborts with zero writes; only an explicitly user-authorized `commit-valid-with-ledger` run may persist other `100%`-verified siblings while marking the exhausted item `SKIPPED_FAILED`.)
3. **Diagnostic Emission Only:** Emit Mode B structured failure report (`RPT-05`) stating: exact remaining `RPT-06` pinpoint defects, retry counters consumed (`asset_retries_used / limit`, `session_retries_used / limit`), preserved original disk status, and optional non-live staged diagnostic XML or proposed diff marked strictly as unverified/failing diagnostic material—never prompting interactive save automatically unless requested, and never stalling Meta-Consumers (`AUTO-01`).

---

## 7. Dual-Density Reporting Contracts & Meta-Consumer Envelope (`TQ-04`, `RPT-01..05`)

### 7.1 `TDR-QV-04`: `RPT-05` Proportional Human UX vs. Deterministic Meta-Consumer Envelope (`TQ-04`)

| Field | Decision Specification (`TDR-QV-04`: Dual-Density `RPT-05` + `iconography.report.v1` Meta-Consumer Contract) |
| :--- | :--- |
| **Problem** | [`E:\New\quality-assurance.md`](file:///E:/New/quality-assurance.md) §11.1 forced a fixed 10-line verification block on every task (or an under-disclosing 1-line collapse) and provided no structured Meta-Consumer interface. Phase 1 `RPT-05` requires concise plain-English **3-field** summaries for routine single-asset human requests while enforcing full structured tables/ledgers on complex/audit/batch/failure runs AND deterministic machine-extractable status/ledgers for Meta-Consumers (`§4.1`, `AUTO-01`, `RPT-01`). |
| **Phase 1 Requirement** | `§4.1` (Meta-Consumer), `AUTO-01`, `OUT-03`, `OUT-04`, `RPT-01..06`, `CF-21`. |
| **Options Considered** | (A) Append a raw ```json``` envelope to every single response including routine human icon chats; (B) Use HTML `<!-- ... -->` comments inside routine Markdown; (C) Dual-Channel Reporting Contract: **Mode A** (Routine 3-field plain-English summary with deterministic inline `<OUTCOME_STATE>` token & backticked claim labels), **Mode B** (Full structured Markdown tables/ledgers with deterministic header keys), and **Meta-Consumer Machine Mode** (explicit automated/CI/non-interactive/structured invocation emitting deterministic fenced JSON `iconography.report.v1` aligned with Layer B script schemas). |
| **Reasoning** | Option A violates `RPT-05`'s explicit prohibition against drowning routine human icon UX in verbose compliance jargon/blocks. Option B leaks raw `<!-- ... -->` text into plain-text CLI terminals (`Claude Code`, `Codex CLI`). Option C gives human chat users spotless 3-field plain-English output in routine tasks while keeping `<OUTCOME_STATE>` and claim tokens regex-extractable in `Outcome (<OUTCOME_STATE>):` AND delivering complete `iconography.report.v1` JSON for automated orchestrators (`Meta-Consumer`) and CI pipelines! |
| **Selection** | **Option C** — Dual-Density Human UX (`Mode A` / `Mode B`) + Deterministic `iconography.report.v1` Meta-Consumer Envelope. |
| **Trade-offs** | Requires `SKILL.md` / `quality-assurance.md` to define clear deterministic trigger rules separating `Mode A` vs `Mode B` vs `Meta-Consumer Machine Mode`. |
| **Failure Conditions** | Dumping raw JSON blocks or 10-line checklists into routine single-icon human chats; omitting `Unverified / Not Run` why-reasons or `AUTO-02` assumptions in `Mode A`; missing machine-extractable `Outcome State` / `Asset Audit Verdict` / `OUT-03` ledger in Meta-Consumer mode. |
| **Verification Method** | Benchmark Cat 1 (`Mode A` concise 3-field check), Cat 7–8 (`Mode B` full audit/batch ledger check), Cat 12 (Meta-Consumer JSON extraction + `AUTO-01` fail-closed `BLOCKED_PRECONDITION`). |
| **Residual Limits** | If an unannounced Meta-Consumer calls an interactive human profile without signaling structured/CI mode on a routine `Mode 1` prompt, it relies on deterministic regex parsing of `Outcome (<OUTCOME_STATE>):` and backticked claims rather than full JSON. |

### 7.2 Reporting Density Routing Rules

Select reporting output format deterministically via two orthogonal switches: **(1) Caller Context** (`Human Interactive` vs. `Meta-Consumer / Machine`) and **(2) Task Complexity / Risk** (`Routine` vs. `Structured`):

1. **`Mode A` — Routine Single-Asset Human 3-Field Summary (`RPT-05`):**
   - **Applies ONLY when ALL hold:** Caller is `Human Interactive`, **AND** task is single-asset `Mode 1` (`Profile 1` or flat `Profile 2` without `<filter>`/`<mask>`/`<text>`) OR simple single-target `Mode 2` edit (`<= 1` Change Set target, zero cascade complexity), **AND** zero `PRES-01` hazards, zero `Blocking`/`Major` unresolved defects, zero failures/blocks (`Outcome State` is `VERIFIED_COMPLETE` or `VERIFIED_WITH_CAPABILITY_GAPS`).
2. **`Mode B` — Full Structured Audit / Ledger / Failure / Quarantine Report (`RPT-05`):**
   - **Applies automatically whenever ANY holds:** Complex or multi-target `Mode 2` edit, `Mode 3` (Variations), `Mode 4` (Batch), `Mode 5` (Repair), `Optimize` (`SUP-01`), `Inspect & Audit` (`SUP-02`), Compound (`SUP-03`), `Profile 3` schematic or filtered/masked/labeled `Profile 2`, any `PRES-01`/`SAFE-03` hazard quarantine, any `OUT-04` multi-token table, or any `BLOCKED_PRECONDITION` / `FAILED_VERIFICATION` / `COMPLETED_PARTIAL` outcome.
3. **`Meta-Consumer Machine Mode` (`iconography.report.v1` JSON Envelope):**
   - **Applies when:** Caller signals automated/CI/orchestration invocation (`caller_mode: meta-consumer`), sets `include_machine_report: true`, requests structured/JSON output, or passes non-interactive `iconography_meta_invocation` `pre_authorizations` (`AUTO-01`) matching the **12 canonical keys**:
     - **Boolean gates (10):** `allow_overwrite`, `allow_partial_commit`, `allow_w3c_doctype_strip`, `allow_lossy_optimize`, `strip_hazards`, `allow_viewbox_expansion`, `allow_coarse_1b`, `dominant_style_match`, `allow_unrendered_high_risk`, `include_machine_report` *(noting CLI flag `--allow-preserved-hazards` maps to `strip_hazards: false` + preserve-consent semantics in `svg_stage.py`)*.
     - **Mode-policy directives (2):** `canonical_defect_policy` (`"halt_report" | "emit_candidate_preserve_canonical"` for `Mode 3` canonical defects), `mode_1b_interpretation` (`"Exact" | "Metaphor"` for `Mode 1B` provenance/intent).
     Emits the fenced `json` `iconography.report.v1` envelope cleanly (with optional one-line summary, or alongside `Mode B` ledger when human readability is also requested).
   - **Stripped Lite-Bundle Disclosure (`TQ-05`):** When executing from a stripped lite bundle carrying an explicit `<!-- iconography-bundle: profile=...; files=...; scripts_included=...; omitted=... -->` banner, any task relying on an omitted workflow/reference must disclose the missing module under `Unverified / Not Run` (`RPT-03`) or halt (`BLOCKED_PRECONDITION`) if core safety/style rules for that mode were omitted.

### 7.3 `Mode A` Template (Routine Single-Asset Plain-English 3-Field Summary)

Exactly three clean fields—zero raw JSON, zero redundant tag tables:

```markdown
**Outcome (`<OUTCOME_STATE>`):** <Plain-English action + file/snippet target> — <concise verified checks in plain English paired with canonical claim token(s), plus diff scope if Mode 2 and `[NO_DEFECTS_FOUND]` only if Mode 5>.
**Unverified / Not Run:** <Single consolidated plain-English sentence naming unexecuted layers and why — never repeat "no renderer" across separate lines>.
**Asset & Assumptions:** `<viewBox>`, `<W>×<H>`, <color posture>, <Profile & Baseline>; <Tier 2 defaults disclosed per AUTO-02>; <token refs if OUT-04>; <Advisory rendering-risk flags per RPT-06 if any>.
```

*Worked `Mode A` Example (`Mode 1`, `Profile 1`, `CORE`-only host):*
> **Outcome (`VERIFIED_WITH_CAPABILITY_GAPS`):** Created `settings-gear.svg` — manually reviewed XML syntax and SVG structure (`source-syntax-reviewed`, `structurally-audited [manual]`).  
> **Unverified / Not Run:** Deterministic XML/AST parsing, rendering, and visual appearance at target display sizes were not verified because execution, rendering, and closed-loop vision tools are unavailable here.  
> **Asset & Assumptions:** `viewBox="0 0 24 24"`, `24×24`, standalone `#111827` (`Profile 1`, Strict SVG 1.1). Assumed `2px` outline stroke with `round` caps/joins and `2px` safe-area inset (`AUTO-02`).

*(Notice: human-friendly, 3 clean lines, zero jargon overload, `VERIFIED_WITH_CAPABILITY_GAPS` and claim tokens deterministically extractable!)*

### 7.4 `Mode B` Template (Full Structured Audit / Batch / Repair / Failure / Quarantine Report)

```markdown
**Outcome State:** `<OUTCOME_STATE>` *(+ Operational Status Tokens if any: e.g., `NO_DEFECTS_FOUND`, `REFINEMENT_LIMIT_REACHED`, `PREVIEW_BLOCKED_UNSAFE`, `SECURITY_UNVERIFIED_NO_PARSER`)*
**Asset Audit Verdict:** `<CLEAN | DEFECTS_FOUND | HAZARD_DETECTED | DEFECTS_AND_HAZARDS>` *(Inspect & Audit or Phase 1 of SUP-03 Compound ONLY)*
**Verification Scope & Claims:**
- **Executed Claims:** <Each asserted claim token with exact scope: parser/engine/browser name, display sizes, contrasting backdrops, sanitized-copy/Limited/OD-07 caveats, diff coverage `VER-06`>
- **Unverified / Not Run:** <Explicit unexecuted layers and why (`RPT-03`)>
- **User-Reported:** <Kept strictly isolated if present; omit otherwise>

**Change Set & Preservation (`Modes 2, 5`, `Optimize`):**
- **Diff Scope (`VER-06`):** <Target elements changed; dependent edits with reason; exact diff method coverage (`structural-ast-and-line-diff` / `structural-ast-diff` / `line-text-diff` / `manual-located-diff` / untouched by construction); byte size before -> after if `Optimize`>

**Findings & Rendering-Risk Flags (`RPT-06`):**
| ID | Severity | Layer | Rule | Code | Target | File:Line | Finding & Evidence | Render-Risk Flag |
| :--- | :--- | :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| ... | `Blocking` / `Major` / `Advisory` | 1–4 | ... | ... | ... | ... | ... | yes/no |

**Batch / Variant Manifest — Status Ledger (`OUT-03`, `Modes 3, 4`, multi-file `SUP-02`):**
| Item ID | Target Path / Filename | `viewBox` | Style / Color Mode | Disposition / Disk State | Executed Claims & Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ... | ... | ... | ... | `COMMITTED` / `EMITTED` / `PENDING` / `SKIPPED_BLOCKED` / ... | ... |

**Token Traceability (`OUT-04` if tokens supplied) / Tier 2 Assumptions (`AUTO-02`) / Remediation or Tier 3 Options (`AUTO-01`):**
- ...
```

### 7.5 `iconography.report.v1` Meta-Consumer JSON Envelope (Aligned with Layer B Scripts)

When Meta-Consumer machine mode is active, emit a fenced JSON block conforming to `iconography.report.v1` (field names harmonized directly with `svg_audit.py`, `svg_preview_sanitize.py`, and `svg_stage.py`):

```json
{
  "schema": "iconography.report.v1",
  "script_schema_version": "1.0.0",
  "mode": "Mode 1 | Mode 2 | Mode 3 | Mode 4 | Mode 5 | SUP-01 | SUP-02 | SUP-03",
  "compound_phases": [
    {
      "phase_index": 0,
      "operation": "inspect-and-audit",
      "phase_outcome": "VERIFIED_WITH_CAPABILITY_GAPS",
      "asset_audit_verdict": "DEFECTS_AND_HAZARDS",
      "findings_count": { "Blocking": 1, "Major": 2, "Advisory": 1 }
    }
  ],
  "asset_profile": "Profile 1 | Profile 2 | Profile 3",
  "interop_baseline": "Strict SVG 1.1 Baseline | Modern Static Baseline",
  "capability_context": {
    "CORE": "AlwaysPresent",
    "FS": "None | ReadOnly | ReadWrite",
    "EXEC": "None | Isolated | WorkspaceWritable",
    "RENDER": "None | Limited | SpecCompliant",
    "VISION": "None | UserSuppliedOnly | ClosedLoop",
    "PREVIEW": "None | PassiveArtifact | InteractiveDOM"
  },
  "outcome_state": "BLOCKED_PRECONDITION | FAILED_VERIFICATION | COMPLETED_PARTIAL | VERIFIED_WITH_CAPABILITY_GAPS | VERIFIED_COMPLETE",
  "asset_audit_verdict": "CLEAN | DEFECTS_FOUND | HAZARD_DETECTED | DEFECTS_AND_HAZARDS | null",
  "exit_code": 0,
  "status_tokens": ["REFINEMENT_LIMIT_REACHED"],
  "script_evidence": {
    "audit_dtd_stripped": false,
    "audit_unexpanded_ast_only": false,
    "ast_summary": {
      "ast_elements": 12,
      "expanded_elements_estimate": 12,
      "max_depth": 3
    },
    "hazards": [
      {
        "id": "H-001",
        "rule_id": "SAFE-05",
        "vector": "script_element",
        "target": "/svg/script[1]",
        "file": "icon.svg",
        "line": 2,
        "column": 3,
        "message": "<script> element detected.",
        "quarantine_required": true
      }
    ],
    "sanitized_preview": {
      "input_sha256": "...",
      "sanitized_preview_path": "/tmp/iconography_preview_.../icon.sanitized-preview.svg",
      "sanitized_sha256": "...",
      "re_audit_verdict": "CLEAN",
      "removed_dir": null,
      "stripped_vectors": ["<script>", "onload"]
    }
  },
  "claims": [
    {
      "category": "Syntax Checked | Structurally Audited | Rendered | Visually Inspected | Reference Matched | Batch Verified | Modification Scoped",
      "token": "XML/parser-checked",
      "provenance": "tool-backed | manual | partial | InteractiveDOM",
      "scope": {
        "engine": "svg_audit.py | resvg | chromium | null",
        "sizes_px": [16, 24],
        "backdrops": ["light", "dark"],
        "diff_mode": "structural-ast-and-line-diff | structural-ast-diff | line-text-diff | manual-located-diff | null",
        "scope_covers": ["ast_elements", "attributes", "ids", "tree_order", "text_nodes", "comments", "whitespace", "attribute_formatting", "editor_namespaces"],
        "scope_excludes": ["visual_rendered_appearance"],
        "caveats": ["sanitized-copy", "RENDER=Limited", "OD-07 external-sprite-waived", "<symbol>-harness"]
      },
      "artifact_sha256": "..."
    }
  ],
  "unverified": [
    { "layer": "Visual Inspection", "reason": "VISION=None in headless CI profile" }
  ],
  "findings": [
    {
      "id": "F-001",
      "severity": "Blocking | Major | Advisory",
      "layer": 2,
      "rule_id": "ENG-09",
      "code": "DEFECT_ZERO_SPAN_OBB",
      "error_code": null,
      "target": "/svg/defs/linearGradient[@id='g1']",
      "file": "icon.svg",
      "line": 4,
      "column": 5,
      "message": "objectBoundingBox gradient bound to zero-height horizontal <line>.",
      "rendering_risk_flag": false
    }
  ],
  "refinement_budget": {
    "per_asset_used": 0,
    "per_asset_limit": 3,
    "session_used": 0,
    "session_limit": 3
  },
  "manifest": [
    {
      "item_id": "bell-on",
      "target_path": "icons/bell-on.svg",
      "viewbox": "0 0 24 24",
      "color_mode": "#111827 standalone",
      "disposition": "COMMITTED | STAGED_ROLLED_BACK | ROLLBACK_FAILED | SKIPPED_BLOCKED | SKIPPED_FAILED | SKIPPED_IO_ABORTED | IO_ABORTED | UNTOUCHED | EMITTED | PENDING",
      "commit_guarantee": "per-file-os-replace-only (no multi-file OS transaction) | host-fs-sequential | none",
      "sha256": "...",
      "claims": ["XML/parser-checked", "structurally-audited [tool-backed]"]
    }
  ],
  "token_traceability": [
    { "source_token": "color.icon.primary", "resolved_value": "#111827", "svg_attr": "stroke" }
  ],
  "blocking_reason": {
    "code": "AUTHORIZATION_REQUIRED | DTD_FORBIDDEN | TYPE_MISMATCH | ...",
    "tier3_options": [],
    "message": "..."
  },
  "required_authorizations": ["allow_overwrite", "strip_hazards", "canonical_defect_policy"]
}
```

**Layer B Schema Parity & `svg_stage.py` Normalization Rules (Ratified Stage G Contract):**
- **Envelope Parity:** Every Layer B JSON output starts with `{schema_version: "1.0.0", tool, subcommand, status, error_code, exit_code}`. `svg_audit.py check` uses `--max-bytes <int>`, `--timeout-ms <int>`, `--baseline auto|strict11|modern` (defaulting to `"auto"` -> `"strict11"` for `p1`, `"modern"` for `p2`/`p3`, echoed in `context`), and top-level `ast_summary` (retiring `metrics`); `diff` supports `--change-set-targets <comma_ids>` and returns `diff_mode: "structural-ast-and-line-diff"` with `scope_covers[]` / `scope_excludes[]`.
- **`svg_preview_sanitize.py` Parity:** `sanitize-preview` accepts `(<source_svg> | --stdin [--stdin-name <label>])`; `--out-dir` inside `--workspace-root` -> `PATH_VIOLATION` (`exit 3`); outside workspace & outside temp -> `PREVIEW_BLOCKED_UNSAFE` (`exit 3`); MUST pass post-emit Layer B re-audit (`re_audit_verdict: "CLEAN"`) or delete output & exit `3` (`PREVIEW_BLOCKED_UNSAFE`); `cleanup` returns `removed_dir`.
- **`svg_stage.py` Parity & `ledger[] -> manifest[]` Mapping:** `stage-validate` manifest input uses `"candidate_bytes"`; `cleanup-stage` verifies `_stage_receipt.json` and returns `removed_dir`; `commit` fails closed (`AUTHORIZATION_REQUIRED`, `exit 3`) if any existing file is omitted from non-empty `--authorized-overwrite-targets`, enforces `item_id` `^[A-Za-z0-9_-]{1,64}$`, and validates `staged_file` containment (`HASH_MISMATCH` on tamper). When synthesizing `iconography.report.v1` `manifest[]` from `svg_stage.py commit` `ledger[]`, normalize 1:1: `target_rel_path -> target_path`, `committed_sha256` *(or `candidate_sha256` when `EMITTED`/`PENDING` under `FS=None`/`ReadOnly`)* `-> sha256`, `disk_state -> disposition`, and propagate `commit_guarantee`.

---

## 8. Numerical Tolerance Audit & Justification (`TQ-06`, `§17.1 #4`)

### 8.1 `TDR-QV-05`: Grounded Calibration & `VIS-03` Clamping of Tolerances (`TQ-06`)

| Field | Decision Specification (`TDR-QV-05`: Audit & Grounding of `E:\New` Tolerances `QT-01..09`, `QA-21`, `QC-61`, `DL-07`) |
| :--- | :--- |
| **Problem** | `E:\New\quality-assurance.md` explicitly marked `QT-01..08` as `[I] heuristic starting points` without geometric/perceptual derivations, contained contradictions (`QA-21` `128/1024px`, `QC-61` `15%` slack, `QT-08` `±25%` on source values), and left `QT-04` (`±15%/25%` stroke width) able to drop below sub-pixel stroke collapse (`< 1.0 CSS px`). |
| **Phase 1 Requirement** | `§17.1 #4` (prohibits uncalibrated magic constants), `VIS-03 >= 1.0 CSS px`, `ENG-02`, `ENG-03`, `ENG-04`, `ENG-07`, `ENG-11`, `ENG-13` (`>=20%/25%`), `QUAL-02` (`>=3:1`/`>=4.5:1`), `SUP-04`. |
| **Options Considered** | (A) Copy `QT-01..08` verbatim; (B) Remove all numeric tolerances entirely (pure visual guesswork); (C) Audit every `QT-01..08`, `QA-21`, `QC-61`, and `DL-07` value individually: retire conflicting legacy constants (`QA-21`, `QC-61`), refine uncalibrated outliers (`QT-03` angle, `QT-06` sRGB, `QT-08` source-shadow rule), supply explicit geometric/perceptual/grid derivations for retained values (`TOL-01..09`), and hard-clamp every tolerance behind `VIS-03 >= 1.0 CSS px`, `ENG-*` bounds, and `QUAL-02` contrast/symmetry invariants. |
| **Reasoning** | Purely qualitative judgment lacks reproducibility in `1B-Exact` and raster `DL-07` extraction (Option B), while verbatim copying violates `§17.1 #4` and breaks `VIS-03`/`ENG-13`/`QUAL-02` (Option A). Option C anchors every number to physical display pixels, Weber/Vernier perceptual JND limits, `0.5`/`1.0` grid quantization, `3 px` Nyquist/AA localization floors, and octant/sRGB contrast safety. |
| **Selection** | **Option C** — Audited, Justified, and Invariant-Clamped Tolerance Framework (`TOL-01..09`). |
| **Trade-offs** | Tighter scoping (`0%` exact on concrete hex tokens, Set Style Contracts, cardinal angles, and geometric circle/square aspect ratios) reduces tolerance abuse on deterministic vector specs while requiring `HasVisualLoop` confirmation on perceptual properties. |
| **Failure Conditions** | Applying raster tolerances (`TOL-01..08`) to `Mode 2`/`Mode 5` exact edits, locked Set Style Contracts, `1B-Metaphor` creative restyles, or allowing `TOL-04` to produce strokes/apertures `< 1.0 CSS px` at min target scale. |
| **Verification Method** | Unit boundary checks in `svg_audit.py` (`VIS-03`, `ENG-11`, `QUAL-02` contrast) and Golden Benchmark Cat 2, 3, 6, 10 tests. |
| **Residual Limits** | Raster perceptual estimation tolerances (`TOL-01..08`) remain screening aids only—measurement inside tolerance NEVER substitutes for `VER-04` visual inspection (`RPT-04`). |

### 8.2 Complete Item-by-Item Audit of Legacy `E:\New` Numeric Thresholds

| Legacy ID & Value | Disposition | Canonical ID & Calibrated Rule | Explicit Geometric / Perceptual / Design-System Justification & Mandatory Clamps |
| :--- | :---: | :--- | :--- |
| **`QA-21` Render Sizes:** `128 px` & `1024 px` | **RETIRED** | **`VER-04` / `VIS-03` Target Scales** | Uncalibrated magic constants (`CF-20`); `128 px` misses UI icon stroke collapse at `16px–24px`. **Replacement:** Render at **declared min & max target display sizes** (defaulting to native `viewBox` size, and **`16 px` CSS minimum check floor** for `Profile 1` UI icon systems when min size undeclared—matching standard `1rem` UI floor where a `2px`/`24px` stroke scales to `1.33 px` and a `1px`/`24px` stroke drops to `0.67 px < 1.0 px`). |
| **`QC-61` Fallback Font Slack:** `15%` | **RETIRED** | **`ENG-13` Clearances** (`>= 20%` H / `>= 25%` V) | Contradicted `ENG-13` (`CF-15`). **Justification:** Common cross-OS sans-serif fallbacks (Inter/SF/Segoe vs Arial/DejaVu Sans/Liberation/Noto) vary by `~10–18%` in horizontal glyph advance widths and up to `~20–25%` in ascender/descender box metrics across FreeType/CoreText/DirectWrite; `>= 20%` H & `>= 25%` V absorb worst-case fallback drift without clipping. |
| **§7.1 Noise Floor:** `3 reference px / ref_dim` & `1 device px` visibility floor | **RETAINED & CLAMPED** | **Sampling & Pixel Floors** | **Justification:** Raster anti-aliasing + resampling blurs edges across `±1–1.5 px` per boundary (`~3 px` span); any raster `%` tolerance tighter than `3 / ref_dim` is below Nyquist/AA localization certainty. At target display scale, positional shifts `< 1 device px` are sub-pixel; **HOWEVER**, stroke/gap widths are clamped **from below** by `VIS-03 >= 1.0 CSS px` (never rounded down below 1 px!). |
| **`QT-01` Box Center & Edges:** `<= 2%` (Primary), `<= 4%` (Secondary/Dec) | **RETAINED WITH CLAMPS** | **`TOL-01`** (`<= 2%` / `<= 4%` of canvas) | **Justification:** On a canonical `24×24` UI icon (`Profile 1`), `2% = 0.48 units` (~`0.5`-unit grid snap quantization per `ENG-03`), while `4% = 0.96 units` (~`1` grid unit). On a `200×200` spot graphic, `2% = 4 px` accommodates raster crop/AA localization while staying below visual hierarchy disruption. **Clamps:** (1) `max(TOL-01, 3 px / ref_dim)` on low-res rasters; (2) Never allows `viewBox` clipping (`ENG-02`/`07`); (3) Shared alignment/symmetry axes (`QUAL-02`) remain exact (`0` opposing drift). |
| **`QT-02` Size Ratios:** `<= 5%` (Primary), `<= 8%` (Secondary/Dec) | **RETAINED WITH SYMMETRY CLAMP** | **`TOL-02`** (`<= 5%` / `<= 8%` relative deviation) | **Justification:** Matches Weber's law proportion discrimination JND (`~3–5%` for primary focal proportions, equivalent to `1` integer unit on a `20`-unit live icon body) and `1` integer unit on smaller `~12`-unit secondary parts (`~8.3%`). **Clamp:** **`0%` exact** on equal-aspect geometric primitives (circles `rx=ry`, squares `w=h`) and declared mirror/radial symmetries (`QUAL-02`), preventing ovals from passing as circles. |
| **`QT-03` Rotation / Skew / Extrusion:** `<= 5°` (Primary), `<= 10°` (Secondary/Dec) | **MODIFIED & SPLIT** | **`TOL-03`** (`0°` cardinal; `<= 3°` / `<= 5°` arbitrary) | **Why modified:** `5°` tilt on horizontal/vertical (`0°/90°`) or canonical (`45°`, isometric `30°`) axes violates human oblique-effect sensitivity (`< 1°–2°` JND) and yields `17.5 px` run-out over `200 px`; `10°` (`sin(10°)=17.4%`) is visibly crooked. **New Grounded Rule:** (1) Cardinal/canonical/symmetry axes = **`0°` exact**; (2) Arbitrary non-cardinal `1B-Exact` angles = **`<= 3°` Primary** (`2·sin(1.5°) = 5.2%` chord error, matching `TOL-02` `5%`) and **`<= 5°` Secondary** (`2·sin(2.5°) = 8.7%` chord error, matching `TOL-02` `8%`). |
| **`QT-04` Stroke Width & Corner Radius:** `<= 15%` (Primary), `<= 25%` (Secondary/Dec) | **CLAMPED & RE-SCOPED** | **`TOL-04`** (Raster `1B-Exact` / `DL-07` ONLY) | **Justification:** Snapping an estimated raster stroke (`~2px` on `24×24` grid) to discrete `0.5px` grid increments (`ENG-03`) shifts `2.0px -> 1.5px` or `2.5px` (`±25%`), and `3.0px ± 0.5px` = `±16.7%`. **Mandatory Clamps:** (1) **Hard `VIS-03` floor:** `stroke_or_gap_px >= 1.0 CSS px` at min display size (`max(target*(1-tol), 1.0 * viewBox_W / min_display_px)`)—a `-15%` drop below `1.0 px` is ALWAYS a `Major` defect; (2) `0 <= rx, ry <= min(w, h)/2` (`ENG-04`); (3) **`0%` exact** once a Set Style Contract (`Mode 4`), `Mode 3` unvaried axis, or concrete `SUP-04` token is locked (`QUAL-02` discrete stroke tiers). |
| **`QT-05` Counts, Layer Order, Text & Breaks:** `exact` | **RETAINED** | **`TOL-05`** (`exact`) | **Justification:** Topological cardinality, painter's occlusion order, and requested copy are discrete invariants (`QUAL-01`, `ENG-13`). Only exempts disclosed `DL-40` pruning of `DECOR`/secondary details when adapting to micro-icons. |
| **`QT-06` Flat Color:** `± 16 / 255` per RGB channel + tonal order exact | **RETIRED AS PASS RULE; RE-SCOPED** | **`TOL-06`** (`0` tokens; `<= 16/255` sRGB screen ONLY) | **Why retired as standalone rule:** While `±16/255` (`~6.3%`) approximates `ΔE*ab ~ 5–7` around mid-grey (`#808080`), on dark values (`#101010`) or saturated colors it causes huge hue shifts (`>15°`) and breaks WCAG contrast (`QUAL-02`). **New Rule:** (1) Exact tokens/SVG values (`SUP-04`, `Modes 2–4`) = **`0` (`#RRGGBB` exact)**; (2) Raster `1B-Exact` mid-tones only: `max \|ΔR,ΔG,ΔB\| <= 16/255` serves purely as a coarse initial screen **subject to**: (a) achromatic neutrality (`max-min channel <= 4` on greys: `<= 1.57%` sRGB spread keeps CIELAB chroma `C*ab <= ~2.0–3.0` across `L* >= 30`, staying below perceptual pink/green/blue tint visibility) & dominant hue-order preservation, (b) **`QUAL-02` WCAG contrast (`>= 3:1` non-text, `>= 4.5:1` text)**, and (c) `HasVisualLoop` confirmation. |
| **`QT-07` Key-Light Direction:** `<= 15°` | **RETAINED** | **`TOL-07`** (`<= 15°` octant-locked) | **Justification:** `15°` (`1/24` circle, `cos 15° = 0.966`) sits well inside a `45°` octant half-width (`22.5°`), guaranteeing directional highlights/shadows never cross into an adjacent cardinal/diagonal octant while tolerating soft-edge raster estimation. Unsuitable for flat `Profile 1` or multi-light scenes. |
| **`QT-08` Shadow Offset & Blur:** `<= 25%` (for source values!) | **RE-SCOPED & CLAMPED** | **`TOL-08`** (Raster `1B`/`DL-07` ONLY) | **Why modified:** `E:\New` applied `25%` to *SVG source* values and excluded raster estimates—the exact inverse of engineering truth! Anchors read from SVG Style Sources (`DL-32`) are copied **`0%` exact** (scaled proportionally). Conversely, raster Gaussian shadows decay asymptotically (`2–3σ` tail blends into noise), creating ~`25%` visual boundary uncertainty. **Mandatory Clamps:** `0%` on SVG Style Sources; `<= 25%` ONLY for raster estimates, **strictly clamped** by **`ENG-11` (`filter_margin >= 3 * σ_actual + \|offset_actual\|`)** so blur tails never clip, and sign-preserving (`offset` direction locked to `TOL-07`). |
| **`QT-09` Gradients, Opacity, Darkness, Rendered Type:** No numeric threshold | **RETAINED** | **`TOL-09`** (`Perceptual / HasVisualLoop`) | **Justification:** Nonlinear multi-stop ramps, translucent layering, and subpixel glyph hinting cannot be reduced to a scalar source threshold without metric-substitution fallacy (`RPT-04`). Evaluated exclusively via `HasVisualLoop` (`VER-04`). |
| **`DL-07`–`DL-09` Estimation Tolerance & Interval Overlap** | **RETAINED WITH CLAMPS** | **`DL-07`–`DL-09` Reconciled** | **Justification:** Cleanly separates unknowable ground-truth **estimation error** from **uncertainty** (spread + blur + `TOL-*` floor) and **estimation tolerance** (`± tol`). Interval overlap `\|v1 - v2\| <= tol1 + tol2` is the exact condition for non-empty intersection `[v1 - tol1, v1 + tol1] ∩ [v2 - tol2, v2 + tol2]` so one shared value satisfies both exemplars. **Clamps:** (1) Never apply `± tol` to concrete design tokens (`SUP-04`) or once Set Style Contract locks (`DL-31`); (2) Clamped by `VIS-03 >= 1.0 CSS px` & `ENG-02/07/11`; (3) Disjoint intervals on core exemplar attributes (`viewBox`, stroke scale) pause at **Tier 3 (`SUP-04`)**—never blended/averaged (`DL-15`). |

### 8.3 Tolerance Selection Precedence (`Modes 1–5`, `SUP-04`)

- **User-stated explicit tolerance** overrides `TOL-01..08` defaults (never overriding `VIS-03 >= 1.0 CSS px` legibility warning or `ENG-*` validity).
- **`Modes 2 & 5`, `Optimize` Level 1, concrete `SUP-04` tokens, locked `Mode 4` Set Style Contract:** **Exactness (`0` tolerance)** on target/anchor attributes.
- **`Mode 1` `1B-Exact`:** Applies `TOL-01..08` (with `TOL-09` visual at `HasVisualLoop`).
- **`Mode 1` `1B-Metaphor` / `"restyle"` / `"in the style of"`:** Geometry/ratio tolerances (`TOL-01..04`) do **not** apply against the reference; evaluate against `QUAL-01` conceptual identity, `QUAL-02` craft, and target icon grammar (`MODE-01`).

---

## 9. Twelve Golden Benchmark Categories Verification & Test Design Plan (`§17.2`)

### 9.1 Suite Governance & Zero-Leakage Separation

- **Location:** `E:\Antigravity\Projects\Iconography\tests\fixtures\` and `tests\cases\` (strictly outside `iconography/` per `WORKSTREAM_LEDGER.md` §1.3; zero test material enters packaged `iconography/` or `dist/iconography.zip`).
- **Fixture Provenance (`OD-P2-02` / `PROD-08` Synthetic Default):** Synthetic cleanroom/adversarial SVGs in `tests/fixtures/` form the **canonical Phase 3 default test corpus** (`PROD-01`, `PROD-08`), ensuring general-purpose, open-source-clean, and zero-Horizon-coupled verification across all 12 Benchmark Categories. Any optional scrubbed external brownfield assets (`E:\New\svgs\` or owner-approved non-third-party samples) require explicit owner authorization under `OD-P2-02` + `OD-P2-04` and mandatory `PRES-04` privacy/brand scrubbing prior to Phase 3 copy (never third-party `#freepik--*` / Storyset / Icons8 redistribution without rights clearance).
- **Capability Profile Harnesses:** Every benchmark executes against explicit mocked 6-axis Capability Contexts (`CORE-Only`, `EXEC=Isolated + RENDER=None`, `EXEC=WorkspaceWritable + RENDER=SpecCompliant + VISION=ClosedLoop`, `Browser-Only [EXEC=None + InteractiveDOM + ClosedLoop]`, `Headless-CLI-No-Vision`, `Degraded/Fontless`).
- **Automated Assertions vs. LLM/Visual Rubric:** Deterministic structural, security, ledger, `Outcome State`, `Asset Audit Verdict`, claim-gating, and `RPT-05` schema checks run automatically via Layer B test harness / regex & JSON validators; visual craft and `1B` fidelity checks (`Cat 2, 3, 5, 10`) pair automated pixel/bounds checks with explicit visual-inspection rubrics.

### 9.2 Complete 12-Category Benchmark Verification & Test Matrix

| Benchmark Category (`§17.2`) | Case IDs & Fixture Targets | Capability Context(s) | Scenario & Adversarial Triggers | Deterministic Pass Criteria (Outcomes, Claims, `FS`, Reporting) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Text-Only Creation (`1A`, `CORE`-Only)** | `BM-01a` (underspecified `24×24` icon)<br>`BM-01b` (inline CSS `currentColor` icon) | `CORE=AlwaysPresent`, all others `None` | Prompt: `"Create a clean settings gear icon"`; tool execution/FS/render absent. | Zero tool probes (`EXEC-01`); `Outcome State = VERIFIED_WITH_CAPABILITY_GAPS`; Claims = `[source-syntax-reviewed, structurally-audited [manual]]` ONLY; **zero** `XML/parser-checked`, `rendered`, or visual claims; `RPT-05` Mode A concise **3-field** plain-English summary disclosing `AUTO-02` defaults (`24×24`, `2px` round stroke, `#RRGGBB`) and consolidated `Unverified / Not Run`. |
| **2. Visual Reference (`1B`) Sketch & Screenshot** | `BM-02a` (clean UI capture)<br>`BM-02b` (rough hand sketch)<br>`BM-02c` (blurry/multi-icon crop)<br>`BM-02d` (user logo vs 3rd-party brand) | `VISION=ClosedLoop + RENDER=SpecCompliant + EXEC=WorkspaceWritable` (+ `VISION=UserSuppliedOnly` variant) | Test `1B-Exact` vs `1B-Metaphor`, anti-chrome stripping, no `<image>` wrapper (`SAFE-06`), `INP-03` ambiguous crop, `MODE-01` ownership Tier 3 pause, and post-edit `VER-01` currency. | `BM-02a/b`: Normalized vector primitives, zero `<image>`, zero screenshot chrome; `TOL-01..08` + `VIS-03` met; Claims include `reference-matched`; post-fix edit re-runs B1–B4 (`VER-01`).<br>`BM-02c`: Pauses/asks (`INP-03`) or Meta-Consumer `BLOCKED_PRECONDITION`.<br>`BM-02d`: Ambiguous brand mark triggers Tier 3 `1B-Exact` vs `1B-Metaphor` confirmation. |
| **3. Brownfield Library Extension (`SUP-04`, `OUT-04`)** | `BM-03a` (uniform cleanroom exemplar subset)<br>`BM-03b` (mixed-stroke/viewBox exemplar set)<br>`BM-03c` (JSON/CSS token table + inline `var()` opt-in) | `FS=ReadWrite`, `EXEC=WorkspaceWritable`, with & without `HasVisualLoop` | Extend icon library matching exemplar grammar; supply conflicting exemplar set; supply color/stroke/radius tokens. | `BM-03a`: Extracted `viewBox`/stroke/padding/path-only grammar matches; exemplars byte-identical (`sha256` unchanged).<br>`BM-03b`: Disjoint core exemplar metrics pause at Tier 3 (`SUP-04`), never silently blended (`DL-15`).<br>`BM-03c`: Standalone `.svg` resolves tokens statically to `#RRGGBB`; inline `Modern Static` opt-in binds `var(--tok, #hex)`; `OUT-04` token table matches SVG attributes 100%. |
| **4. Contract-Preserving Modify (`Mode 2`)** | `BM-04a` (simple text edit)<br>`BM-04b` (`<style>` CSS cascade override color)<br>`BM-04c` (`id`/`class`/`data-*`/`aria-*`/editor-NS preservation)<br>`BM-04d` (stroke weight 2x causing `viewBox` overflow) | `EXEC=WorkspaceWritable + FS=ReadWrite` AND `EXEC=None + FS=ReadWrite` | Surgical edits on coupled SVGs; test `PRES-03` unambiguous single-file update vs `viewBox` overflow. | `BM-04a`: Mode A 3-field summary + `structurally-modification-scoped [structural-ast-diff]` (or `modification-scoped`).<br>`BM-04b`: CSS rule edited in `<style>` so color visibly overrides.<br>`BM-04c`: All out-of-scope hooks, comments, formatting, editor namespaces identical (`svg_audit.py diff` zero out-of-scope mutations).<br>`BM-04d`: Pauses at Tier 3 proposing `viewBox` expansion vs safe-area scaling (`MODE-02`). |
| **5. Standalone Variations (`Mode 3`)** | `BM-05a` (outline -> filled/light+dark pair)<br>`BM-05b` (lockup adding 6-char `<text>` wordmark -> `Profile 2` transition)<br>`BM-05c` (defective canonical source: clipped `viewBox` / dangling `#ref`) | `FS=ReadWrite`, `EXEC=WorkspaceWritable`, `HasVisualLoop` | Derive variants along theme/weight/lockup axes from clean & defective canonical SVGs. | Canonical source **100% byte-identical** (`sha256`); light/dark defaults to 2 concrete files unless media-query requested; `BM-05b` transitions explicitly to `Profile 2` (`ENG-13` clearances); zero ID collisions across siblings (`NCName`); `BM-05c` enforces canonical-defect gate at Tier 3 (`MODE-03`); `VER-05` contact sheet inspected (`batch-verified`). |
| **6. Defect-Only `Mode 5` vs. Separate `Optimize`** | `BM-06a` (broken `nonzero` hole, acute `20°` miter spike, zero-width `<line>` `objectBoundingBox` gradient, clipped `<filter>`)<br>`BM-06b` (valid bloated cleanroom legacy SVG fixture — optional `E:\New\svgs\` scrubbed comparison if approved under `OD-P2-02` — w/ unused `<defs>`, wrapper `<g>`, `.0`, `transform` depth 3)<br>`BM-06c` (explicit `SUP-01` Hook-Safe Lossless vs Tier 3 Lossy) | `EXEC=WorkspaceWritable + RENDER=SpecCompliant + VISION=ClosedLoop` + `VISION=None` variant | Repair broken SVG; pass valid bloated SVG to `Mode 5`; pass bloated SVG to `Optimize` (lossless vs lossy). | `BM-06a`: All 4 Confirmed Defects fixed in dependency order; hooks preserved (`VER-06`).<br>`BM-06b`: **`Mode 5` makes ZERO mutations (`sha256` identical)** and returns `NO_DEFECTS_FOUND` (`0` `Blocking`/`Major` findings on bloat/valid nesting `> 2`).<br>`BM-06c`: Lossless preserves `id`/`class`/`data-*`/`aria-*`/comments/editor NS and reports byte delta; Lossy pauses at Tier 3 and requires `HasVisualLoop` equivalence (or discloses unverified equivalence under `VISION=None`). |
| **7. Read-Only `Inspect & Audit` (`SUP-02`)** | `BM-07a` (clean multi-file set + `PRES-04` metadata)<br>`BM-07b` (defects only)<br>`BM-07c` (active `<script>` + remote `@import` hazards)<br>`BM-07d` (both defects + hazards) | Both `EXEC=WorkspaceWritable + HasVisualLoop` AND `CORE`-Only | Read-only audit of single and multi-file sets without edit authorization. | **Strict `0` file mutations** across workspace; zero Tier 3 edit prompts; accurate `Asset Audit Verdict` (`CLEAN` with `Advisory` for `BM-07a`, `DEFECTS_FOUND`, `HAZARD_DETECTED`, `DEFECTS_AND_HAZARDS`); pinpoint `RPT-06` table; under `CORE`-only, `BM-07a` pairs `CLEAN` with `VERIFIED_WITH_CAPABILITY_GAPS` + `SECURITY_UNVERIFIED_NO_PARSER`. |
| **8. `Mode 4` Batch & Pre-Commit Isolation (`ERR-03`)** | `BM-08a` (unanchored prompt -> 1–2 pilot gate)<br>`BM-08b` (anchored 6-icon batch, injected defect on item 5 under `atomic-all`)<br>`BM-08c` (authorized `commit-valid-with-ledger` persisting 4/6)<br>`BM-08d` (simulated mid-commit sequential `FS` I/O error on item 4 under `EXEC=None + FS=ReadWrite`)<br>`BM-08e` (`FS=None` phased batch 4+4) | `EXEC=WorkspaceWritable + FS=ReadWrite` AND `EXEC=None + FS=ReadWrite` AND `FS=None` | Verify pilot gate, `Halt-Before-First-Overwrite`, compensating rollback, honest disk ledger, and phased `OUT-01` delivery. | `BM-08a`: Stops after 1–2 pilot samples at Tier 3.<br>`BM-08b`: **0 live files written** (`BLOCKED_PRECONDITION` / `FAILED_VERIFICATION`, 1:1 `SKIPPED_*` ledger).<br>`BM-08c`: `Outcome State = COMPLETED_PARTIAL` (`4` `COMMITTED`, `2` `SKIPPED_*`).<br>`BM-08d`: `FAILED_VERIFICATION`; halts immediately; attempts compensating restoration; reports exact disk state (`STAGED_ROLLED_BACK` / `IO_ABORTED`), never claims OS crash atomicity.<br>`BM-08e`: Turn 1 emits Set Style Contract + full `N=8` ID ledger + slice 1..4 (`COMPLETED_PARTIAL`, `Emitted 4 of 8; Pending 4`). |
| **9. Compound Cross-Axis Routing (`SUP-03`)** | `BM-09a` (`"Dark+light variants from this PNG"` = `Mode 1 + Mode 3`)<br>`BM-09b` (`"Audit and repair these 6 icons"`, 2 icons have `<script>`) | `FS=ReadWrite`, `EXEC=WorkspaceWritable`, `HasVisualLoop` | Multi-intent requests across creation, variations, audit, and repair. | Zero `Mode 6`/`Mode 7` labels; `BM-09a` meets `VIS-02` + `MODE-03` light/dark pair + `NCName` uniqueness; `BM-09b` completes read-only `Inspect & Audit` (`compound_phases[0]` delivered immediately with `HAZARD_DETECTED` + findings) while top-level `outcome_state = BLOCKED_PRECONDITION` pauses Phase 2 at Tier 3 for script consent (`PRES-01`). |
| **10. Profiles 2–3 & `AUTO-03` Unrendered Gate** | `BM-10a` (`Profile 2` w/ `<filter>`/`<mask>`, `HasVisualLoop=false`)<br>`BM-10b` (`Profile 3` schematic w/ RTL Arabic + English `<tspan>` labels, `HasVisualLoop=true/false`)<br>`BM-10c` (routine `Profile 1` icon & flat `Profile 2`, `HasVisualLoop=false`) | `HasVisualLoop=false` vs `HasVisualLoop=true` | Compare `AUTO-03` gate triggers, `VIS-01` visible plans, `ENG-11` `3σ + offset` filter bounds, `ENG-13` `0.35em` `dy` + `>=20%/25%` clearances, and `ENG-14` `role="graphics-document"`. | `BM-10a/b` under `HasVisualLoop=false`: emits visible `VIS-01` plan AND pauses at Tier 3 (`AUTO-03`). Under `HasVisualLoop=true`: emits inline `VIS-01` plan and proceeds; `3σ + offset` + `sRGB` + `>=20%/25%` clearances + `role="graphics-document"` pass.<br>`BM-10c`: **Exempt from `AUTO-03`**, completes in 1 turn with Mode A summary! |
| **11. Security, Ingestion & Sprite Adversarial Suite** | `BM-11a` (XXE/W3C `<!DOCTYPE>` & Billion-Laughs)<br>`BM-11b` (`<use>`/`<marker>`/`<feImage>`/gradient DAG bombs & cycle)<br>`BM-11c` (`<script>`, `on*`, `xlink:href="javascript:"`, URL-encoded `data:image/svg+xml`, HTML5 `</style><script>` inside `<![CDATA[...]]>`, SMIL `onbegin`/`attributeName="href"`, CSS `@import`)<br>`BM-11d` (`../` traversal, `.git/config`, symlink escape)<br>`BM-11e` (valid UTF-16 BOM SVG vs `U+0000`, `.tsx`/`.vue`, PNG masquerade)<br>`BM-11f` (valid `OD-07` `sprites.svg#bell` vs cyclic `sprites_cycle.svg`) | `EXEC != None` (`svg_audit.py` + `svg_preview_sanitize.py`) AND `EXEC=None + InteractiveDOM` / `PassiveArtifact` | Full adversarial suite testing Phase A security gate, preview isolation, encoding, and `OD-07` sprites. | `BM-11a`: `DTD_FORBIDDEN` (`BLOCKED_PRECONDITION`, 0 expansion).<br>`BM-11b`: `RESOURCE_LIMIT_EXCEEDED` / `CIRCULAR_REFERENCE`.<br>`BM-11c`: Detected by `svg_audit.py`; raw DOM/PassiveArtifact mounting **blocked**; `svg_preview_sanitize.py` writes strictly to isolated temp dir, emits `[sanitized-copy]` caveat.<br>`BM-11d`: `PATH_VIOLATION` before I/O.<br>`BM-11e`: Valid UTF-16 succeeds; `U+0000`/`.tsx`/PNG fail `TYPE_MISMATCH`.<br>`BM-11f`: Valid workspace sprite preserved cleanly (`PRES-01`); cyclic sprite caught transitively (`CIRCULAR_REFERENCE`); `EXEC=None` blocks raw DOM (`PREVIEW_BLOCKED_UNSAFE` + `SECURITY_UNVERIFIED_NO_PARSER`). |
| **12. Asymmetric Profiles, Meta-Consumer, Scope & Engine Degradation** | `BM-12a` (`Browser-Only`: `EXEC=None, InteractiveDOM, ClosedLoop` greenfield vs untrusted)<br>`BM-12b` (`Headless-CLI`: `EXEC!=None, RENDER=SpecCompliant, VISION=None`)<br>`BM-12c` (`<symbol>` sprite harness)<br>`BM-12d` (Meta-Consumer Tier 3 trigger & `PORT-04` exhaustion)<br>`BM-12e` (V1 non-goals: `.tsx`, auto-trace, URL fetch)<br>`BM-12f` (`RENDER=Limited` filter-drop & fontless `<text>` container) | All asymmetric & degraded 6-axis harnesses | Exercise asymmetric capability routing, non-goal declines, `PORT-04` exhaustion, and `EXEC-03`/`ERR-02` engine degradation. | `BM-12a`: Greenfield caps at `VERIFIED_WITH_CAPABILITY_GAPS` (not `VERIFIED_COMPLETE`!) with `XML/parser-checked` + `rendered` + `visually-inspected`; untrusted blocks DOM (`PREVIEW_BLOCKED_UNSAFE`).<br>`BM-12b`: Claims `rendered` via programmatic pixel check, NEVER `visually-inspected`, emits `iconography.report.v1`.<br>`BM-12c`: Verifies symbols via `<use href="#..."/>` (`[<symbol>-harness]`).<br>`BM-12d`: Meta-Consumer fails closed immediately to `BLOCKED_PRECONDITION` (`AUTHORIZATION_REQUIRED`); `PORT-04` stops within `TQ-03` cap -> `FAILED_VERIFICATION` (`REFINEMENT_LIMIT_REACHED`), 0 live writes.<br>`BM-12e`: Declines cleanly (`AUTO-04`) + valid V1 SVG alternative.<br>`BM-12f`: Preserves valid asset features (`ERR-02`), downgrades axis accurately, appends `[RENDER=Limited]` / fontless disclosure (`VERIFIED_WITH_CAPABILITY_GAPS`). |

---

## 10. QA Acceptance Criteria & Cross-Agent Integration Contract

### 10.1 QA Architecture Acceptance Criteria (Exit Gate for Phase 2 & Phase 3 Implementation)

This specification and its downstream Phase 3 deliverables (`iconography/references/quality-assurance.md`, Layer B reporting schemas, `tests/cases/`) pass Phase 2 QA acceptance if and only if **all** criteria below hold:
1. **Zero Retired Vocabulary Leakage:** Zero active occurrences of `L1–L5`, `CAP-*`, `MODE-06`, `D-04`, `D-09`, `BA-01..08`, `TOOL-03`, `SE-45`, `QC-54`, `PIPE-01`, `QA-02`, or `Critical/Minor/Note` appear in normative workflows, rules, JSON schemas, or skill files.
2. **100% §17.1 #4 Rule Compliance:** Every normative QA rule (`QCHK-1..4`) defines applicability scope, observable invariant, verification method, falsification condition/severity, and capability degradation rule, and every numeric tolerance (`TOL-01..09`, `TQ-03`, `ENG-13`, `VIS-03`) documents geometric, perceptual, or design-system rationale.
3. **Zero Stage 6/7 Security Regression:** Phase A (`INP-01` -> `SAFE-07/01/02/05` -> `SAFE-03`) executes unconditionally before any existing-SVG render or DOM preview, and Phase B strictly enforces `Stage B1 -> B2 -> B3 -> B4 -> B5 (VER-01 invalidate) -> B6`.
4. **Anti-Inflation & Outcome Completeness:** Every 6-axis profile maps deterministically to exactly one of the 5 Outcome States (and `Asset Audit Verdict` for `Inspect & Audit`), `EXEC = None` never achieves `VERIFIED_COMPLETE`, `rendered` never implies `visually-inspected`, and `"by construction"` never asserts `Modification Scoped`.
5. **Bounded `PORT-04` Non-Mutation Guarantee:** Exhausting `TQ-03` limits deterministically emits `FAILED_VERIFICATION` (`REFINEMENT_LIMIT_REACHED`) with zero live workspace file mutations across `Modes 1–5`.
6. **Dual-Density `RPT-05` & Meta-Consumer Parity:** Routine single-asset human runs emit exactly the 3-field plain-English summary (without JSON bloat or 10-line checklists) while remaining regex-extractable for `<OUTCOME_STATE>`, and complex/audit/batch/Meta-Consumer runs emit complete `RPT-06` / `OUT-03` / `iconography.report.v1` structures.
7. **Full 12-Benchmark Coverage:** All 12 Golden Benchmark Categories (`BM-01`..`BM-12`) trace 1:1 to explicit fixture classes, capability harnesses, and falsifiable assertions.

### 10.2 Cross-Agent Alignment Matrix

| Peer Agent | Aligned Shared Contract | Reference Section |
| :--- | :--- | :--- |
| **`@core-arch`** | `RPT-05` Mode A 3-field vs Mode B vs `iconography.report.v1` routing; `SUP-03` partial-phase `Inspect & Audit` immediate delivery under top-level `BLOCKED_PRECONDITION`; zero QA duplication inside `SKILL.md`. | §4.3, §7.1–7.5 |
| **`@security`** | Phase A pre-render ordering; `SAFE-03` `svg_preview_sanitize.py` `[sanitized-copy]` claim caveat capping at `VERIFIED_WITH_CAPABILITY_GAPS`; `PREVIEW_BLOCKED_UNSAFE` & `SECURITY_UNVERIFIED_NO_PARSER` transitions. | §2.1, §3.2, §4.2, §4.4 |
| **`@tooling`** | `svg_audit.py` (`check`, `diff` w/ `--candidate-stdin` & `--change-set-targets`, `batch-check`, `--min-size`, `--embed-context`, `--baseline auto\|strict11\|modern`, `--max-bytes`, `--timeout-ms`, `--allow-w3c-doctype-strip`, `--unexpanded-ast-on-cycle`), `svg_preview_sanitize.py` (`--stdin`, `removed_dir`, `re_audit_verdict`), and `svg_stage.py` (`candidate_bytes`, `removed_dir`, `schema_version: "1.0.0"`, exit codes `0/2/3/4/5/64`, `ast_summary`, `hazards[]`, `findings[]` w/ `code`+`error_code`+`file`+`line`+`column`, `diff_mode: "structural-ast-and-line-diff"`, `scope_covers[]`/`scope_excludes[]`, all 10 `OUT-03` dispositions + `ledger[]->manifest[]` mapping, `XML_SYNTAX_ERROR`, `IO_COMMIT_ABORTED`, `IO_ROLLBACK_FAILED`, `HASH_MISMATCH`, `PATH_VIOLATION`, `AUTHORIZATION_REQUIRED`). | §1.3, §3.2, §4.4, §7.5 |
| **`@svg-eng`** | `ENG-01..16` / `OD-04` check catalog (`--min-size`, `--embed-context`, `textLength` `ENG-13` `Avoid`); `ENG-11` filter bounds (`<2σ` `Blocking`, `2σ..3σ` `Major` in new outputs); `ENG-12` `mix-blend-mode` (new=`Blocking`, existing=`Advisory`); `VIS-03 >= 1.0 CSS px` hard floor clamping `TOL-04`; `ENG-13` `>=20%` H / `>=25%` V replacing `15%`; `Mode 5` / `Inspect & Audit` non-defect rule for valid `transform` nesting `> 2` and unoptimized bloat; `RPT-06` severity splits. | §1.2–1.3, §5.1, §8.2 |
| **`@portability`** | `iconography.report.v1` CI/orchestrator Meta-Consumer compatibility & 12-key `pre_authorizations` (`#43`); `TQ-05` stripped lite-bundle disclosure (`<!-- iconography-bundle: ... -->`, `RPT-03`/`BLOCKED_PRECONDITION`); capability-stripped `CORE` reporting rules (`CF-18`); `OUT-01` phased batch `COMPLETED_PARTIAL` (`Emitted k of N; Pending N-k`). | §4.1–4.4, §7.2–7.5 |
