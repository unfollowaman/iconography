# ICONOGRAPHY — SVG Engineering & Compatibility Architecture (Phase 2)

**Status:** Phase 2 Specialist Architecture Specification (`svg-eng`, Agent 3)  
**Authoritative Baseline:** [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) — Version 2.0 (`OD-01`–`OD-07` Ratified; `ENG-01`–`ENG-16`, `VIS-01`–`VIS-04`, `QUAL-01`–`QUAL-03`, `PRES-01`–`PRES-04`, `SUP-01`, `SUP-04`, `OUT-02`, `OUT-04`, `AUTO-03`, `AUTO-04`, `ERR-02`, Sections 15–17)  
**Shared Contract:** [`WORKSTREAM_LEDGER.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/WORKSTREAM_LEDGER.md)  
**Stage 0 Reconciliation Baseline:** [`docs/audit/`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_STAGE_0_RECOVERY_AUDIT.md) (`CF-03`, `CF-04`, `CF-07`–`CF-17`, `CF-20`, `CF-22`)  
**Recovered Sources Reconciled (Read-Only):** [`E:\New\svg-engineering.md`](file:///E:/New/svg-engineering.md), [`E:\New\design-language.md`](file:///E:/New/design-language.md), [`E:\New\visual-analysis.md`](file:///E:/New/visual-analysis.md)  
**Cross-Workstream Alignments:** Board `#12`, `#13`, `#16`, `#17`, `#20`, `#21` (`@qa-arch`), `#22` (`@tooling`), `#23`

---

## Scope & Document Authority

This document specifies the **SVG engineering, interoperability, preservation, typography, accessibility, geometry, and static verification architecture** governing three Layer A references (`iconography/references/svg-engineering.md`, `iconography/references/design-language.md`, and `iconography/references/typography.md`) and the SVG engineering rules executed by optional Layer B (`iconography/scripts/svg_audit.py`).

All normative terminology strictly follows Phase 1 v2.0 (`WORKSTREAM_LEDGER.md` §1.4): five primary modes (`Mode 1`–`Mode 5`), four supporting capabilities (`SUP-01`–`SUP-04`), three Asset Profiles (`Profile 1`–`Profile 3`), two interoperability baselines (`Strict SVG 1.1 Baseline` and `Modern Static Baseline`), six orthogonal capability axes (`CORE`, `FS`, `EXEC`, `RENDER`, `VISION`, `PREVIEW`), four Quality Layers, five Delivery Outcome States, `Asset Audit Verdict`, seven Claim Categories, and `RPT-06` severities (`Blocking`, `Major`, `Advisory`). Retired v1.x reporting, capability, and mode labels are banned from new normative specifications.

---

## 1. Reconciled SVG Engineering Architecture

### 1.1 Zero-Duplication Layer A Ownership Boundaries

Per Stage 0 ratified decision `OD-S0-02` and `PHASE_2_PROPOSED_ARCHITECTURE_OUTLINE.md` §2, domain knowledge is partitioned without overlap across Layer A modules (cross-referenced exclusively via `[[doc-id]]` stems):

| Layer A File | Canonical Ownership (SVG Engineering & Style Scope) | Explicitly Excluded (Owned Elsewhere) |
| :--- | :--- | :--- |
| `SKILL.md` | Asset Profile classifier (`Profile 1`–`3`) including `Profile 1` zero-`<text>` / `1–3` char geometric monogram gate (`ENG-13`); conditional load triggers for `typography.md`, `design-language.md` (`SUP-04` in `Modes 1–4` + multi-file `SUP-02`), and `svg-engineering.md`. | Detailed geometry formulas, filter arithmetic, ARIA context matrix, defect checklists, `typography` rules. |
| `references/svg-engineering.md` | `ENG-01`–`ENG-12`, `ENG-15`–`ENG-16`; `OD-04` (`Strict SVG 1.1 Baseline` vs. `Modern Static Baseline`); `VIS-03`, `VIS-04`; `SAFE-04`/`SAFE-06` static output allowlist; `OD-07` workspace sprite rules; `SE-40`–`SE-44` surgical modification (`PRES-02`); CSS cascade & `viewBox`-overflow rules (`MODE-02`); `SE-50`–`SE-61` animation/script preservation (`PRES-01`); `ENG-14` 5-context ARIA matrix; low-level precision/merge rules (`ENG-03`). | Reference observation (`[[visual-analysis]]`), multi-asset style extraction & `DL-*` math (`[[design-language]]`), live `<text>` layout/clearances/script handling (`[[typography]]`), `Optimize` Tier 3 authorization flow (`[[optimize]]`), `Mode 5` repair triage (`[[debug-and-repair]]`), QA states/claims (`[[quality-assurance]]`). |
| `references/design-language.md` | `SUP-04` brownfield exemplar extraction & design-token resolution (`OUT-04` traceability) across `Modes 1–4` and multi-file `Inspect & Audit`; `Style Profile` / `Set Style Contract` (11 categories); `DL-01`–`DL-06` (token input allowed, external DS authoring forbidden); `DL-07`–`DL-09` uncertainty vs. error vs. tolerance & interval overlap; `DL-10`–`DL-17` reconciliation (`DL-13` updated with `SUP-04` Tier 3 gate); `DL-20`–`DL-23` (`DL-22` tonal ramps); `DL-30`–`DL-34` anti-drift (`DL-33` reconciled to `ERR-03` `atomic-all`); `DL-40` adaptation; `DQ-01`–`DQ-12` checks aligned to `VER-05` & `PORT-04`. | Single-reference `[O]/[I]/[R]/[U]` passes (`[[visual-analysis]]`), XML/path/filter syntax (`[[svg-engineering]]`), batch file-staging I/O (`[[batch-generation]]`). |
| `references/typography.md` | Reconstructed strictly for `Profiles 2–3` live `<text>`/`<tspan>` (`ENG-13`), generic font stacks, `0.35em` `dy` vertical centering without `dominant-baseline`, `>= 20%` H / `>= 25%` V clearances, RTL/CJK/Indic script handling, `Profile 1` zero-`<text>` & `1–3` char geometric monogram enforcement, outlined-text preservation (`PRES-02`, `Section 16`), and `Profile 3` `role="graphics-document"` navigable `<text>` binding (`ENG-14`). | General path/gradient/filter geometry (`[[svg-engineering]]`), image transcription (`[[visual-analysis]]`), verification state machine (`[[quality-assurance]]`). |
| `operations/optimize.md` | `SUP-01` authorization workflow: Level 1 (`Hook-Safe Lossless Cleanup`) vs. Tier 3 Level 2 (`Lossy Geometry/Hook Simplification`), `VER-04` visual equivalence requirement, before/after byte-delta reporting. | Defect repair (`[[debug-and-repair]]`); never loaded implicitly by `Mode 5`. |

### 1.2 Engineering Scoping Rule (`SPECIFICATION.md` §8)

All greenfield construction, hygiene, and canonicalization rules (`ENG-01`–`ENG-16`, `SAFE-04`, `SAFE-06`) strictly govern:
1. **Newly authored or reconstructed SVGs** (`Mode 1`, `Mode 4`, static default `Mode 3` variants);
2. **Newly introduced or explicitly modified elements** in `Mode 2`, `Mode 3`, and authorized `Optimize` runs;
3. **Target Confirmed Defect repairs** in `Mode 5`.

Pre-existing untouched regions, unvaried `Mode 3` dimensions, valid unoptimized markup in `Mode 5` (`NO_DEFECTS_FOUND`), `External Coupling Contracts` (`PRES-02`), workspace sprites (`OD-07`), and `PRES-01` animations/scripts/rasters remain preserved intact unless explicitly scoped for change or directly causing a Confirmed Defect.

### 1.3 Stage 0 Conflict Reconciliation Summary

| Stage 0 Conflict | Legacy Defect in `E:\New` | Reconciled Phase 2 Disposition | Governing Authority |
| :--- | :--- | :--- | :--- |
| `CF-03` | `OPT-*` optimization embedded inside `Mode 5` (`debug-and-repair.md`) | `Mode 5` fixes Confirmed Defects only; valid bloated SVGs return capability-qualified `NO_DEFECTS_FOUND` with 0 edits. `SUP-01` moves to `operations/optimize.md`. | `OD-01`, `MODE-05`, `SUP-01` |
| `CF-04` | `design-language.md` restricted to Modes 3–4; `DL-06` rejected token schemas; `DL-50` used `MODE-05` for compound | `design-language.md` loads conditionally for `Modes 1–2` when `SUP-04` exemplars/tokens exist + `Modes 3–4` + multi-file `SUP-02`; `DL-06` allows token consumption & `OUT-04` traceability; `SUP-03` governs compound routing. | `SUP-02`, `SUP-03`, `SUP-04`, `OUT-04` |
| `CF-07` | `svg-engineering.md` §2.3 recommended `<![CDATA[...]]>` inside `<style>` | **Removed & prohibited:** zero raw `<![CDATA[...]]>` in newly authored outputs (prevents HTML5 `</style><script>` parser breakouts); presentation attributes default (`ENG-15`). | `SAFE-04`, `ENG-01`, `ENG-15` |
| `CF-08` | `svg-engineering.md` §2.3 & §10.4 banned all relative file links; `QC-11` required root `viewBox` unconditionally | Preserve validated workspace-contained relative `<use href="sprites.svg#id">` links (`SAFE-07` + transitive `SAFE-01`–`05`); permit pure `<symbol>` sprite outer `<svg>` to omit display `viewBox` when every child `<symbol>` declares positive `viewBox` + valid `NCName` `id`. | `OD-07`, `PRES-01`, `ENG-02`, `SAFE-07` |
| `CF-09` | `svg-engineering.md` §10.4 permitted `data:` raster `<image>` in new SVGs with disclosed reason | **Prohibited:** new/reconstructed SVGs follow strict zero-`data:` (`SAFE-04`) and zero-`<image>` (`SAFE-06`) rules. Existing rasters follow `PRES-01`/`PRES-04`. | `SAFE-04`, `SAFE-06`, `PRES-01`, `PRES-04` |
| `CF-11` | Unconditional `xlink:href` in all new files; flat `Baseline / Flagged / Avoid` compatibility table | Replaced by `OD-04` Profile × Baseline split: `Strict SVG 1.1 Baseline` (`xlink:href`, mandatory `Profile 1`, opt-in `2–3`) vs. `Modern Static Baseline` (`href`, default `Profiles 2–3`). | `OD-04`, `ENG-01`, `ENG-16`, §18 |
| `CF-12` | Unconditional `role="img"` + `<title>` on every standalone SVG (`svg-engineering.md` §2.1–2.2) | Replaced by 5-context `ENG-14` ARIA matrix (neutral omission on unknown standalone files, `aria-hidden="true"` + no `<title>` when decorative, `role="graphics-document"` on `Profile 3` schematics). | `ENG-14` |
| `CF-13` | Blanket ban on CSS `var(--x)` in `svg-engineering.md` §5.1 | `var(--token, #RRGGBB)` permitted strictly under `Modern Static Baseline` when inline CSS-themed token binding is explicitly requested; disallowed in standalone `.svg` and `Strict SVG 1.1`. | `ENG-08`, `SUP-04`, `OD-04` |
| `CF-14` | Legacy rule `SE-45` unconditionally forbade in-place modification | **Superseded (`SE-45` retired):** `PRES-03` permits direct single-file update in `Mode 2`/`Mode 5` when target is unambiguous, non-lossy, `PRES-01`/`PRES-02` compliant, and pre-write validated. | `PRES-03`, `MODE-02`, `MODE-05` |
| `CF-15` | Missing `typography.md`; legacy 15% text slack; no `Profile 1` `<text>` ban | Reconstructed `typography.md` scope from `SPECIFICATION.md` + §7 (`Profile 1` zero `<text>` & `1–3` char monogram max; `Profile 2/3` live `<text>` `>= 20%` H / `>= 25%` V clearances). | `ENG-13`, `OUT-02`, §15, §16 |
| `CF-16` | Legacy `Optimize` `Safe` tier stripped editor metadata/namespaced attributes without asking | `SUP-01` Level 1 (`Hook-Safe Lossless`) preserves `id`, `class`, `data-*`, `aria-*`, comments, and editor namespaces unless Tier 3 authorized. | `SUP-01`, `PRES-02` |
| `CF-17` | Blueprint strictly hidden (`visual-analysis.md` §8) | Internal `BLUEPRINT` retained as scaffold, projecting a concise visible `VIS-01` Pre-Flight Design Plan on Tier 3 pauses, unanchored `Mode 4` pilots, `Profile 3`, and filtered/masked/layered-gradient `Profile 2`. | `VIS-01`, `AUTO-03` |
| `CF-22` | `DL-33` allowed independent item commit/failure inside batches | Superseded by `ERR-03` `Halt-Before-First-Overwrite`: validate-all preflight (`atomic-all` default; `commit-valid-with-ledger` only with explicit authorization). | `ERR-03`, `OD-05` |

### 1.4 Retained Mathematical & Engineering Formulations

All verified vector-math and style-extraction invariants from `E:\New\svg-engineering.md` and `E:\New\design-language.md` are retained with exact Phase 1 v2.0 bindings:

1. **Bézier & Arc Construction (`ENG-04`, `VIS-02`, `svg-engineering.md` §3.2–3.4):**
   - **Quarter-circle cubic handle constant:** For radius $r$, tangent handle length $h = 0.5523 \cdot r$ (exact analytical approximation $\frac{4(\sqrt{2}-1)}{3} \approx 0.55228475$).
   - **Extrema & smoothness invariants:** Place curve nodes strictly at coordinate extrema and inflection points (`VIS-02`), avoiding dense traced polygon/point clouds; smooth joins require collinear opposed handles; sharp corners require non-collinear or zero handles; use `Q` for single-bend arcs without inflection and `C` when curvature reverses (`S`/`T` only immediately following compatible `C`/`S` or `Q`/`T`).
   - **Two-arc `A` full-circle & circular-dot rule (`ENG-04`):** A single elliptical arc `A` whose start and end points coincide degenerates to zero chord and renders invisible across SVG engines. Use `<circle>` primitive where exact (and always use `<circle>` rather than zero-length stroked lines/paths for circular dots); where a `<path>` is required (compound hole or `SUP-04` `<path>`-only brownfield library), emit **two 180° semicircles** with space-separated `0`/`1` arc flags (`A r r 0 0 1 ... A r r 0 0 1 ... Z`). Verify rounding preserves `2r >= chord` (`ENG-03`).
   - **Rounded corner on arbitrary polygon angle (`svg-engineering.md` §3.3):** Given interior angle $\theta$ at a vertex and fillet radius $r$, stop straight edges at offset $d = r / \tan(\theta/2)$ along each leg from the vertex and join with `A r r 0 0 sweep x y`.
   - **Symmetry mirroring:** Locked mirror halves across vertical axis $x = c$ use `transform="translate(2c 0) scale(-1 1)"` (horizontal axis $y = c$: `translate(0 2c) scale(1 -1)`), or explicit mirrored user coordinates.
   - **Compound winding (`ENG-05`, `VIS-04`):** Interior cutouts/holes MUST either declare explicit `fill-rule="evenodd"` or enforce opposing subpath winding directions under `fill-rule="nonzero"`. Never fake transparency using background-colored overlay shapes or checkerboards (`VIS-04`).

2. **Filter Region `3σ + Offset` Formula & `SE-30`–`SE-34` (`ENG-11`, `svg-engineering.md` §6.1):**
   - **Scope Gate:** `<filter>` is **strictly prohibited in `Profile 1`** and permitted only in `Profile 2` and `Profile 3` (always triggering `VIS-01` Pre-Flight Plan, plus `AUTO-03` Tier 3 gate when `HasVisualLoop = false`).
   - **Margin formula:** A Gaussian blur drops below quantization noise beyond $3\sigma$ ($\sigma = \text{stdDeviation}$). For per-axis standard deviations $(\sigma_x, \sigma_y)$ and cumulative offsets $(\Delta x, \Delta y)$:
     $$\text{pad}_{\text{left}} \ge 3\sigma_x + \max(0, -\Delta x), \quad \text{pad}_{\text{right}} \ge 3\sigma_x + \max(0, +\Delta x)$$
     $$\text{pad}_{\text{top}} \ge 3\sigma_y + \max(0, -\Delta y), \quad \text{pad}_{\text{bottom}} \ge 3\sigma_y + \max(0, +\Delta y)$$
     (Conservative symmetric envelope required by `ENG-11`: each side margin $\ge 3 \cdot \max(\sigma_x, \sigma_y) + |\Delta x|\text{ or }|\Delta y|$.)
   - **`objectBoundingBox` conversion:** Express margins relative to pre-transform box `(bbox_W, bbox_H)`: e.g., for retained worked example (`200 × 100` box, `stdDeviation="8"`, `dy="6"`): L/R `24 / 200 = 12%`, Top `(24 - 6) / 100 = 18%`, Bottom `(24 + 6) / 100 = 30%`, yielding expanded region `x="-15%" y="-20%" width="130%" height="155%"` (never accepting default `x="-10%" y="-10%" width="120%" height="120%"` unless it satisfies the formula).
   - **Retained `SE-30`–`SE-34` & `ENG-11` rules:** (`SE-30`) size every filter from formula; (`SE-31`) use `filterUnits="userSpaceOnUse"` on zero-span local bounding boxes (`ENG-09`); (`SE-32`) contain filter output within root `viewBox` (`ENG-02`); (`SE-33`) recheck margins under transforms (which scale `stdDeviation` and region); (`SE-34`) filter smallest semantic sub-group, never whole canvas unless intended; explicitly name every `result` and `in`/`in2`; set `color-interpolation-filters="sRGB"` when brand/exact palette accuracy across `<feFlood>`/`<feBlend>` is required (`ENG-11`); and stay within `TQ-02` resource ceilings aligned with `@security` / `@tooling` (`MAX_FILTER_STD_DEV = 256.0`, `MAX_FILTER_PRIMITIVES = 64`, `MAX_FILTER_AREA_MULTIPLIER = 16.0`).

3. **Zero-Span `objectBoundingBox` Collapse Prevention (`ENG-09`, `svg-engineering.md` §4.4, §5.2–5.3):**
   - SVG evaluates `objectBoundingBox` against the element's **pre-transform local geometric bounding box** (excluding `stroke-width` and evaluated *before* `transform="..."`). Any target element with `local_bbox_width == 0` OR `local_bbox_height == 0` (e.g., horizontal/vertical `<line>`, collinear `<polyline>`/`<polygon>`/`<path>`, even if rotated via `transform`) collapses to a singular zero-area matrix and renders invisible or unmasked!
   - **All 8 governed attributes (`ENG-09`):**

     | Element / Container | Attribute | SVG Default | Zero-Span Collapse Risk | Required Safe Alternative |
     | :--- | :--- | :--- | :--- | :--- |
     | `<linearGradient>`, `<radialGradient>` | `gradientUnits` | **`objectBoundingBox`** | Gradient paint vanishes on horizontal/vertical `<line>` or collinear `<path>` | `gradientUnits="userSpaceOnUse"` with explicit coords, or `<rect>` geometry |
     | `<pattern>` | `patternUnits` | **`objectBoundingBox`** | Pattern fails to tile on 1D geometry | `patternUnits="userSpaceOnUse"` |
     | `<pattern>` | `patternContentUnits` | `userSpaceOnUse` | Collapses if explicitly set to `objectBoundingBox` on zero-span target | Keep `userSpaceOnUse` |
     | `<filter>` | `filterUnits` | **`objectBoundingBox`** | Element disappears completely (`SE-31`) | `filterUnits="userSpaceOnUse"` with explicit `x y width height` |
     | `<filter>` | `primitiveUnits` | `userSpaceOnUse` | Collapses primitives if set to `objectBoundingBox` on zero-span target | Keep `userSpaceOnUse` |
     | `<clipPath>` | `clipPathUnits` | `userSpaceOnUse` | Clips everything out if set to `objectBoundingBox` on zero-span target | Keep `userSpaceOnUse` |
     | `<mask>` | `maskUnits` | **`objectBoundingBox`** | Target disappears silently under default `<mask>` on 1D line/path! | `maskUnits="userSpaceOnUse"` with explicit bounds |
     | `<mask>` | `maskContentUnits` | `userSpaceOnUse` | Mask content collapses if set to `objectBoundingBox` on 1D target | Keep `userSpaceOnUse` |

   - **Gradient invariants (`ENG-09`):** Monotonic `<stop>` offsets (`0 <= offset_i <= offset_{i+1} <= 1`); transparent fades preserve base `#RRGGBB` + `stop-opacity="0"` (never `stop-color="none"`/`"transparent"`); `<radialGradient>` focal point `(fx - cx)² + (fy - cy)² < r²`; use `gradientTransform` for rotated/elliptical `objectBoundingBox` highlights or `userSpaceOnUse` for true angles/shared multi-object gradients.

4. **Clip-First Containment, Safe Masking & Group Compositing (`ENG-10`, `ENG-12`, `ENG-15`):**
   - Prefer `<clipPath>` over `<mask>` for crisp geometric clips. `<clipPath>` ignores `fill-rule`, `stroke`, and `opacity`, computes the boolean union of its children, and forbids child `<g>` elements in SVG 1.1 (`ENG-10`). Express interior holes inside a `<clipPath>` using a single compound `<path clip-rule="evenodd">` (or opposing `nonzero` winding).
   - Reserve `<mask>` for soft/gradient-alpha fades (`Profiles 2–3`) using `#ffffff`/`#000000` luminance definitions by default (`mask-type="alpha"` only under verified `Modern Static Baseline` targets).
   - `ENG-12` / `ENG-15`: Use element/group `opacity` for unified non-overlapping translucency (`fill-opacity`/`stroke-opacity` only when independent channels are intended and sibling/stroke-over-fill overlap seams are absent). **Never** blindly hoist non-inherited compositing/effect attributes (`opacity`, `filter`, `clip-path`, `mask`) to a parent `<g>` when per-child behavior is intended, and **never** hoist `fill="none"` onto a `<g>` containing `<text>`. Exclude `mix-blend-mode` from all newly authored V1 outputs.

5. **`DL-07`–`DL-09` Interval Overlap, `DL-22` Tonal Ramps & `SUP-04` Brownfield Extraction (`design-language.md`):**
   - **Three-way epistemic split (`DL-07`–`DL-09`):**
     - *Uncertainty:* Qualitative precision assessment of a raster/inferred estimate (from evidence tag `[O]`/`[I]`/`[R]`, `n/N`, blur, spread). Judged, never stored as arithmetic tolerance.
     - *Estimation Error:* True difference between estimate and ground truth (unknowable on raster sources; never used in checks).
     - *Estimation Tolerance (`± tol`):* Maximum permitted deviation between an output metric and an estimated profile rule (`acceptance region = [v - tol, v + tol]`). Exact values parsed from SVG exemplar markup (`SUP-04`, `[O]`) carry **zero tolerance** (`± 0`). Rules lacking justified tolerance (`DL-08`: single occurrence, `[R]`/`[U]`, blurred raster, no heuristic) are NOT numerically compared—evaluated visually via `HasVisualLoop` and never widened post-hoc.
     - *Interval Overlap (`DL-09`):* Two normalized numeric rules $(v_1 \pm t_1)$ and $(v_2 \pm t_2)$ are mutually compatible iff $|v_1 - v_2| \le t_1 + t_2$ (exact value $t = 0$). Compatible rules intersect at $[\max(v_1-t_1, v_2-t_2), \min(v_1+t_1, v_2+t_2)]$. Disjoint intervals constitute a contradiction resolved via `DL-15` priority (never averaged/blended outside overlap!).
   - **`SUP-04` Brownfield Exemplars & Token Alignment (`CF-04`, `OUT-04`):**
     - `design-language.md` extracts exact exemplar metrics (`viewBox`, live-area inset, stroke weight, cap/join, corner radius, primitive-vs-`<path>` convention, fill/stroke paradigm, color binding, attribute style) across `Modes 1–4` and multi-file `SUP-02` audits **without mutating exemplar files**.
     - **Inconsistent exemplar gate (`DL-13` updated):** Conflicting core parameters (`viewBox`, stroke weight) across brownfield exemplars trigger Autonomy Tier 3 disambiguation (Meta-Consumer `BLOCKED_PRECONDITION`), adopting and disclosing the dominant majority grammar only when explicitly authorized.
     - **Token consumption (`DL-06` updated + `OUT-04`):** While authoring standalone external design systems remains out of scope (`Section 16`), consuming supplied color/numeric tokens is in-scope: resolve tokens statically to `#RRGGBB` / numeric values in standalone `.svg` files (emitting `OUT-04` Token Traceability Summary mapping each attribute back to source token ID), or bind `var(--token, #RRGGBB)` only when inline CSS theming is requested under `Modern Static Baseline`.
     - **Tonal ramp invariance & optical grammar (`DL-22`, `QUAL-02`):** Recolouring extracts relational offsets from mid-tone (lightness delta, saturation delta, hue-shift direction toward shadow/highlight) and applies identical relational steps to new mid-tones while checking `QUAL-02` contrast (`>= 3:1` icon / `>= 4.5:1` schematic text). Across crafted geometry, preserve discrete stroke-weight tiers, matching corner-radius grammar, equal concentric arc spacing (`R_outer = R_inner + gap`), true coordinate symmetry, and optical safe-area centering on asymmetric silhouettes (e.g., shifting triangle visual centroids rather than relying solely on raw bbox centers).
     - **Reconciled `DL-23` / `DL-33` / `DL-50` / `DQ-01`–`12` rules:** (`DL-23`) container enlargement to absorb `ENG-13` `>= 20%` H / `>= 25%` V text clearances is permitted only when container size is not Invariant (`MODE-02`/`MODE-03` `viewBox` rules); (`DL-33`) independent per-item commits are superseded by `ERR-03` `Halt-Before-First-Overwrite` (`atomic-all` default; authorized `commit-valid-with-ledger`); (`DL-50`) compound execution routes through `SUP-03` (never legacy `MODE-05`/`MODE-02` ID collisions); (`DQ-01`–`12` & `DL-60`–`63`) align verification terminology strictly to `VER-05` (`structurally-batch-checked` vs. `batch-verified`) and `PORT-04` finite refinement stop (`REFINEMENT_LIMIT_REACHED`).

### 1.5 Corrected Authoring Defaults (Fixing Stage 0 Conflicts)

1. **Zero Raw `<![CDATA[...]]>` & Presentation-First Styling (`SAFE-04`, `ENG-15`, `CF-07`):** Never wrap `<style>` inside `<![CDATA[...]]>`. Newly authored outputs use presentation attributes by default (`ENG-15`), hoisting only safely inheritable paint attributes (`fill`, `stroke`, `stroke-width`, `stroke-linecap`, `stroke-linejoin`) to logical `<g>` parents. Where an explicit `<style>` block is authorized (`Modern Static` inline theming or adaptive media queries), emit polyglot-safe CSS free of raw `<![CDATA[`, `<`, `>`, or unescaped `&`.
2. **Zero-`data:` & Zero-`<image>` in New Outputs (`SAFE-04`, `SAFE-06`, `CF-09`):** Newly authored or reconstructed SVGs (`Mode 1`, `Mode 4`, new elements in `Modes 2–3`) contain **zero `data:` URIs** and **zero `<image>` elements**. Bitmaps remain input visual references only.
3. **Profile-Scoped `xlink:href` vs. `href` (`ENG-01`, `ENG-16`, `OD-04`, `CF-11`):** Declare `xmlns:xlink="http://www.w3.org/1999/xlink"` **if and only if** `xlink:*` attributes appear in newly authored markup (`ENG-01`). `Profile 1` and opt-in `Strict SVG 1.1 Baseline` targets emit `xlink:href`; default `Modern Static Baseline` `Profiles 2–3` emit `href` (without `xmlns:xlink`).
4. **Strict Color Syntax & Context-Bound Strategy (`ENG-08`, `CF-13`):**
   - Concrete colors strictly use `#RGB`, `#RRGGBB`, or comma-separated `rgb(r, g, b)` paired with explicit `opacity`/`fill-opacity`/`stroke-opacity`/`stop-opacity`.
   - **Forbidden in new outputs:** `#RRGGBBAA`, `#RGBA`, `rgba()`, `hsl()`, `hsla()`, CSS Color 4 (`rgb(r g b / a)`, `oklch()`), `transparent`, `stop-color="none"`.
   - **Posture defaults:** Standalone `.svg` deliverables and multi-color assets default to static concrete hex colors (never blindly flattened to `currentColor`); monochrome/single-hue opacity-duotone UI icons may use `currentColor` when inline CSS-themed usage is specified or matched from `SUP-04` exemplars; `var(--token, #RRGGBB)` is permitted strictly under `Modern Static Baseline` when inline CSS-themed token binding is explicitly requested. Disclose selected color posture in delivery summary (`RPT-05`).
5. **Document Root, Zero `<!DOCTYPE>`, Intrinsic Sizing & `<symbol>` Exemption (`ENG-01`, `ENG-02`, `CF-08`):**
   - Emit UTF-8 well-formed XML, `xmlns="http://www.w3.org/2000/svg"`, zero `<!DOCTYPE>` declarations, zero HTML named entities (`&nbsp;`, `&copy;`, `&mdash;`), zero `--` inside XML comments, and omit `<?xml ...?>` prolog on inline HTML `<svg>` snippets.
   - Standalone display roots declare 4-number `viewBox="minX minY W H"` (`W > 0, H > 0`, origin `0 0` unless polar/radial symmetry), zero root `x`/`y`, omit default `preserveAspectRatio="xMidYMid meet"`, and emit positive numeric `width`/`height` matching the **intended intrinsic display canvas** (equal to `W`/`H` on 1:1 grids like `24×24`, or aspect-proportional CSS pixel dimensions on normalized `[0 0 1 1]` / high-res `[0 0 1000 1000]` grids unless fluid CSS sizing is explicitly requested).
   - Pure `<symbol>` sprite-sheet bundles omit outer display `viewBox` and `width`/`height` provided every child `<symbol>` carries an explicit positive `viewBox` and valid ASCII `NCName` `id` (`ENG-02`).
6. **ASCII CSS-Safe `NCName` IDs & Typed Reference Closure (`ENG-15`):** All newly authored or re-scoped IDs follow `^[A-Za-z][A-Za-z0-9_-]*$` (scoped `<asset-slug>-<purpose>`, globally unique across `Mode 3`/`Mode 4` deliverables, avoiding leading digits/hyphens/underscores and colons), with 100% of `url(#...)`, `href`, `xlink:href`, `aria-labelledby`, `aria-describedby`, `<style>` `#id`, `<mpath>`, `<feImage>`, and preserved SMIL syncbase references resolving to an existing target of compatible semantic type.

---

## 2. Asset-Profile-Specific Construction Rules

### 2.1 Profile Taxonomy (`OD-02`, `OUT-02`, §15, §16)

Every newly authored or derived V1 asset classifies into exactly one explicit Asset Profile:
- **`Profile 1` — `Portable UI Icon & Geometric Mark`:** System/product UI icons, favicons, geometric marks, compact badges, `1–3` character geometric sans-serif brand monograms/emblems.
- **`Profile 2` — `Bounded Geometric Spot Graphic`:** Grid-anchored spot illustrations, badges, empty-state graphics, and short-label lockups built from finite canonical geometric shapes, layered flat/duotone planes, gradients, `<clipPath>`, and optional bounded `<mask>`/`<filter>`.
- **`Profile 3` — `Simple Static Labeled Schematic`:** Finite manually positioned schematic diagrams, callout graphics, and labeled conceptual lockups laid out on an explicit coordinate grid (bounded node/connector topologies).

### 2.2 Construct Allow / Deny Matrix Across Profiles 1–3

| SVG Construct / Rule | `Profile 1` (`Portable UI Icon & Mark`) | `Profile 2` (`Bounded Geometric Spot`) | `Profile 3` (`Simple Static Schematic`) | Authority |
| :--- | :--- | :--- | :--- | :--- |
| **Mandatory / Default Interop Baseline** | **`Strict SVG 1.1 Baseline` (Mandatory)** | **`Modern Static Baseline` (Default)** *(opt-in `Strict 1.1`)* | **`Modern Static Baseline` (Default)** *(opt-in `Strict 1.1`)* | `OD-04`, `ENG-16`, §15 |
| **Canonical Primitives & `<path>`** | **Allowed** (`ENG-04`, `SUP-04` path-only exception) | **Allowed** (finite canonical geometry) | **Allowed** (grid nodes & manual connectors) | `ENG-04`, `VIS-02`, §15 |
| **Flat / Duotone Fills & `<clipPath>`** | **Allowed** (single compound `<path clip-rule>`, no `<g>` child in `Strict 1.1`) | **Allowed** | **Allowed** | `ENG-10`, `VIS-04`, §15 |
| **`<linearGradient>` / `<radialGradient>`** | **Allowed** (SVG 1.1 `cx cy r fx fy`; no `fr`) | **Allowed** (`fr` permitted under `Modern Static`) | **Allowed** (`fr` permitted under `Modern Static`) | `ENG-09`, §15, §18 |
| **`<mask>` (Soft / Alpha Masking)** | **Excluded** (use `ENG-05` cutouts / `<clipPath>`) | **Allowed** (triggers `VIS-01` & unrendered `AUTO-03`) | **Allowed** (triggers `VIS-01` & unrendered `AUTO-03`) | `ENG-10`, `AUTO-03`, §15 |
| **`<filter>` & `<fe*>` Primitives** | **Strictly Forbidden** (vector geometry only) | **Allowed** (`3σ + offset`, `sRGB`; triggers `VIS-01` & unrendered `AUTO-03`) | **Allowed** (`3σ + offset`, `sRGB`; triggers `VIS-01` & unrendered `AUTO-03`) | `ENG-11`, `VIS-01`, `AUTO-03`, §15 |
| **Live `<text>` / `<tspan>`** | **Strictly Forbidden** (`0` `<text>` elements) | **Text-free by default**; allowed for explicit short badge/lockup labels (`ENG-13`; unrendered `AUTO-03`) | **Allowed** (must meet `ENG-13` `>=20%` H / `>=25%` V clearances & fallback stack) | `ENG-13`, `OUT-02`, `AUTO-03`, §15 |
| **Outlined Geometric Text / Monograms** | **`1–3` chars max** simple geometric sans-serif monogram only; `4+` chars -> transition to `Profile 2`/`3` live `<text>` | **Forbidden for `4+` char prose** (use live `<text>` per `ENG-13`; §16 non-goal) | **Forbidden for `4+` char prose** (use live `<text>` per `ENG-13`; §16 non-goal) | `ENG-13`, `AUTO-04`, §16 |
| **Connectors & `<marker>`** | Simple paths (`marker` rarely needed; no `orient="auto-start-reverse"`) | Allowed (SVG 1.1 `marker`; `auto-start-reverse` in `Modern Static`) | **Allowed** (manual routed connectors; `auto-start-reverse` in `Modern Static`) | `ENG-07`, `ENG-16`, §15 |
| **`currentColor` (Monochrome UI)** | **Allowed** when inline CSS-themed usage specified or `SUP-04` matched | **Allowed** for monochrome/duotone inline opt-in | Rare; concrete `#RRGGBB` default | `ENG-08`, §19.1 #2 |
| **CSS `var(--token, #RRGGBB)`** | **Forbidden** (`Strict SVG 1.1 Baseline`) | **Opt-in only** (`Modern Static` + inline CSS-themed request) | **Opt-in only** (`Modern Static` + inline CSS-themed request) | `ENG-08`, `SUP-04`, `OD-04` |
| **ARIA Role (Declared Informative Inline)** | `role="img"` + `aria-label` or `aria-labelledby` (`<title>`) | `role="img"` + `aria-label` or `aria-labelledby` (`<title>`) | **`role="graphics-document"`** (keeps `<text>` navigable; `role="img"` only if whole-summary) | `ENG-14` |
| **`VIS-01` Pre-Flight Plan Trigger** | Only if Tier 3 / `Mode 4` unanchored pilot triggers | **Mandatory** if using `<filter>`, `<mask>`, or layered gradient planes (or Tier 3/pilot) | **Always Mandatory** | `VIS-01`, `MODE-04` |
| **`AUTO-03` Gate (`HasVisualLoop=false`)** | **Exempt** (1-pass execution unless other Tier 3 gate) | **Exempt** if flat; **Gated (Tier 3)** if `<filter>`/`<mask>`/`<text>` or complex `1B` shading | **Gated (Tier 3)** for `1B` & new/lockup live `<text>`/`<filter>`/`<mask>` | `OD-03`, `AUTO-03` |
| **Excluded Art / Layout Domains** | Non-geometric art, `<text>`, `<filter>` | Painterly shading, photo contour trace, `<meshgradient>`, charts, graph layout | Statistical charts (scales/ticks/legends), automated graph routing, painterly art | `OD-02`, §15, §16 |

### 2.3 `VIS-01` Pre-Flight Design Plan & `AUTO-03` Execution Alignment

Aligned with `@core-arch` (`#12` / `#13`), `VIS-01` emits a concise visible **Pre-Flight Design Plan** containing five verifiable fields—`viewBox`, `safe_margin`, `components[]`, `palette_stroke_spec`, and `text_posture`—strictly when any of four conditions holds:
1. Any Autonomy Tier 3 confirmation gate or `Mode 4` unanchored `1–2` pilot gate triggers;
2. Authoring a `Profile 3` `Simple Static Labeled Schematic`;
3. Authoring a `Profile 2` `Bounded Geometric Spot Graphic` using `<filter>`, `<mask>`, or layered gradient planes.

*Non-Blocking Rule (`VIS-01` vs. `AUTO-03`):* When `HasVisualLoop = true` (or when a `1A` `Profile 2` graphic uses layered gradient planes without `<filter>`/`<mask>`/`<text>`), the visible `VIS-01` Pre-Flight Design Plan emits **inline in the same turn** and proceeds immediately to SVG emission without pausing. Only active Tier 3 / `AUTO-03` triggers pause interactive users (or return `BLOCKED_PRECONDITION` to Meta-Consumers).

### 2.4 Profile Transitions & `Section 16` Non-Goal Refusal Boundaries

- **`Mode 3` Lockup & CSS Adaptive Theme Transitions (`MODE-03`, `CR-06`):** Adding a `4+` character wordmark or badge label to a `Profile 1` mark via `Mode 3` `lockup` explicitly transitions the derived variant to `Profile 2` (or `Profile 3` schematic) using `ENG-13` live `<text>` and notifies `AUTO-03` if `HasVisualLoop = false`. Similarly, if a user requests single-file CSS adaptive light/dark theming (`@media (prefers-color-scheme)` inside `<style>`) on a **`Profile 1`** asset, `Mode 3` (`workflows/create-variations.md`) MUST pause at Autonomy Tier 3 (`AUTO-01` §10.1 #4) proposing either a two-file `Strict SVG 1.1 Baseline` light/dark pair OR an explicit upgrade to `Profile 2` (`Modern Static Baseline`), never silently violating `Strict SVG 1.1`.
- **Optical-Size Scale Split (`MODE-03`):** When one variation request spans incompatible minimum-to-maximum scale detail levels (violating `VIS-03` `>= 1.0` CSS px at min size or losing essential silhouette detail), recommend splitting into optical-size sibling variants (`Profile 1` micro `16–24px` vs. `Profile 2` spot `64px+`) rather than cramming unresolvable detail.
- **Hard Scope Exclusions (`AUTO-04`, §16):** Requests demanding photographic auto-tracing, painterly shading, `<meshgradient>`, SMIL/CSS/JS animation authoring, interactive JS widgets, statistical charts, automated multi-node graph layout, arbitrary prose outlining, raster editing, print CMYK/ICC, or direct `.tsx`/`.vue`/`.html` edits (`OD-06`) decline cleanly with valid V1 standalone `.svg` geometric alternatives (`1–3` char geometric monogram or `Profile 2/3` static standalone SVG).

---

## 3. Cross-Renderer Interoperability & Compatibility Matrix (`OD-04`)

Replaces the legacy flat `Baseline / Flagged / Avoid` table in `E:\New\svg-engineering.md` §12.1 with Phase 1 v2.0's profile-scoped dual-baseline model (`OD-04`, `ENG-16`, §18).

### 3.1 Baseline Definitions

- **`Strict SVG 1.1 Baseline`:** Conservative baseline targeting legacy SVG 1.1 rasterizers, email/document processors, and strict cross-tool renderers. **Mandatory** for `Profile 1`; **opt-in** for `Profiles 2–3` when legacy compatibility is requested.
- **`Modern Static Baseline`:** Baseline targeting evergreen web browsers and modern static vector rasterizers. **Default** for `Profiles 2–3`.

### 3.2 Complete Compatibility Matrix (New & Modified Markup)

| Feature / Construct | `Strict SVG 1.1 Baseline` (`Profile 1` Mand. / `2–3` Opt-In) | `Modern Static Baseline` (`Profiles 2–3` Default) | Fallback / Engineering Equivalent Under `Strict SVG 1.1` | Governing Req |
| :--- | :--- | :--- | :--- | :--- |
| Core shapes (`svg`, `g`, `defs`, `use`, `symbol`, `title`, `desc`, `rect`, `circle`, `ellipse`, `line`, `polyline`, `polygon`, `path`) | **Permitted** (`<clipPath>` flat; `<mask>` luminance in `2–3` only) | **Permitted** | N/A | `ENG-04`, `ENG-10`, §15 |
| Resource link attribute | **`xlink:href` only** (`xmlns:xlink` declared on `<svg>`) | **`href` permitted** (`xmlns:xlink` omitted unless `xlink:*` present) | Emit `xlink:href` + `xmlns:xlink` | `OD-04`, `ENG-01`, `ENG-16` |
| Paint & opacity | Presentation attributes; `#RGB`, `#RRGGBB`, `rgb(r,g,b)` + `opacity`/`*-opacity` | Same + optional `var(--token, #RRGGBB)` strictly when inline CSS theming requested | Resolve tokens statically to `#RRGGBB` (`OUT-04`) | `ENG-08`, `ENG-15`, `SUP-04` |
| Inline `<style>` block | **Discouraged / Excluded** (`ENG-15`); presentation attributes required *(Profile 1 adaptive light/dark CSS request pauses Tier 3 per `CR-06`)* | **Opt-in only** for explicit inline CSS theming / `@media (prefers-color-scheme)` (`MODE-03`); **zero `<![CDATA[...]]>`** | Separate light/dark `.svg` file pair (`MODE-03`) + presentation attrs | `ENG-15`, `MODE-03`, `SAFE-04` |
| `paint-order` (stroked text/shapes) | **Excluded** | **Permitted** (`Profiles 2–3`) | Dual stacked elements (stroked element behind filled element) | `OD-04`, `ENG-16`, §7.1 |
| `vector-effect="non-scaling-stroke"` | **Excluded** | **Permitted** (`Profiles 2–3`) **only** if min render scale declared for `ENG-02` overhang math | Bake transformed geometry / uniform coordinates | `ENG-16`, `ENG-02`, §12.1 |
| `<marker orient="auto-start-reverse">` | **Excluded** | **Permitted** (`Profiles 2–3`) | Separate start and end `<marker>` definitions (`orient="auto"`) | `OD-04`, `ENG-16`, §18 |
| `<feDropShadow>` | **Excluded** (`Profile 1`: all `<filter>` banned) | **Permitted** (`Profiles 2–3`; sized `3σ + offset`) | 5-primitive recipe (`feGaussianBlur` + `feOffset` + `feFlood` + `feComposite` + `feMerge`) or layered gradient fills | `OD-04`, `ENG-11`, §6.3 |
| Standard SVG 1.1 `<filter>` primitives (`feGaussianBlur`, `feOffset`, `feFlood`, `feComposite`, `feMerge`, `feColorMatrix`, `feComponentTransfer`, `feMorphology`) | **Forbidden in `Profile 1`**; **Permitted in opt-in `Profiles 2–3`** (`3σ + offset`, `sRGB`) | **Permitted in `Profiles 2–3`** (`3σ + offset`, `sRGB`) | Layered vector fills/gradients (`svg-engineering.md` §5.4) | `ENG-11`, §15 |
| Heavy procedural `<filter>` (`feTurbulence`, `feDisplacementMap`, `feDiffuseLighting`, `feSpecularLighting`, non-basic `feBlend`) | **Discouraged / Risk-Flagged (`RPT-06`)** (`Profiles 2–3` only if blueprint requires unachievable texture; never `Profile 1`) | **Discouraged / Risk-Flagged (`RPT-06`)** (prefer gradients; costly & renderer-divergent) | Gradient/vector approximation | `ENG-11`, `RPT-06`, §6.2 |
| `<radialGradient fr="...">` | **Excluded** | **Permitted** (`Profiles 2–3`) | Omit `fr`; use `cx cy r fx fy` (`(fx-cx)²+(fy-cy)² < r²`) | `OD-04`, `ENG-09`, §18 |
| `<mask mask-type="alpha">` | **Excluded** (luminance `#fff`/`#000` only in `2–3`; no `<mask>` in `Profile 1`) | **Permitted** (`Profiles 2–3` if modern pipeline targeted) | Luminance mask (`#ffffff` shows, `#000000` hides) or `<clipPath>` | `ENG-10`, §18 |
| `dominant-baseline="central"` / `"middle"` | **Excluded** (combined `dy` prohibited everywhere) | **Discouraged**; use `y` + `0.35em` `dy` **without** `dominant-baseline` (`ENG-13`) | Explicit `y` + `0.35em` `dy` | `ENG-13`, §7.1 |
| `textLength` on `<text>` | **Discouraged / Avoid** (`Profile 1`: `<text>` banned) | **Discouraged / Avoid** (distorts glyphs & masks overflow; use explicit `<tspan>` + `>= 20%` H clearance) | Explicit `<tspan>` placement & clearance margin | `ENG-13`, §7.1 |
| **Global Prohibitions (New Outputs, Both Baselines)** | **Banned:** `<script>`, `on*`, `<foreignObject>`, `<!DOCTYPE>`, `<!ENTITY>`, `<?xml-stylesheet?>`, `<![CDATA[...]]>`, `data:` URIs, `<image>`, remote URLs (`http://`, `https://`, `//`, `file://`, `\\`), `javascript:`/`vbscript:`/`blob:`/`filesystem:`, SMIL (`<animate*>`, `<set>`, `<mpath>`), `<handler>`/`<listener>`, `<meshgradient>`, `conic-gradient()`, `context-stroke`, `context-fill`, `mix-blend-mode`, CSS Color 4 (`oklch()`, space-separated `rgb(r g b / a)`), `#RRGGBBAA`, `#RGBA`, `rgba()`, `hsl()`, `hsla()`, `transparent`, `stop-color="none"`, `enable-background`, `BackgroundImage`/`BackgroundAlpha`, `filterRes`, CSS `clip`, `xml:base`, CSS `transform*`. | | | `SAFE-04`, `SAFE-06`, `ENG-06`, `ENG-08`, `ENG-12`, `ENG-16`, §16 |
| **Pre-Existing Features (`Modes 2, 3, 5`, `SUP-02`)** | Preserved intact per `PRES-01` / `PRES-02` / `OD-07` / `ERR-02` (never stripped silently to satisfy baseline tables). | | | `PRES-01`, `PRES-02`, `ERR-02`, `OD-07` |

### 3.3 Source Correctness vs. Rendered Verification Honesty (`svg-engineering.md` §12.3)

Reading or statically parsing SVG markup never establishes visual or cross-consumer runtime behavior (`VER-02`–`VER-04`, `RPT-04`). Design-editor compatibility (`Illustrator`, `Figma`, `Sketch`, `Inkscape`) is **never** claimed even for `Strict SVG 1.1 Baseline` outputs (`RPT-02`):

| Established by Source / `svg_audit.py` (`Layer 1–2`) | Established ONLY by `HasRenderEngine` + `HasVisualLoop` (`Layer 3–4`) |
| :--- | :--- |
| Strict XML well-formedness & DTD/hazard absence (`XML/parser-checked` vs. `source-syntax-reviewed`) | That the asset actually renders non-empty pixels cleanly (`rendered`) |
| Unique ASCII `NCName` IDs & typed `#ref` / workspace sprite closure | That filter `3σ + offset` margins & strokes avoid clipping in practice |
| `viewBox`, `width`/`height`, zero-span `objectBoundingBox` safety, overhang math | Actual gradient falloff, opacity compositing, and shadow appearance |
| Conformance to `Strict SVG 1.1` vs. `Modern Static` allowlist (`Documented` baseline only) | That fallback text fits without overlap/overflow in real OS fonts (`visually-inspected`) |
| Absence of `mix-blend-mode`, `var()`, full-canvas background rects | Multi-scale legibility (`VIS-03`), cutout transparency on light/dark backdrops (`VIS-04`), & browser parity |

---

## 4. Preservation & Surgical Modification Contract

### 4.1 Surgical In-Place Editing (`SE-40`–`SE-44`) & `External Coupling Contracts` (`PRES-02`)

In `Mode 2`, `Mode 5`, and out-of-scope regions of `Mode 3` / `Optimize`:
- **`SE-40` (Minimal Change Set):** Modify strictly the targeted text spans inside the defined `Change Set` (plus explicitly justified dependent edits, e.g., moving a shadow alongside its target).
- **`SE-41` (Verbatim Character Preservation):** Preserve untouched indentation, line endings (`CRLF`/`LF`), attribute order, quote style (`"` vs `'`), coordinate precision/formatting, XML comments/license headers, unused `<defs>`, namespace prefixes, and proprietary editor namespaces (`inkscape:`, `illustrator:`, `sketch:`, `sodipodi:`) character for character.
- **`SE-42` (Zero Re-Serialization):** **Never** write back parsed XML via `ElementTree.tostring()` or DOM re-serializers—re-serialization alters attribute order, mutates namespace prefixes (`ns0:`), normalizes quotes/precision, and destroys comments/formatting. Layer B parsing (`svg_audit.py`) is strictly read-only (`check`, `outline`, `diff`), while actual file updates apply surgical text-span replacements.
- **`SE-43` (External Coupling Contract Lock):** Unreferenced internal `id` and `class` tokens, `data-*` attributes, ARIA attributes (`role`, `aria-*`), `<title>`, `<desc>`, CSS custom properties, and `viewBox` are **always treated as External Coupling Contracts** and never renamed, merged, reordered, or deleted outside explicit Change Set authorization.
- **`SE-44` (Unambiguous Target Counting):** Enumerate every occurrence matching a target selector/text/color across visible artwork, duplicate/shadow copies, hidden nodes, `<title>`/`<desc>`, and `aria-label` before editing; include duplicates in `Change Set` only when covered by the request.

### 4.2 Replacing Legacy `SE-45` with `PRES-03` Disposition & Write Atomicity

Legacy rule `SE-45` (unconditional refusal to update a target file in place) is **retired and replaced by `PRES-03`**:
- **Permitted Direct Single-File Update (`Mode 2` / `Mode 5`):** Direct in-place update of an explicitly named target `.svg` is permitted **only** when all four conditions hold: (1) target path is unambiguous, (2) edit is non-lossy, (3) `PRES-01` and `PRES-02` preservation invariants hold, and (4) full pre-write validation passes (`svg_audit.py check` + `diff --candidate-stdin` when `EXEC != None`, or complete in-memory checks under `EXEC = None`).
- **Non-Destructive Default (Sibling / Staged / Diff):** `Mode 3` variations (canonical source MUST remain byte-identical), ambiguous edit requests, `Optimize` Level 2 lossy simplifications, and multi-file batches default to non-destructive sibling outputs (`<stem>-<descriptor>.svg` or `OUT-03` deterministic kebab-case), isolated staging, or proposed diffs unless bulk overwrite is explicitly authorized at Autonomy Tier 3 (`>= 2` files).
- **Capability-Scoped Commit (`PRES-03`, `ERR-03`):**
  - `EXEC = WorkspaceWritable + FS = ReadWrite`: stage and commit via `svg_stage.py` using same-directory temp write + `os.replace()` (reporting honest `per-file-os-replace-only` guarantee; never claiming multi-file OS crash atomicity).
  - `EXEC != WorkspaceWritable + FS = ReadWrite`: read full baseline, validate completely in memory prior to issuing a single scoped host `FS` write, and verify via post-write read-back diff (explicitly disclosing host-`FS` atomicity reliance without fabricating hashes).

### 4.3 CSS Cascade Precedence Contract (`MODE-02`)

Color, fill, stroke, visibility, and sizing edits in existing SVGs MUST inspect the full CSS cascade before editing:
1. **Precedence hierarchy:** `<style>` `!important` > inline `style=""` `!important` > inline `style=""` declarations > `<style>` selector rules (`#id` > `.class`/attr > element specificity, later source order wins) > presentation attributes on target element > inherited attributes/styles from ancestor `<g>` / `<svg>` (`currentColor` inherits computed CSS `color`).
2. **Edit-in-existing-form rule (`svg-engineering.md` §13.2 + `MODE-02`):** Apply edits in the syntax layer that actually governs the rendered value—never emit a presentation attribute `fill="#..."` that remains silently shadowed by an active `style="fill:..."` or `<style>` class rule. If a `<style>` rule matches multiple elements beyond the `Change Set`, split out a scoped selector/rule rather than mutating shared sibling appearance unintentionally.

### 4.4 `viewBox`-Overflow Tier 3 Gate (`MODE-02`)

Whenever an authorized `Mode 2` modification (e.g., doubling `stroke-width`, changing `stroke-linecap` to `square`, adding acute miter corners, shifting position, widening text, or enlarging filter `stdDeviation`) pushes any geometry, stroke half-width, `square`-cap `√2` overhang, miter spike, or filter bounds outside a preserved `viewBox`:
- **Pause at Autonomy Tier 3** (Meta-Consumer: fail closed as `BLOCKED_PRECONDITION`) unless `viewBox` expansion was already authorized in the prompt;
- Present two explicit choices: **(a)** expand `viewBox` (and proportional intrinsic `width`/`height` where 1:1) to contain the modified artwork, OR **(b)** scale/inset target geometry to fit within the preserved `viewBox` safe margin.

### 4.5 `PRES-01` Hazard Quarantine, `SE-50`–`SE-61` & `PRES-04` Advisories

1. **Active/Remote Hazards (`<script>`, `on*`, `javascript:`, `<foreignObject>`, SMIL, `<handler>`/`<listener>`, `<?xml-stylesheet?>`, external URLs / CSS `@import`, `<![CDATA[...]]>`, SVG-smuggling/unverified `data:`):**
   - **Preview Quarantine (`SAFE-03`):** Never mount raw hazard-retaining or unaudited SVGs into `InteractiveDOM` or echo them into `PassiveArtifact` panels. When `EXEC != None` and `HasRenderEngine`, inspect only via ephemeral `svg_preview_sanitize.py` output (`rendered [sanitized-copy]` / `visually-inspected [sanitized-copy]`, capping Outcome State at `VERIFIED_WITH_CAPABILITY_GAPS`); when `EXEC = None`, emit `PREVIEW_BLOCKED_UNSAFE` (`+ SECURITY_UNVERIFIED_NO_PARSER`).
   - **Workflow Handling (`PRES-01`, `SE-57`–`SE-61`):** In read-only `Inspect & Audit` (`SUP-02`), report all hazards with pinpoint `RPT-06` findings and `HAZARD_DETECTED` / `DEFECTS_AND_HAZARDS` verdict without pausing for edit consent. In mutating workflows (`Modes 2, 3, 5`, `Optimize`), preserve untouched by default and pause at Tier 3 (`BLOCKED_PRECONDITION` for Meta-Consumers) before stripping/modifying hazards; `Mode 3` variants default to static `SAFE-04` outputs unless hazard retention is explicitly authorized.
2. **Pre-Existing Animation Preservation (`SE-50`–`SE-56`, `SE-58`, `ERR-02`):** Preserve SMIL elements (`<animate*>`, `<set>`, `<mpath>`) and CSS animation/transition/transform-origin/transform-box rules, IDs, targets, tree order, initial values, and unmerged `<defs>` intact unless explicitly targeted. Disclose `ERR-02` that single-frame static inspection does not verify motion.
3. **`Mode 3` Canonical-Defect Gate (`MODE-03`):** Malformed unparseable XML halts cleanly (`BLOCKED_PRECONDITION` / `TYPE_MISMATCH`); non-hazard Confirmed Defects on the canonical source affecting derived variants (clipped `viewBox`, dangling `#ref`, invalid path syntax) pause at Tier 3 offering `Mode 5` canonical repair vs. variant-only fix vs. verbatim inheritance.
4. **Embedded Raster & Metadata Privacy Advisory (`PRES-01`, `PRES-04`):** `EXEC`-verified benign raster `<image>` (`data:image/png|jpeg|webp` free of SVG smuggling) is preserved as a non-quarantine asset and surfaced as an `Advisory` (`PRES-04`) reporting exact byte share (`EXEC != None`) or presence/approximate share (`EXEC = None`) alongside local export-path metadata risks, offering opt-in cleanup without silent deletion.

### 4.6 `OD-07` Workspace-Contained Sprite Preservation (`SAFE-05`, `SAFE-07`, `VER-03`)

Explicitly referenced relative workspace sprite links (`<use href="sprites.svg#id">` or `xlink:href="sprites.svg#id"`) in existing projects are **preserved without spurious stripping prompts** provided ALL four checks pass:
1. **Zero network/protocol schemes:** Reject `http://`, `https://`, `//`, `file://`, UNC `\\...`, `javascript:`, `data:`, etc.
2. **`SAFE-07` Containment & Reparse-Point Guard:** Normalized relative target stays strictly inside `--workspace-root`, excludes `.git/` and OS reserved device names, and (when `EXEC != None`) passes `os.path.realpath()` containment + `os.lstat()` symlink AND Windows NTFS junction (`os.path.isjunction()` / `FILE_ATTRIBUTE_REPARSE_POINT`) rejection across path ancestors (per `@tooling` `#22`). Under `EXEC = None`, perform strict lexical containment and disclose host-`FS` symlink reliance.
3. **Transitive `SAFE-01`–`SAFE-05` Sprite File Audit:** Under `EXEC != None`, parse and audit every referenced workspace sprite file within calibrated `TQ-02` ceilings (`MAX_SPRITE_BYTES = 2 MiB`, `MAX_SPRITE_FILES = 16`, `MAX_SPRITE_HOPS = 4`, `MAX_SPRITE_TOTAL_BYTES = 8 MiB`), enforcing `DTD_FORBIDDEN`, `SAFE-05` evasion scanning, cross-file `CIRCULAR_REFERENCE` detection, and compatible `#id` target existence (`<symbol>`/`<g>`/graphic element). Under `EXEC = None`, emit `SECURITY_UNVERIFIED_NO_PARSER` (`SAFE-05`) on unverified external sprite targets.
4. **`VER-03` Render Waiver:** When an isolated verification renderer blocks local file reads (`SAFE-03`), waive external sprite non-empty render failure and explicitly disclose the external-ref render gap rather than deleting or marking valid workspace sprite links defective.

### 4.7 Strict `Mode 5` (`MODE-05`) vs. `Optimize` (`SUP-01`) Separation

- **`Mode 5` (`MODE-05`):** Diagnoses and fixes strictly **Confirmed Defects** in strict dependency order: (1) encoding/XML/root/`xmlns`/`viewBox`, (2) `DTD_FORBIDDEN` (only if literal W3C strip authorized) / structural DoS / cyclic `#ref`, (3) dangling or type-mismatched `#ref`, (4) geometry/path syntax/arc flags/inverted winding/`objectBoundingBox` zero-span/filter `3σ + offset`/invalid color or CSS/`<text>` overlap/clipping. Valid bloated SVGs (`unused <defs>`, single-child `<g>`, `.0` noise, no-op transforms, unused `xmlns:xlink`, editor namespaces, pre-existing valid transform nesting `> 2`) remain **byte-identical** and return capability-qualified `NO_DEFECTS_FOUND`.
- **`Optimize` (`SUP-01`, `operations/optimize.md`):** Executes **only** upon explicit cleanup/minification request:
  - *Level 1 — Hook-Safe Lossless Cleanup:* Removes dead internal `<defs>` (after full `ENG-15` + CSS + script + SMIL reference scan), single-child attributeless wrapper `<g>` tags, trailing `.0` numeric bloat, no-op identity transforms (`translate(0 0)`), and inter-element whitespace outside `<text>` (`xml:space="preserve"` preserved)—while **strictly preserving** `id`, `class`, `data-*`, `aria-*`, `<title>`, `<desc>`, XML comments, and proprietary editor namespaces (`CF-16`).
  - *Level 2 — Lossy Geometry/Hook Simplification:* Coordinate precision re-rounding (`ENG-03`), path simplification, merging identical-paint adjacent paths/defs, or stripping comments/DOM hooks/editor metadata requires **explicit Tier 3 authorization** + `VER-04` visual equivalence check (or explicit unrendered-fidelity disclosure when `HasVisualLoop = false`).

---

## 5. Typography & Accessibility Architecture (`references/typography.md` Reconstruction)

### 5.1 Strict Provenance Constraint (`Zero Invented Rules`)

Because the original `typography.md` was unrecovered (`docs/audit/PHASE_2_STAGE_0_RECOVERY_AUDIT.md` §5, §9 #3), `iconography/references/typography.md` is reconstructed **exclusively** from authoritative Phase 1 v2.0 rules (`ENG-13`, `ENG-14`, `QUAL-02`, `AUTO-03`, `AUTO-04`, `EXEC-03`, `PRES-02`, `RPT-03`, §15, §16) and verified excerpts in `E:\New\svg-engineering.md` §7 and `E:\New\visual-analysis.md` §3.6—introducing **zero** invented `TY-*` or `TQ-*` thresholds or unverified font lists.

### 5.2 Profile Scoping & Monogram Gate (`ENG-13`, §15, §16)

1. **`Profile 1` (`Portable UI Icon & Geometric Mark`):**
   - **Zero live `<text>`, `<tspan>`, or `<textPath>` elements permitted.**
   - Geometric vector marks/monograms constructed from clean primitives/paths are strictly bounded to **`1–3` simple geometric sans-serif characters** (preserving `VIS-03` stroke-weight & counter-aperture legibility on compact icon grids).
   - Requests for **`4+` character wordmarks** or typographic badges transition explicitly to `Profile 2` or `Profile 3` using portable live `<text>` (`ENG-13`, `MODE-03` lockup rule).
   - Requests for arbitrary multi-word prose outlining decline under `Section 16` / `AUTO-04` (offering portable live `<text>` in `Profile 2`/`Profile 3`, or a `1–3` char geometric monogram in `Profile 1` via Tier 3 confirmation).
2. **`Profile 2` (`Bounded Geometric Spot Graphic`):** Text-free by default; short badge/wordmark labels explicitly requested follow full `ENG-13` live `<text>` rules (and trigger `AUTO-03` Tier 3 gate when `HasVisualLoop = false`).
3. **`Profile 3` (`Simple Static Labeled Schematic`):** Live `<text>`/`<tspan>` labels in-scope (`ENG-13`; always emits visible `VIS-01` Plan and triggers `AUTO-03` when `HasVisualLoop = false`).

### 5.3 Live `<text>` / `<tspan>` Determinism (`ENG-13`, `svg-engineering.md` §7.1, `QUAL-02`)

Every live `<text>` element in `Profile 2` or `Profile 3` MUST obey all ten structural invariants:
1. **Cross-platform fallback stack:** `font-family` MUST end in a generic family (`sans-serif`, `serif`, `monospace`). Zero `@font-face`, zero `@import`, zero remote font URLs, zero embedded font `data:` URIs (`SAFE-04`), and zero SVG `<font>` elements (§16).
2. **Unitless sizing & no `textLength`:** `font-size` MUST be unitless user units; `font-weight` numeric; avoid `textLength` (distorts glyph spacing and masks overflow).
3. **Whitespace trimming:** Trim leading/trailing XML formatting whitespace and indentation newlines inside `<text>` and `<tspan>` so centered labels never shift asymmetrically; apply `xml:space="preserve"` only when intentional interior spacing runs are needed (`svg-engineering.md` §7.1).
4. **Explicit multi-line positioning:** SVG does not wrap text automatically. Emit separate `<text>` elements or `<tspan>` children with **explicit `x` and `y`/`dy` coordinates** per line.
5. **Explicit anchor & calibrated vertical centering (`No dominant-baseline` combo):** Always declare explicit `text-anchor` (`start` | `middle` | `end`). Center vertically via explicit baseline `y` + calibrated `dy` (`~0.35em`, i.e., `y = box_center + 0.35 * font-size` for Latin cap-height centering) and **strictly forbid combining `dy` with `dominant-baseline="central"` or `"middle"`** (which double-shifts baselines between browser engines and SVG 1.1 static rasterizers). Confirm visually when `HasVisualLoop` exists.
6. **Mandatory clearances (`CF-15`, superseding legacy `15%` slack):**
   - **Horizontal clearance:** `>= 20%` of estimated label width inside enclosing container/card/`viewBox` bounds (plus extra slack for RTL/wide scripts).
   - **Vertical clearance:** `>= 25%` of `font-size` above cap-height AND `>= 25%` of `font-size` below descender baseline to absorb cross-OS font metric variance (reconciling `DL-23` container enlargement when container size is not Invariant).
7. **Script, RTL & complex shaping (`ENG-13`, `visual-analysis.md` §3.6, `svg-engineering.md` §7.1):** Never assume mixed-script runs share one font metric; tag non-default languages with `xml:lang`. For RTL scripts (Arabic/Hebrew), set `direction="rtl"` (and `unicode-bidi` on mixed bidirectional text), noting `text-anchor="start"` anchors the right edge under RTL, and expand horizontal padding. For wide CJK em-boxes and complex Indic/Devanagari conjuncts/vowel signs (matras), never split conjunct clusters across `<tspan>` nodes and allocate additional horizontal and vertical margin beyond the `20%`/`25%` floor.
8. **Contrast & paint safety (`QUAL-02`, `ENG-15`):** Maintain `>= 4.5:1` WCAG contrast between concrete text fill and concrete background (`QUAL-02`), keep text nodes above background containers in their own semantic `<g>` or labeled ID, and **never** inherit `fill="none"` from a parent `<g>`.
9. **Stroked & shadow text (`OD-04`, §7.1):** Under `Strict SVG 1.1 Baseline`, render stroked text as two stacked `<text>` elements (stroked behind filled) and text shadows via offset low-opacity duplicate `<text>` behind the main label; under `Modern Static Baseline`, `paint-order="stroke fill"` is permitted. Include shadow/duplicate nodes in `Mode 2` `Change Set` checks (`SE-44`).
10. **Existing outlined text (`PRES-02`, §7.1):** Never silently convert pre-existing outlined glyph paths back to live `<text>`. When an edit targets text that is pre-outlined in an existing SVG, pause at Tier 3 (`MODE-02`, §16).

### 5.4 Five-Context Accessibility Semantics (`ENG-14`, `CF-12`)

The canonical 5-context `ENG-14` matrix lives in `references/svg-engineering.md` (ensuring text-free `Profile 1` runs enforce `ENG-14` without loading `typography.md`), while `references/typography.md` cross-links `[[svg-engineering]]` and enforces Context 2 (`role="graphics-document"`) for live `<text>` schematics plus monogram/outlined-run label bindings:

| Asset Context | Required Root & Child Accessibility Markup | Prohibited / Guard Rule |
| :--- | :--- | :--- |
| **1. Declared Informative Inline (`Profile 1` / `Profile 2`)** | `role="img"` + `aria-label="..."`, **OR** `<title id="...">` referenced by `aria-labelledby="..."` (+ optional `<desc id="...">` via **`aria-describedby="..."`**) | **Never** reference `<desc>` inside `aria-labelledby` (causes screen readers to announce long description as accessible name). |
| **2. Declared Informative Inline Schematic (`Profile 3` with live `<text>`)** | Prefer **`role="graphics-document"`** (or `aria-labelledby` / `aria-describedby` **without** `role="img"`) so child `<text>` labels remain navigable | Apply `role="img"` **only** when `<title>`/`<desc>` intentionally summarizes the whole graphic as an opaque atomic image. |
| **3. Declared Decorative (or inside labeled `<button>` / `<a>`)** | `aria-hidden="true"` (+ `focusable="false"` strictly in inline HTML contexts where legacy focus suppression applies) | **Omit `<title>`** to prevent screen-reader double-announcement and unwanted browser hover tooltips. |
| **4. Unknown Context / Raw Standalone `.svg` File** | Neutral root: **omit** `aria-hidden`, `role`, and `<title>` by default | Lets integrating `<img alt>` or host component own accessibility semantics (replaces legacy unconditional `role="img"` + `<title>`). |
| **5. Existing SVGs (`Modes 2, 3, 5`, `SUP-02`)** | Preserve existing `role`, `aria-*`, `<title>`, `<desc>` verbatim (`PRES-02`) | Update `aria-labelledby` / `aria-describedby` targets atomically whenever internal IDs re-scope in `Mode 3` or compound batches (`ENG-15`). |

### 5.5 Text Verification Honesty (`EXEC-03`, `RPT-03`)

Source inspection and `svg_audit.py` clearance heuristics **never** establish rendered text fit (`svg-engineering.md` §12.3, `RPT-04`). When `HasRenderEngine = false`, flag live `<text>` layout and font fallback metrics under `Unverified / Not Run` and `RPT-06` priority visual review. In fontless headless render containers (`EXEC-03`), keep `RENDER = SpecCompliant` for text-free `Profile 1`/`Profile 2` graphics while downgrading/disclosing font-substitution uncertainty on `<text>`-bearing `Profile 2`/`Profile 3` assets.

---

## 6. Geometry & Rendering Constraints

### 6.1 `ENG-07` Acute Miter Geometry: Spike vs. Silent Bevel Regimes

For two stroked segments of width $w = \text{stroke-width}$ meeting at interior vertex angle $\theta \in (0, \pi]$ under `stroke-linejoin="miter"` and limit $M = \text{stroke-miterlimit}$ (SVG default $M = 4$):

$$\frac{\text{miterLength}}{w} = \frac{1}{\sin(\theta / 2)}, \qquad d_{\text{miter}}(\theta) = \frac{w}{2 \cdot \sin(\theta / 2)}$$

where $d_{\text{miter}}$ is the outward protrusion from the path vertex along the angle bisector to the outer miter tip. SVG transitions sharply at critical angle $\theta_{\text{crit}} = 2 \cdot \arcsin(1 / M)$ (at default $M = 4$, $\theta_{\text{crit}} = 2 \cdot \arcsin(0.25) \approx 28.955^\circ$):

| Angle Regime (Default $M = 4$) | SVG Engine Behavior | Radial Protrusion From Vertex | Engineering Action (`ENG-07`) |
| :--- | :--- | :--- | :--- |
| **Regime A — Spike Regime:** $\theta \ge 2 \cdot \arcsin(1 / M)$ *(e.g. $28.96^\circ \le \theta < 90^\circ$ at $M=4$)* | Miter is **active** (NOT blunted); projects sharp protruding spike (`0.65w` at $80^\circ$, `1.0w` at $60^\circ$, `2.0w` near $28.96^\circ$) | $d_{\text{miter}} = \frac{w}{2 \sin(\theta/2)} \le \frac{w}{2} \cdot M$ | Switch to `stroke-linejoin="round"`/`"bevel"`, lower `stroke-miterlimit`, OR inset vertex inside `viewBox` by full outward bisector projection of $d_{\text{miter}}$. |
| **Regime B — Silent Bevel Regime:** $\theta < 2 \cdot \arcsin(1 / M)$ *(e.g. $\theta < 28.96^\circ$ at $M=4$)* | SVG **silently truncates** miter to a flat bevel connecting outer half-width normals | Bounded strictly by $d_{\text{bevel}} \le \frac{w}{2}$ (specifically $\frac{w}{2} \sin(\theta/2)$ along bisector, $\le w/2$ Euclidean) | Explicitly declare `round`/`bevel` if blunt tip is acceptable, OR raise `stroke-miterlimit > 1 / \sin(\theta/2)` **with full `d_miter` `viewBox` inset** if pointed tip is required. |

### 6.2 `stroke-linecap` Diagonal Corner Overhang (`ENG-07`)

| Cap Style | Normal Offset | Tangent Extension Beyond Endpoint | Worst-Case Euclidean Corner Protrusion | `viewBox` Margin Rule |
| :--- | :--- | :--- | :--- | :--- |
| `butt` | $w/2$ | $0$ | $w/2$ | Inset perpendicular edges by $\ge w/2$ |
| `round` | $w/2$ | $w/2$ (circular arc) | $w/2$ | Inset all endpoint directions by $\ge w/2$ |
| `square` | $w/2$ | $w/2$ (rectangular box) | $\mathbf{\frac{w}{2}\sqrt{2} \approx 0.7071\,w}$ | Reserve $\ge \frac{w}{2}\sqrt{2}$ at corners / rotated endpoints (critical on $45^\circ$ paths near `viewBox` edges!) |

### 6.3 `ENG-16` Non-Scaling Stroke Bound (`Modern Static Baseline` `Profiles 2–3`)

When `vector-effect="non-scaling-stroke"` is permitted in `Profiles 2–3` under `Modern Static Baseline`, stroke pixel width $w_{\text{css}}$ remains fixed while the graphic shrinks. At minimum declared display scale $k_{\min} = \min(W_{\min,\text{css}}/W_{\text{vb}}, H_{\min,\text{css}}/H_{\text{vb}})$, the effective stroke width in `viewBox` user units reaches its **maximum**:

$$w_{\text{eff,vb}} = \frac{w_{\text{css}}}{k_{\min}}$$

All `ENG-02`/`ENG-07` `viewBox` overhang checks (`w_eff,vb / 2`, square-cap $\sqrt{2}$, miter spike) MUST evaluate against $w_{\text{eff,vb}}$—proving why `ENG-16` prohibits `vector-effect="non-scaling-stroke"` whenever minimum render scale is undeclared.

### 6.4 `VIS-03` Scale-Appropriate Density, Stroke & Aperture Floor (`>= 1.0` CSS px)

Given minimum target display dimensions $(W_{\min,\text{css}}, H_{\min,\text{css}})$—defaulting to intrinsic `viewBox` CSS dimensions, or **`16px` CSS minimum check floor** for UI icon systems (`Profile 1` / icons without explicit min size):

$$k_{\min} = \min\!\left(\frac{W_{\min,\text{css}}}{W_{\text{vb}}},\; \frac{H_{\min,\text{css}}}{H_{\text{vb}}}\right), \qquad w_{\text{scaled}} = w \cdot k_{\min}, \qquad g_{\text{scaled}} = g \cdot k_{\min}$$

- **Hard Legibility Invariant (`VIS-03`):** Primary structural strokes ($w_{\text{scaled}}$) and separating negative-space gaps / counter apertures ($g_{\text{scaled}}$) MUST satisfy $\ge 1.0\text{ CSS px}$. Any element resolving $< 1.0\text{ CSS px}$ at minimum target render scale is flagged as a subpixel dropout or anti-aliasing merge risk (`RPT-06` `Major`).
- **`TQ-06` Clamp Alignment (`@qa-arch` `#21`, `INT-08`):** Raster-estimated tolerances (`TOL-04` $\pm 15\% / 25\%$ in `QA_VERIFICATION_ARCHITECTURE.md` §8, used ONLY for `1B-Exact` / `DL-07` raster inputs) are **strictly subordinate** to `VIS-03 >= 1.0` CSS px and `ENG-04` $r \le \min(w, h)/2$—tolerances can never relax or waive subpixel dropout.

### 6.5 `ENG-03` Scale-Relative Quantization & `1:1` Pixel Grid Alignment

- **Precision bound (`ENG-03`):** Rounding to $d \ge 0$ decimals bounds axis quantization error to $\le 0.5 \cdot 10^{-d}$ user units. Select minimal $d$ satisfying:
  - When maximum target display scale $k_{\max}$ is declared: $0.5 \cdot 10^{-d} \cdot k_{\max} \le 0.1\text{ CSS px}$ (recommended Euclidean $0.707 \cdot 10^{-d} \cdot k_{\max} \le 0.1\text{ CSS px}$);
  - When $k_{\max}$ is undeclared: $0.5 \cdot 10^{-d} \le 0.001 \cdot \min(W_{\text{vb}}, H_{\text{vb}})$ (`<= 0.1%` of minor `viewBox` side).
  - Never truncate $d$ where elliptical arc $2r \ge \text{chord}$ breaks or collinear Bézier tangents kink; strip trailing `.0` noise.
- **`1:1` Pixel-Crisp UI Grid Alignment:** Align filled shape edges and even integer strokes (`2`, `4`) to integer coordinates; align odd integer strokes (`1`, `3`) to `.5` centers; use `.5` half-grid centers cleanly when fractional strokes (`1.5`) belong to the grid contract.

### 6.6 `ENG-06` Transform Matrix Invertibility, Nesting & `PRES-02` Exemption

- Bake static translations/scales into coordinates on new finalized geometry; reserve `transform` for rotation, mirroring, `<use>` placement, or semantic sub-assemblies.
- **Matrix determinant:** For every transform (and composed matrix product `matrix(a b c d e f)`), require $|\det| = |ad - bc| > 10^{-9}$ (strictly non-singular); reject no-op identity transforms (`translate(0 0)`, `scale(1 1)`, `rotate(0)`) in newly authored assets and CSS `transform`/`transform-origin`/`transform-box` everywhere in new assets.
- **Nesting depth (`ENG-06`):** Keep transform nesting depth `<= 2` on new geometry except where distinct nested sub-assemblies require independent local pivot/rotation frames (documented in `BLUEPRINT`/`VIS-01` Plan). **Mandatory `PRES-02` / `MODE-05` Rule (`#20`, `#22`):** In `--mode repair|audit`, pre-existing valid transform nesting `> 2` (and valid unflattened transforms/identities) MUST **never** be flagged `Blocking` or `Major` Confirmed Defects.

---

## 7. Engineering Verification Requirements (`svg_audit.py` vs. Manual `CORE`)

### 7.1 `svg_audit.py` Deterministic Check Matrix (`EXEC != None`)

Aligned with the Ratified Stage G Shared Contract (`#41`, `@tooling`, `@qa-arch`, `@security`), `svg_audit.py check` runs read-only under confirmed flags `--profile p1|p2|p3`, `--baseline auto|strict11|modern` (**default `"auto"`**: resolves `"strict11"` for `p1`, `"modern"` for `p2`/`p3`, echoed in JSON), `--mode create|edit|vary|batch|repair|audit|optimize`, `[--max-bytes <int>]`, and `[--timeout-ms <int>]` (plus optional context flags `--min-size <px>` defaulting to intrinsic/`16px` UI check floor and `--embed-context standalone|inline-informative|inline-decorative|inline-schematic|unknown` defaulting to `unknown`/`standalone`), while `diff` accepts `[--change-set-targets <comma_ids>]` and emits canonical `diff_mode`, `scope_covers[]`, `scope_excludes[]`, and `out_of_scope_mutations[]`. Every `findings[]` item uses `{id, severity, layer, rule_id, code, error_code, target, file, line, column, message, rendering_risk_flag}`:

| Rule ID | `svg_audit.py check` Deterministic Algorithm | `--mode repair \| audit` Scoping (`PRES-02`, `MODE-05`) | Default `RPT-06` Severity |
| :--- | :--- | :--- | :--- |
| `INP-01`, `SAFE-01`–`07`, `PRES-01` (SMIL) | Magic-byte binary reject, UTF-8/UTF-16 BOM decode, zero `U+0000`, `expat` `DTD_FORBIDDEN`, `TQ-02` ceilings (`MAX_FILTER_STD_DEV=256.0`, `MAX_FILTER_PRIMITIVES=64`, `MAX_FILTER_AREA_MULTIPLIER=16.0`), cross-file weighted DAG & cycles, `SAFE-04`/`05`/`07` & `OD-07` transitive sprite containment/AST, SMIL `attributeName`/`from`/`to`/`values`/`by` URI/event inspection. | Always enforced (`PRES-01` hazards reported without mutating). **CDATA (`#25`):** any `<![CDATA[` in `create`/`vary`/`batch` = `Blocking` (`SAFE-04`); in `repair`/`audit`/`edit`/`optimize`, HTML5-breakout `<![CDATA[` = `Blocking` (`SAFE-05`, `exit 2` with `error_code: null` in `svg_audit.py check`; `exit 3` in `svg_stage`/`svg_preview_sanitize`), benign CSS `<![CDATA[` = `Advisory` (`exit 0`, `NO_DEFECTS_FOUND` preserved). **SMIL (`#41`, `CR-04`, `CR-07`):** any SMIL in `create`/`vary`/`batch` = `Blocking` (`SAFE-04`/`ENG-16`); hostile SMIL (`href`/`x:href`/`on*`/CSS `url()` in `attributeName`/`from`/`to`/`values`/`by`) = `Blocking` (`SAFE-05`, `exit 2` with `error_code: null` in `svg_audit.py check`; `exit 3` in `svg_stage`/`svg_preview_sanitize`); benign visual-only SMIL in existing `audit`/`edit`/`repair` = `Advisory` (`PRES-01`, `rendering_risk_flag: true`, `quarantine_required: true`, `exit 0`). | `Blocking` (new/hostile) / `Advisory` (benign existing CSS CDATA or benign existing SMIL) |
| `ENG-01` | Strict XML parse, `<svg>` root + `http://www.w3.org/2000/svg`, `xmlns:xlink` present iff `xlink:*` used (`create`/`vary`/`batch`), no `--` in comments, no HTML named entities, no `<?xml?>` if inline. | Missing `xmlns`/`<svg>`/malformed XML = `Blocking`; unused `xmlns:xlink` on existing SVG = **Exempt (`Mode 5`) / `Advisory` (`audit`)**. | `Blocking` (syntax/NS) / `Advisory` (unused `xmlns:xlink` in `audit`) |
| `ENG-02`, `ENG-07` | Positive 4-number `viewBox` (`<symbol>` sprite sheet exemption verified per child `<symbol>`), zero root `x`/`y`, intrinsic `width`/`height` check, conservative/exact geometric bbox + `stroke-width/2` + `square`-cap `half_w*sqrt(2)` + miter spike `half_w/sin(theta/2)` (when `theta >= 2*arcsin(1/M)`) + filter expansion vs `viewBox`; open stroked elements inherit `fill="none"`; ban `stroke-alignment`. | Clipped `viewBox` or missing `fill="none"` on open path = `Blocking`/`Major` Confirmed Defect; omitted `width`/`height` on intentional fluid SVGs disclosed as `Advisory` if undeclared. | `Blocking` (missing/bad `viewBox`, clipped art) / `Major` (margin/stroke miss) |
| `ENG-03` | Decimal count & `.0` trailing-zero bloat check vs `<= 0.1 CSS px` / `<= 0.1%` minor `viewBox` bound; optional 1:1 grid integer/`.5` parity check. | **Exempt in `Mode 5`** (never flags valid bloat!); `Advisory` in `audit`/`create`. | `Advisory` |
| `ENG-04`, `ENG-05` | Primitive positivity (`rect`, `circle`, `ellipse`, `rx <= w/2`, `polygon >= 3` / `polyline >= 2` pairs), path grammar tokenizer (`M`/`m` start & post-`Z`, arity, space-separated `0`/`1` flags, no single-arc coincident circle, no `NaN`/`r==0`, zero-len segments), shoelace signed-area winding parity for `fill-rule="nonzero"` cutouts. | Broken path/arc/primitive or inverted `nonzero` cutout = `Blocking` Confirmed Defect; brownfield `SUP-04` `<path>`-only primitives exempt. | `Blocking` |
| `ENG-06` | Transform matrix determinant `|ad - bc| > 1e-9`; CSS `transform*` check; nesting depth counter `> 2`; no-op transform check; anisotropic scale on stroked elements. | Singular matrix (`det == 0`) = `Blocking`; valid nesting `> 2` / no-op transforms in `repair`/`audit` = **Exempt (`repair`) / `Advisory` (`audit`)**! | `Blocking` (`det==0`) / `Major` (new CSS `transform*` / uncompensated non-uniform stroke) / `Advisory` (nesting `> 2` with pivot) |
| `ENG-08` | Color token grammar (`#RGB`, `#RRGGBB`, `rgb(r,g,b)` vs banned CSS Color 4/`rgba()`/`#RRGGBBAA`/`transparent`/`stop-color="none"`), `var(--token, #hex)` allowed only `--baseline modern` + inline context, `currentColor` standalone `<img>` warning. | Invalid color / `stop-color="none"` = `Blocking` Confirmed Defect; `currentColor` in standalone context = `Major` risk (`rendering_risk_flag: true`). | `Blocking` (invalid syntax) / `Major` (`currentColor`/`var` standalone mismatch) |
| `ENG-09` | Pre-transform local geometric bbox (`width == 0 or height == 0`) cross-checked against all 8 `objectBoundingBox` server bindings (`gradientUnits`, `patternUnits`, `patternContentUnits`, `filterUnits`, `primitiveUnits`, `clipPathUnits`, `maskUnits` default, `maskContentUnits`); monotonic stops `0..1`; radial `(fx-cx)^2+(fy-cy)^2 < r^2`. | Zero-span `objectBoundingBox` collapse, non-monotonic stops, or out-of-circle `(fx, fy)` = `Blocking` Confirmed Defect. | `Blocking` |
| `ENG-10`, `ENG-11` | `Profile 1` `<filter>` ban (`--profile p1`); `<clipPath>` `<g>` child check (`strict11`) & single-path `clip-rule`; `Profiles 2–3` filter region `pad` vs `3σ + |offset|` & `2σ + |offset|`; `color-interpolation-filters="sRGB"`; `feDropShadow` vs resolved `--baseline`. | Banned `Profile 1` `<filter>` = `Blocking`; severe region cutoff (`pad < 2σ + |offset|` or primary art clip) = **`Blocking`**; marginal tail cutoff (`2σ + |offset| <= pad < 3σ + |offset|`) = **`Major`** (`rendering_risk_flag: true`, `CR-04`); missing `sRGB` on brand-flood filters = `Major` (`rendering_risk_flag: true`). | `Blocking` (`Profile 1` / `< 2σ`) / `Major` (`2σ..3σ` / `sRGB`) |
| `ENG-12` | `mix-blend-mode` check across new/added vs pre-existing markup; channel opacity on stroked+filled elements overlap heuristic. | **New/added (`create`/`vary`/`batch` or newly added in `edit`/`optimize`) `mix-blend-mode` = `Blocking`**; **pre-existing `mix-blend-mode` in `audit`/`edit`/`repair` = `Advisory`** (`PRES-01`/`ERR-02`, `rendering_risk_flag: true`, `#41`, `CR-04`); channel-opacity overlap = `Advisory`. | `Blocking` (new) / `Advisory` (pre-existing) |
| `ENG-13` | `Profile 1` zero-`<text>`/`<tspan>`/`<textPath>` check; `Profiles 2–3` generic `font-family` tail, zero `@font-face`/URL/`data:`, `textLength` discouraged check, unitless `font-size`, whitespace trimming, `<tspan>` explicit `x`/`y|dy`, no `dy` + `dominant-baseline="central"/"middle"`, **heuristic** `>= 20%` H / `>= 25%` V clearance estimate (always tagged `rendering_risk_flag: true`, heuristic only!). | `Profile 1` `<text>` = `Blocking`; missing generic fallback / combined `dy`+`dominant-baseline` / un-trimmed whitespace / tight heuristic clearance = `Major`; `textLength` (`ENG-13` Avoid) = `Major` (`rendering_risk_flag: true`) in new outputs / `Advisory` in `audit`. | `Blocking` (`Profile 1`) / `Major` / `Advisory` |
| `ENG-14` | Context-parameterized ARIA check (`--embed-context`): `role="img"` + `aria-label`/`aria-labelledby` (never `<desc>` in `aria-labelledby`), `Profile 3` `role="graphics-document"`, decorative `aria-hidden="true"` + no `<title>`, unknown context neutral. | `<desc>` inside `aria-labelledby` or decorative `<title>` leak = `Major`; neutral-context guidance = `Advisory`. | `Major` / `Advisory` |
| `ENG-15` | `^[A-Za-z][A-Za-z0-9_-]*$` ID regex, duplicate ID check, typed `#ref` closure (`url(#...)`, `href`, `xlink:href`, `aria-labelledby`, `aria-describedby`, `<style>` `#id`, `<mpath>`, `<feImage>`, SMIL syncbase) verifying semantic target compatibility; single-child `<g>` & dead `<defs>` & editor NS check; `batch-check` cross-file ID collision + Set Style Contract comparison; `diff` structural AST + line/comment/attr/whitespace preservation (`scope_covers`, `scope_excludes`, `out_of_scope_mutations[]`). | Duplicate ID or dangling/type-mismatched `#ref` = `Blocking`; non-`NCName` ID on new/re-scoped output = `Major`; dead `<defs>` / single-child `<g>` / editor NS = **Exempt (`Mode 5`) / `Advisory` (`audit`)**! | `Blocking` / `Major` / `Advisory` |
| `ENG-16`, `OD-04` | Profile × Baseline construct allowlist/denylist scan (`Strict 1.1` vs `Modern Static`); global banned constructs. | Prohibited construct in new/modified output = `Blocking` (Profile violation) / `Major` (baseline mismatch). | `Blocking` / `Major` |
| `VIS-03`, `VIS-04`, `QUAL-02` | Analytical `min_stroke_or_gap * k_min >= 1.0` CSS px (`--min-size`, defaulting intrinsic or `16px` UI icon floor); full-canvas opaque `<rect>` heuristic (`VIS-04`); WCAG `>= 3:1` icon / `>= 4.5:1` text contrast on concrete declared pairs (`QUAL-02`); `PRES-04` raster share calculation. | `< 1.0` CSS px dropout/merge or `< 3:1` / `< 4.5:1` concrete contrast miss = `Major`; `PRES-04` raster/metadata = `Advisory`. | `Major` / `Advisory` |

**Phase 2 Prototype vs. Phase 3 Implementation Scope (`ARCH-REV-01`):** Stage C/G Phase 2 prototypes (`proto_svg_audit.py`) deterministically implement and test `INP-01`, `SAFE-01`–`07`, `OD-07`, `ENG-01`, `ENG-06`, `ENG-15`, `ENG-16`, `diff`, and `batch-check`; the full deterministic geometry, bounds/miter, winding parity, zero-span `objectBoundingBox`, `ENG-11` filter arithmetic, `ENG-13` text clearances, `ENG-14` ARIA, `VIS-03`–`04`, and `QUAL-02` contrast engines defined above are normative Phase 3 `iconography/scripts/svg_audit.py` target requirements.

### 7.2 Manual `CORE` Self-Audit (`EXEC = None`) & Mandatory Claim Caps

When `EXEC = None`, the agent executes every deterministic arithmetic and lexical check above manually on the exact final SVG source (`ENG-01`–`ENG-16` syntax, `viewBox` & `stroke-width/2` / `square`-cap `√2` / miter bounds, `3σ + offset` filter bounds, zero-span `objectBoundingBox` target check, `NCName` + `#ref` trace, `VIS-03` ratio calculation, `OD-04` feature scan, `SAFE-07` lexical path containment), subject strictly to Phase 1 v2.0 honesty rules:
- **Syntax & Structural Claims (`VER-02`):** Claim **only** `source-syntax-reviewed` and `structurally-audited [manual]` (claiming `XML/parser-checked` ONLY if `PREVIEW = InteractiveDOM` strict `image/svg+xml` DOM diagnostics ran).
- **Security Restriction (`SAFE-05`, `RPT-01`):** Emit `SECURITY_UNVERIFIED_NO_PARSER` on untrusted user inputs and referenced external sprites (`OD-07`), block unisolated preview mounting (`PREVIEW_BLOCKED_UNSAFE`), and **never** emit `VERIFIED_COMPLETE`.
- **Modification Diff Cap (`VER-06`):** Claim at most `structurally-modification-scoped` based on line/element comparison (or `"by construction"` disclosure if baseline was not compared), disclosing host-`FS` reliance per `PRES-03`.

### 7.3 Boundary: What Static Verification (Machine or Manual) Cannot Prove

Neither `svg_audit.py` nor `CORE` inspection establishes rendered pixel appearance (`VER-03`, `VER-04`, `RPT-04`): real OS font glyph widths/collisions (`ENG-13`), visual pixel contrast over gradients/filters (`QUAL-02`), optical weight parity across sibling icons (`QUAL-03`), `1B-Exact` visual fidelity (`QUAL-01`), absence of rendering engine crashes (`RENDER != None`), or multi-frame animation correctness (`ERR-02`). Those claims require `HasRenderEngine` and `HasVisualLoop` execution.

---

## 8. Technical Decisions (9-Field Evidence Format)

### `DEC-SVG-01` — Profile-Scoped Interoperability Baselines (`OD-04`) Replacing Legacy Flat Tiers
- **Problem:** `E:\New\svg-engineering.md` §12.1 grouped `href` without `xlink:`, `paint-order`, `vector-effect`, and `feDropShadow` into one flat `Flagged` tier and mandated `xlink:href` unconditionally (§2.2), penalizing modern static schematics while leaving `Profile 1` icons unguarded.
- **Phase 1 Req:** `OD-04`, `ENG-01`, `ENG-16`, `OUT-02`, §15, §18 (`CF-11`).
- **Options:** (A) Retain flat `Baseline / Flagged / Avoid` globally; (B) Mandate `Strict SVG 1.1` across all Profiles; (C) Split into mandatory `Strict SVG 1.1 Baseline` (`Profile 1`, opt-in `Profiles 2–3`) vs. default `Modern Static Baseline` (`Profiles 2–3`).
- **Reasoning:** UI icons (`Profile 1`) frequently travel through legacy SVG 1.1 toolchains, icon bundlers, and conservative sanitizers where `xlink:href` and pure SVG 1.1 geometry prevent silent drop-outs, whereas `Profiles 2–3` diagrams/spots benefit substantially from `href`, `paint-order`, `orient="auto-start-reverse"`, and `feDropShadow` across modern browsers and static rasterizers (`resvg`, modern `librsvg`).
- **Selection:** **Option (C)** — exact `OD-04` dual-baseline model with explicit global prohibitions (`SAFE-04`, `ENG-16`) across both.
- **Trade-offs:** Requires `svg_audit.py` and `references/svg-engineering.md` to parameterize checks by `(profile, baseline)`.
- **Failure Conditions:** Emitting `href` without `xlink:` in `Profile 1`, emitting `feDropShadow`/`paint-order`/`var()` in opt-in `Strict SVG 1.1`, or failing to disclose active baseline.
- **Verification Method:** `svg_audit.py check --profile p1|p2|p3 --baseline strict11|modern` allowlist tests across §17.2 Cats 1, 10, 12.
- **Residual Limits:** `Documented` baseline compliance never substitutes for runtime `RENDER`/`InteractiveDOM` verification (`RPT-02`, `ERR-02`).

### `DEC-SVG-02` — Profile 1–3 Boundaries & Zero-Duplication `ENG-14` / `typography.md` Split
- **Problem:** `E:\New\typography.md` was lost, `E:\New\svg-engineering.md` mandated unconditional `role="img"` + `<title>` on every asset, and `Profile 1` needed strict `<text>`/`<filter>` exclusions without forcing icon-only runs to load typography instructions.
- **Phase 1 Req:** `ENG-11`, `ENG-13`, `ENG-14`, `OUT-02`, `VIS-01`, `AUTO-03`, `AUTO-04`, §15, §16 (`CF-12`, `CF-15`, `OD-S0-02`).
- **Options:** (A) Put all `ENG-13` and `ENG-14` in `typography.md` and load it on all tasks; (B) Merge `typography.md` into `svg-engineering.md`; (C) Keep `typography.md` strictly for `Profiles 2–3` live `<text>` & monogram gate (reconstructed solely from `SPECIFICATION.md` + §7 + §3.6), while housing the canonical 5-context `ENG-14` ARIA table in `svg-engineering.md` and `Profile 1` routing in `SKILL.md`.
- **Reasoning:** Text-free `Profile 1` icons represent the highest-frequency workload and must still satisfy `ENG-14` (e.g., decorative `aria-hidden="true"` vs. informative `role="img"` vs. unknown standalone neutral root) without paying token overhead to load `<text>`/`<tspan>`/CJK rules (`TQ-05`). Meanwhile, keeping `typography.md` separate honors `OD-S0-02` and `F3` progressive disclosure.
- **Selection:** **Option (C)** (aligned with `@core-arch` `#12` / `#13`).
- **Trade-offs:** `typography.md` cross-references `[[svg-engineering]]` for full non-text ARIA contexts while specializing in `ENG-13` and `Profile 3` `role="graphics-document"`.
- **Failure Conditions:** `Profile 1` emitting `<text>`, `<filter>`, or `4+` char traced wordmarks; `Profile 1` icons missing `ENG-14` context rules; invented rules appearing in `typography.md`.
- **Verification Method:** Traceability audit of `typography.md` against `SPECIFICATION.md` + §7 + §3.6; `SKILL.md` load-map dry runs on §17.2 Cats 1, 5, 10.
- **Residual Limits:** Live `<text>` width/wrapping cannot be measured exactly without `HasRenderEngine` (`RPT-03`).

### `DEC-SVG-03` — Zero-CDATA Polyglot Hygiene, Zero-`data:`, Zero-`<image>`, & Context-Bound Color Strategy
- **Problem:** `E:\New\svg-engineering.md` §2.3 recommended `<![CDATA[...]]>` inside `<style>`, §5.1 unconditionally banned CSS `var(--x)`, and §10.4 allowed `data:` raster `<image>` inside new deliverables.
- **Phase 1 Req:** `SAFE-04`, `SAFE-06`, `ENG-01`, `ENG-08`, `ENG-15`, `SUP-04`, `PRES-01`, `PRES-04` (`CF-07`, `CF-09`, `CF-13`).
- **Options:** (A) Retain legacy rules; (B) Ban `<style>` and `var()` everywhere; (C) Enforce zero `<![CDATA[...]]>`, zero `data:`, and zero `<image>` in all newly authored/reconstructed SVGs while permitting presentation-first static `#RRGGBB` defaults, inline monochrome `currentColor`, and explicitly requested `Modern Static` inline `var(--token, #RRGGBB)`.
- **Reasoning:** Raw `<![CDATA[...]]>` permits HTML5 parser breakout XSS (`</style><script>`) when SVGs are embedded inline; `SAFE-04` / `SAFE-06` block `data:` smuggling and fake raster wrappers; yet `SUP-04` and `ENG-08` require design-token `var(--token, #RRGGBB)` binding when explicitly requested for `Modern Static` inline CSS theming.
- **Selection:** **Option (C)**.
- **Trade-offs:** Any explicitly requested `Modern Static` inline `<style>` block (e.g., `prefers-color-scheme`) must restrict selectors to polyglot-safe syntax avoiding `<![CDATA[` and unescaped `<`/`>`/`&`.
- **Failure Conditions:** Any `<![CDATA[`, `data:`, or `<image>` in newly authored SVG; `var()` in standalone `.svg` or `Strict SVG 1.1`; `currentColor` blindly flattening multi-color standalone artwork.
- **Verification Method:** `svg_audit.py check` AST + CSS/URI scanners across §17.2 Cats 3, 11, 12.
- **Residual Limits:** Under `EXEC = None`, `data:` raster inspection inside pre-existing SVGs cannot be parsed (`SECURITY_UNVERIFIED_NO_PARSER`).

### `DEC-SVG-04` — Surgical Text-Span Edits (`SE-40`–`SE-44`) + `PRES-03` vs. Read-Only AST Validation
- **Problem:** Legacy `SE-45` forbade updating single target files in place, while XML DOM re-serialization destroys formatting/comments/namespaces (`SE-42`), and naive attribute edits fail under CSS `<style>` cascades or overflow `viewBox` (`MODE-02`).
- **Phase 1 Req:** `MODE-02`, `MODE-05`, `PRES-02`, `PRES-03`, `VER-06` (`CF-10`, `CF-14`).
- **Options:** (A) Re-serialize via Python `ElementTree` and always write new filenames; (B) Edit via surgical text spans validated by read-only `svg_audit.py check`/`diff`, honoring CSS cascade precedence, `viewBox`-overflow Tier 3 gates, and `PRES-03` single-target update criteria.
- **Reasoning:** Preserving `External Coupling Contracts` (`SE-41`–`SE-43`) prohibits parser round-trips; `PRES-03` improves developer ergonomics on unambiguous non-lossy `Mode 2`/`Mode 5` edits while protecting `Mode 3`, lossy `Optimize`, ambiguous edits, and batches via non-destructive defaults and pre-write validation.
- **Selection:** **Option (B)** (aligned with `@tooling` `#22` `svg_audit.py diff --candidate-stdin` and `svg_stage.py`).
- **Trade-offs:** Surgical text-span editing requires careful target occurrence counting (`SE-44`) and CSS selector inspection (`MODE-02`).
- **Failure Conditions:** Out-of-scope formatting/comment/ID mutation (`VER-06` catch), attribute edits masked by active `style=""`/`<style>` rules, silent `viewBox` clipping on stroke doubling, or unvalidated file writes.
- **Verification Method:** `svg_audit.py diff` structural + text/comment/whitespace scope checks on §17.2 Cats 4, 6.
- **Residual Limits:** Without `EXEC`, structural diff relies on manual baseline reading (`structurally-modification-scoped`) and host-`FS` write semantics (`PRES-03`).

### `DEC-SVG-05` — Workspace-Contained Sprite Preservation & Transitive Security (`OD-07`)
- **Problem:** `E:\New\svg-engineering.md` §2.3 & §10.4 banned all relative `url(...)`/`<use>` links, breaking legitimate project sprite architectures, whereas naive relative-link allowance opens path-traversal, Windows junction escape, and cross-file `<use>`-cycle DoS.
- **Phase 1 Req:** `OD-07`, `PRES-01`, `SAFE-02`, `SAFE-05`, `SAFE-07`, `VER-03` (`CF-08`).
- **Options:** (A) Ban all external/relative `<use>` links; (B) Allow relative links unchecked; (C) Preserve workspace-contained relative `<use href="sprites.svg#id">` links only after `SAFE-07` path + symlink/junction containment and transitive `SAFE-01`–`05` sprite audit (`TQ-02` bounds), with `VER-03` waiver when isolated renderers block local reads.
- **Reasoning:** Satisfies `OD-07` protection of real workspace icon systems while closing directory traversal, Windows NTFS junction bypass (`#22`), XXE/XSS smuggling inside `sprites.svg`, and cross-file `<use>` loops.
- **Selection:** **Option (C)**.
- **Trade-offs:** Requires transitive sprite resolution (`MAX_SPRITE_FILES = 16`, `MAX_SPRITE_HOPS = 4`) in `svg_audit.py` and `SECURITY_UNVERIFIED_NO_PARSER` disclosure when `EXEC = None`.
- **Failure Conditions:** Stripping valid workspace sprites in `Mode 2`/`5`, allowing `../` or protocol URIs, or missing cycles across `a.svg -> b.svg -> a.svg`.
- **Verification Method:** Adversarial traversal, NTFS junction, cyclic sprite, and benign `sprites.svg` fixtures in §17.2 Cat 11.
- **Residual Limits:** Isolated renderers blocking local file reads leave sprite visual composition unrendered (`VER-03` disclosed external-ref gap).

### `DEC-SVG-06` — `SUP-04` Brownfield Exemplars, Token Traceability (`OUT-04`), & `DL-*` Reconciliation
- **Problem:** Legacy `design-language.md` isolated itself to `Modes 3–4`, rejected token outputs (`DL-06`), allowed independent per-item batch failures (`DL-33`), and auto-adopted majority rules on conflicting exemplars (`DL-13`), conflicting with `SUP-04`, `OUT-04`, `ERR-03`, and `SUP-03`.
- **Phase 1 Req:** `SUP-02`, `SUP-03`, `SUP-04`, `MODE-04`, `ERR-03`, `OUT-04`, `QUAL-03` (`CF-02`, `CF-04`, `CF-22`).
- **Options:** (A) Build separate token-engine architecture outside `design-language.md`; (B) Keep `DL-01`–`DL-05`, `DL-07`–`DL-09`, and `DL-22` intact inside `design-language.md` while expanding loading to `Modes 1–4` + multi-file `SUP-02`, adding `OUT-04` traceability, adding `DL-13` Tier 3 gate for inconsistent exemplars, and binding `DL-33` to `ERR-03` `atomic-all` preflight.
- **Reasoning:** Preserves verified interval-overlap and tonal-ramp mathematics with zero redundant files while reconciling every v1.x conflict.
- **Selection:** **Option (B)**.
- **Trade-offs:** `design-language.md` must stay concise so conditional loading in `Modes 1–2` stays well within `TQ-05` token budgets.
- **Failure Conditions:** Mutating exemplar files, silent averaging of disjoint exemplar parameters, undocumented token substitutions (`OUT-04` miss), or mid-batch writes prior to `ERR-03` preflight.
- **Verification Method:** Uniform vs. inconsistent exemplar sets, design-token inputs, and `Mode 4` item-*k* preflight faults in §17.2 Cats 3, 8.
- **Residual Limits:** Perceptual style parity (`DQ-10`–`DQ-12`) remains `structurally-batch-checked` without `HasVisualLoop` (`VER-05`).

### `DEC-SVG-07` — Analytical Geometry/Bounds Engine (`svg_audit.py`) & `VIS-03` / `ENG-06` Scoping
- **Problem:** Naive static checks miss zero-span `objectBoundingBox` collapse on rotated horizontal/vertical lines, confuse `ENG-07` miter bevel fallback vs. spike protrusion, omit `square`-cap `√2` overhang, relax `VIS-03` beneath `TOL-04` tolerances, or falsely block valid existing nesting (`ENG-06`) and bloat (`Mode 5`).
- **Phase 1 Req:** `ENG-02`–`ENG-07`, `ENG-09`, `ENG-11`, `ENG-16`, `VIS-03`, `MODE-05`, `PRES-02`, `VER-02`, `RPT-06` (`#16`, `#20`, `#21`, `#22`).
- **Options:** (A) Heuristic regex bounds + uniform `Blocking` on all style warnings; (B) Deterministic AST geometry evaluator parameterized by `--mode`, `--profile`, `--baseline`, and optional `--min-size` enforcing exact mathematical bounds while scoping `Mode 5` / `audit` strictly to Confirmed Defects.
- **Reasoning:** Exact pre-transform bbox, miter/bevel regime trigonometry, `3σ + offset` arithmetic, and mode-scoped defect filtering eliminate false positives on valid bloated SVGs (`NO_DEFECTS_FOUND`) and existing multi-pivot transforms (`PRES-02`) while catching real rendering collapses deterministically.
- **Selection:** **Option (B)** (aligned with `@tooling` `#22` and `@qa-arch` `#21`).
- **Trade-offs:** Complex curved `<path>` bounds require exact cubic/elliptical arc extrema (or tight control-hull envelope flagging marginal cases for visual review).
- **Failure Conditions:** False `Blocking` defect on valid bloated SVG or pre-existing nested transform `> 2` in `--mode repair|audit`; missed zero-span `<mask>`/`<linearGradient>` collapse; `TOL-04` relaxing `VIS-03 < 1.0` CSS px floor.
- **Verification Method:** Fault-injection unit & benchmark suite in §17.2 Cats 6, 7, 10, 11.
- **Residual Limits:** Analytical `<text>` clearances and non-rendered bounds remain source-level estimates until `HasRenderEngine` + `HasVisualLoop` execute (`VER-03`, `VER-04`).

---

## 9. SVG Engineering Acceptance Criteria (`SPECIFICATION.md` §17.1 #4 Compliant)

Every acceptance criterion below specifies Scope, Observable Invariant, Verification Method, Falsification Condition, and Capability Degradation Rule, mapping directly to `SPECIFICATION.md` §17.2 Golden Benchmark Categories:

| ID | Applicability Scope | Observable Invariant | Verification Method | Falsification Condition | Capability Degradation Rule (`EXEC=None` / No Render) | Benchmark Trace (§17.2) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`AC-SVG-01`** | All newly authored/added SVG markup (`Modes 1, 3, 4`, new elements in `Mode 2`/`5`) | Strictly valid UTF-8 XML (`xmlns="http://www.w3.org/2000/svg"`), zero `<!DOCTYPE>`, zero HTML entities/`--` in comments, zero `<![CDATA[...]]>`, zero `data:`, zero `<image>`, positive `viewBox` + aspect-matched intrinsic sizing (`<symbol>` sheet exemption honored). | `svg_audit.py check` (`expat` hardened) + AST allowlist scan. | Any XML parse error, DTD, `<![CDATA[`, `data:`, `<image>`, missing `viewBox`/intrinsic size, or unbound prefix. | Manual lexical audit (`CORE`): claims `source-syntax-reviewed` + `structurally-audited [manual]` + `SECURITY_UNVERIFIED_NO_PARSER`; never claims `XML/parser-checked` or `VERIFIED_COMPLETE`. | Cats 1, 2, 11 |
| **`AC-SVG-02`** | All Profile-classified deliverables (`Profile 1`–`3`) & `OD-04` baselines | `Profile 1` enforces `Strict SVG 1.1 Baseline`, zero `<text>`, zero `<filter>`, zero `<mask>`, `1–3` char geometric monogram max; `Profiles 2–3` default `Modern Static Baseline` (`Strict 1.1` opt-in) and emit `VIS-01` Plan on `Profile 3` / filtered-masked-layered `Profile 2`; global bans (`ENG-12`, `ENG-16`) empty. | `svg_audit.py check --profile ... --baseline ...` + `VIS-01` plan-to-XML comparison. | Any `<text>`/`<filter>`/`href` w/o `xlink:` in `Profile 1`, any banned `ENG-16` construct, or missing/mismatched `VIS-01` Plan. | Manual feature scan against Profile × Baseline table; `AUTO-03` Tier 3 gate triggers when `HasVisualLoop = false` on high-risk `Profile 2/3`. | Cats 1, 5, 10, 12 |
| **`AC-SVG-03`** | All geometry, paint servers, clips, masks, filters, and transforms (`ENG-03`–`12`, `VIS-03`) | Zero-span pre-transform local bbox never bound to any of the 8 `objectBoundingBox` attrs; filter regions `>= 3σ + offset` (`< 2σ + offset` `Blocking`, `2σ..3σ` `Major`, `sRGB` on brand floods, within `TQ-02` filter bounds); `<clipPath>` uses single compound `<path clip-rule>` (`strict11` zero `<g>`); `ENG-12` `mix-blend-mode` `Blocking` on new outputs / `Advisory` on pre-existing; `ENG-07` spike/bevel & `square`-cap `√2` overhang inside `viewBox`; `ENG-03` quantization `<= 0.1 px`/`0.1%`; `VIS-03 >= 1.0` CSS px at min scale (`16px` UI floor, never relaxed by `TOL-04`); `|det| > 1e-9`; `ENG-05` winding valid. | `svg_audit.py check` (optional `--min-size` or default `16px`/intrinsic) + `HasVisualLoop` multi-scale/light-dark render (`VER-04`). | Collapsed `objectBoundingBox` server on line/collinear path, rectangular blur cutoff, new `mix-blend-mode`, clipped miter spike or `square` cap, inverted cutout, or stroke/gap `< 1.0` CSS px. | Manual coordinate/angle/margin arithmetic under `CORE`; real render clipping & appearance flagged under `Unverified / Not Run` (`RPT-03`). | Cats 2, 6, 10 |
| **`AC-SVG-04`** | Existing-SVG edits, repairs, variations, audits, and `OD-07` workspace sprites (`PRES-01`–`04`, `MODE-02`, `MODE-03`, `MODE-05`, `SUP-01`) | `SE-40`–`SE-44` surgical spans preserve unaffected comments, formatting, editor NS, IDs/classes/ARIA verbatim (zero XML re-serialization); CSS cascade honored; `viewBox` overflow pauses Tier 3; `PRES-03` governs in-place vs. sibling writes; validated `OD-07` sprites preserved; `PRES-01` hazards quarantined (`SAFE-03`); `Mode 5` returns `NO_DEFECTS_FOUND` unaltered on bloated valid SVGs; `SUP-01` Level 1 keeps hooks/comments/editor NS. | `svg_audit.py diff` + `svg_audit.py check --mode repair|audit` + `SAFE-03`/`07` adversarial tests. | Out-of-scope formatting/comment/ID mutation, silent stripping of valid sprites/animations/scripts, silent optimization in `Mode 5`, or unisolated `InteractiveDOM`/`PassiveArtifact` hazard mount. | Manual text diff + lexical `SAFE-07` check with host-`FS`/symlink disclosure; `EXEC=None` blocks raw preview (`PREVIEW_BLOCKED_UNSAFE` + `SECURITY_UNVERIFIED_NO_PARSER`). | Cats 4, 5, 6, 7, 11 |
| **`AC-SVG-05`** | Live `<text>`, monograms, and accessibility semantics (`ENG-13`, `ENG-14`, `typography.md`) | `Profiles 2–3` live `<text>` declares generic fallback tail, unitless `font-size`, trimmed content, explicit `<tspan>` coords, calibrated `0.35em` `dy` **without** `dominant-baseline="central"/"middle"`, `>= 20%` H / `>= 25%` V clearances (`RTL`/CJK extra margin), `>= 4.5:1` concrete contrast; `ENG-14` matches all 5 contexts cleanly (`graphics-document` in `Profile 3`, neutral raw standalone root, zero `<desc>` in `aria-labelledby`, zero `<title>` when `aria-hidden="true"`). | `svg_audit.py check` (optional `--embed-context` or default `unknown`/`standalone`) + `HasVisualLoop` inspection across target sizes/OS fonts (`VER-04`). | Combined `dy` + `dominant-baseline`, XML indentation whitespace inside `<text>`, `< 20%/25%` clearances, `<desc>` in `aria-labelledby`, `<title>` on decorative icon, or invented `TY-*`/`TQ-*` rule. | Analytical attribute & clearance check (`CORE`); font-metric collision & substitution explicitly flagged `Unverified / Not Run` (`EXEC-03`, `RPT-03`). | Cats 4, 5, 10, 12 |
| **`AC-SVG-06`** | Brownfield exemplars, design tokens, variations & batches (`SUP-04`, `DL-*`, `QUAL-03`, `OUT-04`, `ERR-03`) | Exemplars remain untouched; exact SVG values carry `±0` tolerance (`DL-07`–`09` interval overlap respected); conflicting core exemplars trigger Tier 3 disambiguation (`DL-13`); tonal ramps preserve relational offsets (`DL-22`); tokens resolve/bind cleanly with `OUT-04` mapping; ASCII `NCName` IDs globally unique; `Mode 4` enforces `ERR-03` `Halt-Before-First-Overwrite` (`atomic-all` default). | `svg_audit.py batch-check` + token/exemplar audit + `HasVisualLoop` uniform-scale contact sheet (`VER-05`). | Mutated exemplar, averaged hex outside overlap, missing `OUT-04` token map, cross-file ID collision, or partial live disk write on preflight error without explicit authorization. | `structurally-batch-checked` claim only (`VER-05`) + `OUT-01` phased slices when `FS = None`; visual set consistency (`QUAL-03`) remains `Unverified / Not Run`. | Cats 3, 5, 8, 9 |
