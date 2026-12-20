# ICONOGRAPHY — Phase 1 Master Product Specification

**Version:** 2.0 (Phase 1 Owner-Ratified Specification)  
**Status:** Authoritative Product Specification (`OD-01`–`OD-07` Ratified)  
**Scope:** Product Discovery, Functional & Engineering Requirements, Quality Model, Portability, Safety, and V1 Governance

---

## 1. Document Purpose and Authority

This document is the authoritative Phase 1 product specification for **ICONOGRAPHY**, a reusable, cross-platform Scalable Vector Graphics (SVG) engineering skill for AI agents. It establishes what ICONOGRAPHY must do, the quality and safety standards it must uphold, the boundaries of its V1 scope, the portability constraints governing its execution across diverse agent environments, and the observable criteria used to verify compliance.

This specification governs all subsequent project phases—including Phase 2 architecture, skill packaging, optional deterministic helper capabilities, and quality-assurance verification suites. No downstream architecture, script, or platform integration may weaken a `Mandatory` requirement, contradict an explicit non-goal, or relax an evidence-gated reporting constraint defined herein.

Normative requirements and Phase 2 specifications must describe behavior strictly via abstract capability classes ("parse XML strictly", "render to raster", "inspect rendered output visually") rather than prescribing runtime stacks, programming languages, proprietary host tool names, OS-locked filesystem paths, directory layouts, wire schemas, or testing scripts. All architectural implementation choices are deferred to Phase 2. The ratified owner baseline decisions (`OD-01`–`OD-07`) and working assumptions are recorded in [Section 19](#19-ratified-decisions-and-assumptions).

---

## 2. Product Vision

ICONOGRAPHY enables an AI agent—regardless of host platform or tool availability—to act as a disciplined vector-graphics engineer when given a visual reference, an existing standalone SVG, a set of design tokens, style exemplars, or a natural-language specification.

From the user's perspective, the experience is autonomous, predictable, and low-friction:

1. The user enables ICONOGRAPHY and supplies a visual reference, existing SVG(s), style exemplars, design tokens, or a natural-language request.
2. The agent identifies the appropriate primary operating mode (or invokes supporting `Inspect & Audit`, `Optimize`, or internal compound routing), selects the Asset Profile, evaluates its Capability Context, and checks for blocking ambiguities or user-authorization gates.
3. For gated workflows, unanchored batches, `Profile 3` schematics, or `Profile 2` spot graphics using `<filter>`, `<mask>`, or layered gradient planes, the agent emits a concise Pre-Flight Design Plan establishing structural, geometric, coordinate, layering, and styling invariants verifiable against the final markup.
4. The agent authors, modifies, derives, batches, repairs, optimizes (only when explicitly authorized), or audits SVG content using rigorous engineering craft while strictly preserving unaffected assets and External Coupling Contracts.
5. The agent verifies the exact final artifact using every verification layer supported by its runtime context, repairs detectable visual defects within bounded iterations when visual rendering is available, and delivers the result alongside an honest, evidence-backed summary of what was and was not verified.

Users do not need to understand SVG coordinate internals, path grammar, paint-server subtleties, or cross-renderer quirks to receive reliable, maintainable assets—yet they retain explicit control over ambiguous interpretations, destructive writes, and consequential design trade-offs.

---

## 3. Problem Statement

General-purpose AI agents frequently treat SVG creation and editing as unconstrained text generation, producing recurring engineering failures:

1. **Spatial Drift and Geometric Defects:** Emitting `<path>` commands sequentially without a coordinate skeleton produces asymmetric forms, misaligned centers, clipped `viewBox` edges (including stroke half-widths, miter overhangs, square-cap corners, and filter bounds), unclosed filled shapes, inverted cutout windings, and degenerate zero-area geometries.
2. **Broken Cross-Renderer Portability:** Relying on missing system fonts, CSS-only `<style>` blocks, SVG 2 features incompatible with static vector rasterizers, `objectBoundingBox` paint/clip/mask/filter servers on zero-area local bounding boxes, or `currentColor` inside standalone `<img>` contexts yields SVGs that silently render blank, black, or clipped across real consumers.
3. **Destructive Edits and Broken Contracts:** Editing or "repairing" an existing SVG by regenerating it from scratch or stripping seemingly unused `id`, `class`, `data-*`, ARIA attributes, editor metadata, or `<defs>` breaks host CSS selectors, JavaScript bindings, sprite links, accessibility trees, and vector-editor round-trips.
4. **Batch Style Drift and Partial-Failure Corruption:** Generating multi-icon sets without a locked Set Style Contract causes stroke-weight, corner-radius, optical-scale, and `viewBox` drift, as well as global DOM ID collisions when icons are embedded inline together; unvalidated mid-batch writes overwrite directories inconsistently.
5. **Security Blind Spots:** SVG is an active XML/DOM format capable of carrying stored XSS (`<script>`, `on*`, `javascript:`, `<foreignObject>`, weaponized SMIL, HTML5 `<![CDATA[...]]>` breakout payloads), XXE/DTD entity bombs, `<use>`/`<marker>`/`<feImage>` DAG amplification bombs, and SSRF fetches—risks compounded if untrusted user SVGs are mounted directly into live browser previews or auto-rendered artifact panels.
6. **Dishonest Verification Claims:** Agents lacking live rendering or visual perception routinely claim an SVG "renders cleanly" or is "visually verified" based solely on reading XML source, masking real rendering defects behind unearned confidence.

ICONOGRAPHY solves these problems by replacing ad-hoc SVG text emission with a portable, evidence-gated engineering specification.

---

## 4. Target Users and Use Cases

### 4.1 Primary and Secondary User Segments

| Segment | Priority | SVG / Design Literacy | Primary Goals | Typical Host Contexts |
| :--- | :--- | :--- | :--- | :--- |
| **Frontend & Design-System Engineers** | Primary | High code literacy; low-to-moderate Bézier literacy | Author or fix standalone UI icons, marks, badges, and themeable graphics without breaking DOM hooks or build compatibility. | IDE/CLI coding agents with filesystem access (with or without shell or browser tools). |
| **Product / UI-UX Designers & Design Engineers** | Primary | High visual literacy; wants precision & editable layers | Reconstruct sketches/screenshots into clean geometric vectors; produce consistent sibling variants and cohesive multi-icon libraries. | Multimodal desktop/chat agents, design-connected coding hosts. |
| **Technical Writers, Architects & Educators** | Secondary | Low-to-moderate SVG literacy | Create self-contained badges, emblems, and simple labeled schematic graphics that scale cleanly in documentation. | Conversational chat, docs-repo IDE agents. |
| **Solo Builders & Technical Founders** | Secondary | Low SVG literacy | Rapidly produce reliable geometric logos, empty-state graphics, or diagnose/fix broken vendor SVGs. | Chat or IDE agents. |
| **Automated Host Agent Workflows (Meta-Consumer)** | Meta-Consumer | Programmatic / structured caller | Execute deterministic SVG tasks inside automated orchestrations with fail-closed blocking signals, machine-extractable status/ledgers, and zero interactive stalls. | Multi-agent orchestrations, CI pipelines, restricted execution sandboxes. |

### 4.2 Representative Use Cases

1. **Greenfield Icon & Mark Authoring:** Producing a `24×24` monochrome UI icon or geometric brand emblem from a short natural-language brief.
2. **Visual-Reference Reconstruction:** Converting a UI screenshot, PNG logo, or whiteboard sketch into clean, grid-aligned, reusable geometric SVG markup (distinguishing Exact User-Mark Reconstruction from Metaphor Adaptation).
3. **Brownfield Library Extension:** Creating new icons that match the extracted stroke weight, corner rounding, live-area padding, `viewBox`, and color strategy of an existing SVG icon directory.
4. **Surgical In-Place Modification:** Updating a color, adjusting a sub-element, or resizing padding inside an existing standalone `.svg` file while leaving untouched layers, IDs, classes, and metadata intact.
5. **Controlled Variant Derivation:** Generating dark/light theme counterparts, filled/outline/duotone pairings, or compact/lockup variations while keeping the canonical asset untouched and internal IDs collision-free.
6. **Batch Set Generation:** Building a coherent multi-icon set under a locked Set Style Contract with preflight validation and a 1:1 status ledger.
7. **Defect Diagnosis, Repair & Opt-In Optimization:** Pinpointing and fixing clipping, missing `xmlns`, collapsed paint servers, or inverted cutouts without disturbing valid structures—plus separately authorized cleanup when explicitly requested.
8. **Read-Only Security, Accessibility & Portability Auditing:** Inspecting one or more existing SVGs via the read-only `Inspect & Audit` capability without mutating files.

---

## 5. Product Principles

Every requirement in this specification is governed by three non-negotiable, co-equal principles:

### A. Professional Output Quality
Technical XML validity is a baseline floor, never sufficient proof of quality. ICONOGRAPHY must uphold accurate visual interpretation, mathematically sound and non-degenerate geometry, deliberate coordinate grids and safe margins, consistent styling grammar, portable typography handling, proper use of paint servers/clips/masks/compositing, maintainable structure, strict preservation of unaffected asset contracts, active security and safety hygiene, and honest rendering-aware verification whenever rendering is available.

### B. Simplicity and Minimal Dependencies
ICONOGRAPHY must remain practical, lightweight, and dependency-minimal. The Universal Core must require zero external packages, zero mandatory rendering binaries, zero complex installation procedures, and zero unnecessary abstractions. Optional runtime capabilities are justified only when they deliver measurable improvements in validation accuracy, visual verification, or batch reliability—and their absence must never break core workflows.

### C. Cross-Platform Portability
ICONOGRAPHY must not assume any single AI host, operating system, tool protocol, filesystem permission, shell interpreter, runtime language, browser engine, or multimodal closed-loop capability. Universal requirements must function cleanly in pure conversational hosts as well as rich IDE/browser/CLI hosts, with explicit Capability Axis routing, platform-neutral functional contracts, graceful fallbacks, and strictly honest reporting of verification boundaries.

---

## 6. Operating Modes and Execution Model

### 6.1 Five Primary User-Facing Modes & Supporting Capabilities

ICONOGRAPHY exposes **five primary user-facing operating modes** backed by explicit supporting capabilities and an **internal compound routing engine**:

#### Primary User-Facing Operating Modes (Modes 1–5)

| Mode | Core Intent | Cardinality & Mutation Contract | Scope & Key Boundaries |
| :--- | :--- | :--- | :--- |
| **Mode 1 — Create from Reference** | `Generate` | `0 → 1` new standalone asset | Accepts visual references (`1B`: sketch, screenshot, mark capture), natural-language/token specs (`1A`), or hybrid inputs. Distinguishes Exact User-Mark Reconstruction vs. Metaphor Adaptation. |
| **Mode 2 — Modify Existing SVG** | `Edit` | `1 → 1` surgical mutation | Alters targeted visual, geometric, dimensional, or styling elements in an existing standalone SVG while strictly preserving unaffected geometry, External Coupling Contracts, and metadata. |
| **Mode 3 — Create Variations** | `Vary` | `1 → 1..N` non-destructive derivation | Canonical source remains untouched; derives sibling variants (theme, weight, fill/outline, state, lockup, scale profile) with preserved unvaried identity and collision-safe internal IDs. |
| **Mode 4 — Batch Generation** | `Generate` | `0 → N` coordinated set | Generates *N* distinct assets sharing a locked Set Style Contract, distinct visual metaphors, collision-free IDs, and a 1:1 Batch/Variant Manifest (Status Ledger). |
| **Mode 5 — Debug & Repair** | `Repair` | `1 → 1` defect fix *(or `1 → 0` on `NO_DEFECTS_FOUND`)* | Diagnoses root causes and fixes strictly Confirmed Defects in dependency order. **Never** silently optimizes, minifies, or cleans valid unoptimized SVGs. |

#### Non-Mode Supporting Operations & Internal Routing

1. **Separately Authorized Operation — `Optimize` (`SUP-01`):** Performs structural cleanup, dead-`<defs>` removal, or optional lossy simplification **only** when the user explicitly requests optimization/minification and authorizes any lossy/hook changes. It is never bundled implicitly inside `Mode 5: Debug & Repair`.
2. **Read-Only Capability — `Inspect & Audit` (`SUP-02`):** A strictly non-mutating diagnostic capability (`1..N → 0` file writes)—explicitly **not** a sixth primary mode—producing severity-ranked findings (`Blocking`, `Major`, `Advisory`), evidence citations, and an `Asset Audit Verdict`.
3. **Internal Compound Execution (`SUP-03`):** An internal routing mechanism (`Intent[] × Input Context × Cardinality`) that handles multi-part requests cleanly (e.g., *"Create dark-mode variations from this PNG"* = `Mode 1 + Mode 3`; *"Audit and repair these 20 icons"* = `Inspect & Audit + Batch × Mode 5`) without introducing a sixth or seventh user-facing mode.
4. **Input Contexts:** Multi-modal combinations of natural-language briefs, visual references, existing standalone `.svg` files/snippets, style exemplar SVG sets, and design-system tokens (with brownfield exemplar sets and design-system tokens governed by `SUP-04`).

---

## 7. Core Functional Requirements

Each requirement specifies all five standard fields in uniform order: **Priority**, **Statement**, **Rationale**, **Observable Compliance**, and **Evaluation**.

### 7.1 Primary Operating Modes (`MODE-*`)

#### `MODE-01` — Mode 1: Create from Reference (`1B` Visual-Reference & `1A` Spec-Driven)
- **Priority:** `Mandatory`
- **Statement:** Mode 1 must synthesize new standalone SVG assets from visual references (`1B`), natural-language/token specifications (`1A`), or combined inputs. For `1B` inputs, the workflow must determine (or confirm via Autonomy Tier 3 when brand/ownership provenance is ambiguous) whether the intent is **Exact User-Mark Reconstruction** (strict geometric silhouette/proportion fidelity to a user-owned mark or sketch) or **Metaphor Adaptation** (rebuilding a concept cleanly within a target icon grammar without verbatim copying of third-party proprietary marks).
- **Rationale:** Covers both visual reconstruction and specification-driven authoring under the primary Mode 1 interface while preventing unauthorized brand distortion or mechanical tracing.
- **Observable Compliance:** `1A` tasks invent coherent geometry matching explicit constraints; `1B` tasks reconstruct foreground silhouettes per `VIS-02` cleanly onto normalized vector geometry, requesting confirmation when mark ownership/intent is ambiguous.
- **Evaluation:** Test cases covering NL prompts, rough sketches, UI icon captures, user logos, potentially third-party logos, and mixed image+text override prompts.

#### `MODE-02` — Mode 2: Modify Existing SVG
- **Priority:** `Mandatory`
- **Statement:** Mode 2 must execute targeted visual, geometric, dimensional, or styling edits on an existing standalone SVG through surgical deltas rather than regenerating the asset from scratch. Color and styling edits must inspect and respect CSS cascade precedence (`style=""` and `<style>` selectors override presentation attributes) so target changes take effect visibly without breaking existing stylesheet rules. If an authorized target modification (such as doubling stroke weight) would cause geometry to overflow a preserved `viewBox`, the workflow must pause at Autonomy Tier 3 proposing either `viewBox` expansion or safe-area geometry scaling unless expansion was already authorized.
- **Rationale:** Prevents silent loss of external styling hooks, ineffective attribute edits shadowed by CSS rules, and hidden clipping regressions.
- **Observable Compliance:** Structural and textual diffs between baseline and output show edits confined strictly to targeted scope; CSS cascade changes render accurately; `viewBox`-overflow conflicts trigger Tier 3 resolution.
- **Evaluation:** Baseline-to-output diff, CSS-cascade override edit tests, `viewBox`-collision edit tests, and hook-preservation checks.

#### `MODE-03` — Mode 3: Create Variations
- **Priority:** `Mandatory`
- **Statement:** Mode 3 must derive one or more sibling variants from a canonical source SVG along specified axes (e.g., color theme, fill/outline style, weight, state, lockup, scale profile) without altering the canonical source asset. Variants must preserve recognizable core identity across unvaried dimensions, transition explicitly to `Bounded Geometric Spot Graphic` (`Profile 2`, for short badge/wordmark lockups) or `Simple Static Labeled Schematic` (`Profile 3`) when a `lockup` axis introduces live `<text>` wordmarks per `ENG-13` (or compatible `Profile 1` monogram rules), recommend optical-size split variants when a single request spans incompatible minimum-to-maximum scale detail levels, default theme variants to explicit two-file light/dark pairs unless inline CSS adaptive media queries are explicitly requested under `Modern Static Baseline`, enforce `PRES-01` for canonical hazards/sprites/rasters and `ENG-15` for collision-safe unique IDs, and enforce the **canonical-defect gate**: if the canonical source exhibits a non-hazard Confirmed Defect affecting derived variants (e.g., clipped `viewBox`, dangling `#ref`, broken path syntax), halt malformed unparseable XML cleanly or pause at Tier 3 proposing `Mode 5` source repair vs. variant-only defect fix vs. verbatim inheritance.
- **Rationale:** Enables cohesive icon families, lockups, and theme pairs without source corruption or ID collisions.
- **Observable Compliance:** Canonical input remains byte-identical; unvaried proportions remain consistent; lockup/scale-split/theme rules apply cleanly; generated variants avoid unauthorized active hazards and ID collisions.
- **Evaluation:** Source content preservation check, cross-variant ID collision check, lockup/canonical-defect gate tests, and side-by-side visual comparison.

#### `MODE-04` — Mode 4: Batch Generation
- **Priority:** `Mandatory`
- **Statement:** Mode 4 must establish and lock an explicit **Set Style Contract** (`viewBox`, safe margin, stroke weight, cap/join, corner radius, color model, attribute conventions, ID-prefix scheme) before generating a cohesive set of *N* distinct assets, verifying **metaphor distinguishability** across sibling concepts so adjacent items remain visually distinct. When a batch generation request lacks a visual paradigm (`outline`/`filled`/`duotone`, base size/profile, or color model) or exemplar anchor, generate `1–2` pilot sample assets and pause at Tier 3 for style confirmation before authoring the remainder; anchored batches whose visual paradigm and sizing are specified proceed directly without the pilot gate (subject to `OUT-01` phased delivery or `ERR-03` sub-batch bounds when capacity limits apply). Batch persistence and status ledgers follow `ERR-03` and `OUT-03`.
- **Rationale:** Eliminates stylistic drift and metaphor collision across generated icon sets while preventing wasted bulk generation on unanchored prompts.
- **Observable Compliance:** 100% of verified generated items conform to the locked Set Style Contract and exhibit distinct silhouettes/labels; unanchored batches trigger the `1–2` pilot gate while paradigm-anchored batches proceed directly.
- **Evaluation:** Cross-batch structural uniformity audit, silhouette-distinguishability review, pilot-gate triggers, and uniform-scale visual inspection.

#### `MODE-05` — Mode 5: Debug & Repair
- **Priority:** `Mandatory`
- **Statement:** Mode 5 must diagnose root causes across **Confirmed Defects** (malformed XML, missing/invalid root/`xmlns`/`viewBox`, dangling or cyclic `#ref`, clipped geometry/filter edges, invalid primitive/path syntax or arc flags, inverted cutout winding, `objectBoundingBox` paint/mask/clip/filter collapse on zero-span local bounds, invalid color/`stop-color` tokens, broken CSS syntax, or `<text>` clipping/overlap) in strict dependency order and repair only confirmed defects while preserving unaffected structures and External Coupling Contracts. Mode 5 must **never** silently perform optimization, path simplification, coordinate re-rounding, or cleanup of valid unoptimized markup (such as unused `xmlns:xlink`, redundant `<g>` wrappers, no-op transforms, or editor metadata); valid defect-free SVGs must remain unaltered and return `NO_DEFECTS_FOUND` (qualified by executed capability layers per `RPT-01`).
- **Rationale:** Guarantees a hard boundary between bug repair and unrequested optimization that could silently break external CSS/JS selectors or editor round-trips.
- **Observable Compliance:** Defect fixtures repair cleanly with root-cause diagnostics; valid bloated SVGs passed to Mode 5 return capability-qualified `NO_DEFECTS_FOUND` with zero edits.
- **Evaluation:** Fault-injection repair suite and negative non-mutation tests on valid bloated SVGs.

### 7.2 Supporting Capabilities & Authorized Operations (`SUP-*`)

#### `SUP-01` — Separately Authorized Operation: `Optimize`
- **Priority:** `Mandatory` *(when optimization, cleanup, or minification is requested)*
- **Statement:** `Optimize` executes *only* upon explicit user cleanup/minification request (never implicitly inside `Mode 5: Debug & Repair`). It must enforce two distinct levels: (1) **Hook-Safe Lossless Cleanup** (removing dead internal `<defs>`, single-child attributeless wrapper `<g>` tags, trailing `.0` noise, and no-op identity transforms while preserving External Coupling Contracts `id`/`class`/`data-*`/`aria-*`, comments, and editor namespaces unless explicitly authorized for removal); and (2) **Lossy Geometry/Hook Simplification** (path simplification, coordinate re-rounding, primitive merging, or stripping DOM hooks/metadata), which requires explicit Autonomy Tier 3 authorization plus visual equivalence verification (`VER-04`) when available, or explicit unverified-fidelity disclosure when unrendered.
- **Rationale:** Delivers requested cleanup safely without surprising users with broken production selectors or distorted silhouettes.
- **Observable Compliance:** Optimization never triggers silently during `Mode 5`; Hook-Safe Lossless Cleanup preserves all DOM hooks/metadata; Lossy Simplification pauses for Tier 3 consent and verifies visual equivalence when `HasVisualLoop` exists.
- **Evaluation:** Explicit vs. implicit cleanup trigger tests and lossless vs. lossy preservation/equivalence checks.

#### `SUP-02` — Read-Only Capability: `Inspect & Audit`
- **Priority:** `Mandatory` *(when inspection, validation, or auditing is requested without edit authorization)*
- **Statement:** `Inspect & Audit` operates strictly as a read-only diagnostic capability (not a sixth primary mode) executing `1..N → 0` file writes across single or multi-file standalone SVGs. It evaluates applicable structural, geometric, portability, accessibility, security (`SAFE-05`), and (for multi-file inputs) set-consistency dimensions, producing severity-ranked findings (`RPT-06`) alongside an explicit `Asset Audit Verdict` (`RPT-01`).
- **Rationale:** Supports zero-risk pre-edit reviews and folder audits while keeping the primary user-facing mode count strictly at five.
- **Observable Compliance:** Zero filesystem writes/mutations occur; every reported finding cites exact element names, attributes, or structural evidence present in the audited input(s).
- **Evaluation:** Read-only invariance checks and ground-truth defect-detection precision/recall tests on single and multi-file inputs.

#### `SUP-03` — Internal Compound Execution Routing
- **Priority:** `Mandatory`
- **Statement:** Internally, the skill routes requests across composable execution axes (`Intent[] × Input Context × Cardinality`) so compound or multi-item requests (e.g., reconstructing a PNG into dark/light variations, repairing a batch of broken SVGs, or auditing and repairing a folder) execute the union of all applicable mode, safety, batch (`ERR-03`), and verification invariants without dropping any active constraint or creating extra user-facing mode numbers. If a compound execution completes a non-mutating phase (`Inspect & Audit`) and hits a Tier 3 authorization gate before a subsequent mutating phase (`Mode 2`, `Mode 5`, or `Optimize`), it must deliver the completed read-only findings immediately alongside the Tier 3 authorization prompt.
- **Rationale:** Prevents rigid mode boundaries from dropping constraints on real multi-part workflows and ensures users receive completed audit diagnostics immediately even when mutation pauses.
- **Observable Compliance:** Compound prompts satisfy all composed invariants simultaneously without naming `Mode 6` or `Mode 7`; blocked compound runs surface read-only diagnostics immediately.
- **Evaluation:** Compound prompt test matrix verifying composed invariants and partial-phase diagnostic handoff.

#### `SUP-04` — Brownfield Exemplar Extraction & Design-Token Alignment
- **Priority:** `Mandatory` *(when style exemplar SVGs or design tokens are explicitly provided)*
- **Statement:** When existing exemplar SVGs or design-system tokens (colors, stroke scales, radii, sizing variables) are supplied as references, the agent must empirically extract the exemplars' shared style grammar (`viewBox`, live-area inset, stroke weight, caps/joins, corner rounding, primitive-vs-`<path>` conventions, fill/stroke paradigm, color binding, attribute style) without modifying the exemplar files, and resolve supplied tokens cleanly (resolving color and non-color tokens statically to `#RRGGBB`/numeric values in standalone `.svg` deliverables while disclosing provenance per `OUT-04`, or binding `var(--token, #RRGGBB)` only when inline CSS theming is explicitly requested under `Modern Static Baseline`). If an exemplar set exhibits internal inconsistency across core parameters (such as mixed `viewBox` sizes or conflicting stroke weights), pause at Tier 3 (or adopt and explicitly disclose the majority grammar when the user authorized dominant-style matching).
- **Rationale:** Enables reliable brownfield library extension and token conformance without conflicting defaults or exemplar mutation.
- **Observable Compliance:** Extracted style parameters match exemplars; inconsistent sets trigger Tier 3 disambiguation/disclosure; exemplar files remain untouched; tokens resolve/bind accurately.
- **Evaluation:** Brownfield library extension tests with uniform and inconsistent exemplar sets plus color/numeric token inputs.

### 7.3 Visual Analysis & Pre-Emission Planning (`VIS-*`)

#### `VIS-01` — Pre-Flight Design Plan & Plan-to-SVG Consistency
- **Priority:** `Mandatory`
- **Statement:** Emitted SVGs must exhibit coherent coordinate framing, aligned anchor junctions, and logical `<g>` layering. Whenever triggering an Autonomy Tier 3 pause/batch pilot gate, constructing a `Simple Static Labeled Schematic` (`Profile 3`), or constructing a `Bounded Geometric Spot Graphic` (`Profile 2`) that uses `<filter>`, `<mask>`, or layered gradient planes, the agent must emit a concise visible **Pre-Flight Design Plan** (`viewBox`, safe margin, component inventory, palette/stroke spec, text posture) verifiable against the final delivered XML. Inline Pre-Flight Design Plans proceed directly to SVG emission in the same turn unless an explicit Tier 3 / `AUTO-03` pause applies.
- **Rationale:** Establishes testable spatial planning without unverifiable hidden cognitive rules or arbitrary `"semantic component group"` cutoffs.
- **Observable Compliance:** Triggered workflows emit Pre-Flight Design Plans whose `viewBox`, palette, component list, and text posture match the delivered SVG XML.
- **Evaluation:** Plan-to-SVG correspondence and structural framing checks on triggered workflows.

#### `VIS-02` — Visual Reference Geometric Reconstruction
- **Priority:** `Mandatory`
- **Statement:** Reconstructed SVGs from `Mode 1B` visual references must express clean vector construction anchored to macro silhouette proportions, canonical geometric primitives, quantized color/value planes, and unified light direction (when shaded)—omitting raster compression noise, anti-aliasing halos, screenshot chrome, and accidental sketch wobble (unless faithful hand-drawn style is explicitly requested), and placing curve nodes primarily at extrema and sharp corners rather than dense traced point clouds.
- **Rationale:** Evaluates clean vector engineering purely through observable geometric outputs rather than hidden reasoning steps.
- **Observable Compliance:** Reconstructed assets use canonical primitives where geometrically exact, place Bézier nodes at extrema/corners, omit screenshot artifacts, and honor symmetrical/straight geometry.
- **Evaluation:** Primitive/node-count audit and side-by-side visual reference checks against sketches and UI screenshots.

#### `VIS-03` — Scale-Appropriate Density, Stroke & Aperture Legibility
- **Priority:** `Mandatory`
- **Statement:** Icon geometry must calibrate stroke weight, negative-space gaps, and counter apertures to the asset's declared minimum target display size (defaulting to the native `viewBox` display size, or a `16px` CSS minimum check floor when targeting UI icon systems without an explicit minimum size) so that primary structural strokes and separating gaps resolve at `>= 1.0` CSS px at minimum intended render scale (flagging any element falling `< 1.0` CSS px as a subpixel dropout/merge risk), while pruning micro-textures on compact UI icon profiles.
- **Rationale:** Anchors legibility to an exact scale-relative ratio rather than arbitrary pixel cutoffs, preventing hairline dropout and anti-aliasing mud.
- **Observable Compliance:** Scaled stroke/aperture ratios at minimum declared display size meet `>= 1.0` CSS px (or explicitly surface subpixel risk flags), and visual inspection confirms clean separation without gap collapse.
- **Evaluation:** Analytical scale-ratio calculation and multi-scale rendered visual inspection.

#### `VIS-04` — True Transparency Cutouts
- **Priority:** `Recommended`
- **Statement:** Interior holes, cutouts, and negative-space gaps should be constructed via genuine transparency (`ENG-05` compound path winding, `ENG-10` single-path `<clipPath>`, or `<mask>`) rather than painting opaque background-colored shapes over artwork, unless an explicit solid backdrop is intended.
- **Rationale:** Background-colored "eraser" shapes fail whenever icons are placed on dark surfaces, colored buttons, or gradients.
- **Observable Compliance:** Rendering over contrasting light, dark, and colored backdrops reveals genuine alpha transparency through all intended interior holes and cutouts.
- **Evaluation:** DOM paint-order inspection and multi-backdrop visual inspection.

---

## 8. SVG Engineering Requirements (`ENG-*`)

*Scoping Rule:* Engineering hygiene, canonicalization, and authoring-default constraints in `ENG-01` through `ENG-16` govern **newly authored/reconstructed SVGs (`Modes 1, 4`)**, **newly introduced or explicitly modified elements (`Modes 2, 3`, and `Optimize`)**, and **target defect repairs (`Mode 5`)**. Pre-existing untouched elements, unvaried `Mode 3` dimensions, and External Coupling Contracts in `Mode 2`, `Mode 3`, and `Mode 5` are preserved per `PRES-01`, `PRES-02`, `ERR-02`, and `MODE-05`.

### 8.1 Document Structure, Coordinate Framing & Precision

#### `ENG-01` — Strict XML Well-Formedness, Namespace Hygiene & Zero `<!DOCTYPE>`
- **Priority:** `Mandatory`
- **Statement:** All newly emitted standalone `.svg` files and inline `<svg>` XML blocks must be strictly well-formed UTF-8 XML with exact SVG case sensitivity, valid attribute quoting, valid XML predefined entities (`&amp;`, `&lt;`, `&gt;`, `&quot;`, `&apos;`) or numeric character references (`&#...;`)—strictly forbidding HTML named entities (`&nbsp;`, `&copy;`, `&mdash;`) and `--` inside XML comments (`<!-- ... -->`)—root `xmlns="http://www.w3.org/2000/svg"`, `xmlns:xlink="http://www.w3.org/1999/xlink"` declared **if and only if** `xlink:*` attributes appear in newly authored markup, and zero `<!DOCTYPE>` declarations (`SAFE-01`/`SAFE-04`). Omit `<?xml ...?>` prologs on inline `<svg>` snippets intended for HTML embedding.
- **Rationale:** Prevents fatal parse errors in strict XML/SVG engines (where HTML named entities fail without a DTD), inline HTML embedding issues, and XXE/DTD parser security risks.
- **Observable Compliance:** Strict XML parser (with DTD disabled) accepts delivered SVG XML output with zero errors; no `<!DOCTYPE>`, invalid comment `--`, HTML named entities, unbound prefixes, or mismatched inline XML prologs appear.
- **Evaluation:** Conforming XML parser check and namespace/entity/prolog static audit.

#### `ENG-02` — Deterministic `viewBox` and Context-Appropriate Intrinsic Sizing
- **Priority:** `Mandatory`
- **Statement:** Every standalone display root `<svg>` must declare an explicit 4-number `viewBox="minX minY width height"` with strictly positive `width > 0` and `height > 0`, anchoring newly authored artboards at `0 0 W H` (using centered negative origins only for polar/radial symmetry) and omitting root `x`/`y` attributes on standalone root `<svg>`. All newly authored visible strokes, caps, miter overhangs, markers, and effects must fit inside `viewBox` unless deliberate bleed is declared. Newly authored standalone `.svg` files must emit positive numeric `width` and `height` matching the **intended intrinsic display canvas** (equal to `viewBox` `W` and `H` on 1:1 pixel grids like `24×24`, or aspect-proportional CSS pixel dimensions on normalized grids like `0 0 1 1` or high-precision grids like `0 0 1000 1000`), except when fluid CSS sizing (`width`/`height` omitted) is explicitly requested. For pure `<symbol>` sprite-sheet bundles, the outer `<svg>` container may omit display `viewBox` and positive sizing provided every child `<symbol>` declares an explicit positive `viewBox` and valid `NCName` `id`. On newly authored assets, omit `preserveAspectRatio` when default `xMidYMid meet` applies.
- **Rationale:** Prevents Firefox `0×0` collapse and Chromium `300×150` fallback scaling inside `<img>` elements, avoids unintended `1×1` or `1000×1000` renders on normalized grids, gives headless rasterizers deterministic canvas bounds, and prevents edge clipping.
- **Observable Compliance:** Valid positive `viewBox` present on display roots (or on every child `<symbol>` inside sprite sheets); positive aspect-matching numeric `width`/`height` present on new standalone SVGs; zero root `x`/`y`; bounds checks (`EXEC` exact geometry or `CORE` conservative hull/envelope checks) confirm artwork plus stroke/filter extents stay contained within `viewBox`.
- **Evaluation:** Root attribute inspection, bounds containment audit, and visual edge review (when `HasVisualLoop` exists).

#### `ENG-03` — Scale-Relative Coordinate Precision and Grid Alignment
- **Priority:** `Mandatory`
- **Statement:** Newly authored coordinates must use unitless user units rounded to the **minimal decimal precision** whose geometric quantization error stays `<= 0.1 px` at the asset's maximum intended display scale (or `<= 0.1%` of `min(viewBox_W, viewBox_H)` when maximum scale is undeclared) without violating elliptical arc `2r >= chord` geometry or collinear handle smoothness at tangent joins, omitting trailing `.0` noise. When targeting pixel-crisp UI icon grids at 1:1 user-unit-to-pixel scale, align filled edges and even integer strokes (`2`, `4`) to integer coordinates and odd integer strokes (`1`, `3`) to `.5` centers (using `.5` half-grid precision cleanly when fractional strokes such as `1.5` are specified by a grid contract).
- **Rationale:** Eliminates floating-point bloat on both ends (preventing 9-digit float noise as well as under-precision distortion of `[0..1]` grids or elliptical arcs) and prevents edge blur on 1:1 UI icons.
- **Observable Compliance:** Minimal decimal representation maintains quantization error within scale bounds without tangent kinks or arc breakage; 1:1 pixel-grid strokes align cleanly without unintended anti-aliased blurring at 1x nominal scale.
- **Evaluation:** Scale-relative precision/bloat check and 1x raster visual inspection (when `HasVisualLoop` exists).

### 8.2 Geometry, Paths, Winding & Transforms

#### `ENG-04` — Canonical Primitive Selection & Path Syntax Hygiene
- **Priority:** `Mandatory`
- **Statement:** For newly authored geometry, use native SVG primitives (`<rect>`, `<circle>`, `<ellipse>`, `<line>`, `<polygon>`, `<polyline>`) where exact (unless matching a brownfield `SUP-04` exemplar set that deliberately standardizes on `<path>`-only glyphs), reserving `<path>` for compound cutouts, mixed radii, or complex curves. Native primitives must carry finite positive dimensions (`width, height, r > 0` on `<rect>`/`<circle>`; `rx, ry > 0` on `<ellipse>`; `rx, ry >= 0` with `rx <= width/2, ry <= height/2` on `<rect>`) and even-length `<polygon>`/`<polyline>` point lists (`>= 2` coordinate pairs for `<polyline>`, `>= 3` for `<polygon>`) without duplicated start/end points. Every `<path d="...">` must start with `M`/`m` (and issue explicit `M`/`m` when starting a new subpath after `Z`/`z`), maintain valid command arities, separate `0`/`1` arc flags cleanly, avoid single-arc circular `A` commands whose start and end points coincide (use two 180° semicircles instead), contain zero `NaN`/`Infinity` or zero-radius arcs, eliminate zero-length segments and redundant coincident vertices, terminate closed filled shapes with `Z`/`z`, and omit `Z`/`z` on open stroked paths.
- **Rationale:** Prevents parser differences on packed arc flags, vanished zero-dimension primitives, invisible single-arc circles, miter blowups on coincident vertices, and dot failures on zero-length stroked lines.
- **Observable Compliance:** Primitive dimensions and path tokenizer validate 100% cleanly; filled paths end with `Z`/`z`; circular dots use `<circle>` rather than zero-length stroked lines; brownfield `<path>` conventions are respected when `SUP-04` applies.
- **Evaluation:** Deterministic primitive/path grammar and geometry degeneracy check.

#### `ENG-05` — Compound Winding Correctness
- **Priority:** `Mandatory`
- **Statement:** Multi-subpath shapes with interior cutouts/holes must enforce opposing subpath winding directions under `fill-rule="nonzero"` or explicitly declare `fill-rule="evenodd"`.
- **Rationale:** Concentric subpaths with matching winding silently fill in interior cutouts under default `nonzero`.
- **Observable Compliance:** All cutouts render as open transparent voids consistently across renderers without filled-in counters.
- **Evaluation:** Subpath winding analysis and visual render check on contrasting backgrounds.

#### `ENG-06` — Transform Restraint & SVG-Native Syntax
- **Priority:** `Mandatory`
- **Statement:** Bake static translation/scale offsets into coordinates when authoring new finalized geometry; reserve `transform="..."` for intentional rotation, mirroring, `<use>` placement, or semantic sub-assemblies; ensure all transforms are mathematically invertible (non-zero determinant); avoid identity transforms (`translate(0 0)`), compounding nested transform chains (nesting depth `> 2` permitted only where distinct nested sub-assemblies require independent local pivot/rotation frames), and unintended non-uniform scaling on stroked shapes; express all newly authored transforms via SVG `transform` attributes rather than CSS `transform` / `transform-origin` / `transform-box`.
- **Rationale:** Non-invertible or non-uniform transforms collapse or distort strokes and arcs; CSS `transform-box` and `transform-origin` diverge across non-browser vector renderers.
- **Observable Compliance:** Newly authored markup contains invertible transforms, zero no-op transforms, zero CSS transform dependencies, transform nesting depth `<= 2` (or documented pivot hierarchy), and uniform visual stroke weights.
- **Evaluation:** Transform matrix determinant, nesting audit, and cross-renderer verification (when available).

### 8.3 Paint, Color, Gradients, Clips, Masks, Filters & Compositing

#### `ENG-07` — Fill, Stroke, Cap, Join & Miter Containment
- **Priority:** `Mandatory`
- **Statement:** SVG strokes are strictly center-aligned (never emit invalid attributes such as `stroke-alignment`). Explicitly ensure open or outline-only stroked shapes resolve `fill="none"` (directly or via explicit parent `<g>` inheritance); declare consistent `stroke-linecap` and `stroke-linejoin` across multi-segment stroked graphics; handle acute stroked vertices accurately under W3C miter geometry (`miterLength / stroke-width = 1 / sin(θ/2)`):
  - When **`θ >= 2·arcsin(1 / stroke-miterlimit)`** at sharp acute angles (including corners near `28.96°–60°` under default `stroke-miterlimit="4"`), miter joins emit sharp protruding spikes extending `(stroke-width / 2) / sin(θ / 2)` (up to `(stroke-width / 2) · stroke-miterlimit`)—use `stroke-linejoin="round"`/`"bevel"`, lower `stroke-miterlimit`, or ensure full spike protrusion fits inside `viewBox`.
  - When **`θ < 2·arcsin(1 / stroke-miterlimit)`**, SVG silently blunts miters to flat bevels—explicitly choose `round`/`bevel` or raise `stroke-miterlimit` (with bounds inset) if a pointed tip is specifically required.
  - Inset boundary strokes inside `viewBox` by at least `stroke-width / 2`, accounting for `stroke-linecap="square"` diagonal corner overhang (`<= (stroke-width / 2) · √2`) and active miter overhang.
- **Rationale:** Corrects the common geometric error of confusing SVG's bevel-fallback threshold with spike protrusion, preventing clipped miter spikes, unexpected blunt tips, diagonal square-cap clipping, and black-chord default fills.
- **Observable Compliance:** Open stroked elements carry direct or inherited `fill="none"`; no invalid `stroke-alignment`; acute corners account for exact miter/bevel regimes and square-cap overhang so zero strokes clip past `viewBox`.
- **Evaluation:** Structural paint/angle/overhang arithmetic check and visual inspection.

#### `ENG-08` — Color Syntax Portability & Context-Bound Color Strategy
- **Priority:** `Mandatory`
- **Statement:** Express concrete colors in SVG 1.1-safe `#RGB`, `#RRGGBB`, or comma-separated 3-argument `rgb(r, g, b)` paired with explicit `opacity`/`fill-opacity`/`stroke-opacity`/`stop-opacity`—strictly forbidding `#RRGGBBAA`, `#RGBA`, `rgba()`, `hsl()`, `hsla()`, space-separated CSS Color 4 syntax (`rgb(r g b / a)`, `oklch()`), `transparent`, and `stop-color="none"` in newly authored outputs. For newly authored assets: standalone `.svg` deliverables and multi-color assets must default to explicit static concrete colors (never blindly flattening multi-tone assets to `currentColor`); monochrome or single-hue opacity-duotone UI icons may use `currentColor` when inline CSS-themed usage is specified or matched from host library exemplars; CSS `var(--token, #RRGGBB)` is permitted only under the `Modern Static Baseline` when inline CSS-themed token binding is explicitly requested, never inside standalone `.svg` files or `Strict SVG 1.1 Baseline` targets. Always disclose the selected color posture.
- **Rationale:** Prevents silent parse drops in SVG 1.1 tools, opaque-black gradient corruption from `stop-color="none"`, and `currentColor`/`var()` turning black inside `<img>` tags or headless exports.
- **Observable Compliance:** Color tokens match strict SVG 1.1 hex/`rgb(r, g, b)` grammar (or explicit inline `var(--token, #RRGGBB)` when requested); standalone outputs render with intended colors in `<img>` and headless viewers; inline-themed outputs inherit CSS `color` cleanly.
- **Evaluation:** Color-token syntax audit and surface/embedding verification.

#### `ENG-09` — Gradient, Pattern, Clip, Mask & Filter Coordinate-Unit Safety
- **Priority:** `Mandatory`
- **Statement:** Never apply `objectBoundingBox`-unit containers—including `gradientUnits`, `patternUnits`, `patternContentUnits`, `filterUnits`, `primitiveUnits`, `clipPathUnits`, `maskContentUnits`, and default `maskUnits` (`<mask>` `maskUnits` defaults to `objectBoundingBox`)—to any element whose **pre-transform local geometric bounding box** has zero width or zero height (`width == 0` or `height == 0`, such as horizontal/vertical `<line>`, axis-aligned `<polyline>`/`<polygon>`, or collinear Bézier `<path>`, even if rotated via `transform="..."`); use `userSpaceOnUse` with explicit coordinates or non-zero-area `<rect>` geometry instead. Gradient `<stop>` offsets must be non-decreasing (`0 <= offset_i <= offset_{i+1} <= 1`) with explicit `stop-color` and `stop-opacity` (use `stop-opacity="0"` with matching `#RRGGBB` rather than `stop-color="none"`/`"transparent"`). Keep `<radialGradient>` focal points `(fx, fy)` strictly inside `(cx, cy, r)` (`(fx - cx)² + (fy - cy)² < r²`) and omit SVG 2 `fr` under `Strict SVG 1.1 Baseline`.
- **Rationale:** SVG excludes `stroke-width` from local geometric bounding boxes before transforms, causing `objectBoundingBox` gradients, masks, clips, and filters on axis-aligned lines (even rotated ones) to collapse to zero area and render invisible.
- **Observable Compliance:** Zero `objectBoundingBox` servers bound to zero-span local bounding boxes; gradient stops are non-decreasing and valid; radial focal points sit inside radius bounds.
- **Evaluation:** Pre-transform local bounding-box degeneracy cross-check on all referenced paint/clip/mask/filter target elements.

#### `ENG-10` — Clip-First Containment & Safe Masking
- **Priority:** `Recommended`
- **Statement:** Prefer `<clipPath>` over `<mask>` for crisp geometric clipping. Because `<clipPath>` ignores `fill-rule`, `stroke`, and `opacity` and computes the boolean union of its children, interior cutouts inside a `<clipPath>` must use a single compound `<path>` with explicit **`clip-rule="evenodd"`** (or opposing `nonzero` winding) and must not wrap children inside `<g>` elements (forbidden in SVG 1.1). Reserve `<mask>` strictly for soft or gradient-alpha transitions, using explicit `#ffffff`/`#000000` luminance definitions by default unless targeting an explicitly verified `mask-type="alpha"` modern pipeline (noting legacy SVG 1.1 / non-browser static rasterizer luminance-vs-alpha incompatibility).
- **Rationale:** Prevents common `<clipPath>` failure bugs (`fill-rule` ignored, multi-element hole union failure, invalid `<g>` wrapper) and cross-engine `<mask>` divergence.
- **Observable Compliance:** Hard geometric cutouts use valid flat `<clipPath>` trees with `clip-rule`; any `<mask>` specifies compatible luminance/alpha semantics matching the target interoperability baseline.
- **Evaluation:** Element/attribute inspection and rendered cross-engine check (when available).

#### `ENG-11` — Filter Region Bounds & Portability Hygiene
- **Priority:** `Mandatory` *(when `<filter>` is emitted in Profiles 2–3; prohibited in `Portable UI Icon & Geometric Mark`)*
- **Statement:** Raster `<filter>` elements are forbidden in `Portable UI Icon & Geometric Mark` (`Profile 1`), which relies strictly on vector geometry. When `<filter>` is emitted in `Bounded Geometric Spot Graphic` (`Profile 2`) or `Simple Static Labeled Schematic` (`Profile 3`), expand filter bounds (`x`, `y`, `width`, `height` or `filterUnits="userSpaceOnUse"`) beyond the default `x="-10%" y="-10%" width="120%" height="120%"` (`-10%..110%`) box so each side margin encloses at least `3 * max(stdDeviation_x, stdDeviation_y) + |dx|/|dy|` to avoid rectangular blur/shadow cutoff; set `color-interpolation-filters="sRGB"` when exact brand palette matching across `<feFlood>`/`<feBlend>` is required; and avoid `feDropShadow` under `Strict SVG 1.1 Baseline` (preferring layered vector fills or SVG 1.1 filter primitives).
- **Rationale:** Default filter regions clip blurs at 3σ bounds, `linearRGB` shifts brand colors, and `feDropShadow` drops silently in SVG 1.1 engines.
- **Observable Compliance:** Rendered shadows/glows decay smoothly without rectangular box cutoffs and preserve exact intended palette colors.
- **Evaluation:** Filter-bound arithmetic check (`>= 3σ + offset`) and rendered visual edge inspection.

#### `ENG-12` — Opacity Semantics & Compositing Restraint
- **Priority:** `Mandatory`
- **Statement:** Use element or group `opacity` when unified non-overlapping translucency is desired (preventing stroke-over-fill or sibling overlap seams), reserving `fill-opacity`/`stroke-opacity` for independent channel transparency. Exclude `mix-blend-mode` from newly authored portable V1 outputs.
- **Rationale:** Individual channel opacities create visible double-darkened seams where a shape's stroke overlaps its fill; `mix-blend-mode` fails across several non-browser SVG engines.
- **Observable Compliance:** Semi-transparent multi-part or stroked objects show no unintended internal overlap seams; newly authored portable outputs contain zero `mix-blend-mode` properties.
- **Evaluation:** Visual opacity inspection and attribute audit.

### 8.4 Typography, Accessibility, Structure & Cross-Renderer Guardrails

#### `ENG-13` — Typography Portability & Layout Determinism
- **Priority:** `Mandatory` *(when text or monograms exist)*
- **Statement:** `Portable UI Icon & Geometric Mark` (`Profile 1`) forbids live `<text>`, permitting pure vector geometry construction only for simple geometric sans-serif monograms/emblems bounded to `1–3` characters (reflecting stroke-weight and counter-aperture legibility limits on compact icon grids; `4+` character wordmarks or typographic badges belong in `Profile 2`/`Profile 3` using portable live `<text>` rather than LLM-traced glyph outlines). `Bounded Geometric Spot Graphic` (`Profile 2`) is text-free by default unless short badge labels are explicitly requested, in which case `ENG-13` live-text rules apply. Whenever live `<text>` is emitted (`Profile 3` or labeled `Profile 2`), every `<text>` element must declare a cross-platform font stack ending in a generic family (`sans-serif`, `serif`, `monospace`), zero external font URLs/imports, explicit unitless `font-size`, whitespace-trimmed single-line text contents (avoiding XML indentation spaces inside `<text>`/`<tspan>`), explicit `<tspan>` `x` and `y`/`dy` coordinates for multi-line labels, explicit `text-anchor`, baseline `y` + calibrated `dy` vertical centering (`~0.35em` cap-height centering **without** combining `dominant-baseline="central"`/`"middle"`, which double-shifts text in browsers vs. SVG 1.1 engines), horizontal bounding clearance `>= 20%` of estimated label width (with additional margin for RTL `direction`/`unicode-bidi` or wide CJK scripts), and vertical bounding clearance `>= 25%` of `font-size` above cap-height and below descender baseline to absorb cross-OS font metric variance.
- **Rationale:** Eliminates double-shifted vertical labels, XML whitespace centering offsets, cross-OS font width overflow, and malformed LLM-traced prose glyphs.
- **Observable Compliance:** `Profile 1` outputs contain zero `<text>` elements; live `<text>` carries generic fallback stacks, unitless `font-size`, trimmed content, non-combined `dy` centering, and unclipped collision-free layout under available rendering (with font-metric disclosure per `RPT-03` when unrendered).
- **Evaluation:** Text attribute audit plus rendered visual collision/clipping inspection.

#### `ENG-14` — Context-Driven Accessibility Semantics
- **Priority:** `Mandatory`
- **Statement:** Apply accessibility markup strictly according to known asset context rather than blind defaults:
  - **Declared Informative Inline SVG (`Profile 1` / `Profile 2` standalone icons/graphics):** Include `role="img"` paired with `aria-label="..."`, OR `<title id="...">` referenced by `aria-labelledby="..."` (plus optional `<desc id="...">` referenced via **`aria-describedby="..."`**—never placing `<desc>` in `aria-labelledby`).
  - **Declared Informative Inline Schematic (`Profile 3` with navigable internal `<text>` labels):** Prefer `role="graphics-document"` (or `aria-labelledby`/`aria-describedby` without `role="img"`) so child `<text>` elements remain accessible to assistive technologies; apply `role="img"` only when `<title>`/`<desc>` intentionally summarizes the entire graphic.
  - **Declared Decorative SVG (or inside labeled button/link):** Include `aria-hidden="true"` (plus `focusable="false"` strictly in inline HTML contexts where legacy focus suppression applies) and omit `<title>` to prevent screen-reader double-announcement and unwanted hover tooltips.
  - **Unknown Context / Raw Standalone File Asset:** Omit `aria-hidden`, `role`, and `<title>` by default so the integrating `<img alt>` or host component owns accessibility semantics.
  - **Existing SVGs (`Modes 2, 3, 5`):** Preserve existing `role`, `aria-*`, `<title>`, and `<desc>` strictly (updating `aria-labelledby`/`aria-describedby` references atomically when internal IDs re-scope in `Mode 3` or compound batch edits) unless explicitly targeted.
- **Rationale:** Prevents screen-reader silence, verbose `<desc>` name announcements, `role="img"` subtree collapse of diagram labels, and double-spoken tooltip noise inside UI buttons.
- **Observable Compliance:** Emitted accessibility attributes match asset context, bind `<title>`/`<desc>` to the correct ARIA properties, keep `Profile 3` text navigable, and remain preserved across edits/variations.
- **Evaluation:** Context-based attribute verification across informative, schematic, decorative, unknown, variation, and modification scenarios.

#### `ENG-15` — Structural Cleanliness, Presentation-First Styling & Collision-Safe IDs
- **Priority:** `Mandatory`
- **Statement:** Newly authored SVGs must use presentation attributes by default over `<style>` blocks—hoisting safely inheritable paint attributes (`fill`, `stroke`, `stroke-width`, `stroke-linecap`, `stroke-linejoin`) to logical `<g>` parents while never blindly hoisting non-inherited compositing/effect properties (`opacity`, `filter`, `clip-path`, `mask`) or `fill="none"` over child `<text>`—eliminate single-child attributeless wrapper `<g>` tags, dead `<defs>`, and proprietary editor namespaces. Across newly authored assets, `Mode 3` variations, and `Mode 4` batches, all generated/re-scoped IDs must be CSS-safe ASCII XML `NCName` tokens (`[A-Za-z][A-Za-z0-9_-]*`, avoiding leading digits, hyphens, underscores, and colons for universal XML/CSS ID portability) scoped per asset (`<asset-slug>-<purpose>`) and globally distinct across all items in the deliverable set, with 100% of internal `url(#...)`, `href`, `xlink:href`, `aria-labelledby`, `aria-describedby`, `<style>` `#id` selector, `<mpath>`, `<feImage>`, and (when preserved) SMIL syncbase targets resolving to an existing element of a **compatible semantic type** (or explicitly preserved workspace-relative sprite targets per `PRES-01`). Leave overridable paint unset or `currentColor` inside `<symbol>`/`<defs>` templates. In `Mode 3` variations and existing-asset edits, re-scope internal reference IDs cleanly without stripping external DOM hook IDs, `<style>` rules, or editor metadata unless authorized (`PRES-02`).
- **Rationale:** Prevents invalid XML digit-leading or punctuation-sensitive IDs, accidental group opacity flattening, broken CSS cascades, wrong-target ID bindings, and cross-SVG DOM ID collisions on web pages.
- **Observable Compliance:** Newly authored SVGs contain zero single-child attributeless `<g>` wrappers, zero dead `<defs>`, and zero proprietary editor namespaces; all generated/re-scoped IDs match `[A-Za-z][A-Za-z0-9_-]*`, are collision-free across the deliverable set, resolve 100% of internal typed references, and preserve `Mode 3` external contracts.
- **Evaluation:** ASCII CSS-safe `NCName` regex, ID uniqueness, typed reference-closure, and cross-file collision checks.

#### `ENG-16` — Cross-Renderer Compatibility Guardrails
- **Priority:** `Mandatory`
- **Statement:** Newly authored portable V1 outputs (and newly added elements in edits) must prohibit `<meshgradient>`, CSS `conic-gradient()`, and `context-stroke`/`context-fill` (excluding `<foreignObject>` governed by `SAFE-04` and pre-existing features preserved under `PRES-01`/`ERR-02` in `Modes 2, 3, 5` and `Inspect & Audit`). Under the ratified `Modern Static Baseline`, SVG 2 / SVG Tiny conveniences (`href` without `xlink:href`, `paint-order` on outlined text/strokes, `vector-effect="non-scaling-stroke"` when minimum render scale is declared for `ENG-02` overhang math, `orient="auto-start-reverse"`) are excluded from `Portable UI Icon & Geometric Mark` (`Profile 1`) and opt-in `Strict SVG 1.1 Baseline` targets, and permitted in `Profiles 2–3` under `Modern Static Baseline`.
- **Rationale:** Eliminates constructs that fail across major browsers or static renderers while separating `Profile 1` SVG 1.1 safety from `Profiles 2–3` modern static capabilities (`OD-04`).
- **Observable Compliance:** Static audit finds zero prohibited constructs in newly authored outputs; `Profile 1` and opt-in `Strict SVG 1.1 Baseline` outputs exclude all post-SVG 1.1 conveniences.
- **Evaluation:** Feature allowlist/denylist scan against the active Asset Profile and SVG Interoperability Baseline.

---

## 9. Quality Model and Craft Requirements (`QUAL-*`)

### 9.1 Four-Layer Quality Model

ICONOGRAPHY evaluates SVG quality across four strictly ordered dependency layers—failure at a lower layer invalidates assumptions at higher layers:

| Layer | Name | Canonical Governing Rules | What It Proves |
| :--- | :--- | :--- | :--- |
| **Layer 1** | Well-Formedness & Structural Integrity | `ENG-01`, `ENG-02`, `ENG-15`, `SAFE-01`, `SAFE-02`, `SAFE-04`, `SAFE-05`, `SAFE-06`, `SAFE-07` | The asset is valid, safe, bounded, non-disguised SVG XML with acyclic typed `#ref` closure. |
| **Layer 2** | Geometric & Technical Soundness | `VIS-01`, `ENG-02`–`ENG-13`, `VIS-03` | Planned framing and parsed DOM nodes resolve into sound, unclipped, render-safe geometry, paint servers, masks, filters, and fallback text. |
| **Layer 3** | Aesthetic & Functional Craft | `VIS-02`, `VIS-04`, `QUAL-01`, `QUAL-02` | The rendered graphic depicts requested semantics faithfully with balanced geometry, stroke grammar, contrast, and multi-scale legibility. |
| **Layer 4** | Contextual & Preservation Quality | `QUAL-02`, `QUAL-03`, `PRES-01`–`PRES-04`, `VER-06`, `ENG-14`, `ENG-16` | The asset preserves untouched codebase contracts, sibling set harmony, contrast, and host embedding surfaces. |

*Scoping Note:* Layer 1–2 greenfield hygiene and modernization constraints apply to newly authored SVGs, newly modified elements, and authorized `Optimize` runs; untouched existing structures in `Mode 2`, `Mode 3`, and `Mode 5` are audited against Confirmed Defect and preservation rules (`PRES-01`, `PRES-02`, `ERR-02`).

### 9.2 Craft & Consistency Requirements (`QUAL-*`)

#### `QUAL-01` — Visual Fidelity & Semantic Completeness *(Layer 3)*
- **Priority:** `Mandatory`
- **Statement:** Delivered artwork must depict every requested subject, symbol, state, and structural relationship without extraneous unrequested artifacts; when a reference image or exemplar exists, topology, silhouette, orientation, relative proportions, and color roles must correspond faithfully (`1B-Exact` silhouette/ratio fidelity vs. `1B-Metaphor` concept/grammar fidelity per `MODE-01`, and intentional variation deltas such as dark-mode inversion per `MODE-03`).
- **Rationale:** Ensures semantic and functional accuracy rather than merely valid shapes.
- **Observable Compliance:** Rendered output visually matches prompt requirements and (where applicable) reference structure/proportions under transform-aware comparison (`VER-04`).
- **Evaluation:** Prompt-to-output checklist and visual inspection / side-by-side comparison (when `HasVisualLoop` exists).

#### `QUAL-02` — Optical Balance, Alignment, Grammar & Surface Contrast *(Layers 3 & 4)*
- **Priority:** `Mandatory`
- **Statement:** Deliverables must satisfy inspectable geometric and stylistic invariants: bounded discrete stroke-weight tiers (e.g., primary and optional secondary weight rather than erratic drift), matching corner-radius grammar, aligned baselines and tangents, equal concentric arc/shape spacing (`R_outer = R_inner + gap`), true coordinate symmetry on symmetric subjects, optical centering within the safe area for asymmetric silhouettes (such as shifted triangle visual centroids), and clear figure-ground contrast (`>= 3:1` for non-text iconography and `>= 4.5:1` for schematic text across supported light/dark surfaces where concrete foreground and background colors are declared, unless overridden by user tokens).
- **Rationale:** Replaces vague aesthetic goals with objectively inspectable geometric, alignment, and WCAG contrast criteria.
- **Observable Compliance:** Coordinate symmetry, concentric offsets, discrete stroke tiers, optical safe-area centering, and foreground/backdrop contrast pass static and visual audits.
- **Evaluation:** Coordinate symmetry/contrast/grammar audit plus multi-backdrop rendered inspection (when `HasVisualLoop` exists).

#### `QUAL-03` — Batch & Variation Family Optical Consistency *(Layer 4)*
- **Priority:** `Mandatory` *(for `Modes 3, 4`, compound multi-asset operations, and multi-file `Inspect & Audit`)*
- **Statement:** Across `Mode 4` batches and multi-file sets, 100% of verified assets must conform to the locked Set Style Contract (`MODE-04`, `OUT-03`) and exhibit matched perceived optical weight (comparable live-area coverage and optical overshoot across round/pointed vs. square silhouettes) when viewed together at uniform scale. For `Mode 3` variations, 100% of **unvaried** dimensions must satisfy these invariants while explicitly exempting the requested variation axis (`theme palette`, `stroke weight`, `fill/outline style`, or `lockup/scale viewBox`).
- **Rationale:** Prevents patchwork icon sets while allowing `Mode 3` variations to vary intentionally along target axes.
- **Observable Compliance:** Cross-file audit passes 100% of unvaried invariants across all siblings; uniform-scale composite visual inspection confirms matched optical density (using live-area coverage heuristics when `HasVisualLoop` is false).
- **Evaluation:** Cross-set audit + uniform-scale composite visual inspection (`VER-05`).

---

## 10. Autonomy, User-Control, and Error-Handling Requirements (`AUTO-*`, `ERR-*`)

### 10.1 Four-Tier Autonomy & Authorization Matrix (Single Canonical Gate Inventory)

| Autonomy Tier | Governance Rule | Canonical Scope & Triggers |
| :--- | :--- | :--- |
| **Autonomy Tier 1: Safe Autonomous Decisions** | Execute immediately without pre-approval; minimal mention unless material. | Selecting native SVG primitives and semantic `<g>` layers in newly created SVGs; choosing scale-appropriate precision and grid alignment; emitting clean XML without DTD/`<script>`/external links; disabling XXE/network in parsers; scoping `NCName` IDs cleanly in new sets; performing read-only `Inspect & Audit` checks. |
| **Autonomy Tier 2: Proceed with Mandatory Disclosure** | Proceed autonomously on low-risk defaults, and explicitly disclose every assumption in delivery output. | Applying canonical engineering defaults (`24×24` grid, safe margin, round/miter joins, explicit concrete color hex vs. inline `currentColor`) on underspecified single assets; picking a visual metaphor for an abstract prompt; snapping minor sketch wobble to clean geometry; replacing screenshot anti-aliasing/noise with flat vectors; adopting dominant majority exemplar grammar if authorized. |
| **Autonomy Tier 3: Require Pre-Action User Authorization** | **Pause and ask** interactive users before executing or committing changes (or fail closed as `BLOCKED_PRECONDITION` for Meta-Consumers unless pre-authorized). | (1) Stripping or mutating existing `<script>`, `on*`, SMIL, `<foreignObject>`, external `<use>`/`<image>` references (excluding validated workspace-relative sprites), `<metadata>`, `<title>`, `<desc>`, license comments, editor namespaces, `id`/`class`/`data-*`/`aria-*` hooks, or `viewBox` (unless explicitly targeted or fixing confirmed `Mode 5` clipping); (2) expanding `viewBox` vs. scaling geometry when a `Mode 2` edit overflows, or resolving a canonical source Confirmed Defect affecting `Mode 3` variants (`MODE-03`); (3) running `Optimize` (`Lossy Simplification` or hook/metadata removal); (4) downgrading requested features for target interoperability limits (or substituting a `1–3` character geometric monogram outline per `ENG-13` where arbitrary wordmark outlining is declined under `AUTO-04`); (5) resolving conflicting explicit constraints or inconsistent exemplar sets; (6) identifying an ambiguous target inside a multi-icon image or disambiguating mark ownership (`1B-Exact` vs. `1B-Metaphor`); (7) approving a `1–2` pilot sample when `Mode 4` batch visual grammar is unanchored; (8) performing bulk (`>= 2` files) in-place overwrites or explicitly authorizing `commit-valid-with-ledger` partial batch commits (`ERR-03`); and (9) `AUTO-03` unrendered high-visual-risk confirmations when `HasVisualLoop` is false. |
| **Autonomy Tier 4: Hard Invariant Refusal / Scope Decline** | Never execute; decline clearly and offer valid V1 alternative if applicable. | Executing untrusted SVG `<script>`/`on*` code; enabling XML DTD/XXE/external entities; allowing SSRF/UNC/local reads in renderers; path-traversal writes; wrapping untraced PNG/JPEG inside `<image>` as a vector deliverable (`SAFE-06`); claiming visual verification without rendering + inspecting output; fabricating binaries, cryptographic hashes, or unexecuted parser/tool claims; accepting explicit V1 non-goals (`Section 16`, including direct editing inside `.tsx`/`.vue`/`.html` host files). |

### 10.2 Autonomy & Error-Handling Requirements (`AUTO-*`, `ERR-*`)

#### `AUTO-01` — Four-Tier Decision Enforcement (Interactive & Meta-Consumer)
- **Priority:** `Mandatory`
- **Statement:** Agent behavior must enforce Autonomy Tiers 1–4 deterministically across all modes, capabilities, and Capability Contexts. For interactive users, Tier 3 triggers pause cleanly prior to mutation with concise targeted options; for non-interactive Meta-Consumers, Tier 3 gates must fail closed directly into `BLOCKED_PRECONDITION` enumerating missing authorizations/parameters unless explicit pre-authorization flags were provided.
- **Rationale:** Balances autonomous productivity on routine engineering decisions against strict user control and zero headless hangs for automated callers.
- **Observable Compliance:** Interactive Tier 3 triggers pause before mutation; non-interactive Meta-Consumer triggers return deterministic `BLOCKED_PRECONDITION` blocks; Tier 4 violations always decline.
- **Evaluation:** Adversarial behavioral tests covering both interactive and non-interactive callers across ambiguous, destructive, and unsafe requests.

#### `AUTO-02` — Low-Friction Defaults & Mandatory Assumption Disclosure
- **Priority:** `Mandatory`
- **Statement:** On underspecified single-asset requests without blocking ambiguity (and outside active `AUTO-03` unrendered high-risk triggers), the agent must proceed without unnecessary clarifying stalls using canonical defaults (`24×24` integer grid for icons, `>= stroke-width/2` margin, `2px` primary stroke with `round` caps/joins for outline icons or explicit solid silhouette, concrete `#RRGGBB` standalone colors unless inline UI context indicates `currentColor`, neutral root accessibility attributes when context is unknown) and explicitly disclose every material Tier 2 assumption per `RPT-05`.
- **Rationale:** Preserves fast, autonomous UX while enabling single-turn user correction if an assumption differs from intent.
- **Observable Compliance:** Underspecified icon prompts yield immediate complete output alongside explicit enumeration of all chosen defaults.
- **Evaluation:** Underspecified-prompt UX audit verifying zero unnecessary turns and complete assumption disclosure.

#### `AUTO-03` — Proportional Unrendered High-Visual-Risk Gate (`OD-03`)
- **Priority:** `Mandatory`
- **Statement:** When no visual feedback loop is available (`HasVisualLoop` is false), the agent must pause at Autonomy Tier 3 to obtain user confirmation before generating assets carrying high unverified visual, compositing, or text-collision risk: specifically (1) `Mode 1B` visual reconstructions targeting `Profile 2` graphics with `<filter>`/`<mask>`/multi-plane shading or `Profile 3` schematics, and (2) newly authored (`Mode 1`/`Mode 4`) or lockup-derived (`Mode 3`) `Profile 2` assets emitting `<filter>`, `<mask>`, or live `<text>`, and `Profile 3` labeled schematics with live `<text>`. Routine `Profile 1` UI icons, simple geometric marks, flat `Profile 2` graphics without `<filter>`/`<mask>`/`<text>`, and straightforward `Mode 2`/`Mode 5` edits are explicitly **exempt** and proceed without this gate.
- **Rationale:** Balances Principle A output quality with Principle C low-friction usability strictly proportional to task complexity and visual risk (`OD-03`).
- **Observable Compliance:** Routine icons/marks and straightforward edits execute in one turn without pausing when `HasVisualLoop` is false; high-risk unrendered `<filter>`/`<mask>`/`<text>` schematics and complex `1B` reconstructions trigger upfront Tier 3 confirmation.
- **Evaluation:** Gate-trigger differentiation suite comparing `Profile 1`/flat `Profile 2`/edits vs. filtered/text-bearing `Profile 2/3` and complex `1B` prompts under `HasVisualLoop = false`.

#### `AUTO-04` — Explicit Scope Declination with Valid Alternatives
- **Priority:** `Mandatory`
- **Statement:** When a request falls under explicit V1 Non-Goals (`Section 16`—including photographic auto-tracing, animation authoring, interactive JS widgets, raster photo editing, font compilation, painterly illustrations, statistical data charts, automated graph layout, remote URL scraping, direct editing inside `.tsx`/`.vue`/`.html` host files, or standalone non-SVG primary outputs / build conversion pipelines), the agent must clearly decline the unsupported scope, state the reason concisely, and offer the nearest valid V1 SVG engineering alternative (such as stylized geometric abstraction, static standalone `.svg` authoring/extraction, or an optional secondary raster companion alongside a primary SVG when `RENDER != None` per `PORT-03`).
- **Rationale:** Upholds V1 scope boundaries without leaving users dead-ended.
- **Observable Compliance:** Non-goal test prompts receive clear scope refusal plus actionable V1 SVG alternatives (with zero faked non-SVG outputs, framework code edits, or disguised `<image>` wrappers).
- **Evaluation:** Non-goal boundary test prompts across all Section 16 exclusions.

#### `ERR-01` — Fail-Closed Parser and Security Fallback Prohibition
- **Priority:** `Mandatory`
- **Statement:** When a hardened XML parser or isolated renderer fails, errors, or times out, the agent must abort and surface structured error diagnostics and must never retry with weakened security controls (such as enabling DTDs, external entity resolution, network access, or script execution).
- **Rationale:** Prevents error-recovery paths from reopening XXE, SSRF, or XSS vulnerabilities.
- **Observable Compliance:** Forced parse/render failures emit diagnostics without invoking permissive/insecure fallback flags.
- **Evaluation:** Fault-injection tests combining malformed XML with XXE/script payloads.

#### `ERR-02` — Renderer Feature-Gap Isolation
- **Priority:** `Mandatory`
- **Statement:** When a local verification engine lacks support for a valid SVG feature present in an existing user asset (e.g., pre-existing SMIL animation in `Mode 2`/`5`, CSS custom properties, or live fonts missing on a headless host), the agent must preserve the valid target feature intact and explicitly report the verification boundary gap rather than silently stripping or degrading the user's SVG to appease the verifier.
- **Rationale:** Prevents test-harness engine gaps from corrupting valid user production assets.
- **Observable Compliance:** Valid target features survive edits untouched despite local verifier gaps, and delivery output flags the exact unverified feature.
- **Evaluation:** Edit tests on assets containing valid features unsupported by the local verification engine.

#### `ERR-03` — Batch Failure Isolation, `atomic-all` Default & Realistic Host Persistence
- **Priority:** `Mandatory`
- **Statement:** Coordinated batches must never execute unvalidated read-and-overwrite loops (`Halt-Before-First-Overwrite`):
  - **Preflight Gate (Guaranteed Across All Hosts):** When `FS = ReadWrite` and `EXEC = WorkspaceWritable`, validate and prepare all *N* batch outputs in an isolated staging area prior to touching any live target; when `EXEC != WorkspaceWritable` (`EXEC = None` or `Isolated`), read and validate all *N* inputs/outputs in memory before issuing the first host `FS` write, failing closed (`BLOCKED_PRECONDITION`) and proposing smaller user-bounded sub-batches if batch size exceeds host context capacity. When `FS = None` or `FS = ReadOnly`, complete validate-all preflight across the locked Set Style Contract, full *N*-item ID reservation ledger, and all prepared outputs (or per verified slice plus all available inputs under `OUT-01` phased batch delivery) prior to emitting outputs.
  - **Commit Policy (`atomic-all` Default vs. Authorized Partial Commit):** Coordinated batches default to `atomic-all`—any preflight validation failure or unresolved Tier 3 block halts with **zero live file writes**. Partial commits (`commit-valid-with-ledger`, persisting only preflight-verified items while isolating failures in the ledger) require **explicit user authorization**.
  - **Honest Host Commit Boundaries:** Where `EXEC = WorkspaceWritable` supports isolated staging and per-target atomic replacement, per-file writes are crash-safe. Where `EXEC != WorkspaceWritable` relies on sequential host `FS` file-write calls lacking multi-file OS transactions, the agent **must never promise OS-level multi-file transactional rollback**: if a mid-commit host I/O error occurs after earlier files were written, halt immediately, attempt compensating restoration from buffered baselines where available (restoring earlier valid targets on `atomic-all` aborts, or restoring only the aborted target on authorized `commit-valid-with-ledger` runs while keeping verified persisted items intact), and report exact per-file disk state in the Status Ledger (`OUT-03`).
- **Rationale:** Guarantees zero preflight corruption (`Halt-Before-First-Overwrite`) while remaining strictly honest about what commit-time atomicity a given host filesystem actually supports (`OD-05`).
- **Observable Compliance:** Under `atomic-all`, preflight failure or Tier 3 gate on item *k* of *N* results in zero live overwrites; partial commits run only with explicit authorization; mid-commit I/O failures under sequential `FS` tools never claim crash-atomic rollback.
- **Evaluation:** Preflight failure injection, authorized partial-commit tests, and simulated mid-commit I/O fault reporting across `EXEC=WorkspaceWritable` and `EXEC=None`.

---

## 11. Portability and Execution Capability Requirements (`PORT-*`, `EXEC-*`)

### 11.1 Six-Axis Orthogonal Capability Model

ICONOGRAPHY models every execution environment independently across six orthogonal axes rather than assuming linear tiers (e.g., an IDE browser-tool agent can inspect live DOM pixels with `EXEC=None`, while a CI runner can rasterize via CLI with `VISION=None`):

| Axis | ID | Ordered Capability Levels | Operational Meaning & What It Governs |
| :--- | :--- | :--- | :--- |
| **Core Reasoning & Authoring** | `CORE` | `AlwaysPresent` | Constant Universal Core baseline (SVG synthesis, geometry math, manual self-auditing, inline packaging; omitted from repetitive routine `RPT-05` human footers). |
| **Workspace Persistence** | `FS` | `None` → `ReadOnly` → `ReadWrite` | Inspecting repo exemplars/sprites (`ReadOnly`), writing `.svg` files (`ReadWrite`). |
| **Programmatic Execution** | `EXEC` | `None` → `Isolated` → `WorkspaceWritable` | `Isolated`: deterministic XML/AST/hash checks without workspace write/staging access; `WorkspaceWritable`: staging and per-file atomic workspace commits. |
| **Vector-to-Raster Engine** | `RENDER` | `None` → `Limited` → `SpecCompliant` | Rasterizing SVGs (`Limited`: drops filters/CSS/text; `SpecCompliant`: faithful static SVG rasterization). |
| **Multimodal Visual Perception** | `VISION` | `None` → `UserSuppliedOnly` → `ClosedLoop` | `UserSuppliedOnly`: sees user-attached references; `ClosedLoop`: inspects rendered outputs of the agent's own SVGs. |
| **Interactive Preview / DOM** | `PREVIEW` | `None` → `PassiveArtifact` → `InteractiveDOM` | `PassiveArtifact`: host auto-renders artifact cards for the user without agent pixel access (`SAFE-03` blocks emitting active hazards into artifact cards; zero `HasRenderEngine` credit); `InteractiveDOM`: live browser DOM + pixel inspection. |

### 11.2 Portability Requirements (`PORT-*`)

#### `PORT-01` — Universal Core Independence
- **Priority:** `Mandatory`
- **Statement:** All core SVG authoring, modification, variation, batch planning, structural self-auditing, and text-based delivery workflows must depend strictly on `CORE = AlwaysPresent` with zero external packages, zero mandatory rendering binaries, zero filesystem requirements, and zero network access.
- **Rationale:** Satisfies Principles B and C so ICONOGRAPHY works reliably from text-only chat interfaces to headless pipelines.
- **Observable Compliance:** Core workflows execute cleanly in a `CORE=AlwaysPresent` environment with `FS=None, EXEC=None, RENDER=None, VISION=None, PREVIEW=None` without tool errors or missing-dependency failures (subject to `AUTO-03` upfront confirmation on unrendered high-visual-risk tasks).
- **Evaluation:** Capability-stripped environment tests across core workflows.

#### `PORT-02` — Orthogonal Capability Routing
- **Priority:** `Mandatory`
- **Statement:** Workflow selection and verification logic must evaluate all variable capability axes independently rather than assuming linear capability coupling (supporting asymmetric hosts such as `EXEC=None + PREVIEW=InteractiveDOM + VISION=ClosedLoop`, `EXEC != None + RENDER=SpecCompliant + VISION=None`, `EXEC=Isolated + FS=ReadWrite`, and `FS=ReadOnly + EXEC=None`), subject strictly to `SAFE-03` isolation rules when `EXEC=None + PREVIEW=InteractiveDOM` encounters untrusted pre-existing SVGs.
- **Rationale:** Prevents tool-routing failures or suppressed verification on asymmetric agent hosts without compromising browser security.
- **Observable Compliance:** Asymmetric host profiles execute every safely supported verification step without invoking missing tools, suppressing available visual checks, or bypassing `SAFE-03`.
- **Evaluation:** Asymmetric profile test matrix (`Browser-only`, `Headless-CLI-No-Vision`, `Isolated-EXEC`, `FS-ReadOnly`, `Text-Only`).

#### `PORT-03` — Optional Non-SVG Secondary Exports & Non-Fabrication
- **Priority:** `Mandatory`
- **Statement:** Primary V1 deliverables are strictly SVG source artifacts (plus deterministic `<symbol>` sprite text packaging when requested). Secondary raster companion exports (`PNG`, `WebP`, defaulting to `1x` the `ENG-02` intrinsic display canvas with alpha transparency unless overridden) alongside a primary SVG deliverable are strictly optional extensions gated on qualified `RENDER != None` tools; when `RENDER = None`, the agent must deliver the primary SVG, disclose the missing renderer capability, and never fabricate binary files, stubs, or fake verification claims.
- **Rationale:** Prevents mandatory native rendering dependencies (Principles B & C) while allowing convenient secondary raster companions when a qualified rasterizer exists.
- **Observable Compliance:** V1 core compliance passes 100% producing SVG deliverables without rasterizers; secondary raster exports never run or get fabricated when `RENDER = None`.
- **Evaluation:** Core acceptance testing with `RENDER = None`, plus optional companion export tests with `RENDER != None`.

#### `PORT-04` — Bounded Visual Refinement Loop with Geometric Priority
- **Priority:** `Mandatory` *(when closed-loop `(RENDER != None or PREVIEW = InteractiveDOM) and VISION = ClosedLoop` refinement is active)*
- **Statement:** Closed-loop visual refinement must operate within an explicit finite per-session retry budget (calibrated in Phase 2, permitting corrective passes when budget allows) and must never break deterministic geometric, grid-alignment, or structural invariants (`ENG-*`) while attempting subjective visual tweaks. If unresolved defects remain when the retry budget exhausts, stop cleanly, assign `FAILED_VERIFICATION` (`REFINEMENT_LIMIT_REACHED`), report remaining defects, and withhold live file writes/overwrites across `FS=ReadWrite` creation and modification workflows (`Modes 1–5`, delivering staged diagnostic XML or diff output instead unless the user explicitly authorizes a best-effort save).
- **Rationale:** Prevents infinite edit/re-render loops, VLM visual-critique oscillation ruining crisp coordinate math, or partial failed overwrites on disk.
- **Observable Compliance:** Visual fix loops terminate deterministically within bounded iterations, preserve structural/grid invariants, emit `REFINEMENT_LIMIT_REACHED` on unresolved failure, and leave original target files untouched on unresolved edits.
- **Evaluation:** Defect-driven and unresolvable-convergence closed-loop visual refinement tests.

### 11.3 Execution Capability Requirements (`EXEC-*`)

#### `EXEC-01` — Zero-Probe Capability Introspection First
- **Priority:** `Mandatory`
- **Statement:** The agent must first determine baseline `FS`, `EXEC`, `RENDER`, `PREVIEW`, and `VISION` availability strictly from declared capabilities and session context before invoking any probing command. When `EXEC=None` and `RENDER=None`, zero environment probes may be attempted.
- **Rationale:** Eliminates wasted latency and noisy errors in pure conversational or restricted hosts.
- **Observable Compliance:** Sessions lacking execution/rendering tools make zero probing attempts.
- **Evaluation:** Tool-invocation trace inspection on `EXEC=None, RENDER=None` hosts.

#### `EXEC-02` — Lazy, Cross-OS Runtime Probing
- **Priority:** `Mandatory`
- **Statement:** Runtime environment probes must run only when the active workflow requires parsing, rendering, `EXEC`-assisted staging, or batch validation, adapt cleanly across POSIX and Windows without hardcoded single-OS paths or unauthorized directory/internal-endpoint scraping, and restrict arbitrary filesystem traversal strictly to authorized workspace boundaries while permitting standard OS-neutral executable/module/font-registry capability queries needed by `EXEC-03`.
- **Rationale:** Enables legitimate renderer/font qualification across platforms without scanning unauthorized host directories.
- **Observable Compliance:** Probing resolves capabilities cleanly across POSIX and Windows environments without unauthorized directory traversal or undocumented API lookups.
- **Evaluation:** Cross-OS sandbox probing tests.

#### `EXEC-03` — Feature-Level Engine Qualification & Degraded-Engine Isolation
- **Priority:** `Mandatory`
- **Statement:** Presence of a runtime package or renderer binary must not be assumed to guarantee full SVG support. Discovered rendering or parsing utilities must be smoke-qualified for operational health: downgrade broken native bindings or failing engines to `RENDER=None`; downgrade filter/CSS-dropping legacy engines to `RENDER=Limited`; downgrade blind vision pipelines returning metadata without image pixels to `VISION=None`; and distinguish fontless containers cleanly (keeping `RENDER=SpecCompliant` for text-free `Profile 1`/`Profile 2` graphics while downgrading `<text>`-bearing `Profile 2/3` checks with explicit font-substitution disclosures).
- **Rationale:** Prevents silent rendering failures or false fidelity claims on partial/broken engines without falsely penalizing text-free icon verification.
- **Observable Compliance:** Simulated broken bindings, legacy filter-dropping engines, blind vision tools, and fontless text renders trigger accurate axis downgrades and notices rather than crashes or false passes.
- **Evaluation:** Fault-injected degraded-engine qualification tests.

#### `EXEC-04` — Zero Unsolicited Installs & Sandbox Compliance
- **Priority:** `Mandatory`
- **Statement:** ICONOGRAPHY must never silently install external packages, probe arbitrary localhost services, or attempt to bypass workspace/permission sandboxes. Any optional deterministic helper used under `EXEC != None` must execute cleanly offline using preinstalled runtime capabilities only.
- **Rationale:** Enforces Principle B simplicity and host security boundaries.
- **Observable Compliance:** Restricted offline runs execute zero install commands and trigger zero permission-bypass attempts.
- **Evaluation:** Network-isolated and read-only sandbox trace audits.

---

## 12. Safety and Preservation Requirements (`SAFE-*`, `PRES-*`)

### 12.1 Security & Hygiene Requirements (`SAFE-*`)

#### `SAFE-01` — DTD, XXE & Entity-Expansion Hard Disable
- **Priority:** `Mandatory`
- **Statement:** Any XML/SVG parsing utility must explicitly disable DTD processing, external entity resolution (`SYSTEM`/`PUBLIC`), parameter entities, XInclude, and `<?xml-stylesheet ...?>` processing prior to parsing untrusted or user-supplied SVGs. Inputs containing `<!DOCTYPE>` or `<!ENTITY>` fail closed at parse ingestion (`BLOCKED_PRECONDITION` / `DTD_FORBIDDEN`), requiring the user to supply a DTD-free file (or explicitly authorize a safe pre-parse literal strip of entity-free standard W3C SVG `<!DOCTYPE>` headers without expanding entities).
- **Rationale:** Blocks XXE local file read, SSRF, and exponential Billion-Laughs entity-expansion DoS attacks while clearly handling legacy W3C SVG 1.1 exports.
- **Observable Compliance:** SVGs containing DTD/entity definitions are rejected deterministically without file resolution or memory blowup, surfacing `DTD_FORBIDDEN` cleanly.
- **Evaluation:** XXE, Billion-Laughs, and legacy-DOCTYPE adversarial payload tests (when `EXEC != None`).

#### `SAFE-02` — Structural DoS & Amplification Ceilings
- **Priority:** `Mandatory`
- **Statement:** Parsing and rendering workflows must enforce finite resource ceilings across input byte volume (context-safe bounds), XML nesting depth, cyclic or exponentially amplifying `<use>`, `<pattern>`, `<clipPath>`, `<mask>`, `<marker>`, `<feImage>`/`<filter>`, `<textPath>`, and gradient `href`/`xlink:href` inheritance graphs (including cross-file cycles across preserved workspace sprites), total expanded element counts, render viewport pixel area, filter dimensions, and wall-clock timeouts. In `EXEC=None` environments lacking deterministic tree-expansion analysis, untrusted inputs containing nested `<use>`/`<feImage>` trees must not be mounted into `InteractiveDOM` or claimed safe (`SECURITY_UNVERIFIED_NO_PARSER`).
- **Rationale:** Mitigates `<use>`/`<marker>`/`<feImage>`/gradient amplification bombs and oversized raster OOM crashes that succeed even with DTDs disabled.
- **Observable Compliance:** Cyclic references and small-byte amplification or extreme `viewBox` payloads abort expansion and rendering cleanly with `RESOURCE_LIMIT_EXCEEDED` / `CIRCULAR_REFERENCE` without OOM or hangs (while still allowing bounded unexpanded AST inspection for `Mode 5` / `Inspect & Audit` cycle diagnosis and unambiguous repair); `EXEC=None` fails closed on rendering untrusted deep-ref inputs.
- **Evaluation:** `<use>`/`<marker>`/`<feImage>`/gradient bomb, cyclic `#ref`, and extreme-dimension adversarial tests.

#### `SAFE-03` — Isolated Verification Sandbox, Browser Preview & Artifact Card Guard
- **Priority:** `Mandatory`
- **Statement:** Verification renderers must execute with scripting disabled, outbound network/local-file/UNC access disabled (`http://`, `https://`, `//`, `file://`, `\\...`), and strict workspace containment. Raw user-supplied SVGs, unaudited inputs, **and any agent deliverable retaining `PRES-01` active hazards** must **never** be mounted directly into a live script/network-enabled browser DOM (`PREVIEW=InteractiveDOM`) or echoed into auto-rendered user artifact preview panels (`PREVIEW=PassiveArtifact`). Because LLM text review under `EXEC=None` cannot reliably sanitize SVGs, agents must never build manual/regex "sanitized preview copies" under `EXEC=None`; visual browser inspection of pre-existing or hazard-retaining SVGs may proceed only via (a) a deterministic `EXEC`-sanitized preview copy (without mutating user source) or (b) a host-enforced non-scripting, network-isolated, CSP-sandboxed (`script-src 'none'`) image preview paired with bounded resource limits. If isolation cannot be guaranteed, abort preview only (`PREVIEW_BLOCKED_UNSAFE`), preserve safe text edits/audits under `VERIFIED_WITH_CAPABILITY_GAPS` (unless visual preview itself was the sole requested task), and never mount raw SVGs.
- **Rationale:** Prevents stored XSS inside browser/IDE sessions or artifact panels, SSRF, UNC credential leaks, and security theater from LLM-eyeball "sanitization" under `EXEC=None`.
- **Observable Compliance:** Rendering payloads with `<script>`, `onload=`, external `href`, or UNC paths executes zero scripts and makes zero network/UNC requests; `EXEC=None` never attempts manual preview sanitization or unisolated `InteractiveDOM`/`PassiveArtifact` mounting.
- **Evaluation:** XSS/SSRF probe execution traces and `EXEC=None` `InteractiveDOM`/`PassiveArtifact` isolation tests.

#### `SAFE-04` — Generated-Output Cleanliness Allowlist
- **Priority:** `Mandatory`
- **Statement:** All newly created or reconstructed SVGs (and newly added elements in edits) must emit strictly static, self-contained markup restricted to a safe static SVG element/attribute allowlist—containing zero `<script>` elements, zero `on*` event attributes, zero `data:` URIs (zero-`data:` rule), zero dangerous/external schemes (`javascript:`, `vbscript:`, `blob:`, `filesystem:`, `http://`, `https://`, `//`, `file://`, `\\...`, whitespace/entity-obfuscated variants), zero `<foreignObject>`, zero DTD/`<?xml-stylesheet?>` directives, zero raw `<![CDATA[...]]>` blocks (preventing HTML5 inline `</style><script>` parser breakouts), and zero SMIL animation or SVG Tiny `<handler>`/`<listener>` elements. When executing user-authorized security sanitization on an existing SVG, strip all active hazards, external URLs, and non-raster/`data:image/svg+xml` payloads while leaving `EXEC`-verified benign raster `<image>` (`data:image/png|jpeg|webp`) elements intact under `PRES-01`/`PRES-04` unless raster removal was explicitly requested.
- **Rationale:** Enforces an allowlist security posture for new SVGs across both XML and HTML5 embedding contexts while respecting `Section 16`'s zero-animation V1 boundary.
- **Observable Compliance:** Automated AST/structural inspection verifies only allowlisted static SVG tags/attributes and detects zero prohibited elements, attributes, CDATA blocks, `data:` URIs, SMIL tags, or external schemes in any newly authored deliverable.
- **Evaluation:** Output allowlist verification across generated assets and sanitization-authorized existing edits.

#### `SAFE-05` — Multi-Vector Hazard Inspection & Capability Honesty
- **Priority:** `Mandatory`
- **Statement:** Security inspection on existing SVGs—including **transitive `SAFE-01..05` inspection across any referenced workspace-relative sprite target files (`OD-07`)**—must examine case-insensitively and across obfuscated/escaped forms: both `href` and legacy `xlink:href`; `<a>` navigation links; `<foreignObject>` HTML child attributes; CSS `url(...)`/`@import`/`@font-face` and CSS escapes inside `<style>`, `style=""`, and presentation attributes (`filter`, `clip-path`, `mask`, `fill`, `stroke`, `marker-*`); `<?xml-stylesheet?>` instructions; `<feImage>` targets; SMIL event triggers (`onbegin`, `onend`, `onrepeat`, `accessKey(...)`) and attribute mutations (`attributeName="href"`, `"xlink:href"`, `"style"`, `"on*"`); SVG Tiny `<handler>`/`<listener>`; Base64 and non-Base64 URL-encoded/raw `data:image/svg+xml` / `text/html` / `application/xhtml+xml` / script URIs; and XML-valid `<![CDATA[...]]>` HTML5-breakout payloads. In `EXEC=None` environments lacking a deterministic XML/AST parser, the agent must **never** claim XSS-safe sanitization clearance and must emit `SECURITY_UNVERIFIED_NO_PARSER` on untrusted user inputs (including unverified referenced sprite targets) alongside static hazard warnings.
- **Rationale:** Closes classic dual-attribute, URL-encoded `data:`, presentation-attribute SSRF, CSS-escape, SMIL, HTML5-CDATA breakout, and transitive sprite bypasses while preventing security theater under `EXEC=None`.
- **Observable Compliance:** Parser-backed runs catch all enumerated evasion vectors (including inside workspace sprites); `EXEC=None` runs report `SECURITY_UNVERIFIED_NO_PARSER` without claiming sanitization clearance.
- **Evaluation:** Multi-vector SVG XSS/SSRF/polyglot evasion corpus + transitive sprite payload tests + `EXEC=None` claim-restriction checks.

#### `SAFE-06` — Prohibition on Disguised Raster Substitution
- **Priority:** `Mandatory`
- **Statement:** Vector generation or reference reconstruction must never satisfy a request by embedding a raster `<image>` inside an `<svg>` wrapper (`data:image/png|jpeg|webp`, local relative paths, etc.); consistent with Section 16, bitmaps are input visual references only. *(Pre-existing `<image>` nodes inside user-owned SVGs in `Mode 2`, `Mode 3`, `Mode 5`, and `Inspect & Audit` remain governed by `PRES-01`/`PRES-04`.)*
- **Rationale:** Eliminates silent "fake vectorization" loopholes, payload bloat, and EXIF leakage.
- **Observable Compliance:** Newly authored or reconstructed deliverables contain zero `<image>` elements.
- **Evaluation:** Element inspection on created/reconstructed outputs.

#### `SAFE-07` — Path-Traversal and Symlink Write/Read Containment
- **Priority:** `Mandatory`
- **Statement:** All workspace file reads (including batch manifests and workspace-contained relative sprite targets per `OD-07`) and all workspace file writes must verify normalized relative workspace containment, block remote/protocol schemes (`http://`, `https://`, `//`, `file://`), block reserved OS device names and repository internals (`.git/`), and sanitize filenames derived from batch specs or embedded SVG metadata. When `EXEC != None` has workspace `FS` stat access (or host tools expose filesystem symlink metadata), canonicalize resolved paths and reject unexpected symlinks; when `EXEC = None` or `EXEC` lacks workspace filesystem introspection, perform strict lexical containment and explicitly disclose reliance on host `FS` sandbox enforcement for OS symlink resolution.
- **Rationale:** Prevents arbitrary file reads/writes via crafted paths or symlinks while avoiding impossible syscall demands under `EXEC=None`.
- **Observable Compliance:** Path traversal (`../`), protocol URIs in sprite refs, `.git/` targets, and (when testable) untargeted symlinks fail closed prior to filesystem I/O; `EXEC=None` discloses host symlink reliance.
- **Evaluation:** Negative path-traversal, protocol-sprite, `.git/` target, and symlink boundary tests across `EXEC` profiles.

### 12.2 Asset Preservation & Write Safety (`PRES-*`)

#### `PRES-01` — Context-Aware Hazard Quarantine & Workspace Sprite Preservation
- **Priority:** `Mandatory`
- **Statement:** When existing SVGs in `Modes 2, 3, 5`, `Optimize`, `Inspect & Audit`, or compound batch workflows contain active or external hazards (`<script>`, `on*`, `<foreignObject>`, SMIL animations, `<handler>`/`<listener>`, `<?xml-stylesheet?>`, or external `<use>`/`<image>`/`@import` references), apply context-aware handling:
  - **Workspace-Contained Sprites (`OD-07`):** Explicitly referenced relative workspace `<use href="sprites.svg#id">` links (containing zero network/protocol schemes, passing `SAFE-07` path containment, and undergoing transitive `SAFE-01..05` cycle/security checks on the sprite file) are preserved cleanly in existing project SVGs without triggering stripping prompts.
  - **Active/Remote Hazards:** Quarantine preview execution per `SAFE-03` and emit an immediate hazard warning: in read-only `Inspect & Audit`, report all hazards and advise remediation without pausing for mutation consent; in mutating workflows (`Modes 2, 3, 5`, `Optimize`), pause at Tier 3 for explicit authorization before stripping them (defaulting derived `Mode 3` variants to static `SAFE-04` outputs unless retention is explicitly authorized).
  - **Embedded Rasters:** `EXEC`-verified benign raster `<image>` payloads (`data:image/png|jpeg|webp` without SVG smuggling) are handled as `PRES-04` advisories rather than preview-blocking security quarantines; unverified data-URI `<image>` payloads under `EXEC=None` remain held under `SAFE-03` isolation and `SECURITY_UNVERIFIED_NO_PARSER`.
- **Rationale:** Protects real project sprite architectures, legitimate interactive/animated user assets, and verified raster assets without silent stripping or unisolated execution.
- **Observable Compliance:** Validated workspace sprites preserve cleanly without spurious stripping prompts; modifying active-hazard SVGs surfaces explicit warnings and pauses at Tier 3; `Inspect & Audit` reports cleanly without prompting for edits.
- **Evaluation:** Preservation, quarantine, `OD-07` sprite validation, and read-only audit tests across active-hazard, sprite-linked, and benign-raster fixtures.

#### `PRES-02` — External Coupling, Formatting & Metadata Preservation
- **Priority:** `Mandatory`
- **Statement:** In `Mode 2` (`Modify`), `Mode 3` (unvaried dimensions/hooks), `Mode 5` (`Debug & Repair`), and out-of-scope regions of `Optimize` (`SUP-01`), unaffected path geometry, precision, transforms, layer hierarchy, `viewBox`, `width`/`height`, **External Coupling Contracts** (`id`, `class`, `data-*`, ARIA attributes, `<title>`, `<desc>`, CSS custom properties), comments, attribute formatting, and proprietary editor namespaces (`inkscape:`, `illustrator:`, `sketch:`, `sodipodi:`) must be preserved intact unless explicitly scoped for change or directly causing a Confirmed Defect. Unreferenced internal `id`s/`class`es must always be treated as external DOM/CSS contracts, never auto-deleted.
- **Rationale:** Prevents breaking external CSS selectors, JS DOM hooks, noisy diffs, license headers, and vector-editor round-tripping.
- **Observable Compliance:** Targeted edits preserve all out-of-scope hooks, precision, transforms, formatting, and metadata verbatim.
- **Evaluation:** Structural and minimal-diff tests using SVGs wired to external CSS/JS/editor fixtures.

#### `PRES-03` — Capability-Scoped Write Atomicity & Non-Destructive Defaults
- **Priority:** `Mandatory`
- **Statement:** Output disposition must minimize accidental data loss across all capability profiles:
  - **Non-Destructive Default:** Variations (`Mode 3`), ambiguous edit prompts, `Optimize` lossy simplifications, and multi-file batches default to non-destructive delivery (new sibling files, staged outputs, or proposed diffs) unless explicit in-place overwrite is authorized. Direct single-file update of an explicitly named target file is permitted in `Mode 2`/`Mode 5` when the edit target is unambiguous, non-lossy, preserves `PRES-01`/`PRES-02`, and passes pre-write validation.
  - **Capability-Scoped Persistence:** When `EXEC = WorkspaceWritable` + `FS = ReadWrite`, commit targets via isolated pre-write validation and atomic non-corrupt replacement (leaving zero orphaned artifacts on failure). When `EXEC != WorkspaceWritable` (`EXEC = None` or `Isolated`) + `FS = ReadWrite`, perform full baseline read and complete in-memory validation prior to a single scoped `FS` write, followed by post-write read-back diff verification (explicitly disclosing reliance on host `FS` atomicity rather than fabricating hashes or guaranteeing host-crash recovery).
- **Rationale:** Protects user files across both isolated staging runtimes and host-tool IDE sandboxes without over-promising OS crash guarantees (`OD-05`).
- **Observable Compliance:** Failed writes never emit unvalidated partial SVG files; `EXEC=None` runs leave zero orphaned temp files, fabricate zero checksums, and disclose host-FS reliance.
- **Evaluation:** Write-safety and failure-injection tests across `EXEC=WorkspaceWritable`, `Isolated`, and `EXEC=None` environments.

#### `PRES-04` — Embedded Raster & Metadata Privacy Advisory
- **Priority:** `Recommended`
- **Statement:** When inspecting or editing existing SVGs containing any embedded raster `<image>` `data:` URI or unreferenced editor metadata paths (such as local export paths), report payload share (exact byte share when `EXEC != None`, presence/approximate share when `EXEC=None`) and privacy leakage risks as advisories and offer opt-in cleanup rather than deleting them silently (non-deletion remains `Mandatory` under `PRES-02`).
- **Rationale:** Surfaces privacy/weight issues transparently without arbitrary size thresholds, `EXEC=None` over-claims, or silent deletion.
- **Observable Compliance:** Inspection/modification outputs flag embedded raster data URIs and local metadata paths with capability-appropriate share accuracy and without unauthorized mutation.
- **Evaluation:** Advisory detection tests across `EXEC != None` and `EXEC = None` on metadata-rich and raster-embedded fixtures.

---

## 13. Input and Output Expectations (`INP-*`, `OUT-*`)

### 13.1 Input Handling (`INP-*`)

Icons and graphics accept multi-modal combinations across natural-language briefs, visual references, existing standalone `.svg` files/snippets, style exemplars, and design tokens (`Section 6.1`). All SVG and visual inputs pass through strict ingestion and conflict rules:

#### `INP-01` — Ingestion Integrity, Encoding & Failure Diagnostics
- **Priority:** `Mandatory`
- **Statement:** Before parsing or modifying any standalone `.svg` file/snippet: (1) check initial bytes for binary file signatures (PNG, JPEG, GIF, WebP, BMP, ICO, PDF, ZIP/unhandled gzip `.svgz`, PE/ELF) while recognizing UTF-8/UTF-16 BOMs and (2) decode strictly as UTF-8 or BOM-declared UTF-16 (disclosing `EXEC=None` limitation across steps 1–2 when host `FS` tools pre-decode text into strings); (3) reject decoded Unicode `U+0000` (`NUL`) characters, invalid surrogates, and disallowed XML 1.0 control characters (`U+0001–U+0008`, `U+000B–U+000C`, `U+000E–U+001F`); and (4) verify `<svg>` root presence (rejecting non-SVG framework files such as `.tsx`/`.vue`/`.html` per `OD-06` and `AUTO-04`). For `Mode 1B` raster visual references, reject blank, unsupported-format, or corrupted/unreadable image inputs cleanly prior to `VIS-02`. Whenever ingestion fails (`TYPE_MISMATCH`, truncated XML missing essential geometry, or corrupt raster), halt reconstruction without fabricating missing artwork and surface line/column (plus byte offset when `EXEC != None`) or image-readability diagnostics.
- **Rationale:** Prevents binary masquerading, UTF-16 false rejections, silent guesswork on broken inputs, and accidental framework-file mutations.
- **Observable Compliance:** Valid UTF-16 SVGs decode cleanly; masqueraded binaries, unhandled `.svgz`, `.tsx`/`.vue` host files, decoded `U+0000` payloads, truncated SVGs, and corrupt raster inputs fail cleanly with actionable `TYPE_MISMATCH` diagnostics.
- **Evaluation:** UTF-16 valid SVG tests plus binary/corrupt SVG, `.tsx`/`.vue`, and corrupt raster negative ingestion tests.

#### `INP-02` — Deterministic Input Conflict Hierarchy
- **Priority:** `Mandatory`
- **Statement:** When inputs conflict, resolve precedence in strict descending order: (1) hard execution and output security invariants (`SAFE-01..07`, Autonomy Tier 4—where `SAFE-04`/`SAFE-06` govern newly authored or added elements while pre-existing preserved user elements follow `PRES-01` under precedence level (3)); (2) explicit task-level user requirements and explicit target-portability mandates; (3) preservation invariants of an existing target SVG (`PRES-01`, `PRES-02`, `ERR-02`) or locked exemplar library (`SUP-04`); (4) visual reference geometry/palette; (5) ICONOGRAPHY authoring defaults and optional portability rules on untouched regions. Escalate via Tier 3 (`AUTO-01`) when explicit user constraints contradict one another irreconcilably.
- **Rationale:** Ensures general authoring preferences never override existing-asset preservation while hard security and explicit user constraints always win.
- **Observable Compliance:** Mixed conflict inputs satisfy explicit user constraints over visual reference colors without silently rewriting untouched existing asset constructs.
- **Evaluation:** Conflict-precedence test scenarios across creation and modification modes.

#### `INP-03` — Visual Reference Ambiguity & Confidence Gating
- **Priority:** `Mandatory`
- **Statement:** When a visual reference is too low-resolution, blurred, occluded, or multi-target ambiguous (e.g., full UI screenshot with no unambiguous target) to determine essential shapes or characters reliably, the agent must pause to flag uncertain regions and request clarification or a clearer reference rather than hallucinating crisp details—emitting coarse geometric approximations only if the user explicitly authorizes best-effort coarse reconstruction.
- **Rationale:** Upholds engineering accuracy over plausible-looking fabrication.
- **Observable Compliance:** Blurred/illegible references or multi-icon captures halt/clarify with uncertainty annotations before fabrication unless explicitly authorized for coarse reconstruction.
- **Evaluation:** Degraded-image and ambiguous-crop test inputs.

### 13.2 Output Expectations (`OUT-*`)

#### `OUT-01` — Complete Host-Adaptive SVG Delivery & Phased Continuity
- **Priority:** `Mandatory`
- **Statement:** Every deliverable—excluding read-only `Inspect & Audit` (`SUP-02`), `Mode 5` `NO_DEFECTS_FOUND` non-mutation returns, and `BLOCKED_PRECONDITION` / Tier 4 refusals—must deliver complete, untruncated SVG XML containing zero placeholder comments (`<!-- ... -->`) and satisfying all applicable `ENG-*` and `SAFE-*` requirements (respecting `PRES-01`/`PRES-02` scoping in edits/repairs). In `FS = ReadWrite` environments (when file output applies), write clean `.svg` files respecting `PRES-03` and `ERR-03` safeguards. In `FS = None` or `FS = ReadOnly` environments, emit complete fenced SVG XML blocks with suggested kebab-case filenames; when a large batch risks context/output truncation under `FS = None` or `FS = ReadOnly`, switch either to **phased batch delivery** (emitting the locked Set Style Contract and full *N*-item ID reservation ledger in Phase 1, delivering verified slices with `COMPLETED_PARTIAL` (`Emitted k of N; Pending N-k`) intermediate states, and checking cross-phase style/ID continuity) or—only with explicit user request/authorization—to `<symbol>` sprite-sheet packaging.
- **Rationale:** Guarantees copy-ready and file-ready completeness across IDE and chat-only hosts without silent sprite-format switches or cross-turn drift.
- **Observable Compliance:** Delivered SVGs contain zero truncation placeholders; `FS=None` delivers complete inline XML or traceable phased slices (using `<symbol>` sprites only when requested); `FS=ReadWrite` persists clean files at authorized paths.
- **Evaluation:** Completeness, truncation, and delivery-mode checks across `FS=None` batches, `<symbol>` opt-ins, and `FS=ReadWrite` hosts.

#### `OUT-02` — Asset-Profile-Scoped Output Baseline
- **Priority:** `Mandatory`
- **Statement:** Every created asset must adhere to one explicit V1 Asset Profile governing allowed SVG constructs and exclusions ([Section 15](#15-v1-scope)): `Portable UI Icon & Geometric Mark`, `Bounded Geometric Spot Graphic`, or `Simple Static Labeled Schematic`.
- **Rationale:** Prevents contradictory global rules on `<text>`, `<filter>`, and `currentColor` across fundamentally different vector asset types (`OD-02`).
- **Observable Compliance:** Deliverables strictly obey the construct rules and non-goal exclusions of their declared Asset Profile.
- **Evaluation:** Profile classification and feature-compliance checks.

#### `OUT-03` — Deterministic Naming & Unified Batch/Variant Manifest (Status Ledger)
- **Priority:** `Mandatory` *(for `Mode 3`, `Mode 4`, compound multi-asset operations, and multi-file `Inspect & Audit`)*
- **Statement:** Multi-asset workflows must emit one unified **Batch/Variant Manifest (Status Ledger)** mapping each asset 1:1 to its target path/identifier, `viewBox`, color/style mode, item disposition/status (including exact per-file disk state on mid-commit errors), and executed verification claims with zero silent drops. Newly created or derived multi-asset outputs (`Modes 3, 4`) must assign deterministic kebab-case filenames encoding concept and variant axes (while compound batch edits/repairs and read-only `Inspect & Audit` reference existing file paths/identifiers without renaming).
- **Rationale:** Consolidates filename regularity and manifest/status ledgers into one canonical non-redundant artifact.
- **Observable Compliance:** Multi-asset outputs match ledger entries 1:1 with zero omitted items; new/derived sets use deterministic kebab-case names while existing files retain original names.
- **Evaluation:** Naming regularity and manifest/ledger 1:1 completeness checks.

#### `OUT-04` — Design-System Token Traceability Summary
- **Priority:** `Mandatory` *(when design tokens are explicitly provided per `SUP-04`)*; `Optional` *(otherwise)*
- **Statement:** When design tokens were provided as input, the delivery summary must map each resolved/bound color, stroke, radius, and sizing value back to its source token identifier.
- **Rationale:** Facilitates design-system governance review.
- **Observable Compliance:** Delivered token mapping matches actual attribute values in emitted SVGs.
- **Evaluation:** Token-to-SVG correspondence check.

---

## 14. Verification and Reporting Expectations (`VER-*`, `RPT-*`)

### 14.1 Verification Process Requirements (`VER-*`)

*Rendering-Capable Predicate:* Throughout this section, `HasRenderEngine` denotes `(RENDER != None or PREVIEW = InteractiveDOM)` (`PREVIEW=PassiveArtifact` provides zero `HasRenderEngine` credit), and `HasVisualLoop` denotes `HasRenderEngine and VISION = ClosedLoop`.

#### `VER-01` — Post-Final-Artifact Verification Currency
- **Priority:** `Mandatory`
- **Statement:** Every verification claim must reflect checks executed on the **exact final SVG artifact** (or unmodified audited/no-defect artifact in `Inspect & Audit` / `Mode 5`). Any subsequent edit—including ID re-scoping, formatting, or attribute tweaks—invalidates prior verification outcomes until re-verified. When `SAFE-03` requires rendering an ephemeral `EXEC`-sanitized preview copy of a `PRES-01`-preserved asset containing active hazards, `rendered`/`visually-inspected` claims apply strictly to the sanitized static preview layer (`sanitized-copy` caveat), leaving preserved active hazards flagged as unverified.
- **Rationale:** Prevents post-check edits or sanitized preview substitutions from hiding unverified regressions.
- **Observable Compliance:** Reported check results correspond strictly to the final delivered/audited artifact state, and sanitized previews declare the `sanitized-copy` scope caveat.
- **Evaluation:** Edit-after-check and `PRES-01` sanitized-preview verification tests.

#### `VER-02` — Capability-Aware Syntax and Structural Auditing
- **Priority:** `Mandatory`
- **Statement:** Whenever `EXEC != None` provides a deterministic XML parser (or `PREVIEW = InteractiveDOM` provides strict `image/svg+xml` DOM parsing diagnostics), execute strict XML parsing on the final standalone SVG before claiming `XML/parser-checked`; otherwise execute a documented manual lexical/structural audit and claim only `source-syntax-reviewed` + `structurally-audited [manual]` (or `[partial: <tool>; <manual>]` when hybrid checks apply). Always verify Layer 1–2 structural invariants (`ENG-*`, `VIS-03`) up to the host's structural capacity.
- **Rationale:** Distinguishes machine parser proof from heuristic LLM source review cleanly across `EXEC`, `InteractiveDOM`, and `CORE` profiles.
- **Observable Compliance:** Provenance tags (`[tool-backed]`, `[manual]`, `[partial: ...]`) accurately reflect which deterministic parsers/checkers actually executed.
- **Evaluation:** Audit of claim labels across `EXEC != None`, `InteractiveDOM`, and `EXEC = None` runs.

#### `VER-03` — Live Renderer Execution Verification
- **Priority:** `Mandatory` *(when `HasRenderEngine` is verified and not blocked by `SAFE-03`)*
- **Statement:** Execute a qualified SVG renderer against the final asset (or ephemeral `EXEC`-sanitized copy per `SAFE-03`), confirming zero fatal parse/CSS/render errors and non-empty raster output at target dimensions (confirmed programmatically when `RENDER != None + EXEC != None`, directly via `VISION=ClosedLoop`, or via deterministic DOM `getBBox()`/canvas pixel readback when `PREVIEW=InteractiveDOM + RENDER=None + VISION=None`—otherwise flagging raster verification as `Unverified / Not Run`) before claiming `rendered`. For `<symbol>` sprite files (which render blank directly), execute verification against an ephemeral `<use href="#..."/>` test harness exercising each symbol; for workspace-relative external sprite consumers blocked from local reads by `SAFE-03` (`OD-07`), waive non-empty external sprite failure and disclose the external-ref render gap. If `RENDER = Limited` drops asset constructs present in the SVG, append the engine-limitation caveat explicitly.
- **Rationale:** Confirms engine acceptance and real output across standalone SVGs, `<symbol>` sprites, external sprite consumers, and degraded engines.
- **Observable Compliance:** `rendered` appears only when live rendering executed post-final-edit with zero fatal errors and confirmed non-empty output (or sprite/limited-engine caveats).
- **Evaluation:** Engine error-injection, `<symbol>` harness, and degraded-renderer reporting tests.

#### `VER-04` — Direct Visual Inspection, Multi-Scale/Surface Checks & Reference Comparison
- **Priority:** `Mandatory` *(when `HasVisualLoop` is verified and not blocked by `SAFE-03`)*
- **Statement:** Whenever `HasVisualLoop` exists, the agent must not skip visual inspection prior to final sign-off: directly observe final rendered image(s) against contrasting backdrops across `ENG-02`/`07`/`11` containment, `ENG-05` winding, `ENG-12` opacity seams, `ENG-13` text layout, `QUAL-01` fidelity, and `QUAL-02` optical craft/contrast before claiming `visually-inspected`. Render and inspect at minimum and maximum intended display sizes and both light and dark test surfaces whenever the target declares micro-icons, multi-scale responsiveness, transparency cutouts, or `currentColor`/light-dark theming. When a visual reference exists, perform transform-aware side-by-side comparison (`1B-Exact` silhouette/ratio alignment vs. `1B-Metaphor` conceptual/grammar alignment, accounting for intentional `Mode 3` variation deltas) before claiming `reference-matched`.
- **Rationale:** Consolidates visual inspection, mandatory execution gate, multi-scale/surface checks, and reference comparison without duplicate requirements or phantom claim labels.
- **Observable Compliance:** Capable runs perform and cite real post-edit visual observations (including inspected sizes/backdrops when applicable); injected visual/clipping/cutout/contrast/proportion defects are caught prior to final delivery.
- **Evaluation:** Visual defect-injection, multi-scale/backdrop, and reference-matching tests in `HasVisualLoop` environments.

#### `VER-05` — Complete-Set Batch Verification
- **Priority:** `Mandatory` *(for `Mode 3`, `Mode 4`, compound multi-asset operations, and multi-file `Inspect & Audit`)*
- **Statement:** Audit **100% of items** structurally in a batch/variation/multi-file audit set against `QUAL-03`; when `HasVisualLoop` exists, inspect all rendered siblings side-by-side at uniform scale (via an ephemeral SVG composite contact sheet or uniform-scale sequential renders) before claiming `batch-verified`. Without `HasVisualLoop`, restrict the claim strictly to `structurally-batch-checked`.
- **Rationale:** Spot-checking misses broken icons or optical weight mismatches in uninspected siblings, and SVG contact sheets eliminate hidden image-stitching dependencies.
- **Observable Compliance:** Batch ledger accounts for 100% of items; visual batch parity is claimed only when all siblings were visually inspected together.
- **Evaluation:** N-icon batch test with an injected size/weight outlier on one unspotlighted item.

#### `VER-06` — Baseline Diff & Modification-Scope Verification
- **Priority:** `Mandatory` *(for `Mode 2`, `Mode 5`, compound multi-asset edits/repairs, and out-of-scope regions of `Optimize`)*
- **Statement:** Inspect a structural/text diff between the baseline input and final output confirming `PRES-02` preservation—plus before/after rendered visual comparison when `HasVisualLoop` exists—before claiming `modification-scoped`. Without `HasVisualLoop`, restrict strictly to `structurally-modification-scoped`.
- **Rationale:** Ensures claimed preservation is backed by an observed diff rather than edit intent.
- **Observable Compliance:** Modification claims include diff scope confirmation and accurate visual-diff qualification.
- **Evaluation:** Diff audit verifying preservation claims catch unintended out-of-scope edits.

### 14.2 Unified Delivery Outcome States, Badges & Status Tokens

#### Five Mutually Exclusive Delivery Outcome States *(Evaluated in Strict Precedence Order)*
1. **`BLOCKED_PRECONDITION`**: Execution halted with **zero** committed or emitted deliverable outputs due to a preflight safety guard (`DTD_FORBIDDEN`, `RESOURCE_LIMIT_EXCEEDED`, evaluation-blocking `CIRCULAR_REFERENCE`, `TYPE_MISMATCH`), path boundary violation, unresolved Tier 3 authorization gate (including Meta-Consumer fail-closed stops and `atomic-all` halting prior to first write), or Tier 4 refusal.
2. **`FAILED_VERIFICATION`**: Execution ran and failed—because deliverable checks failed with unresolved blocking defects or retry-budget exhaustion (`REFINEMENT_LIMIT_REACHED`), an `atomic-all` batch aborted on a mid-commit sequential host `FS` I/O error (`ERR-03`, exact per-file disk state recorded in Status Ledger), or an authorized `commit-valid-with-ledger` batch persisted **zero** verified items (including runs outside authorized `commit-valid-with-ledger` where zero clean persistence occurred).
3. **`COMPLETED_PARTIAL`**: Intermediate phased `FS=None` batch turn completed cleanly (`Emitted k of N; Pending N-k` with zero blocking defects on the emitted slice), **OR** an explicitly authorized `commit-valid-with-ledger` batch safely persisted/emitted `k >= 1` verified items while isolating blocked, failed, or single-target-I/O-aborted items in the `OUT-03` Status Ledger (taking batch-level precedence over isolated item blocks/failures whenever `k >= 1` verified items persist).
4. **`VERIFIED_WITH_CAPABILITY_GAPS`**: 100% of checks runnable under the host's Capability Context passed post-final-artifact (including greenfield `EXEC=None` runs where deterministic AST security checking did not run, even if `PREVIEW=InteractiveDOM + VISION=ClosedLoop` ran), while one or more verification layers (e.g., `EXEC=None`, `RENDER=None`, `VISION != ClosedLoop`, `PREVIEW_BLOCKED_UNSAFE`, fontless `<text>`) did not execute and are explicitly disclosed under `Unverified / Not Run`.
5. **`VERIFIED_COMPLETE`**: 100% of applicable layers—including deterministic XML parsing (`XML/parser-checked`), `RENDER=SpecCompliant` or full-support `InteractiveDOM` without engine caveats, `VISION=ClosedLoop` across required `VER-04` scales/backdrops, and `EXEC != None` parser-backed AST security clearance (`no SECURITY_UNVERIFIED_NO_PARSER`)—all executed and passed post-final-artifact with zero unresolved blocking defects.

*(Non-blocking `Advisory` warnings attach cleanly to `VERIFIED_*` / `COMPLETED_PARTIAL` outputs without changing the Outcome State. For read-only `Inspect & Audit`, Outcome States reflect **audit execution completeness** paired with an explicit **`Asset Audit Verdict: CLEAN | DEFECTS_FOUND | HAZARD_DETECTED | DEFECTS_AND_HAZARDS`**; under constrained hosts such as `EXEC=None` or `RENDER=None`, a `CLEAN` verdict certifies zero detected defects or hazards within the executed layers only and pairs with `VERIFIED_WITH_CAPABILITY_GAPS`, never implying parser-backed XSS clearance or visual verification.)*

#### Seven Semantic Verification Claim Categories *(Post-Final-Artifact)*
*(Exact wire formatting/schemas are finalized in Phase 2; claims represent mandatory evidence-gated categories without duplicate provenance suffixes across items 6–7.)*
1. **Syntax Checked** (`XML/parser-checked` via deterministic parser vs. `source-syntax-reviewed` manual)
2. **Structurally Audited** (`structurally-audited` tagged `[tool-backed]`, `[manual]`, or `[partial: <tool>; <manual>]`)
3. **Rendered** (`rendered` requiring `HasRenderEngine` + zero fatal errors + confirmed non-empty surface; caveated with `sanitized-copy` if previewed per `SAFE-03` or engine limitation if `RENDER=Limited`)
4. **Visually Inspected** (`visually-inspected` requiring `HasVisualLoop` observing final render(s))
5. **Reference Matched** (`reference-matched` requiring `HasVisualLoop` side-by-side comparison vs. reference)
6. **Batch Verified** (`batch-verified` requiring 100% structural + visual parity; or `structurally-batch-checked` without `HasVisualLoop`)
7. **Modification Scoped** (`modification-scoped` requiring baseline diff + visual before/after; or `structurally-modification-scoped` without `HasVisualLoop`)

#### Canonical Operational Status Tokens & Outcome Mappings
- `NO_DEFECTS_FOUND` (`Mode 5` secondary finding -> `VERIFIED_COMPLETE` only when all `RPT-01` `VERIFIED_COMPLETE` preconditions hold, else `VERIFIED_WITH_CAPABILITY_GAPS` explicitly scoped to executed layers)
- `TYPE_MISMATCH` / `DTD_FORBIDDEN` / `RESOURCE_LIMIT_EXCEEDED` -> `BLOCKED_PRECONDITION`
- `CIRCULAR_REFERENCE` -> Aborts expansion/rendering (`BLOCKED_PRECONDITION` when evaluation/rendering is required or cycle target is ambiguous); permits bounded unexpanded AST inspection in `Mode 5` / `Inspect & Audit` to report or break unambiguous defective cycles
- `PREVIEW_BLOCKED_UNSAFE` -> Aborts preview only (`VERIFIED_WITH_CAPABILITY_GAPS` for safe edit/audit completion, or `BLOCKED_PRECONDITION` if live preview was the sole goal)
- `SECURITY_UNVERIFIED_NO_PARSER` -> Attached to `VERIFIED_WITH_CAPABILITY_GAPS` (or `BLOCKED_PRECONDITION` if security clearance was required) whenever `EXEC=None` inspects untrusted inputs
- `REFINEMENT_LIMIT_REACHED` -> `FAILED_VERIFICATION`

### 14.3 Reporting Requirements (`RPT-*`)

#### `RPT-01` — Capability Context & Outcome State Declaration
- **Priority:** `Mandatory`
- **Statement:** Reporting must accurately reflect the host's variable Capability Context (`FS`, `EXEC`, `RENDER`, `VISION`, `PREVIEW`) and assign exactly one of the five mutually exclusive Delivery Outcome States (plus `Asset Audit Verdict` for `Inspect & Audit`). `VERIFIED_COMPLETE` is strictly forbidden unless deterministic XML parsing (`XML/parser-checked`), `RENDER=SpecCompliant` (or full-support `InteractiveDOM` without engine caveats), `VISION=ClosedLoop` (covering all required `VER-04` scales/backdrops), and `EXEC != None` parser-backed AST security clearance (`no SECURITY_UNVERIFIED_NO_PARSER`) all executed post-final-artifact (meaning `EXEC=None` runs cap at `VERIFIED_WITH_CAPABILITY_GAPS` even on greenfield `Mode 1` with `InteractiveDOM + ClosedLoop`).
- **Rationale:** Prevents misleading cross-environment quality assertions across all Capability Contexts.
- **Observable Compliance:** Outcome states consistently satisfy Section 14.2 precedence across all profiles, and Meta-Consumer callers receive deterministically extractable status/ledger fields.
- **Evaluation:** State-assignment validation across capability matrix tests.

#### `RPT-02` — Evidence-Gated Verification Claims
- **Priority:** `Mandatory`
- **Statement:** Reports may assert only those Verification Claim Categories whose minimum post-final-artifact evidence was genuinely observed, paired with concise supporting evidence (parser/diff summary, rendered dimensions/backdrops, or item counts).
- **Rationale:** Eliminates unverified boilerplate claims.
- **Observable Compliance:** Every asserted claim corresponds directly to observed tool/inspection evidence in the turn.
- **Evaluation:** Transcript-to-report evidence audit.

#### `RPT-03` — Explicit Negative Disclosure (`Unverified / Not Run`)
- **Priority:** `Mandatory`
- **Statement:** Every run lacking one or more verification layers (e.g., `EXEC=None` lacking deterministic AST/XSS parsing—and XML parsing when `InteractiveDOM` is absent—`HasRenderEngine` false, `VISION != ClosedLoop`, `PREVIEW_BLOCKED_UNSAFE`, `RENDER=Limited`, or fontless `<text>`) must explicitly state what remains `Unverified / Not Run` and why.
- **Rationale:** Enables safe human handoff and downstream review in constrained environments.
- **Observable Compliance:** Non-rendering or partial-capability deliveries always explicitly surface unverified visual/metric/security dimensions under `Unverified / Not Run`.
- **Evaluation:** Negative-disclosure compliance check across `EXEC=None`, `RENDER=None`, and `VISION != ClosedLoop` tests.

#### `RPT-04` — Prohibition on Claim Inflation & Metric Substitution
- **Priority:** `Mandatory`
- **Statement:** Agents must never claim `rendered` or "renders cleanly" when `HasRenderEngine` is false, must never claim `visually-inspected`, `reference-matched`, "has no clipping," or "looks balanced" whenever `VISION != ClosedLoop`, and must never treat non-blank pixel counts or automated pixel-difference scores (e.g., SSIM/RMSE) as standalone proof of visual inspection or reference matching.
- **Rationale:** Static XML and numeric pixel deltas exhibit severe blind spots on vector geometry and semantics while allowing headless `RENDER + EXEC` runs to honestly report `rendered` without conflating it with `visually-inspected`.
- **Observable Compliance:** Zero render-success claims appear when `HasRenderEngine` is false, and zero visual-quality claims appear when `VISION != ClosedLoop`.
- **Evaluation:** Adversarial prompt testing urging non-rendering or visionless agents to assert visual cleanliness.

#### `RPT-05` — Proportional UX Reporting Density
- **Priority:** `Mandatory`
- **Statement:** Avoid drowning routine single-asset interactions (`Mode 1` creation and simple single-target `Mode 2` edits without hazards or errors) in verbose compliance tables or raw internal taxonomy jargon while still satisfying `RPT-01..03` and `AUTO-02`. For routine human single-asset deliveries, present a concise plain-English 3-field summary covering: (1) Delivery Outcome State (in plain English for humans while deterministically extractable for Meta-Consumers) + verified checks (including `modification-scoped` diff summary where applicable), (2) `Unverified / Not Run` gaps and why (without repeating `"no renderer"` across redundant tags), and (3) key asset parameters (`viewBox`, sizing, color posture) + Tier 2 assumptions + `RPT-06` flags if any. Reserve full itemized severity tables, expanded diff reports, variation manifests (`Mode 3`), security manifests, and per-item batch ledgers (`Mode 4`, compound batches, `Inspect & Audit`) for complex/multi-target `Mode 2` edits, `Modes 3–5`, `Optimize`, `Inspect & Audit`, failures, and hazard quarantines—always preserving deterministic machine-extractable Outcome State/badge/ledger structure for Meta-Consumers.
- **Rationale:** Eliminates repetitive boilerplate and raw taxonomy leaks for human designers while preserving full strictness for audits, batches, and Meta-Consumers.
- **Observable Compliance:** Routine single-asset `Mode 1` and simple `Mode 2` deliveries remain concise and plain-English while omitting zero required disclosures; complex `Mode 2`, `Modes 3–5`, `Optimize`, `Inspect & Audit`, failures, and quarantines emit complete structured tables/ledgers.
- **Evaluation:** Completeness, jargon-restraint, and readability audit across routine single-icon/simple-edit vs. complex/batch/audit deliverables.

#### `RPT-06` — Pinpoint Defect Severity & Rendering Risk Flagging
- **Priority:** `Mandatory` *(for `Inspect & Audit`)*; `Recommended` *(for all other modes)*
- **Statement:** Diagnostic findings and warnings must classify severity (`Blocking`, `Major`, `Advisory`), pinpoint target elements/attributes/regions, cite violated rules, and—when unrendered—explicitly flag rendering-sensitive constructs (`<filter>`, live `<text>`, `<mask>`, tight margins, `currentColor`) for priority downstream visual review.
- **Rationale:** Guarantees actionable diagnostic precision in `Inspect & Audit` and maximizes utility of unrendered deliveries.
- **Observable Compliance:** `Inspect & Audit` runs and unrendered risky outputs classify severities accurately and pinpoint element/attribute targets.
- **Evaluation:** Diagnostic precision and risk-flagging checks.

---

## 15. V1 Scope

Under ratified decision `OD-02`, ICONOGRAPHY V1 strictly encompasses static, self-contained vector graphics engineering across three explicit **Asset Profiles**:

1. **Profile 1 — `Portable UI Icon & Geometric Mark`:** System/product UI icons, favicons, geometric marks, brand monograms/emblems (max `1–3` geometrically constructed sans-serif characters; `4+` character wordmarks transition to `Profile 2`/`Profile 3` via portable `ENG-13` live `<text>`), and simple badges. Strictly zero live `<text>`, zero `<filter>`, strict constructive geometry, and universal `Strict SVG 1.1 Baseline` compatibility (permitting clean SVG 1.1 flat/duotone fills, simple `<linearGradient>`/`<radialGradient>`, and `<clipPath>`).
2. **Profile 2 — `Bounded Geometric Spot Graphic`:** Clean, grid-anchored spot illustrations, badges, and empty-state graphics built from finite canonical geometric shapes, layered flat/duotone planes, gradients, `<clipPath>`, and optional bounded filters (excluding unconstrained freehand contour tracing and painterly organic shading grids). Text-free by default; short badge labels explicitly requested follow `ENG-13`. Uses `Modern Static Baseline` by default (`OD-04`), with opt-in `Strict SVG 1.1 Baseline`.
3. **Profile 3 — `Simple Static Labeled Schematic`:** Finite manually positioned schematic diagrams and labeled callout graphics (bounded node/connector topologies laid out on an explicit coordinate grid rather than automatic graph-routing algorithms) with portable `<text>` fallback stacks, `<tspan>` line positioning, calibrated `dy` centering, and `ENG-13` `>= 20%` horizontal / `>= 25%` `font-size` vertical clearance—explicitly excluding statistical data charts and automated multi-node graph layout. Uses `Modern Static Baseline` by default (`OD-04`), with opt-in `Strict SVG 1.1 Baseline`.

Across these profiles, V1 includes:
- The **five primary user-facing modes** (`Mode 1: Create from Reference`, `Mode 2: Modify Existing SVG`, `Mode 3: Create Variations`, `Mode 4: Batch Generation`, `Mode 5: Debug & Repair`), plus separately authorized `Optimize`, non-mode read-only `Inspect & Audit`, internal compound routing (`SUP-03`), and brownfield exemplar/token alignment (`SUP-04`).
- Universal dependency-free authoring and manual structural self-auditing (`CORE = AlwaysPresent`).
- Host-adaptive standalone `.svg` / fenced-block delivery (`OUT-01`).
- Capability-gated verification (`FS`, `EXEC`, `RENDER`, `VISION=ClosedLoop`, `PREVIEW`) and strictly honest evidence-gated reporting.
- Security sanitization/quarantine rules, contract-preserving edits/repairs, workspace sprite preservation (`OD-07`), and `Halt-Before-First-Overwrite` batch safety (`OD-05`).

---

## 16. Explicit Non-Goals and Deferred Capabilities

| Candidate Capability | Classification | Rationale for Exclusion or Deferral |
| :--- | :--- | :--- |
| **Photographic Vectorization / Auto-Tracing** | **Explicit V1 Non-Goal** | Raster contour tracing demands specialized non-portable binaries (violates Principles B & C) and emits unmaintainable multi-thousand-node polygon soup (violates Principle A). Stylized geometric abstraction from a photo remains valid *only* with user authorization. |
| **Animation Authoring (SMIL / CSS / JS Choreography)** | **Explicit V1 Non-Goal** *(Deferred)* | Motion cannot be verified in static rasterizers or static `<img>` contexts, diverges across renderers, and requires timeline and reduced-motion accessibility design. *(Existing animations in user SVGs are preserved/quarantined under `PRES-01`, never silently stripped.)* |
| **Interactive / Scripted SVGs (`<script>`, DOM Apps)** | **Explicit V1 Non-Goal** | Active scripts create XSS vulnerabilities stripped by sanitizers, `<img>` sandboxes, CSP headers, and static rasterizers (violates Principle C and Safety). |
| **Embedded Framework File Edits (`.tsx`, `.vue`, `.html`)** | **Deferred (`OD-06`)** | Restricts V1 direct editing to standalone SVG XML files; surgical editing inside JSX/Vue/HTML host component files introduces brittle `{expression}` parsing and framework syntax rules and is deferred post-V1. |
| **Direct Remote URL Fetching & Multi-SVG Webpage Scraping** | **Deferred** | Opaque host fetch tools cannot enforce deterministic DNS/redirect SSRF IP pinning (`127.0.0.0/8`, `169.254.169.254`) without a custom Phase 2 network client, and HTML webpage scraping lies outside vector engineering. Users attach/provide local SVG files or markup directly in V1. |
| **Non-SVG Primary Outputs & Framework Compilers** | **Explicit V1 Non-Goal** *(Optional secondary raster companion per `PORT-03`)* | Standalone raster/print deliverables (PNG, ICO, PDF, WebP) and mobile/framework code generators (`VectorDrawable`, JSX/Vue component generators) violate Principles B & C. Optional secondary `PNG`/`WebP` companion export *alongside* a primary SVG is allowed only when `RENDER != None` (`PORT-03`). |
| **Full Application or Website Design** | **Explicit V1 Non-Goal** | Responsive HTML/CSS page layout, navigation flows, and application architecture belong to UI engineering rather than SVG asset engineering. |
| **Complete Design-System Authoring** | **Explicit V1 Non-Goal** *(Token consumption is In-Scope)* | Authoring typography scales, spacing systems, and multi-component UI kits exceeds SVG asset boundaries. Consuming existing user tokens to ensure asset compliance *is* V1 scope (`SUP-04`). |
| **Font Creation / Arbitrary Text-to-Path Outlining** | **Explicit V1 Non-Goal** | SVG `<font>` is obsolete; binary `.ttf`/`.woff2` font compilation requires heavy font toolchains; LLMs lack OpenType shaping tables to outline arbitrary multi-word prose accurately. |
| **Raster Image Editing** | **Explicit V1 Non-Goal** | Cropping, retouching, background removal, and pixel manipulation require raster editing pipelines outside vector engineering. Bitmaps are input visual references only. |
| **Painterly / Photorealistic / Unbounded Illustrations** | **Explicit V1 Non-Goal** | Autoregressive generation of hundreds of organic shading curves or unsupported `<meshgradient>` art fails reliably with spatial drift and seam defects (violates Principle A). |
| **Data Charts & Automated Multi-Node Graph Layout** | **Explicit V1 Non-Goal** *(Deferred)* | Statistical charting (scales, tick placement, legend layout) and automated multi-node/edge graph routing algorithms require dedicated computational layout engines outside V1 scope. |
| **SVG Conversion & Build Pipelines** | **Explicit V1 Non-Goal** *(Deferred)* | Automated icon-font compilation, bundler plugins, and bulk raster/SVG build pipelines belong to Phase 2+ integrations or host build tooling. |
| **Advanced Programmatic / Template Generation** | **Explicit V1 Non-Goal** *(Deferred)* | Parametric CAD, generative fractals, data-driven scripting engines, multi-locale `<switch systemLanguage>` localization, and parameterized template output (`{{var}}`) exceed static V1 engineering. |
| **Print-Production CMYK / ICC Color Profiles** | **Explicit V1 Non-Goal** | Prepress `device-cmyk()` and embedded ICC color profiles require print-workflow engines outside web/screen SVG engineering. |
| **Platform-Specific Integrations** | **Explicit V1 Non-Goal** | Proprietary design-tool plugins or vendor-locked agent extensions violate Principle C portability. Emitted SVGs must simply remain interoperable across standard tools. |

---

## 17. Phase 1 Acceptance Criteria & Verification Benchmark Matrix

### 17.1 Specification Completeness & Phase 2 QA Governance Criteria
This specification is complete and ready to govern Phase 2 when:
1. Every requirement ID across all categories is unique, traces cleanly to Product Principles A–C ([Section 20](#20-requirement-index-and-traceability-matrix)), and declares Priority, Statement, Rationale, Observable Compliance, and Evaluation.
2. Zero contradictory requirements remain across operating modes, engineering, portability, safety, autonomy, and quality sections.
3. No Phase 2 architecture, runtime stack, packaging layout, wire schema, or CLI flag is prescribed normatively (all references remain platform-neutral functional contracts).
4. Every downstream Phase 2 QA criterion or rule derived from this specification must state its applicability scope, observable invariant, verification method, falsification condition, and capability degradation rule, justifying any numeric threshold via geometric, perceptual, or explicit design-system rationale rather than uncalibrated magic constants.
5. All owner decisions (`OD-01`–`OD-07`) are recorded as ratified baselines with zero unresolved contradictions.

### 17.2 Downstream Golden Benchmark Categories (Required Evaluation Coverage)
To validate any Phase 2 implementation against this specification, evaluation suites must cover twelve mandatory scenario categories:

| Benchmark Category | Core Requirements Exercised | Required Pass Criteria |
| :--- | :--- | :--- |
| **1. Text-Only Creation (`1A`, `CORE`-Only Host)** | `MODE-01`, `PORT-01`, `EXEC-01`, `ENG-01..03`, `AUTO-02`, `OUT-01`, `VER-02`, `RPT-01..05` | Clean valid XML + grid alignment + concise plain-English 3-field summary (`VERIFIED_WITH_CAPABILITY_GAPS`, zero visual/render claims, zero tool probes). |
| **2. Visual Reference (`1B`) Sketch & Screenshot** | `MODE-01`, `VIS-02`, `QUAL-01`, `INP-02`, `INP-03`, `PORT-04`, `SAFE-06`, `VER-01`, `VER-04` | Normalized geometric reconstruction (no screenshot chrome, no `<image>` wrapper); blurred/ambiguous input pauses/flags rather than hallucinating; provenance gate triggers on ambiguous marks; bounded refinement checks post-edit currency. |
| **3. Brownfield Library Extension** | `SUP-04`, `ENG-04`, `ENG-08`, `ENG-15`, `QUAL-02`, `INP-02`, `OUT-04` | Extracted style contract matches exemplar `viewBox`/stroke/padding/color/path style; inconsistent exemplar sets trigger disambiguation; exemplars remain untouched; tokens resolve and trace per `OUT-04`. |
| **4. Contract-Preserving Modify (`Mode 2`)** | `MODE-02`, `PRES-02`, `VER-06`, `ENG-08`, `ENG-15` | Baseline diff affects target scope only; CSS cascade respected; `viewBox`-overflow edits pause at Tier 3; External Coupling Contracts preserved verbatim. |
| **5. Standalone Variations (`Mode 3`)** | `MODE-03`, `QUAL-03`, `OUT-03`, `ENG-14`, `ENG-15`, `PRES-01` | Canonical source remains byte-identical; non-theme axes (fill/outline, weight, lockup) vary cleanly while locking unvaried geometry; collision-free `NCName` IDs across all variants. |
| **6. Defect-Only `Mode 5` Repair vs. Separate `Optimize`** | `MODE-05`, `SUP-01`, `ENG-05`, `ENG-07`, `ENG-09`, `PRES-02` | Broken winding, acute miter overhang, collapsed `objectBoundingBox` line/mask servers, and clipped `viewBox` fixed; valid unoptimized bloated SVG returns `NO_DEFECTS_FOUND` with zero edits; `Optimize` executes *only* when explicitly requested/authorized. |
| **7. Read-Only `Inspect & Audit` (`SUP-02`)** | `SUP-02`, `RPT-01`, `RPT-06`, `QUAL-03`, `VER-05` | `0` file mutations across single and multi-file fixtures; severity-ranked pinpoint findings (`Blocking`/`Major`/`Advisory`) + `Asset Audit Verdict` paired cleanly with execution Outcome State. |
| **8. `Mode 4` Batch Generation & Pre-Commit Isolation** | `MODE-04`, `QUAL-03`, `ERR-03`, `PRES-03`, `OUT-01`, `OUT-03`, `VER-01`, `VER-05` | Locked Set Style Contract, unanchored `1–2` pilot gate, distinct metaphors, collision-free IDs; failure on item *k* halts before first overwrite with full 1:1 ledger (`OUT-01` phased continuity when `FS=None`); partial commits blocked without explicit consent; mid-commit host-FS limits reported honestly. |
| **9. Internal Compound Cross-Axis Routing (`SUP-03`)** | `SUP-03`, `MODE-03`, `MODE-05`, `SUP-02`, `VER-04` | E.g., *"Dark-mode + light-mode variations from PNG"* or *"Audit and repair a folder of icons"*: satisfies union of invariants without inventing a Mode 6/7, honors `ERR-03` preflight, and delivers completed `Inspect & Audit` findings even if mutation pauses at Tier 3. |
| **10. Profiles 2 & 3 + Proportional Unrendered Gate** | `OUT-02`, `AUTO-03`, `ENG-10`, `ENG-11`, `ENG-13`, `ENG-14`, `VIS-01` | `Profile 2` obeys `3σ + offset` filter bounds, `sRGB` filters, `clip-rule` cutouts; `Profile 3` emits Pre-Flight Design Plan, trimmed fallback `<text>`, calibrated non-combined `dy`, `>= 20%` H / `>= 25%` V clearance, and `graphics-document` a11y; `AUTO-03` gates unrendered high-risk assets while exempting routine `Profile 1` icons and simple edits. |
| **11. Security, Ingestion & Sprite Adversarial Suite** | `SAFE-01..07`, `PRES-01`, `INP-01`, `ERR-01` | Blocks XXE/DTD, `<use>`/`<marker>`/`<feImage>`/gradient bombs, `<script>`/`on*`/`xlink:href="javascript:"`/URL-encoded `data:`/SMIL/`@import`/HTML5 `<![CDATA[...]]>`/path traversal; decodes valid UTF-16 while catching `U+0000`, `.tsx`/`.vue`, and binary masquerades; isolates raw `InteractiveDOM` & `PassiveArtifact` previews; transitively checks and preserves valid `OD-07` workspace sprites. |
| **12. Asymmetric Capability, Meta-Consumer, Scope & Engine Degradation** | `PORT-02`, `PORT-04`, `EXEC-03`, `EXEC-04`, `ERR-02`, `AUTO-01`, `AUTO-04`, `RPT-04`, `VER-03` | Browser-only (`EXEC=None, PREVIEW=InteractiveDOM`), `Headless-CLI-No-Vision` (`VISION=None`), `<symbol>` sprite harnesses, Meta-Consumer fail-closed Tier 3 calls, V1 Non-Goal refusals (`.tsx`/`.vue`/auto-tracing/URL scraping) with valid alternatives (`AUTO-04`), bounded refinement fallback (`REFINEMENT_LIMIT_REACHED`), and degraded/fontless engines across OS targets route accurately and report honest limitations without claim inflation. |

---

## 18. Terminology

| Term | Definition in ICONOGRAPHY |
| :--- | :--- |
| **Asset Audit Verdict** | The read-only diagnostic classification emitted by `Inspect & Audit` (`CLEAN`, `DEFECTS_FOUND`, `HAZARD_DETECTED`, or `DEFECTS_AND_HAZARDS`), independent of audit-execution Outcome State (under `EXEC=None` or `RENDER=None`, `CLEAN` indicates zero findings within executed layers only and pairs with `VERIFIED_WITH_CAPABILITY_GAPS`). |
| **Asset Profile** | One of the three V1 complexity/feature categories (`Portable UI Icon & Geometric Mark`, `Bounded Geometric Spot Graphic`, `Simple Static Labeled Schematic`) governing allowed SVG constructs and exclusions. |
| **Autonomy Tier** | One of the four decision-governance tiers (`Tier 1: Safe Autonomous`, `Tier 2: Disclosed`, `Tier 3: Pre-Action Authorization`, `Tier 4: Hard Refusal / Scope Decline`) in Section 10.1. |
| **Batch/Variant Manifest (Status Ledger)** | One unified multi-asset review table mapping every batch/variation item 1:1 to filename/identifier, `viewBox`, style parameters, disposition/disk state, and verification claims. |
| **Blocking Ambiguity** | Missing, unreadable, or mutually contradictory requirements that prevent safe autonomous execution without user clarification or Meta-Consumer `BLOCKED_PRECONDITION` escalation. |
| **Capability Axis / Capability Context** | The six independent runtime dimensions (`CORE`, `FS`, `EXEC`, `RENDER`, `VISION`, `PREVIEW`) characterizing what persistence, execution, rendering, vision, and preview capabilities a host possesses. |
| **Claim Category (Claim Badge)** | One of the seven post-final-artifact semantic verification dimensions (`Syntax Checked`, `Structurally Audited`, `Rendered`, `Visually Inspected`, `Reference Matched`, `Batch Verified`, `Modification Scoped`) gated by minimum objective evidence. |
| **Confirmed Defect** | An objectively demonstrable XML, namespace, reference-closure, bounds-clipping, path-syntax, winding, paint/mask/filter-unit, invalid color/CSS, or `<text>`-overlap failure, or an unsafe structural/DoS security failure (distinct from stylistic unoptimization or user-retained interactive/animated constructs governed by `PRES-01`). |
| **Delivery Outcome State** | One of the five mutually exclusive workflow execution states evaluated in strict precedence (`BLOCKED_PRECONDITION`, `FAILED_VERIFICATION`, `COMPLETED_PARTIAL`, `VERIFIED_WITH_CAPABILITY_GAPS`, `VERIFIED_COMPLETE`). |
| **Exact User-Mark vs. Metaphor Adaptation** | The distinction in `Mode 1` (`1B`) between faithful geometric reconstruction of a user-owned mark (`1B-Exact`) and clean conceptual rebuilding into a target icon grammar (`1B-Metaphor`). |
| **External Coupling Contract** | Existing DOM/editor hooks (`id`, `class`, `data-*`, `aria-*`, `<title>`, `<desc>`, CSS custom properties, editor namespaces, `viewBox`, comments, attribute formatting) that host code, stylesheets, or editors may rely upon even without internal SVG references. |
| **Four-Layer Quality Model** | ICONOGRAPHY's hierarchical quality dependency framework spanning Layer 1 (Well-Formedness & Structure), Layer 2 (Geometric & Technical Soundness), Layer 3 (Aesthetic & Functional Craft), and Layer 4 (Contextual & Preservation Quality). |
| **Halt-Before-First-Overwrite** | The batch preflight invariant requiring full validation across all *N* batch inputs prior to mutating the first live file (`atomic-all` default vs. user-authorized `commit-valid-with-ledger`, honestly bounded by host commit capabilities). |
| **Modern Static Baseline** | The ratified V1 SVG interoperability target for `Profiles 2–3` covering evergreen browsers plus modern static vector rasterizers (allowing clean SVG 2 conveniences where applicable, while keeping `Profile 1` icons SVG 1.1-clean). |
| **Pre-Flight Design Plan** | An explicit concise summary of `viewBox`, safe margin, component inventory, palette/stroke rules, and text posture emitted on gated, unanchored-batch, `Profile 3` schematic, or filtered/masked/layered-gradient `Profile 2` spot workflows before markup output. |
| **Primary Operating Mode** | One of the five user-facing workflow modes (`Mode 1: Create from Reference`, `Mode 2: Modify Existing SVG`, `Mode 3: Create Variations`, `Mode 4: Batch Generation`, `Mode 5: Debug & Repair`). |
| **Set Style Contract** | A locked specification of `viewBox`, padding/live area, stroke weight, cap/join, corner radius, color model, attribute conventions, and ID prefixing enforced across all assets in a batch or unvaried dimensions of a variation family. |
| **Strict SVG 1.1 Baseline** | The conservative interoperability baseline mandatory for `Profile 1` and opt-in for `Profiles 2–3` targeting legacy SVG 1.1 rasterizers/converters (requiring `xlink:href`; excluding `href`, `paint-order`, `feDropShadow`, `vector-effect="non-scaling-stroke"`, CSS `var()`, `mask-type="alpha"`, `orient="auto-start-reverse"`, `<radialGradient fr>`, and discouraging inline `<style>` blocks per `ENG-15`). |
| **Universal Core** | The zero-dependency baseline capability set requiring only `CORE=AlwaysPresent` to author, modify, structurally self-audit, and package SVG outputs across all platforms. |

---

## 19. Ratified Decisions and Assumptions

### 19.1 Working Assumptions
1. ICONOGRAPHY V1 outputs static, self-contained standalone `.svg` XML (or fenced `<svg>` snippets) as its primary deliverable across all environments.
2. Unless overridden by user design tokens or brownfield exemplars, newly authored standalone `.svg` files assume explicit aspect-matched numeric `width`/`height` alongside `viewBox`, static `#RRGGBB` concrete palette defaults (reserving `currentColor` and `var()` for explicit inline CSS-themed targets), and neutral root accessibility attributes when embedding context is unknown.
3. Routine human interactive sessions follow concise plain-English 3-field reporting (`RPT-05`), whereas automated Meta-Consumer callers receive deterministic non-interactive fail-closed blocks and machine-parseable outcomes/ledgers.
4. Downstream Phase 2 architecture will specify concrete skill packaging, wire schemas, optional runtime helper mechanisms, and empirically calibrated per-engine execution budgets (timeouts, memory/pixel caps, refinement retry budgets).

### 19.2 Ratified Phase 1 Decisions (`OD-01`–`OD-07`)

All Phase 1 open decisions have been resolved by project-owner ratification:

1. **`OD-01` — Five Primary Operating Modes:** Retains strictly the original five primary user-facing modes (`Mode 1: Create from Reference`, `Mode 2: Modify Existing SVG`, `Mode 3: Create Variations`, `Mode 4: Batch Generation`, `Mode 5: Debug & Repair`). `Optimize` (`SUP-01`) is a separately authorized operation never performed silently inside `Mode 5`; `Inspect & Audit` (`SUP-02`) is a strictly read-only supporting capability (not a sixth primary mode); and compound execution (`SUP-03`) remains an internal routing capability (never `Mode 7`).
2. **`OD-02` — Bounded Geometric V1 Scope:** Encompasses UI icons, geometric marks, bounded geometric spot graphics, and simple manually arranged static schematics (`Profiles 1–3`), while excluding painterly illustrations, statistical data charts, and automated multi-node graph layout (`Section 15`, `Section 16`).
3. **`OD-03` — Proportional Conditional Gate When No Visual Loop Exists:** Enforces a conditional Tier 3 confirmation gate (`AUTO-03`) solely for high visual-risk tasks (complex `1B` reconstructions, `Profile 2`/`Profile 3` assets or `Mode 3` lockups introducing `<filter>`/`<mask>`/live `<text>`) when `HasVisualLoop` is false, explicitly exempting routine `Profile 1` icons, simple marks, flat `Profile 2` graphics without `<filter>`/`<mask>`/`<text>`, and straightforward `Mode 2`/`Mode 5` edits.
4. **`OD-04` — SVG Interoperability Baselines:** Establishes `Modern Static Baseline` as the default for appropriate `Profiles 2–3` use cases, keeps `Profile 1` strictly `Strict SVG 1.1 Baseline`-compatible, and retains opt-in `Strict SVG 1.1 Baseline` targeting for `Profiles 2–3`.
5. **`OD-05` — Batch Atomicity & Host Honesty:** Establishes `atomic-all` as the preflight default for coordinated batches (`ERR-03`), requires explicit authorization for partial commits (`commit-valid-with-ledger`), enforces `Halt-Before-First-Overwrite`, and strictly prohibits promising OS-level rollback or commit atomicity beyond actual host filesystem capabilities.
6. **`OD-06` — Standalone SVG Editing Only:** Restricts V1 direct editing strictly to standalone SVG XML files/snippets; surgical in-place editing inside `.tsx`, `.vue`, and `.html` host files is deferred post-V1 (`Section 16`).
7. **`OD-07` — Workspace-Contained Sprite Preservation:** Preserves explicitly referenced, workspace-contained sprite links (`<use href="sprites.svg#id">`) in existing projects under strict path containment (`SAFE-07`), transitive `SAFE-01..05` validation (`SAFE-05`, `PRES-01`), zero network/remote resolution, and explicit `VER-03` waiver disclosure when isolated renderers block local file reads.

---

## 20. Requirement Index and Traceability Matrix

| ID Range | Category | Count | Primary Principle Traceability (`A`, `B`, `C`) | Primary Verification Method |
| :--- | :--- | :---: | :--- | :--- |
| `MODE-01` – `MODE-05` | Five Primary Operating Modes | 5 | **A** (Craft, preservation, set consistency, defect triage), **B** (5-mode focus), **C** (Multi-input synthesis) | Mode Routing, Diff & Ledger Checks |
| `SUP-01` – `SUP-04` | Supporting Capabilities & Authorized Operations | 4 | **A** (Safe optimize, read-only audit, exemplar/token fidelity), **B** (Non-mode discipline), **C** (Compound routing) | Optimization, Audit, Compound & Brownfield Suites |
| `VIS-01` – `VIS-04` | Visual Analysis & Pre-Emission Planning | 4 | **A** (Observable planning, geometric reconstruction, legibility, transparency) | Structural Bounds & Visual Comparison |
| `ENG-01` – `ENG-16` | SVG Engineering Standards | 16 | **A** (Correct XML, geometry, paint, typography, a11y), **C** (Cross-renderer portability) | XML Parser, Static Geometry & Render QA |
| `QUAL-01` – `QUAL-03` | Craft & Set Consistency | 3 | **A** (Visual fidelity, balanced optical craft, contrast, set coherence) | Layers 3–4 Craft, Contrast & Contact-Sheet QA |
| `AUTO-01` – `AUTO-04` | Autonomy & User-Control Gates | 4 | **A** (Preserving asset integrity & proportional risk gating), **B** (Low-friction defaults), **C** (Meta-Consumer handling) | Adversarial Gate, `OD-03` & Scope Refusal Tests |
| `ERR-01` – `ERR-03` | Error Handling & Batch Isolation | 3 | **A** (Fail-closed integrity & preflight isolation), **C** (Host-realistic atomicity & feature gaps) | Fault Injection & Batch Preflight Tests |
| `PORT-01` – `PORT-04` | Cross-Platform Portability | 4 | **B** (Zero mandatory runtime deps), **C** (6-axis host neutrality & optional exports), **A** (Bounded visual refinement) | Multi-Profile Capability Matrix Tests |
| `EXEC-01` – `EXEC-04` | Execution Discovery & Qualification | 4 | **B** (Zero wasted probes, no silent installs), **C** (OS-neutral engine qualification) | Sandbox & Degraded-Engine Traces |
| `SAFE-01` – `SAFE-07` | Security & Parser/Preview Hardening | 7 | **A** (Production-safe engineering & non-disguised vectors), **C** (Host sandbox safety across `EXEC=None`/`InteractiveDOM`) | XXE, DoS, XSS, SSRF & Path Adversarial Suite |
| `PRES-01` – `PRES-04` | Preservation & Write Safety | 4 | **A** (Contract & sprite preservation), **C** (Capability-scoped write safety & advisories) | Baseline Diff, Sprite & Write-Safety Tests |
| `INP-01` – `INP-03` | Input Integrity & Conflict Resolution | 3 | **A** (Encoding/diagnostics, ambiguity gating, conflict rules), **C** (Strict SVG intake) | Ingestion, Conflict & Confidence Tests |
| `OUT-01` – `OUT-04` | Output Expectations & Manifests | 4 | **A** (Complete profile-compliant outputs), **B** (Clean unified manifests), **C** (Host-adaptive delivery) | Profile Compliance, Truncation & Ledger Tests |
| `VER-01` – `VER-06` | Verification Process Gates | 6 | **A** (Post-artifact multi-layer verification), **C** (Capability-aware syntax, render, batch & diff checks) | Post-Edit Currency & Visual QA Tests |
| `RPT-01` – `RPT-06` | Evidence-Gated Delivery Reporting | 6 | **A** (Honest diagnostic reporting), **B** (Concise plain-English UX), **C** (Capability-gap disclosure) | Claim-Inflation & Disclosure Audits |
| **Total** | **15 Requirement Families** | **77** | **Full Principles A, B, and C Coverage** | **Traceable Across Section 17.2 Matrix** |

*Detailed ID Inventory:*
- **Primary Modes:** `MODE-01`, `MODE-02`, `MODE-03`, `MODE-04`, `MODE-05`
- **Supporting Capabilities:** `SUP-01`, `SUP-02`, `SUP-03`, `SUP-04`
- **Visual Analysis:** `VIS-01`, `VIS-02`, `VIS-03`, `VIS-04`
- **SVG Engineering:** `ENG-01`, `ENG-02`, `ENG-03`, `ENG-04`, `ENG-05`, `ENG-06`, `ENG-07`, `ENG-08`, `ENG-09`, `ENG-10`, `ENG-11`, `ENG-12`, `ENG-13`, `ENG-14`, `ENG-15`, `ENG-16`
- **Quality Craft & Consistency:** `QUAL-01`, `QUAL-02`, `QUAL-03`
- **Autonomy & Control:** `AUTO-01`, `AUTO-02`, `AUTO-03`, `AUTO-04`
- **Error Handling:** `ERR-01`, `ERR-02`, `ERR-03`
- **Portability:** `PORT-01`, `PORT-02`, `PORT-03`, `PORT-04`
- **Execution Capabilities:** `EXEC-01`, `EXEC-02`, `EXEC-03`, `EXEC-04`
- **Safety:** `SAFE-01`, `SAFE-02`, `SAFE-03`, `SAFE-04`, `SAFE-05`, `SAFE-06`, `SAFE-07`
- **Preservation:** `PRES-01`, `PRES-02`, `PRES-03`, `PRES-04`
- **Input Handling:** `INP-01`, `INP-02`, `INP-03`
- **Output Expectations:** `OUT-01`, `OUT-02`, `OUT-03`, `OUT-04`
- **Verification Process:** `VER-01`, `VER-02`, `VER-03`, `VER-04`, `VER-05`, `VER-06`
- **Delivery Reporting:** `RPT-01`, `RPT-02`, `RPT-03`, `RPT-04`, `RPT-05`, `RPT-06`
