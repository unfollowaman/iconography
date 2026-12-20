# ICONOGRAPHY — Phase 2 Universal Core (Layer A) Architecture

**Workstream:** Agent 2 — Universal Core Architect (`Layer A`)  
**Status:** Phase 2 Technical Architecture Specification (Aligned with `@svg-eng`, `@qa-arch`, `@portability`)  
**Authoritative Baseline:** [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) (v2.0, `OD-01`–`OD-07` Ratified)  
**Shared Contract:** [`WORKSTREAM_LEDGER.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/WORKSTREAM_LEDGER.md)  
**Audit Provenance:** [`PHASE_2_STAGE_0_RECOVERY_AUDIT.md`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_STAGE_0_RECOVERY_AUDIT.md), [`PHASE_2_CONFLICT_AND_DECISION_REGISTER.md`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_CONFLICT_AND_DECISION_REGISTER.md) (`OD-S0-01`–`OD-S0-03`, `CF-01`–`CF-24`, `TQ-05`, `TQ-07`)

---

## 1. Layer A Architecture & Tool-Neutral Boundaries

### 1.1 Purpose and Structural Topology (`OD-S0-02`, `PORT-01`)

Layer A is the **Universal Core** of the distributable `iconography/` skill package. It is a self-contained, dependency-free Markdown instruction system running strictly on `CORE = AlwaysPresent` (`PORT-01`, Principle B & Principle C). Every authoring, modification, variation, batch-planning, repair, optimization, read-only audit, and reporting behavior defined in Layer A **must execute cleanly when `FS = None`, `EXEC = None`, `RENDER = None`, `VISION = None`, and `PREVIEW = None`**, subject solely to explicit Phase 1 safety gates (`AUTO-03`, `SAFE-03`, `SAFE-05`) and honest reporting (`RPT-01`–`RPT-05`).

Per ratified Stage 0 decision `OD-S0-02` and `TREE-04` (one-level maximum depth beneath `SKILL.md`), Layer A consists of **13 Markdown files** across 1 entry file and 3 depth-1 subdirectories inside `iconography/`:

```text
iconography/                              # Distributable package root (17 total files; Layer A = 13)
├── SKILL.md                              # [1] Always-loaded entry point, router, load map, single Layer B hook
├── references/                           # [5] Passive domain standards & verification rules
│   ├── visual-analysis.md                # [2] Observation, [O/I/R/U], Depth 0-2, BLUEPRINT -> VIS-01, SVG inspect
│   ├── design-language.md                # [3] SUP-04 brownfield/tokens, Style Profiles, Set Contracts, DL-07..09
│   ├── svg-engineering.md                # [4] ENG-01..16 (non-text), OD-04 baselines, PRES-01..02, SE-40..44/50..61
│   ├── typography.md                     # [5] Profiles 2-3 live <text> (ENG-13), Profile 1 monogram gate, graphics-doc a11y
│   └── quality-assurance.md              # [6] 4 Quality Layers, 5 Outcomes, 7 Claims, VER-01..06, PORT-04, RPT-01..06
├── workflows/                            # [5] Strictly the 5 Primary User-Facing Modes (OD-01)
│   ├── create-from-reference.md          # [7] MODE-01 (1A / 1B-Exact / 1B-Metaphor, INP-03, AUTO-03)
│   ├── modify-existing-svg.md            # [8] MODE-02 (Change Set, CSS cascade, viewBox overflow, PRES-01..03)
│   ├── create-variations.md              # [9] MODE-03 (Canonical-defect gate, lockup transitions, ENG-15 ID scoping)
│   ├── batch-generation.md               # [10] MODE-04 (Set Style Contract, 1-2 pilot gate, ERR-03, OUT-01/03)
│   └── debug-and-repair.md               # [11] MODE-05 (Confirmed Defects dependency triage, strict zero-optimize)
└── operations/                           # [2] Non-mode supporting operations (OD-01, OD-S0-02)
    ├── optimize.md                       # [12] SUP-01 (Explicit opt-in only; Hook-Safe Lossless vs Tier 3 Lossy)
    └── inspect-and-audit.md              # [13] SUP-02 (Read-only 1..N -> 0 writes, Asset Audit Verdict, RPT-06)
```

*(Layer B adds 4 files in `iconography/scripts/`, excluded from Layer A and omitted from the Lite Bundle; Layer C `PLATFORMS.md` and `dist/` sit outside `iconography/`.)*

### 1.2 Tool-Neutral Boundary & Lint-Enforceable Isolation Rules (`DEP-01`–`DEP-07`)

Layer A governs **what** must be inspected, decided, constructed, verified, and reported—never **which concrete host binary, language runtime, or platform adapter** executes it.

| Boundary Rule | Enforced Scope | Verification Check (Static Release Gate) |
| :--- | :--- | :--- |
| **LA-BND-01: Zero Runtime Dependencies** | All 13 Layer A files | Must require zero external packages, zero Python/Node runtimes, zero renderers, zero FS permissions, and zero network calls (`PORT-01`, `EXEC-04`). |
| **LA-BND-02: Zero Platform/Product Names** | All 13 Layer A files | Zero mentions of host products/platforms (e.g., vendor LLM apps, IDE names, chat product names) anywhere in Layer A (`DEP-02`). |
| **LA-BND-03: Zero External Tool/Binary/Script Names** | All 13 Layer A files | Zero mentions of Python, Node, `xml.parsers.expat`, `resvg`, `rsvg-convert`, `inkscape`, `cairosvg`, `imagemagick`, `chromium`, `playwright`, `svgo`, `lxml`, `.py` script filenames, or CLI flags (`--json`, `--workspace-root`, etc.) anywhere in Layer A (`DEP-02`, `DEP-06`). |
| **LA-BND-04: Single Discovery Hook** | `SKILL.md` only | Exactly **one** conditional pointer in `SKILL.md` references `scripts/README.md` (Section 1.3). Zero occurrences of `scripts/` appear in `references/`, `workflows/`, or `operations/` (`DEP-03`, `DEP-06`). |
| **LA-BND-05: Zero OS-Specific Paths** | All 13 Layer A files | Zero OS-specific filesystem roots, path separators (`C:\`, `~/.`), or temp paths anywhere in Layer A. |
| **LA-BND-06: Abstract Capability Slots** | `SKILL.md`, `workflows/`, `operations/`, `quality-assurance.md` | Optional execution/rendering/filesystem actions are invoked strictly through the 5 abstract capability slots in Section 1.4. |

### 1.3 Single Layer B Discovery Hook (`SKILL.md` Only)

To satisfy `DEP-03`, `DEP-06`, `EXEC-01` (zero-probe), and `EXEC-02` (lazy OS-neutral probing) without coupling Layer A to Python scripts or CLI schemas, `SKILL.md` holds **only** this normative conditional hook:

> **Optional Execution & Rendering Hook:** When session context declares `EXEC != None` or `RENDER != None` AND `scripts/README.md` is readable in the installed package, load `scripts/README.md` lazily **only** if the active task requires deterministic XML/security auditing, structural diffing, isolated preview sanitization, workspace staging, or raster rendering (`EXEC-02`). When `EXEC = None` and `RENDER = None`—or when `scripts/README.md` is absent (e.g., single-file bundle)—skip this hook with **zero environment probes** (`EXEC-01`) and execute all checks and deliveries via `CORE` procedures (`PORT-01`).

### 1.4 Abstract Capability Slots (How Layer A Invokes Optional Tools)

Layer A references optional capabilities solely by abstract contract name and falls back deterministically when unavailable:

| Abstract Slot | Required Capability Axis Predicate | Functional Responsibility | Mandatory `CORE` Fallback When Absent |
| :--- | :--- | :--- | :--- |
| `[Parser-Audit]` | `EXEC != None` *(full AST/security)*; `PREVIEW = InteractiveDOM` *(strict XML syntax parse only)* | Enforces `INP-01` bytes/encoding, `SAFE-01..05` DTD/DoS/XSS/sprite traversal, `SAFE-07` symlink containment, `ENG-*` static AST checks, `outline`, `diff`, `batch-check`. | Manual source/lexical audit (`VER-02` `source-syntax-reviewed`, `structurally-audited [manual]`); lexical `SAFE-07` check with host-FS symlink disclosure; mandatory `SECURITY_UNVERIFIED_NO_PARSER` on untrusted inputs; `VERIFIED_COMPLETE` unreachable (`RPT-01`). |
| `[Sanitized-Preview]` | `EXEC != None` AND `HasRenderEngine` | Produces non-mutating ephemeral sanitized copy of `PRES-01`-preserved SVGs (`SAFE-03`) for preview rendering (`rendered [sanitized-copy]`). | **Never** construct manual/regex sanitized copies under `EXEC = None` (`SAFE-03`). Abort preview only (`PREVIEW_BLOCKED_UNSAFE`); preserve safe text/audit completion under `VERIFIED_WITH_CAPABILITY_GAPS` (or `BLOCKED_PRECONDITION` if live preview was the sole task). |
| `[Raster-Render]` | `HasRenderEngine` (`RENDER != None` OR `PREVIEW = InteractiveDOM`) | Renders final SVG (or `[Sanitized-Preview]`) at min/max target display sizes and light/dark surfaces (`VER-03`, `VER-04`), or optional secondary `PNG`/`WebP` companion (`PORT-03`, `RENDER != None` only). | Skip `VER-03`; omit `rendered`; disclose `Unverified / Not Run` (`RPT-03`); emit zero binary stubs/companions (`PORT-03`); enforce `AUTO-03` upfront gate on high-risk `Profile 2/3` tasks. |
| `[Visual-Inspect]` | `HasVisualLoop` (`HasRenderEngine` AND `VISION = ClosedLoop`) | Directly inspects rendered pixels across required scales/surfaces (`VER-04`), reference comparisons (`1B-Exact`/`1B-Metaphor`), and uniform-scale batch contact sheets (`VER-05`). | Omit `visually-inspected`, `reference-matched`, `batch-verified` (cap at `structurally-batch-checked` / `structurally-modification-scoped`); enforce `AUTO-03` upfront gate when `HasVisualLoop = false`. |
| `[Staged-Write]` | `FS = ReadWrite` AND `EXEC = WorkspaceWritable` | Stages all *N* batch/single outputs, runs `[Parser-Audit]` preflight on all *N*, and commits via per-file atomic swap (`PRES-03`, `ERR-03`). | If `FS = ReadWrite` + `EXEC != WorkspaceWritable`: full in-memory preflight validation + single scoped host `FS` write(s) + post-write read-back diff (`PRES-03`), explicit non-transactionality disclosure (`ERR-03`), compensating restoration attempt on `atomic-all` abort. If `FS = None | ReadOnly`: fenced XML blocks + `OUT-01` phased batching. |

### 1.5 Reordered Six-Phase Security-First Execution Pipeline (`CF-06` Fix)

To eliminate the Stage 6/7 render-before-validate security vulnerability identified in `CF-06`, all Layer A workflows enforce a strict **security-before-render** six-phase pipeline:

```text
Phase 1: INTAKE, CAPABILITY & ROUTING (SKILL.md)
  ├─ 1.1 Zero-probe 6-axis Capability Context introspection (EXEC-01)
  ├─ 1.2 Tier 4 / Section 16 non-goal & OD-06 file-type pre-screen (INP-01 -> TYPE_MISMATCH / AUTO-04)
  ├─ 1.3 Classify Intent[], Input Context, Cardinality, Asset Profile (1-3), Interop Baseline (OD-04), Caller Mode
  └─ 1.4 Load workflow/operation + required references from SKILL.md Load Map (+ scripts/README.md hook if needed)

Phase 2: INPUT INTEGRITY & PRE-RENDER SECURITY GATE (INP-01..03, SAFE-01..05, SAFE-07, OD-07)
  ├─ 2.1 Existing SVGs & workspace sprite targets: execute [Parser-Audit] (or manual lexical review + SECURITY_UNVERIFIED_NO_PARSER) BEFORE any render or DOM preview
  ├─ 2.2 Fail closed immediately on TYPE_MISMATCH, DTD_FORBIDDEN, PATH_VIOLATION, or evaluation-blocking RESOURCE_LIMIT_EXCEEDED / CIRCULAR_REFERENCE (Mode 5 / SUP-02 allow bounded unexpanded AST cycle diagnosis)
  └─ 2.3 Quarantine PRES-01 active hazards (SAFE-03: never mount raw into InteractiveDOM or PassiveArtifact)

Phase 3: ANALYSIS, CONTRACT LOCK & PRE-FLIGHT GATES (VIS-01..02, SUP-04, AUTO-01..04)
  ├─ 3.1 Run visual-analysis passes (Depth 0-2 internal) & SUP-04 exemplar/token extraction (read-only on sources)
  ├─ 3.2 Lock Set Style Contract & NCName ID prefixes (Mode 4 / Mode 3) or Change Set (Mode 2 / Mode 5)
  ├─ 3.3 Emit visible VIS-01 Pre-Flight Design Plan when triggered (Tier 3/pilot, Profile 3, filtered/masked/layered-gradient Profile 2)
  └─ 3.4 Evaluate Tier 3 Gates (AUTO-03 unrendered risk, 1B provenance, viewBox overflow, canonical defect, unanchored Mode 4 pilot, PRES-01 strip, lossy Optimize, >=2 bulk overwrite, conflicting exemplars)
        └─ Interactive -> pause cleanly | Meta-Consumer -> fail closed BLOCKED_PRECONDITION (after delivering completed Phase 1 SUP-02 diagnostics if SUP-03 compound!)

Phase 4: AUTHORING / SURGICAL EDIT / DERIVATION / REPAIR / OPTIMIZE / READ-ONLY AUDIT
  ├─ 4.1 Apply profile/baseline engineering rules (ENG-01..16, SAFE-04/06 on new/added markup; PRES-01..02 on preserved)
  └─ 4.2 Enforce Mode 5 strict zero-optimize (NO_DEFECTS_FOUND on valid bloated SVGs) & Mode 4/Batch Halt-Before-First-Overwrite preflight (ERR-03)

Phase 5: POST-FINAL-ARTIFACT VERIFICATION LOOP (VER-01..06, PORT-04) — Currency Enforced!
  ├─ 5.1 Structural & Security Check (VER-02): [Parser-Audit] (or manual review) on exact final candidate(s)
  ├─ 5.2 Preview Isolation & Render (VER-03): if HasRenderEngine, run [Raster-Render] (via [Sanitized-Preview] for PRES-01 hazards; block raw under EXEC=None -> PREVIEW_BLOCKED_UNSAFE)
  ├─ 5.3 Visual & Batch Inspection (VER-04, VER-05): if HasVisualLoop, inspect required scales, light/dark surfaces, reference match, & 100% uniform-scale batch contact sheet
  ├─ 5.4 Bounded Refinement (PORT-04): root-cause-first fix within finite budget preserving ENG-* math; re-run VER-01 checks; budget exhausted -> FAILED_VERIFICATION (REFINEMENT_LIMIT_REACHED), withhold live writes
  └─ 5.5 Baseline Diff (VER-06): structural/text diff + visual before/after confirming Change Set & PRES-02

Phase 6: CAPABILITY-SCOPED PERSISTENCE & EVIDENCE-GATED DELIVERY (PRES-03, ERR-03, OUT-01..04, RPT-01..06)
  ├─ 6.1 FS=ReadWrite -> [Staged-Write] atomic per-file swap OR validated host FS write + read-back diff (Mode 2/5 unambiguous single-file update allowed per PRES-03; batches follow atomic-all vs authorized commit-valid-with-ledger)
  ├─ 6.2 FS=None | ReadOnly -> complete untruncated fenced SVG XML blocks (or OUT-01 phased batching COMPLETED_PARTIAL)
  └─ 6.3 Emit RPT-05 output: Mode A concise 3-field plain-English summary | Mode B full structured ledger | Meta-Consumer iconography.report.v1 fenced JSON
```

---

## 2. Routing & Dispatch Model (`MODE-01`–`05` + `SUP-01`–`04`)

### 2.1 Canonical Routing Tuple (`SUP-03`)

`SKILL.md` Stage 1 parses every incoming request into an explicit **Routing Tuple** before loading downstream Layer A files:

```text
RoutingPlan = (
  Intents[]         ∈ ordered subset of { Mode1_1A, Mode1_1B_Exact, Mode1_1B_Metaphor,
                                          Mode2, Mode3, Mode4, Mode5,
                                          SUP01_Optimize, SUP02_InspectAudit },
  InputContext[]    ⊆ { NL, ImageRef, ExistingSVG, ExemplarSet, DesignTokens, SpriteRefs },
  Cardinality       ∈ { Single(1), Batch(N >= 2) },
  AssetProfile      ∈ { Profile1, Profile2, Profile3 },
  InteropBaseline   ∈ { StrictSVG11, ModernStatic },
  CallerMode        ∈ { InteractiveHuman, MetaConsumer },
  PreAuthorizations ⊆ { allow_overwrite, allow_partial_commit, allow_w3c_doctype_strip,
                        allow_lossy_optimize, strip_hazards, allow_viewbox_expansion,
                        allow_coarse_1b, dominant_style_match, allow_unrendered_high_risk,
                        include_machine_report,
                        canonical_defect_policy ∈ {"halt_report", "emit_candidate_preserve_canonical"},
                        mode_1b_interpretation ∈ {"Exact", "Metaphor"} }
)
```

*(Notes on Meta-Consumer `PreAuthorizations`, aligned across `CORE` §2.1, `PORTABILITY` §1.2.B, `QA` §7.2, `SEC` §8.1 via Stage G amendment `#43`: (1) Boolean flags default `false` and fail closed to `BLOCKED_PRECONDITION` / `AUTHORIZATION_REQUIRED` if their Tier 3 trigger activates; `include_machine_report` resides inside `pre_authorizations` alongside `caller_mode: meta-consumer`. (2) `canonical_defect_policy` governs `Mode 3` canonical Confirmed Defects (`MODE-03`); `mode_1b_interpretation` pins `1B-Exact` vs `1B-Metaphor` (`MODE-01`); both fail closed (`AUTHORIZATION_REQUIRED`) when unset under ambiguous Meta-Consumer inputs. (3) Evaluated strictly abstractly in Layer A without naming host CLI flags.)*

### 2.2 Tier 4 Pre-Routing Scope & Intake Filter (`AUTO-04`, `OD-06`, `INP-01`)

Before dispatching any workflow, `SKILL.md` evaluates hard exclusions:

1. **Framework Host File Rejection (`OD-06`, `INP-01`):** Any request targeting direct in-place edits inside `.tsx`, `.jsx`, `.vue`, `.svelte`, or `.html` files fails intake immediately with **`TYPE_MISMATCH`** (`BLOCKED_PRECONDITION`) and offers the V1 alternative: author or extract/modify a standalone `.svg` asset (`AUTO-04`).
2. **Section 16 Non-Goals (`AUTO-04`):** Requests exclusively demanding photographic auto-tracing, SMIL/CSS/JS animation authoring, interactive `<script>` authoring, remote URL scraping, standalone raster/print primary outputs (`.png`/`.ico`/`.pdf`/`.webp`), mobile/framework code compilation (`VectorDrawable`), font compilation, arbitrary prose text-to-path outlining, painterly/photorealistic shading, statistical data charts, automated graph layout, or CMYK/ICC print profiles trigger **Tier 4 Scope Refusal** with the nearest valid V1 SVG alternative (e.g., stylized geometric abstraction from a photo with user confirmation, static standalone `.svg`, or secondary `PNG`/`WebP` companion alongside primary SVG when `RENDER != None` per `PORT-03`).

### 2.3 Primary Mode & Supporting Operation Dispatch Table (`OD-01`, `OD-S0-02`)

| Operation Class | Dispatch Condition | Target Doc (`[[doc-id]]`) | Mutation Contract | Mandatory Mode-Specific Gates & Guards |
| :--- | :--- | :--- | :--- | :--- |
| **`Mode 1` (`MODE-01`)** | Synthesize new standalone SVG (`1A` brief/tokens, `1B-Exact` user mark/sketch, `1B-Metaphor` conceptual adaptation) | `[[create-from-reference]]` | `0 -> 1` | `1B` provenance/intent (`Exact` vs `Metaphor`) Tier 3 gate on ambiguous logos/marks; `INP-03` blur/multi-target pause; `SAFE-04`/`SAFE-06` zero-`data:`/zero-`<image>`; `AUTO-03` when `HasVisualLoop=false`. |
| **`Mode 2` (`MODE-02`)** | Targeted edit on existing standalone SVG | `[[modify-existing-svg]]` | `1 -> 1` surgical | Inspect CSS cascade (`style=""`/`<style>` > presentation attrs); `viewBox`-overflow Tier 3 gate; `PRES-01` sprite/hazard/animation preservation; `PRES-02` External Coupling Contracts; `PRES-03` unambiguous single-file update allowed. |
| **`Mode 3` (`MODE-03`)** | Derive 1..N sibling variations from canonical SVG | `[[create-variations]]` | `1 -> 1..N` non-destructive | Canonical source strictly untouched; canonical-defect Tier 3 gate (`Mode 5` source repair vs variant-only fix vs inherit; Meta-Consumer `canonical_defect_policy`); theme defaults to two-file light/dark (single-file CSS adaptive `@media` opt-in requires `Modern Static` — requesting CSS adaptive on `Profile 1` triggers Tier 3 interoperability trade-off / `Profile 2` `Modern Static` upgrade per `AUTO-01` §10.1 #4, never silently violating `Strict SVG 1.1`); `lockup` axis transitions `Profile 1` -> `Profile 2/3` (`ENG-13`); `ENG-15` collision-safe IDs. |
| **`Mode 4` (`MODE-04`)** | Coordinated set of *N* distinct new assets | `[[batch-generation]]` | `0 -> N` | Lock Set Style Contract before item 1; verify metaphor distinguishability; unanchored `1–2` pilot Tier 3 gate; `ERR-03` `Halt-Before-First-Overwrite` (`atomic-all` default); `OUT-03` 1:1 ledger; `OUT-01` phased `FS=None` slicing. |
| **`Mode 5` (`MODE-05`)** | Diagnose & fix Confirmed Defects in existing SVG | `[[debug-and-repair]]` | `1 -> 1` *(or `1 -> 0`)* | Strict dependency-order repair (Layer 1 -> Layer 2 -> Layer 3/4); **strictly forbidden** from silent optimization/simplification/bloat cleanup; valid bloated SVGs return capability-qualified `NO_DEFECTS_FOUND` (`1 -> 0` mutations). |
| **`SUP-01` (`Optimize`)** | Explicit user request for cleanup, dead-`<defs>` removal, or minification | `[[optimize]]` | `1 -> 1` *(Tier 3 for lossy)* | **Never** invoked implicitly by `Mode 5`. Level 1 (`Hook-Safe Lossless`: retains `id`/`class`/`data-*`/`aria-*`, comments, editor namespaces) vs Level 2 (`Lossy Simplification`/hook removal: requires Tier 3 consent + `VER-04` equivalence or unrendered disclosure). |
| **`SUP-02` (`Inspect & Audit`)** | Read-only inspection, validation, security/a11y/set audit without edit authorization | `[[inspect-and-audit]]` | `1..N -> 0` writes | Zero filesystem writes; **never** pauses for Tier 3 mutation consent on `PRES-01` hazards (reports + advises remediation); outputs `RPT-06` pinpoint findings + `Asset Audit Verdict` + execution `Outcome State`. |

### 2.4 `SUP-03` Compound Routing & `SUP-04` Input Modifiers

`SUP-03` handles multi-part and multi-item requests by composing the **ordered union** of active workflow/operation documents and invariants without introducing any sixth or seventh user-facing mode (`CF-01`, `CF-02`, `CF-03`):

1. **Canonical Compound Patterns & Ordering Rules:**
   - **`Mode 1 + Mode 3`** (e.g., *"Convert this PNG into light and dark SVG variations"*): Execute `Mode 1` (`1B`) canonical synthesis + verification (`VER-01`–`04`) -> pass canonical output as Style/Subject input to `Mode 3` deriving light/dark siblings -> verify 100% via `VER-05` + `OUT-03` unified manifest. Apply `AUTO-03` against all derived profiles (e.g., if `Mode 3` adds a `lockup` `<text>` label).
   - **`Inspect & Audit + Mutating Phase`** (e.g., *"Audit and repair these 20 icons"*, *"Inspect and optimize if safe"*):
     - **Strict Read-Only First Invariant (`SUP-03`):** Always execute `SUP-02` (`1..N -> 0` writes) across 100% of inputs *first*.
     - **Downstream Tier 3 Gate Handoff (Aligned with `@qa-arch` `#21`):** If Phase 1 (`Inspect & Audit`) completes and Phase 2 (`Mode 2` / `Mode 5` / `Optimize`) hits an unresolved Tier 3 gate (`PRES-01` hazard strip, `>= 2` bulk overwrite consent, lossy `Optimize` consent, canonical defect, or missing Meta-Consumer pre-authorization), immediately deliver the **full completed read-only `Inspect & Audit` report** (`Asset Audit Verdict`, `RPT-06` findings, `OUT-03` ledger, `compound_phases[0].phase_outcome: VERIFIED_COMPLETE | VERIFIED_WITH_CAPABILITY_GAPS`) alongside the Tier 3 prompt / `blocking_reason`, while top-level execution reports **`Outcome State = BLOCKED_PRECONDITION`** (zero mutations committed).
     - **Conditional `"audit and repair if broken"` on `CLEAN` input:** Phase 1 returns `CLEAN` -> Phase 2 (`Mode 5`) performs 0 edits returning `NO_DEFECTS_FOUND` -> top-level `Outcome State = VERIFIED_COMPLETE | VERIFIED_WITH_CAPABILITY_GAPS`.
   - **`Mode 5 + Optimize`** (e.g., *"Fix this broken SVG and minify it"*): Execute `Mode 5` Confirmed Defect repair + `VER-01`/`VER-06` verification **strictly before** invoking `SUP-01` (`Optimize`) + post-optimize `VER-01`/`VER-04` verification. Never conflate repair diffs with optimization deltas.
   - **`Batch × (Mode 2 | Mode 3 | Mode 5 | Optimize)`**: Any `N >= 2` existing-file mutation composes the target mode/operation with `MODE-04`/`ERR-03` (`Halt-Before-First-Overwrite`, `atomic-all` default, `>= 2` bulk-overwrite Tier 3 gate per §10.1 #8), `OUT-03` 1:1 ledger (preserving existing file paths without renaming), and `VER-05` 100% cross-set check.
2. **`SUP-04` Input Context Modifiers (Across `Modes 1–4` & Multi-File `SUP-02`):**
   - When `ExemplarSet` or `DesignTokens` accompany a `Mode 1` or `Mode 2` request, `SKILL.md` retains the primary mode (`Mode 1` or `Mode 2`) rather than misrouting to `Mode 3` (`CF-02`, `CF-04`), and activates `[[design-language]]` conditionally via the Load Map to extract exemplar grammar (without mutating exemplars), enforce `SUP-04` inconsistent-exemplar Tier 3 disambiguation, resolve/bind tokens (`#RRGGBB`/numeric standalone default vs `var(--token, #RRGGBB)` explicit inline `Modern Static` opt-in), and mandate `OUT-04` Token Traceability Summary in delivery.
3. **`INP-02` Input Conflict Precedence Hierarchy:**
   Whenever inputs conflict inside any routed plan, Layer A enforces strict descending precedence:
   `(1) Hard Security & Tier 4 Invariants (SAFE-01..07; note SAFE-04/06 govern newly added/authored markup while pre-existing user elements follow PRES-01 under level 3)` > `(2) Explicit Task User Requirements & Target Portability Mandate` > `(3) Existing Target Preservation (PRES-01, PRES-02, ERR-02) & Locked Exemplar Grammar (SUP-04)` > `(4) Visual Reference Geometry/Palette` > `(5) ICONOGRAPHY Authoring Defaults`. Irreconcilable contradictions within level `(2)` trigger Tier 3 pause / `BLOCKED_PRECONDITION`.

### 2.5 Caller Mode & `RPT-05` / `TQ-04` Routing Contract (Aligned with `@qa-arch` `#21`)

`SKILL.md` classifies caller interaction style at Stage 1 so reporting density (`RPT-05`) and Tier 3 gating (`AUTO-01`) remain consistent without cluttering human UX:

| Caller Classification | Detection Basis | Tier 3 Gate Behavior (`AUTO-01`) | Output Reporting Mode (`RPT-05`, `TQ-04`) |
| :--- | :--- | :--- | :--- |
| **`InteractiveHuman`** | Conversational or IDE user turn lacking automated/CI/structured-JSON contract flags | Pause prior to mutation with concise targeted options + `VIS-01` Pre-Flight Plan (where applicable) | **Mode A** (routine single-asset `Mode 1` or simple single-target `Mode 2` with zero hazards/errors): concise plain-English **3-field** summary (`Outcome (<OUTCOME_STATE>): ...`, `Unverified / Not Run: ...`, `Asset & Assumptions: ...`). **Mode B** (complex `Mode 2`, `Modes 3–5`, `Optimize`, `Inspect & Audit`, failures, quarantines): full parseable header + `RPT-06` findings + `OUT-03` ledger. |
| **`MetaConsumer`** | Explicit automated/CI/orchestration/non-interactive caller framing (`caller_mode: meta-consumer`) or `include_machine_report` flag | **Fail closed immediately** into `BLOCKED_PRECONDITION` enumerating missing `PreAuthorizations` / `required_authorizations[]` unless matching flag was pre-supplied | Deterministic fenced JSON block **`iconography.report.v1`** (`schema`, `script_schema_version`, `mode`, `compound_phases[]`, `asset_profile`, `interop_baseline`, `capability_context`, `outcome_state`, `asset_audit_verdict`, `exit_code`, `status_tokens[]`, `script_evidence`, `claims[]`, `unverified[]`, `findings[]`, `refinement_budget`, `manifest[]`, `token_traceability[]`, `blocking_reason` w/ `required_authorizations[]`) paired with Mode B header where prose accompanies it. |

---

## 3. Six-Axis Capability Decision Matrix (`EXEC-01`–`03`, `PORT-02`, `CF-18`)

### 3.1 Three-Step Capability Resolution State Machine (`CF-18`)

Replacing retired single-label capability heuristics (`CF-18`), Layer A evaluates every environment strictly via the six orthogonal axes from `SPECIFICATION.md` §11.1 (`PORT-02`)—never inferring capabilities from host product names (`PLAT-04`):

1. **Step 1 — Zero-Probe Introspection (`EXEC-01`):** Inspect declared session tools only:
   - `CORE`: `AlwaysPresent`
   - `FS`: `None` | `ReadOnly` | `ReadWrite`
   - `EXEC`: `None` | `Isolated` | `WorkspaceWritable`
   - `RENDER`: `None` (no rasterizer/exec tool available) | `UnprobedCandidate` (exec or standalone render tool declared)
   - `VISION`: `None` | `UserSuppliedOnly` | `ClosedLoop`
   - `PREVIEW`: `None` | `PassiveArtifact` *(zero `HasRenderEngine` credit)* | `InteractiveDOM`
   - **Hard Zero-Probe Rule:** If `EXEC = None` AND no render tool is declared -> set `RENDER = None`, **emit zero probing commands**, and skip `scripts/README.md`.
2. **Step 2 — Lazy Cross-OS Probing (`EXEC-02`):** Only when `EXEC != None` (or a render tool exists) AND the routed workflow actually needs `[Parser-Audit]`, `[Sanitized-Preview]`, `[Raster-Render]`, or `[Staged-Write]`, load `scripts/README.md` via `SKILL.md`'s single hook to query pre-installed runtime/renderer/font availability within authorized workspace boundaries (zero arbitrary host directory scans, zero localhost/network probes, zero silent package installs per `EXEC-04`).
3. **Step 3 — Smoke Qualification & Degraded-Engine Downgrades (`EXEC-03`, `ERR-01`, `ERR-02`):**
   - Broken/missing script or parser failure -> abort fail-closed (`ERR-01`), never retry with insecure parser flags, degrade `[Parser-Audit]` to `CORE` manual inspection + `SECURITY_UNVERIFIED_NO_PARSER`.
   - Broken/failing renderer binary -> downgrade `RENDER` to `None`.
   - Filter/CSS-dropping legacy renderer -> downgrade `RENDER` to `Limited` (append `VER-03` engine-limitation caveat; preserve valid SVG constructs per `ERR-02`).
   - Fontless container -> retain `RENDER = SpecCompliant` for text-free `Profile 1`/`Profile 2` graphics; downgrade `<text>`-bearing `Profile 2`/`Profile 3` verification with explicit font-substitution disclosure (`VER-03`, `RPT-03`).
   - Blind vision pipeline (returns metadata without image pixel inspection) -> downgrade `VISION` to `None` (or `UserSuppliedOnly` if user attachment perception worked), setting `HasVisualLoop = false`.

Derived Predicates (`SPECIFICATION.md` §14.1):
- `HasRenderEngine = (RENDER != None OR PREVIEW == InteractiveDOM)` (`PassiveArtifact` yields `False`).
- `HasVisualLoop = (HasRenderEngine AND VISION == ClosedLoop)`.

### 3.2 Asymmetric Host Routing Matrix (`PORT-02`)

| Host Archetype | Capability Context (`FS / EXEC / RENDER / VISION / PREVIEW`) | `HasRenderEngine` / `HasVisualLoop` | Verification & Delivery Routing | Ceiling / Special Constraints |
| :--- | :--- | :--- | :--- | :--- |
| **1. `CORE`-Only Chat** | `None / None / None / None\|UserSuppliedOnly / None` | `False / False` | Zero probes (`EXEC-01`). Manual `VER-02` (`source-syntax-reviewed`, `structurally-audited [manual]`). Fenced SVG XML + `OUT-01` phased batching. | `AUTO-03` gates high-risk `Profile 2/3`. `SECURITY_UNVERIFIED_NO_PARSER` on existing SVGs. Caps at `VERIFIED_WITH_CAPABILITY_GAPS`. |
| **2. Browser-Only IDE** | `ReadWrite / None / None / ClosedLoop / InteractiveDOM` | `True / True` *(new safe SVGs only)* | Host `FS` read/write (`PRES-03` in-memory preflight + read-back diff). `InteractiveDOM` strict XML parse (`XML/parser-checked` syntax only) + DOM/pixel inspection on newly authored `SAFE-04` static SVGs. | **Security Split (`SAFE-03`, `RPT-01`):** Untrusted/hazard existing SVGs CANNOT mount in `InteractiveDOM` (`PREVIEW_BLOCKED_UNSAFE`); `EXEC=None` means zero AST security clearance (`SECURITY_UNVERIFIED_NO_PARSER` on untrusted SVGs) -> **caps at `VERIFIED_WITH_CAPABILITY_GAPS` even on greenfield `Mode 1`** (`RPT-01`). |
| **3. Headless CI / Meta-Consumer** | `ReadWrite / WorkspaceWritable / SpecCompliant / None / None` | `True / False` | `[Parser-Audit]` + `[Staged-Write]` atomic per-file swap + `[Raster-Render]` programmatic non-empty/error check (`rendered`). | `VISION=None` -> zero `visually-inspected`/`reference-matched`/`batch-verified`. `AUTO-03` fails closed (`BLOCKED_PRECONDITION`) on unrendered high-risk `Profile 2/3` unless pre-authorized. Caps at `VERIFIED_WITH_CAPABILITY_GAPS`. |
| **4. Isolated Exec + Passive Card** | `ReadWrite / Isolated / Limited\|None / UserSuppliedOnly / PassiveArtifact` | `False` *(if `RENDER=None`)* / `False` | `[Parser-Audit]` runs via read/stdin (`XML/parser-checked` + AST security cleared). Writes use host `FS` sequential write + read-back diff (NO `[Staged-Write]`). | `PassiveArtifact` yields 0 `HasRenderEngine` credit; blocks echoing raw `PRES-01` active hazards into artifact cards (`SAFE-03`). `RENDER=Limited` triggers `VER-03`/`ERR-02` caveats. |
| **5. Read-Only Repo Audit** | `ReadOnly / None\|Isolated / None / None / None` | `False / False` | Reads brownfield exemplars (`SUP-04`), traverses `OD-07` workspace sprites (`SAFE-07`), runs read-only `Inspect & Audit`. | Mutating requests emit fenced XML blocks + `OUT-01` phased batching (0 workspace writes). `EXEC=None` discloses host symlink reliance (`SAFE-07`). |
| **6. Full-Capability Workstation** | `ReadWrite / WorkspaceWritable / SpecCompliant / ClosedLoop / InteractiveDOM\|None` | `True / True` | Full pipeline: `[Parser-Audit]` -> `[Sanitized-Preview]` (if `PRES-01`) -> `[Raster-Render]` across min/max scales & light/dark -> `[Visual-Inspect]` -> `[Staged-Write]`. | Only profile capable of reaching **`VERIFIED_COMPLETE`** (except `PRES-01` `sanitized-copy` previews or `OD-07` external-sprite render waivers, which cap at `VERIFIED_WITH_CAPABILITY_GAPS`). |

---

## 4. Asset Profile (1–3) × Autonomy Tier (1–4) × Analysis Depth (0–2) Interaction Model (`TQ-07`)

### 4.1 Strict Orthogonality & Renaming Resolution (`TQ-07`)

In recovered `E:\New\visual-analysis.md` §2.1, inspection effort was named `"Analysis tiers 0, 1, 2"`. Under Phase 1 v2.0, `"Tier"` denotes `Autonomy Tier 1–4` (`§10.1`), while asset complexity/construct scope is **`Asset Profile 1–3`** (`§15`). To eliminate terminology collision permanently (`TQ-07`), Layer A establishes **three strictly orthogonal dimensions** and renames the internal inspection effort metric to **`Analysis Depth (Depth 0, Depth 1, Depth 2)`**:

1. **Axis A — `Asset Profile` (`OUT-02`, §15, User/Task Construct Scope):**
   - `Profile 1 — Portable UI Icon & Geometric Mark`: Mandatory `Strict SVG 1.1 Baseline` (`OD-04`); strictly zero live `<text>` (permits `1–3` char geometric sans-serif monograms only; `4+` char wordmarks transition to `Profile 2/3` via `ENG-13`), zero `<filter>`, zero `<mask>` (aligned with `@svg-eng` `#13`; uses `ENG-05` cutouts or flat `<clipPath>`), flat/duotone or simple gradients.
   - `Profile 2 — Bounded Geometric Spot Graphic`: Default `Modern Static Baseline` (opt-in `Strict SVG 1.1`); finite canonical geometric shapes, layered gradient planes, `<clipPath>`, optional `<filter>` (`>= 3σ + offset`, `sRGB`), optional `<mask>`; text-free by default (explicit short badge labels follow `ENG-13`).
   - `Profile 3 — Simple Static Labeled Schematic`: Default `Modern Static Baseline` (opt-in `Strict SVG 1.1`); manually positioned bounded node/connector grid topologies (no statistical charts or automated graph layout per `Section 16`); portable live `<text>`/`<tspan>` with `>= 20%` H / `>= 25%` V clearances and `0.35em` `dy` (`ENG-13`), preferring `role="graphics-document"` (`ENG-14`).
2. **Axis B — `Autonomy Tier` (`AUTO-01`–`04`, §10.1, User Authorization & Safety Governance):**
   - `Tier 1 (Safe Autonomous)`: Native primitives, semantic `<g>`, `ENG-03` precision, clean static XML, read-only `Inspect & Audit`.
   - `Tier 2 (Proceed with Mandatory Disclosure)`: `AUTO-02` defaults (`24×24` grid, safe margin, `2px` round stroke, `#RRGGBB` standalone color, neutral a11y), `1B-Metaphor` conceptual choices, sketch wobble snap, authorized majority exemplar match -> disclosed in `RPT-05`.
   - `Tier 3 (Pre-Action User Authorization)`: All 9 canonical gates in `SPECIFICATION.md` §10.1: (1) strip/mutate `<script>`/`on*`/SMIL/`<foreignObject>`/external refs/contracts/`viewBox`, (2) `Mode 2` `viewBox` overflow or `Mode 3` canonical defect, (3) `Optimize` lossy/hook strip, (4) interop feature downgrade or `1–3` char monogram substitution, (5) conflicting explicit constraints or inconsistent `SUP-04` exemplars, (6) `1B` multi-target ambiguity or `1B-Exact` vs `1B-Metaphor` ownership ambiguity, (7) `Mode 4` unanchored `1–2` pilot sample gate, (8) `>= 2` files in-place overwrite or `commit-valid-with-ledger` partial commit, (9) `AUTO-03` unrendered high-visual-risk gate.
   - `Tier 4 (Hard Refusal / Scope Decline)`: `Section 16` non-goals, executing untrusted script, enabling DTD/XXE/SSRF/traversal, `SAFE-06` `<image>` raster wrapper, unverified claim inflation, fabricating binaries/hashes.
3. **Axis C — `Analysis Depth` (`Depth 0–2`, Internal-Only Inspection Pass Count in `[[visual-analysis]]`):**
   - `Depth 0 (Compact)`: `<= 3` geometric objects, flat/minimal shading, no/trivial labels -> 1 combined pass (`§3.1–3.5`), ~10-line compact internal `BLUEPRINT`.
   - `Depth 1 (Standard)`: `4–12` objects, moderate shading/gradients, or short badge labels -> sequential passes (`§3.1–3.7`), full `BLUEPRINT` template with brief entries.
   - `Depth 2 (Deep)`: `> 12` **bounded geometric objects** (strictly capped against `Section 16` painterly shading / multi-thousand-node polygon soup / automated multi-node graph routing), complex lighting/material planes, or dense manual schematic topologies -> full sequential passes + cross-check refinement pass + sub-blueprints per major group.

### 4.2 Formal Non-Override Proofs (`TQ-07`)

Layer A proves mathematically that `Analysis Depth (0–2)` is a **purely internal observation-rigor heuristic** that **never overrides `VIS-01` or `AUTO-03`**:

- **Theorem 1 (`Analysis Depth` $\perp$ `VIS-01` Visible Pre-Flight Plan):**
  Define the deterministic boolean predicate for emitting a visible `VIS-01` Pre-Flight Design Plan (`viewBox`, `safe_margin`, `components[]`, `palette_stroke_spec`, `text_posture`, aligned with `@svg-eng` `#13`):
  $$\text{Emit\_VIS01} \iff (\text{AutonomyTier} = 3) \lor \text{BatchPilotGate} \lor (\text{AssetProfile} = 3) \lor \big(\text{AssetProfile} = 2 \land (\text{uses}(\langle\text{filter}\rangle) \lor \text{uses}(\langle\text{mask}\rangle) \lor \text{layered\_gradient\_planes})\big)$$
  Because `AnalysisDepth` does not appear anywhere in `Emit_VIS01`:
  - A 2-box `Profile 3` schematic (`Depth 0`!) **still forces `Emit_VIS01 = True`**.
  - A 6-facet flat `Profile 1` geometric mark (`Depth 1`!) **keeps `Emit_VIS01 = False`** unless a Tier 3 gate independently triggers (using only an internal `BLUEPRINT`).
- **Theorem 2 (`Analysis Depth` $\perp$ `AUTO-03` Unrendered High-Risk Gate):**
  When `HasVisualLoop == False`, define the deterministic boolean predicate for the `AUTO-03` Tier 3 gate (`SPECIFICATION.md` §10.2 `AUTO-03`, broadened per `ARCH-REV-02` so `Profile 3` assets using `<filter>`/`<mask>` without `<text>` are gated consistently alongside `Profile 2`):
  $$\text{Trigger\_AUTO03} \iff (\neg\text{HasVisualLoop}) \land \Big[\big(\text{Mode} = \text{1B} \land (\text{Profile} = 3 \lor (\text{Profile} = 2 \land \text{has\_filter\_mask\_or\_multiplane}))\big) \lor \big((\text{Mode} \in \{1, 4\} \lor \text{Mode} = \text{3\_lockup}) \land ((\text{Profile} = 2 \land \text{has\_filter\_mask\_or\_text}) \lor (\text{Profile} = 3 \land (\text{has\_text} \lor \text{has\_filter\_or\_mask})))\big)\Big]$$
  Because `AnalysisDepth` does not appear anywhere in `Trigger_AUTO03`:
  - A simple 2-node labeled `Profile 3` schematic (`Depth 0`)—or a `Profile 3` asset using `<filter>`/`<mask>`—under `HasVisualLoop = False` **still triggers `AUTO-03` Tier 3 pause** (`BLOCKED_PRECONDITION` for Meta-Consumer).
  - A flat 8-primitive `Profile 1` or flat `Profile 2` spot illustration without `<filter>`/`<mask>`/`<text>` (`Depth 1`) under `HasVisualLoop = False` **remains exempt (`Trigger_AUTO03 = False`)** and executes in one turn!

### 4.3 Combined Interaction Matrix (`Profile` × `HasVisualLoop` × `Analysis Depth`)

| Asset Profile (`OUT-02`) | Typical `Analysis Depth` (Internal) | Example Request | `VIS-01` Visible Plan? | `AUTO-03` When `HasVisualLoop=False`? | `typography.md` Loaded? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`Profile 1`** (UI Icon / Mark) | `Depth 0` (`<= 3` objs) or `Depth 1` (`4–12` geom primitives) | `24×24` outline bell icon or `1–3` char geometric monogram | No *(internal `BLUEPRINT` only; emits if Tier 3 triggers)* | **Exempt** (`False`) | **No** *(unless rejecting `<text>` or verifying `1–3` char monogram vs `4+` char boundary)* |
| **`Profile 2`** (Flat Spot Graphic) | `Depth 1` (`4–12` flat geometric planes) | Flat geometric empty-state card without `<filter>`/`<mask>`/`<text>` | No *(unless Tier 3 triggers, e.g., `Mode 4` pilot)* | **Exempt** (`False`) | **No** |
| **`Profile 2`** (Rich / Labeled Spot) | `Depth 1` or `Depth 2` (bounded geometric shapes) | Spot illustration with `<filter>` shadow, `<mask>`, layered gradients, or short badge `<text>` | **Yes** (`<filter>`/`<mask>`/layered gradient planes -> same-turn inline plan if `HasVisualLoop=True` or no Tier 3) | **Triggered** (when `<filter>`, `<mask>`, `<text>`, or `1B` with multi-plane shading; `Mode 3` lockup w/ `<text>`) | **Yes** *(if `<text>` present)* |
| **`Profile 3`** (Labeled Schematic) | `Depth 0` (2-box) to `Depth 2` (dense bounded grid) | Any manually grid-aligned labeled node/connector schematic | **Yes — Always** (regardless of `Depth 0/1/2`) | **Triggered** (if `1B` schematic or emits live `<text>`, `<filter>`, or `<mask>`) | **Yes** *(always when `<text>` present)* |

**Exposure Decision (`TQ-07`):** `Analysis Depth (0–2)` is **strictly internal to `references/visual-analysis.md`**. It is never exposed in `SKILL.md` routing menus, user prompts, or `RPT-05` reports.

---

## 5. Document Loading Graph & Single `SKILL.md` Load Map

### 5.1 Single Source of Truth & Acyclic Loading Rules (`AD-11`, `TREE-04`)

1. **`SKILL.md` Is the Exclusive Load Map:** Only `SKILL.md` maps `[[doc-id]]` identifiers to relative package files and states when each file loads. Workflows, operations, and references never restate load conditions (`AD-11`).
2. **One-Level Acyclic Graph:** Every loaded file is directly 1 directory hop from `SKILL.md` (`TREE-04`). References never invoke workflows, operations, or other references as load instructions (cross-references `[[doc-id]]` are passive lookups, not runtime load directives).
3. **Delegation Without Cycles:** `workflows/batch-generation.md` delegates per-item synthesis to `create-from-reference.md` (`Mode 1`) or `create-variations.md` (`Mode 3`), and `SUP-03` executes compound workflows in sequence; both load paths are declared directly in `SKILL.md`'s Load Map so graph depth from `SKILL.md` remains strictly `1`.

```text
                        ┌───────────────────────────────────────┐
                        │           SKILL.md (Always)           │
                        │ Router + Load Map + Single B Hook     │
                        └──────┬───────────────────────┬────────┘
                               │ Level 2 (Selected)    │ Level 3 (Lazy, EXEC/RENDER != None)
             ┌─────────────────┴───────────────┐       ▼
             ▼                                 ▼   scripts/README.md (Layer B)
    workflows/ (Modes 1-5)            operations/ (SUP-01..02)
    ├─ create-from-reference          ├─ optimize
    ├─ modify-existing-svg            └─ inspect-and-audit
    ├─ create-variations
    ├─ batch-generation ──(item synthesis via SKILL.md)──▶ Mode 1 / Mode 3 workflow
    └─ debug-and-repair
             │
             └──────(All reference loads dispatched directly by SKILL.md Load Map)──────▶
                     references/{visual-analysis, design-language, svg-engineering,
                                 typography, quality-assurance}.md
```

### 5.2 Complete `SKILL.md` Load Map (Single Authoritative Table)

Legend: **●** Always loaded for this row · **○** Conditionally loaded when predicate holds · **—** Not loaded.

| Execution Mode / Operation | Primary Procedure (`workflows/` or `operations/`) | `[[visual-analysis]]` | `[[design-language]]` | `[[svg-engineering]]` | `[[typography]]` | `[[quality-assurance]]` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **`Mode 1` — Create from Reference** | `workflows/create-from-reference.md` | **●** | **○** *(if `SUP-04`: exemplars or tokens supplied)* | **●** | **○** *(if `Profiles 2–3` live `<text>`, or checking `Profile 1` `<text>`/monogram boundary)* | **●** |
| **`Mode 2` — Modify Existing SVG** | `workflows/modify-existing-svg.md` | **○** *(if Change Set not directly locatable by ID/text/label, multi-element, or involves animation/clip/mask/filter/nested transform)* | **○** *(if `SUP-04`: exemplars or tokens supplied)* | **○** *(if edit goes beyond trivial text/single-attr swap, alters CSS cascade/bounds, or inspects hazards; when skipped, `[[modify-existing-svg]]` embeds inline `ENG-14`/`OD-04` swap-safety invariants)* | **○** *(if `Profiles 2–3` `<text>` edited, or `Profile 1` text-ban check)* | **●** |
| **`Mode 3` — Create Variations** | `workflows/create-variations.md` | **●** | **●** | **●** | **○** *(if source or derived axis—e.g., `lockup`—contains `<text>` in `Profiles 2–3`)* | **●** |
| **`Mode 4` — Batch Generation** | `workflows/batch-generation.md` + (`[[create-from-reference]]` or `[[create-variations]]` per item) | **●** | **●** | **●** | **○** *(if any batch item uses `Profiles 2–3` live `<text>` or monogram check)* | **●** |
| **`Mode 5` — Debug & Repair** | `workflows/debug-and-repair.md` | **○** *(if defect root cause is unclear from parse/attr or requires symptom/appearance localization)* | **—** *(repair preserves existing style)* | **●** | **○** *(if `<text>` defect or illegal `Profile 1` `<text>` present)* | **●** |
| **`SUP-01` — `Optimize`** *(Explicit opt-in ONLY)* | `operations/optimize.md` | **○** *(if `Level 2 Lossy Simplification` on multi-object SVG — existing-SVG §6 semantic inventory)* | **—** | **●** | **○** *(if `<text>`/`<tspan>` whitespace or text hooks are in scope)* | **●** |
| **`SUP-02` — `Inspect & Audit`** *(Read-only)* | `operations/inspect-and-audit.md` | **●** *(existing SVG §6 inventory)* | **○** *(if multi-file set `QUAL-03` or `SUP-04` style audit)* | **●** | **○** *(if `<text>` present or `Profile 1` check)* | **●** |
| **`SUP-03` — Compound Routing** | Union of active workflows/operations above (non-mutating Phase 1 loaded/executed before mutating Phase 2) | Union of conditions | Union of conditions | Union of conditions | Union of conditions | **●** |

*(Notes on Load-Map Safety Guards: (1) Aligned with `@svg-eng` `#13`, `SKILL.md` carries the 1-line `Profile 1` zero-`<text>` / `1–3` char geometric monogram vs `4+` char wordmark rule so routine text-free `Profile 1` icons never load `typography.md`. (2) Per `ARCH-REV-02`, when `Mode 2` skips `[[svg-engineering]]` on a trivial text or single-attribute swap, `workflows/modify-existing-svg.md` enforces embedded `ENG-14` (`aria-labelledby`/`title`/`desc` preservation on text edits) and `OD-04` (`Strict SVG 1.1` vs `Modern Static` attribute legality) checks inline before mutation.)*

---

## 6. Progressive Disclosure & `[[doc-id]]` Cross-Reference Rules

### 6.1 Four-Stage Progressive Disclosure Protocol

| Disclosure Stage | Payload | Trigger | Budget / Rule |
| :--- | :--- | :--- | :--- |
| **Stage 0 (Metadata)** | `SKILL.md` YAML frontmatter (`name: iconography`, `description`) | Platform skill index startup | `description <= 450` chars (strictly `<= 1,024` spec cap); **front-load core SVG creation, surgical modification, repair, and audit keywords in the first `200–250` chars** so host description truncation preserves recall (`#24`). |
| **Stage 1 (Activation)** | `SKILL.md` body | Skill invoked by user/orchestrator | Target `220` lines (hard ceiling `250` lines, `~2,300` tokens — well under `500`-line/`5,000`-token recommendation). Contains **only** routing, `[[doc-id]]` rule, 6-axis `EXEC-01` check, Profile/Autonomy summaries, Load Map, irreducible honesty floor, and single Layer B hook. |
| **Stage 2 (Task Scope)** | 1 workflow/operation (or union for `SUP-03`) + required `references/` | After Stage 1 Routing Tuple locks | Loaded strictly on-demand per Load Map. Never pre-loads unused `design-language.md` (in plain `Mode 1/2/5`), `typography.md` (in text-free `Profile 1/2`), or `optimize.md` (unless explicitly requested). |
| **Stage 3 (Optional Layer B)** | `scripts/README.md` | Only when `EXEC != None` or `RENDER != None` AND task needs tooling | Lazily read via `SKILL.md` single hook (`EXEC-02`). Skipped completely when `EXEC = None & RENDER = None` or in Lite Bundle (`EXEC-01`). |

### 6.2 Canonical `[[doc-id]]` Cross-Reference Rules (`AD-12`, `BUNDLE-01`–`03`)

1. **Dual-Environment Resolution Rule (Stated Verbatim in `SKILL.md`):**
   > *Document Cross-Reference Rule:* Every `[[doc-id]]` token resolves to the relative path mapped in the `SKILL.md` Load Map when executing from the multi-file `iconography/` package, OR to the section headed `## [[doc-id]]` when executing from a single-file bundle.
2. **Canonical 13-ID Registry:**
   - `[[SKILL]]` (`SKILL.md`)
   - `[[visual-analysis]]` (`references/visual-analysis.md`)
   - `[[design-language]]` (`references/design-language.md`)
   - `[[svg-engineering]]` (`references/svg-engineering.md`)
   - `[[typography]]` (`references/typography.md`)
   - `[[quality-assurance]]` (`references/quality-assurance.md`)
   - `[[create-from-reference]]` (`workflows/create-from-reference.md`)
   - `[[modify-existing-svg]]` (`workflows/modify-existing-svg.md`)
   - `[[create-variations]]` (`workflows/create-variations.md`)
   - `[[batch-generation]]` (`workflows/batch-generation.md`)
   - `[[debug-and-repair]]` (`workflows/debug-and-repair.md`)
   - `[[optimize]]` (`operations/optimize.md`)
   - `[[inspect-and-audit]]` (`operations/inspect-and-audit.md`)
3. **Zero Relative Paths Outside `SKILL.md` Load Map:** Files inside `references/`, `workflows/`, and `operations/` MUST cite sibling files solely via `[[doc-id]]` (and optional section/requirement IDs such as `[[svg-engineering]] §3.3` or `ENG-07`). Never write `../references/...` or `./...`, ensuring `dist/iconography-lite.md` is a lossless concatenation without text rewriting (`BUNDLE-01`–`03`).
4. **Bundle Manifest Header Recognition:** When running from a single-file or stripped Lite Bundle (`TQ-05`), `SKILL.md` inspects any top-level `<!-- iconography-bundle: profile=<tier>; files=<n>; scripts_included=false; omitted=<doc-id,...> -->` banner (`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md` §5.2 & §6.2) to recognize intentionally omitted modules immediately before attempting to resolve `[[doc-id]]`.

---

## 7. Missing-Capability & Missing-File Graceful Degradation

### 7.1 Missing-Capability Degradation & `OUT-01` Phased `FS=None` Batching

| Missing / Restricted Capability | Behavioral Degradation (`CORE` Contract) | Mandatory Disclosure / Outcome Impact (`RPT-01`–`05`) |
| :--- | :--- | :--- |
| **`FS = None` or `FS = ReadOnly`** | Emit complete, untruncated fenced `svg` XML blocks paired with deterministic kebab-case filenames (`OUT-01`, `OUT-03`). (`ReadOnly` still inspects existing workspace exemplars/sprites.) | Disclose delivery via inline XML blocks (`FS` absent/read-only). Never silently collapse into `<symbol>` sprite sheets unless explicitly requested (`OUT-01`). |
| **`FS = None / ReadOnly` + Large Batch (`OUT-01` Phased Delivery)** | When *N* items risk output truncation: **(1) Phase 1:** Lock Set Style Contract + reserve **all *N* globally unique `NCName` ID prefixes** (`<asset-slug>-*`) in the full *N*-item ID Reservation Ledger + complete `ERR-03` preflight across all inputs and slice `1..k`; emit slice `1..k` complete SVGs + unified `OUT-03` Status Ledger (`Emitted k of N; Pending N-k`). **(2) Phase 2..m:** Re-anchor strictly to Phase 1's Set Style Contract and ID Reservation Ledger, verify cross-phase style/ID continuity (`QUAL-03`, `ENG-15`), emit verified slices until `N of N` complete. | Intermediate turns emit **`Outcome State = COMPLETED_PARTIAL`** (`Emitted k of N; Pending N-k`). Final turn (`N of N`) transitions to `VERIFIED_WITH_CAPABILITY_GAPS` (or `VERIFIED_COMPLETE` only if all `RPT-01` requirements hold). |
| **`FS = ReadWrite` + `EXEC != WorkspaceWritable`** (`None` or `Isolated`) | Cannot invoke `[Staged-Write]`. Perform full baseline read + complete in-memory `ERR-03` preflight validation across all *N* items prior to the first host `FS` write; execute single scoped host `FS` write(s) + post-write read-back diff (`PRES-03`). On mid-commit host I/O failure: halt immediately, attempt compensating restoration from buffered baselines (for `atomic-all` aborts, or aborted target only under authorized `commit-valid-with-ledger`), record exact disk state per item in `OUT-03` ledger. | **Never** promise OS-level multi-file crash atomicity (`OD-05`, `ERR-03`). Explicitly disclose reliance on sequential host `FS` calls and report exact restoration outcomes. |
| **`EXEC = None`** | Zero probes (`EXEC-01`). Manual lexical/structural audit (`VER-02`). Strict lexical `SAFE-07` containment check (`..`, `.git/`, protocol schemes, OS reserved names). **Never** create LLM/regex sanitized preview copies (`SAFE-03`). | Attach `SECURITY_UNVERIFIED_NO_PARSER` on untrusted existing SVGs/sprites (`SAFE-05`); disclose host `FS` sandbox reliance for OS symlinks (`SAFE-07`); emit `PREVIEW_BLOCKED_UNSAFE` if untrusted/hazard preview requested; **cap Outcome State at `VERIFIED_WITH_CAPABILITY_GAPS`** even if `InteractiveDOM + ClosedLoop` ran (`RPT-01`). |
| **`RENDER = None` (and `PREVIEW != InteractiveDOM`)** | `HasRenderEngine = False`. Skip `VER-03`/`VER-04`. Emit **zero** `PNG`/`WebP` companions or stub binaries (`PORT-03`). Enforce `AUTO-03` Tier 3 gate on high-risk `Profile 2/3` tasks. | Omit `rendered`, `visually-inspected`, `reference-matched`, `batch-verified`; disclose missing rasterizer under `Unverified / Not Run` (`RPT-03`, `RPT-04`). |
| **`RENDER = Limited`** | Execute `[Raster-Render]` on supported subset; preserve valid SVG constructs intact (`ERR-02`). | Append engine-limitation caveat on `rendered` claim (`VER-03`); list unrendered/dropped constructs under `Unverified / Not Run`. |
| **`VISION != ClosedLoop`** | `HasVisualLoop = False`. Enforce `AUTO-03` Tier 3 gate on high-risk `Profile 2/3` tasks. Keep `Mode 1B` disabled if `VISION = None` (`INP-01`). | Never claim `visually-inspected` or `reference-matched`; cap `VER-05` at `structurally-batch-checked` and `VER-06` at `structurally-modification-scoped`. |
| **`PREVIEW = PassiveArtifact`** | Zero `HasRenderEngine` credit. Block echoing raw `PRES-01` active-hazard or untrusted SVGs into auto-rendered artifact output (`SAFE-03`). | Disclose passive-card non-verification; emit `PREVIEW_BLOCKED_UNSAFE` if active hazards prevent artifact card display. |

### 7.2 Missing-File Degradation Matrix (Partial Installs & Stripped Lite Bundles)

Layer A never crashes silently when one or more auxiliary files are unreadable or omitted by a stripped Lite Bundle (`<!-- iconography-bundle: profile=...; omitted=... -->`):

| Missing Layer A File(s) | Fallback Behavior | Gate / Claim Impact |
| :--- | :--- | :--- |
| **`operations/optimize.md`** | Refuse lossy optimization cleanly. Permit Hook-Safe Lossless cleanup only if explicitly confirmed; otherwise halt cleanly. | Cite omitted `[[optimize]]` under `Unverified / Not Run` (or `BLOCKED_PRECONDITION` if lossy cleanup was requested). |
| **`workflows/batch-generation.md`**, **`create-variations.md`**, **`design-language.md`** | For single-asset `Mode 1/2/5` without `SUP-04`: unaffected. For `Mode 3/4` or `SUP-04` brownfield/token requests: **do not invent ad-hoc multi-item style rules**; halt cleanly (`BLOCKED_PRECONDITION`) if full `Mode 4`/`SUP-04` governance is unavailable, or allow single-item degraded fallback only with explicit user confirmation. | Disclose exact omitted `[[doc-id]]` modules per `RPT-03`. |
| **`references/typography.md`** | `Profile 1` text-free tasks unaffected. For `Profiles 2–3` live `<text>` tasks: enforce `SKILL.md` core floor (`ENG-13` generic fallback stacks, unitless `font-size`, trimmed content, non-combined `dy`, `>= 20%` H / `>= 25%` V clearance) OR pause at Tier 3 if complex multi-line/RTL/CJK text layout is requested. | Disclose `[[typography]]` unavailable; flag text fit under `RPT-06` & `Unverified / Not Run`. |
| **`operations/inspect-and-audit.md`** | Execute read-only `0`-write audit using `SKILL.md` 4-Layer Quality summary + `[[quality-assurance]]` + `[[svg-engineering]]` + `[[visual-analysis]]`. | State `[[inspect-and-audit]]` procedure unavailable; preserve `Asset Audit Verdict` + `RPT-06` pinpoint structure. |
| **`workflows/<mode>.md`** (`Mode 1, 2, or 5`) | Follow the mode's 1-line contract, `PRES-01..03`, and Tier 1–4 invariants inside `SKILL.md` with conservative non-destructive defaults. | State exact missing workflow file under `Unverified / Not Run` / limitations. |
| **`references/quality-assurance.md`** | `SKILL.md`'s irreducible honesty floor governs: enforce 5 Outcome States precedence, never claim unexecuted parser/render/visual checks, emit concise 3-field (or Meta-Consumer) summary. | State `[[quality-assurance]]` unavailable; cap at `VERIFIED_WITH_CAPABILITY_GAPS` (`structurally-audited [partial]`). |
| **`references/visual-analysis.md`** or **`svg-engineering.md`** | `SKILL.md` maintains hard `ENG-01`/`SAFE-01..07`/`AUTO-01..04` safety floors; pause at Tier 3 (`BLOCKED_PRECONDITION` for Meta-Consumer) on non-trivial `1B`, `Mode 2/5`, or `Profile 2/3` tasks lacking engineering/analysis reference. | Never stop silently; surface explicit missing-reference diagnostic and `VERIFIED_WITH_CAPABILITY_GAPS` or `BLOCKED_PRECONDITION`. |
| **Everything except `SKILL.md`** | `SKILL.md` remains self-consistent as an emergency minimal floor for simple `Profile 1` `Mode 1A` creation or Tier 4 / `BLOCKED_PRECONDITION` gating on complex tasks. | Explicitly disclose degraded single-file state (`RPT-03`). |

---

## 8. Document Responsibility Matrix (Zero Duplication)

Every rule family from `SPECIFICATION.md` has **exactly one canonical owner** in Layer A. Cross-file references use `[[doc-id]]` rather than duplicating prose.

| File (`[[doc-id]]`) | Canonical Primary Ownership (Single Source of Truth) | Must NOT Duplicate (Owned Elsewhere) |
| :--- | :--- | :--- |
| **`SKILL.md`** (`[[SKILL]]`) | Frontmatter (`<= 450` chars); `[[doc-id]]` resolution & bundle-manifest rule; `EXEC-01` zero-probe 6-axis introspection; Routing Tuple (`MODE-01..05` + `SUP-01..03` + `SUP-04`); `Profile 1–3` classifier & `Profile 1` `<text>`/`1–3` char monogram boundary; `Tier 1–4` + `AUTO-03`/`04` summary; **Single Load Map**; irreducible `RPT-01/04/05` honesty floor; **Single Layer B hook**. | Full SVG geometry/filter/gradient tutorials (`[[svg-engineering]]`), defect repair catalog (`[[debug-and-repair]]`), detailed observation passes (`[[visual-analysis]]`), QA tolerances/checklists (`[[quality-assurance]]`), CLI flags/script names (`scripts/README.md`), platform install steps (`PLATFORMS.md`). |
| **`references/visual-analysis.md`** (`[[visual-analysis]]`) | Raster & existing-SVG observation (`VA-01..06`, `[O/I/R/U]` tags, `1000`-unit ratio frame); internal **`Analysis Depth (0–2)`** (`TQ-07`); `INP-03` ambiguity/blur gating; `1B-Exact` 7-tier fidelity vs `1B-Metaphor`; internal `BLUEPRINT` template & deterministic projection to visible `VIS-01` Pre-Flight Plan; existing-SVG §6 contract/animation/hazard/sprite inventory. | Cross-asset Style Profile reconciliation (`[[design-language]]`), SVG XML/geometry/paint syntax (`[[svg-engineering]]`), verification state precedence/claims (`[[quality-assurance]]`), `Mode 5` defect catalog (`[[debug-and-repair]]`). |
| **`references/design-language.md`** (`[[design-language]]`) | `SUP-04` brownfield exemplar extraction & user design-token static/inline resolution (`OUT-04` traceability summary); `Style Profile Record` & `Set Style Contract` schema; `DL-07..09` uncertainty vs estimation tolerance & interval overlap; `DL-20..23` tonal ramps & scaling adaptation; `DL-30..34` anti-drift (subordinated to `ERR-03`); `DQ-01..12` set checks. | Single-image observation passes (`[[visual-analysis]]`), low-level SVG attribute syntax (`[[svg-engineering]]`), `Mode 4` batch persistence/phased slicing mechanics (`[[batch-generation]]`). |
| **`references/svg-engineering.md`** (`[[svg-engineering]]`) | `ENG-01`–`ENG-12`, **unified 5-context `ENG-14` ARIA matrix** (aligned with `@svg-eng` `#13`), `ENG-15`–`ENG-16`; `OD-04` `Strict SVG 1.1` vs `Modern Static` compatibility matrix; `VIS-03`/`VIS-04`; `SAFE-04`/`SAFE-06` output allowlist; `OD-07` sprite mechanics; `SE-40..44` surgical edits (`PRES-02`); `SE-50..61` animation/script preservation (`PRES-01`); precision/merge low-level primitives. | Deep `<text>`/`<tspan>` clearance/RTL/CJK mechanics (`[[typography]]`), `Optimize` authorization flow (`[[optimize]]`), `Mode 5` repair workflow (`[[debug-and-repair]]`), 5 Outcome States / 7 Claims (`[[quality-assurance]]`). |
| **`references/typography.md`** (`[[typography]]`) | `ENG-13` live `<text>` & `<tspan>` mechanics for `Profiles 2–3` (generic stacks, unitless `font-size`, whitespace trim, `0.35em` `dy` vs `dominant-baseline`, `>= 20%` H / `>= 25%` V clearances, RTL/CJK margins); `Profile 1` `1–3` char geometric monogram vs `4+` char wordmark / `AUTO-04` no-prose-outlining gate; `Profile 3` `role="graphics-document"` navigable-label guidance (cross-linking `[[svg-engineering]]` for full `ENG-14`). | Non-text geometry/path/filter rules (`[[svg-engineering]]`), general visual observation (`[[visual-analysis]]`), full 5-context ARIA matrix (`[[svg-engineering]]`). |
| **`references/quality-assurance.md`** (`[[quality-assurance]]`) | 4-Layer Quality Model (§9.1); 5 Outcome States precedence + `Asset Audit Verdict` + 7 Claim Categories (§14.2); `VER-01..06` verification sequence & currency; `SAFE-01..05`/`SAFE-07` verification safety rules; `PORT-04` finite retry budget; calibrated `TOL-01..09` tolerances; `RPT-01..06` Mode A (3-field), Mode B (structured), & Meta-Consumer (`iconography.report.v1`) contracts. | Mode-specific editing steps (`workflows/*`), SVG construction tutorials (`[[svg-engineering]]`), `Inspect & Audit` read-only intake flow (`[[inspect-and-audit]]`). |
| **`workflows/*.md` (5 files)** | Strictly mode-specific staged procedure (`MODE-01..05`): Tier 3 gates (`1B` ownership, `viewBox` overflow, canonical defect, unanchored `1–2` pilot), `Mode 2` inline `ENG-14`/`OD-04` swap-safety check (when skipping `[[svg-engineering]]`) & `Mode 3` `Profile 1` CSS adaptive upgrade gate (`CR-06`), `PRES-03` write rules, `ERR-03` `atomic-all` preflight & `OUT-01`/`OUT-03` batch ledger (`Mode 4`), Confirmed Defect dependency triage + strict zero-optimize `NO_DEFECTS_FOUND` (`Mode 5`). | Restating `SKILL.md` Load Map (`AD-11`), copying `ENG-*` standards or `RPT-*` claim tables, calling scripts or naming CLI commands (`DEP-06`). |
| **`operations/optimize.md`** (`[[optimize]]`) | `SUP-01` explicit opt-in gate, Level 1 (`Hook-Safe Lossless`) vs Level 2 (`Tier 3 Lossy Simplification`), `VER-04` visual equivalence gate, byte/node delta reporting (`RPT-02`). | Defect diagnosis/repair (`[[debug-and-repair]]`); **never** loaded implicitly by `Mode 5`. |
| **`operations/inspect-and-audit.md`** (`[[inspect-and-audit]]`) | `SUP-02` strictly read-only (`1..N -> 0` writes) single/multi-file audit orchestration, non-pausing `PRES-01` hazard reporting, `OD-07` transitive sprite check coordination, `RPT-06` pinpoint finding assembly, `Asset Audit Verdict` + execution `Outcome State`. | File writes, `Optimize`, or mutating repairs (offers remediation options only). |

*(External Boundary Wall: Layer B `scripts/*` implements optional deterministic execution recipes/scripts only and defines zero new standards (`DEP-04`); Layer C `PLATFORMS.md` + `dist/*` handles installation and packaging without editing Layer A prose (`DEP-05`, `PLAT-03`).)*

---

## 9. Layer A Budget Estimation (`TQ-05`) & Acceptance Criteria

### 9.1 Estimated Line & Token Budget Across All 13 Files (`TQ-05`)

Estimates assume dense, zero-duplication Markdown (`~9.5–10.5` tokens/line, `~52–60` bytes/line) aligned with `@portability` (`#24`):

| # | Package File (`iconography/...`) | Authoring Target (Lines) | Hard Max Ceiling (Lines) | Est. Tokens (Target) | Est. Size (KB) | Notes / Comparison vs Recovered v1.x |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | `SKILL.md` | **220** | **250** | ~2,300 | ~13 KB | Frontmatter `<= 450` chars (`200–250` trigger lead); well below `500` lines / `5,000` tokens. |
| 2 | `references/visual-analysis.md` | **260** | **300** | ~2,600 | ~15 KB | v1.x was 299 lines; adds `VIS-01` projection & `PRES-01`/`02` §6 hooks. |
| 3 | `references/design-language.md` | **240** | **280** | ~2,400 | ~14 KB | v1.x was 248 lines; adds `SUP-04`/`OUT-04`, removes retired claim prose. |
| 4 | `references/svg-engineering.md` | **400** | **450** | ~4,200 | ~24 KB | v1.x was 450 lines; removes `Optimize` workflow prose, adds `OD-04`/`ENG-07`/`ENG-14`/`SAFE-04`. |
| 5 | `references/typography.md` | **160** | **200** | ~1,500 | ~9 KB | Scoped strictly to `Profiles 2–3` `ENG-13`/`ENG-14` + `Profile 1` monogram gate. |
| 6 | `references/quality-assurance.md` | **280** | **320** | ~2,900 | ~17 KB | v1.x was 299 lines; retires redundant checklists, adds 5 Outcomes / 7 Claims / `RPT-05` + `iconography.report.v1`. |
| 7 | `workflows/create-from-reference.md` | **130** | **160** | ~1,200 | ~7 KB | `MODE-01` (`1A` / `1B-Exact` / `1B-Metaphor`, `AUTO-03`). |
| 8 | `workflows/modify-existing-svg.md` | **140** | **170** | ~1,350 | ~8 KB | `MODE-02` (Change Set, CSS cascade, `viewBox` overflow, `PRES-03`). |
| 9 | `workflows/create-variations.md` | **120** | **140** | ~1,150 | ~7 KB | `MODE-03` (Canonical defect gate, `lockup` transition, `ENG-15` IDs). |
| 10 | `workflows/batch-generation.md` | **130** | **160** | ~1,300 | ~8 KB | `MODE-04` (Set Style Contract, pilot gate, `ERR-03`, `OUT-01`/`03`). |
| 11 | `workflows/debug-and-repair.md` | **150** | **180** | ~1,450 | ~9 KB | `MODE-05` (Defect dependency triage, zero-optimize `NO_DEFECTS_FOUND`). |
| 12 | `operations/optimize.md` | **110** | **130** | ~1,050 | ~6 KB | `SUP-01` extracted cleanly out of Mode 5. |
| 13 | `operations/inspect-and-audit.md` | **120** | **150** | ~1,150 | ~7 KB | `SUP-02` read-only `1..N -> 0` audit + `Asset Audit Verdict`. |
| **Total** | **Full Layer A (13 Files)** | **2,460** | **2,890** | **~24,550** | **~144 KB** | Meets `~2,500`-line v1.x budget target despite adding `SUP-01..04`, `SAFE-*`, `PRES-*`, `RPT-*`! |

### 9.2 Tiered Lite-Bundle Degradation Policy (`TQ-05`, `OD-P2-01`, Aligned with `@portability` `#24`)

When `dist/iconography-lite.md` (Tier 0 Full Lite, ~2,460 lines / ~24.5k tokens / ~144 KB) fits host upload/context caps (per `@portability` `#24` `TQ-08` findings), ship all 13 files. If a tight host context requires truncation, Layer C emits suffixed variants in strict descending order **never silently dropping `SAFE-*`, `ENG-*`, `AUTO-*`, or `RPT-*` core floors**:

| Bundle Tier | Stripped `[[doc-id]]` Files | Est. Lines / Tokens | Embedded Header Marker & Preserved Capabilities |
| :--- | :--- | :---: | :--- |
| **Tier 0 (Full Lite)** | None (all 13 Layer A files) | ~2,460 lines / ~24.5k tok | `<!-- iconography-bundle: profile=tier-0-full; files=13; scripts_included=false; omitted=none -->`; default `dist/iconography-lite.md`; all Modes 1–5 + `SUP-01..04` intact. |
| **Tier 1 (No-Optimize)** | Drop `[[optimize]]` | ~2,350 lines / ~23.5k tok | `<!-- iconography-bundle: profile=tier-1-no-opt; files=12; scripts_included=false; omitted=optimize -->`; `SUP-01` declines cleanly (`RPT-03` / `BLOCKED_PRECONDITION`). |
| **Tier 2 (Single-Asset Core)** | + Drop `[[batch-generation]]`, `[[create-variations]]`, `[[design-language]]` | ~1,860 lines / ~18.6k tok | `<!-- iconography-bundle: profile=tier-2-single; files=9; scripts_included=false; omitted=optimize,batch-generation,create-variations,design-language -->`; `Modes 1, 2, 5` + `Inspect & Audit` intact; `Modes 3, 4` & `SUP-04` degrade per Section 7.2. |
| **Tier 3 (`< 32k` Micro-Chat)** | + Drop `[[typography]]`, `[[inspect-and-audit]]` | ~1,580 lines / ~15.8k tok | `<!-- iconography-bundle: profile=tier-3-p1; files=7; scripts_included=false; omitted=optimize,batch-generation,create-variations,design-language,typography,inspect-and-audit -->`; `Profile 1` + basic `Mode 2/5` core intact; live `<text>` & formal audit degrade per Section 7.2. |
| **Tier 4 (Emergency Floor)** | `SKILL.md` only | ~220 lines / ~2.3k tok | `<!-- iconography-bundle: profile=tier-4-skill-only; files=1; scripts_included=false; omitted=all-subdocs -->`; irreducible routing, safety & honesty floors only. |

### 9.3 Layer A Acceptance Criteria (`AC-LA-01`–`AC-LA-12`)

Phase 3 authoring of the 13 Layer A files is accepted **only** when every criterion below passes verification:

1. **`AC-LA-01` Topology & Depth Check:** Exactly 13 Layer A files exist under `iconography/` at depth `<= 1` (`TREE-04`), zero `assets/` (`TREE-05`), zero root docs/tests (`TREE-03`).
2. **`AC-LA-02` Tool-Neutrality Lint:** Regex/token scan across all 13 Layer A files yields **0 matches** for host platform names, external renderer/package names, `.py` filenames, CLI flags, or OS paths, and **exactly 1 match** for `scripts/` (the conditional `scripts/README.md` hook in `SKILL.md`).
3. **`AC-LA-03` Zero Retired Vocabulary Lint:** Token scan across all 13 Layer A files yields **0 matches** for retired v1.x identifiers (`WORKSTREAM_LEDGER.md` ban list).
4. **`AC-LA-04` `SKILL.md` & Load-Map SSOT Check:** `SKILL.md` `description <= 450` chars (primary triggers in first `200–250` chars), body `<= 250` lines (`<= 3,000` tokens), and **only** `SKILL.md` defines the Load Map (`AD-11`).
5. **`AC-LA-05` `[[doc-id]]` & Lite-Bundle Round-Trip:** Every internal reference outside `SKILL.md`'s Load Map uses `[[doc-id]]`; concatenating Layer A under `## [[doc-id]]` resolves 100% of cross-references with 0 dangling IDs (`BUNDLE-01`–`03`).
6. **`AC-LA-06` Budget Compliance (`TQ-05`):** Each of the 13 files stays within its Section 9.1 hard line ceiling, and total Layer A stays `<= 2,890` lines (targeting `<= 2,460` lines).
7. **`AC-LA-07` Security-Before-Render Ordering (`CF-06`):** Every workflow touching existing SVGs executes Phase 2 (`INP-01` + `SAFE-01..05` + `SAFE-07` + `OD-07`) **before** any render/DOM preview call, and enforces `SAFE-03` (`PREVIEW_BLOCKED_UNSAFE` under `EXEC=None`).
8. **`AC-LA-08` `Mode 5` vs `SUP-01` & `SUP-02` Separation (`OD-01`):** `Mode 5` explicitly blocks optimization and returns `NO_DEFECTS_FOUND` (`1 -> 0`) on bloated valid SVGs; `SUP-01` executes only on explicit opt-in; `SUP-02` enforces `0` writes and non-pausing hazard reporting.
9. **`AC-LA-09` `SUP-03` Compound & `SUP-04` Modifier Coverage:** Compound `Audit + Repair` executes `SUP-02` completely before Tier 3 pause, emitting completed Phase 1 diagnostics alongside `BLOCKED_PRECONDITION`; `SUP-04` loads `[[design-language]]` across `Modes 1–4` without mode-ID collisions.
10. **`AC-LA-10` `TQ-07` Non-Override Proof:** Adversarial test scenarios confirm `Depth 0` `Profile 3` (including `<text>` or `<filter>`/`<mask>`) triggers `VIS-01` & `AUTO-03` (`HasVisualLoop=False`), while `Depth 1` flat `Profile 1/2` skips `AUTO-03` and visible `VIS-01` (unless Tier 3 gated).
11. **`AC-LA-11` Degradation & `OUT-01` Phased Continuity:** Capability-stripped simulation (`FS=None, EXEC=None, RENDER=None, VISION=None, PREVIEW=None`) runs `EXEC-01` with 0 probes, handles large batches via `OUT-01` phased `COMPLETED_PARTIAL` + ID reservation without silent `<symbol>` switch, and degrades gracefully when individual `[[doc-id]]` files are unreadable.
12. **`AC-LA-12` Dual `RPT-05` + Meta-Consumer Contract:** Routine `Mode 1` / simple `Mode 2` human turns produce concise 3-field plain-English output; Meta-Consumer turns fail closed on Tier 3 (`BLOCKED_PRECONDITION`) with extractable `iconography.report.v1` JSON; Section 17.2 Benchmarks 1–12 map cleanly onto Layer A workflows.

---

## 10. Architectural Decision Records (9-Field Format)

### `ADR-LA-01` — 13-File Layer A Topology & Single `scripts/README.md` Hook
- **Problem:** Phase 1 v2.0 added `SUP-01` (`Optimize`), `SUP-02` (`Inspect & Audit`), `SUP-03` (Compound Routing), and `SUP-04` (Brownfield/Tokens in Modes 1–4) while `OD-01` restricted primary modes to 5 and `OD-S0-02` mandated `operations/` + `typography.md` for `Profiles 2–3`. Layer A needed to absorb these without bloating `SKILL.md` or leaking Layer B tool dependencies.
- **Phase 1 Req:** `OD-01`, `MODE-01..05`, `SUP-01..04`, `PORT-01`, `EXEC-01..02`, `TREE-04` (`OD-S0-02`).
- **Options:** (a) Embed `Optimize` inside `debug-and-repair.md` and `Inspect & Audit` inside `quality-assurance.md`; (b) Create a 6th/7th workflow in `workflows/`; (c) 13-file Layer A (`SKILL.md` + 5 `references/` + 5 `workflows/` + 2 `operations/{optimize,inspect-and-audit}.md`) at depth 1 with a single `SKILL.md` hook to `scripts/README.md`.
- **Reasoning:** Option (a) caused `CF-03` (silent optimization inside Mode 5) and bloated `quality-assurance.md`. Option (b) violated `OD-01` (strictly 5 primary modes). Option (c) isolates supporting operations cleanly at depth 1 (`agentskills.io` verified valid per `@portability` `#24`), keeps `Mode 5` defect-only, and isolates Layer B behind one conditional `SKILL.md` line (`DEP-03`).
- **Selection:** Option (c) — 13-file Layer A topology + single conditional `scripts/README.md` hook in `SKILL.md`.
- **Trade-offs:** Adds 2 files to `iconography/` (increasing full Lite Bundle file count from 11 to 13, mitigated by zero-duplication budgeting keeping total lines ~2,460).
- **Failure Conditions:** Any workflow/reference naming `.py` scripts or CLI flags directly; `Mode 5` loading `operations/optimize.md`; directory depth > 1.
- **Verification Method:** Static grep lint (`AC-LA-02`), directory tree depth validator (`AC-LA-01`), and `Mode 5` negative non-mutation tests on bloated valid SVGs.
- **Residual Limits:** A restrictive third-party ZIP uploader rejecting custom depth-1 dir names (`workflows/`/`operations/`) would require a Layer C packaging adapter (tracked by `@portability` as `Not Tested` until Phase 3).

### `ADR-LA-02` — Orthogonality & Internalization of `Analysis Depth (0–2)` (`TQ-07`)
- **Problem:** Recovered `visual-analysis.md` §2.1 used `"Analysis tiers 0, 1, 2"` based on object counts (`<=3`, `4–12`, `>12`), risking terminology collision with `Autonomy Tier 1–4` and potentially conflicting with `Asset Profile 1–3`, `VIS-01` Pre-Flight Plan triggers, and `AUTO-03` unrendered risk gates.
- **Phase 1 Req:** `OUT-02`, `VIS-01`, `AUTO-01`, `AUTO-03` (`OD-02`, `OD-03`), `RPT-05`, `Section 16`.
- **Options:** (a) Replace `Analysis Depth` completely with `Asset Profiles 1–3`; (b) Expose `Analysis Tier 0–2` in `SKILL.md` alongside `Profile 1–3` and `Autonomy Tier 1–4`; (c) Rename to internal-only **`Analysis Depth (Depth 0–2)`** inside `visual-analysis.md` and formally subordinate it to `Asset Profile` and `Autonomy Tier` predicates.
- **Reasoning:** Option (a) loses useful observation-pass scaling between a 2-primitive circle-check icon and a 10-shape flat spot graphic. Option (b) creates `"Tier 2"` ambiguity and leaks internal jargon into `RPT-05`. Option (c) retains observation efficiency inside `visual-analysis.md`, eliminates `"Tier"` collision, caps `Depth 2` to bounded geometric shapes (`Section 16`), and mathematically isolates `VIS-01` and `AUTO-03` predicates from `Analysis Depth`.
- **Selection:** Option (c).
- **Trade-offs:** Requires careful onboarding prose in `visual-analysis.md` clarifying that `Depth 2` never authorizes painterly/organic auto-traced artwork.
- **Failure Conditions:** Any workflow skipping `VIS-01` on a 2-node `Profile 3` schematic (`Depth 0`) or skipping `AUTO-03` when `HasVisualLoop=False`.
- **Verification Method:** Boundary matrix verification (`AC-LA-10`) across `Depth 0` `Profile 3` and `Depth 1` flat `Profile 1/2` cases under `HasVisualLoop=False`.
- **Residual Limits:** Object-count cutoffs (`3`, `12`) remain heuristics for pass count only; agents must escalate depth mid-analysis if hidden geometric sub-parts emerge (`VA-03`).

### `ADR-LA-03` — Reordered Security-First Six-Phase Pipeline & `SUP-03` Compound Semantics (`CF-06`)
- **Problem:** Recovered `ARCHITECTURE.md` §9.2 and `quality-assurance.md` §9 executed rendering/visual inspection (Stage 6) before structural/security parsing (Stage 7), exposing renderers/DOM previews to XXE/DoS/XSS; additionally, compound requests (`SUP-03`) risked dropping Phase 1 audit output if Phase 2 paused at Tier 3.
- **Phase 1 Req:** `INP-01`, `SAFE-01..05`, `SAFE-07`, `OD-07`, `SUP-03`, `VER-01..06`.
- **Options:** (a) Keep Stage 6 render before Stage 7 validate with ad-hoc warnings; (b) Enforce Phase 2 pre-render `INP-01`/`SAFE-01..05`/`SAFE-07` gate before ANY render/preview, run Phase 5 post-final-edit `VER-01..06` verification (parse -> sanitized/safe render -> visual -> diff), and execute `SUP-03` non-mutating phases first with partial diagnostic handoff on downstream Tier 3 pause.
- **Reasoning:** Option (a) directly violates `SAFE-01..03`. Option (b) enforces security before any untrusted input touches a rasterizer or `InteractiveDOM`, preserves `VER-01` currency by re-running checks on the final edited artifact, and ensures `Inspect & Audit + Repair` delivers full read-only diagnostics even when mutation halts at `BLOCKED_PRECONDITION` (`#21`).
- **Selection:** Option (b).
- **Trade-offs:** Slightly longer pipeline specification in `SKILL.md` and `quality-assurance.md` (~15 lines) to distinguish intake security checks from post-edit `VER-01` verification.
- **Failure Conditions:** Any workflow calling `[Raster-Render]` or `InteractiveDOM` on an unparsed existing SVG, or withholding completed `Inspect & Audit` findings on a `SUP-03` Tier 3 block.
- **Verification Method:** Benchmark Category 9 (`SUP-03`) and Category 11 (`SAFE-01..05` trace verifying zero render calls on `DTD_FORBIDDEN`/`CIRCULAR_REFERENCE`/raw hazard fixtures).
- **Residual Limits:** Under `EXEC = None`, intake security relies on `CORE` lexical review (`SECURITY_UNVERIFIED_NO_PARSER`), requiring strict `PREVIEW_BLOCKED_UNSAFE` abort of any `InteractiveDOM`/`PassiveArtifact` mount.

### `ADR-LA-04` — Dual-Density `RPT-05` & Meta-Consumer Wire Routing (`TQ-04`)
- **Problem:** Phase 1 `RPT-05` mandates concise plain-English 3-field summaries for routine human single-asset turns, full itemized ledgers for complex/batch/audit/failure turns, AND deterministic machine-extractable status/ledgers for Meta-Consumers (`§4.1`, `AUTO-01`), whereas v1.x mandated a rigid 10-line block (`CF-21`).
- **Phase 1 Req:** `§4.1`, `AUTO-01`, `RPT-01..06`, `OUT-03`.
- **Options:** (a) Always emit a JSON fence on every human and CI response; (b) Emit natural-language-only prose with no extractable fields; (c) Context-routed Mode A (plain-English 3-field with inline `<OUTCOME_STATE>`) vs Mode B (parseable header + structured tables) vs Meta-Consumer (`iconography.report.v1` fenced JSON), defined canonically in `quality-assurance.md` and triggered by `SKILL.md`.
- **Reasoning:** Option (a) violates `RPT-05` human UX clarity by drowning single-icon prompts in raw JSON. Option (b) breaks automated orchestrations (`§4.1`). Option (c), aligned directly with `@qa-arch` `#21` and `@portability` `#24`, gives humans clean 3-field summaries while giving automated callers zero-ambiguity extraction and fail-closed `BLOCKED_PRECONDITION` behavior.
- **Selection:** Option (c).
- **Trade-offs:** Requires Stage 1 detection of Meta-Consumer framing (or explicit `include_machine_report` flag) to select `iconography.report.v1`.
- **Failure Conditions:** Emitting raw JSON fences on routine human `Mode 1` requests, omitting `Outcome State` / `Unverified / Not Run` in Mode A, or pausing interactively when `CallerMode = MetaConsumer`.
- **Verification Method:** Benchmark Category 1 (`Mode 1A` human 3-field check) and Category 12 (Meta-Consumer fail-closed & JSON extraction checks).
- **Residual Limits:** If a human caller uses ambiguous semi-structured phrasing without signaling Meta-Consumer, Mode A still embeds `<OUTCOME_STATE>` in Field 1 for minimal extractability.

### `ADR-LA-05` — `OUT-01` Phased `FS=None` Batch Delivery & Cross-Phase ID Reservation
- **Problem:** Under `FS = None` or `FS = ReadOnly`, large `Mode 4` / `Mode 3` / batch sets exceed single-turn output limits without disk persistence; naive truncation violates `OUT-01` ("zero truncation placeholders"), while silent `<symbol>` sprite conversion violates `OUT-01` explicit-opt-in rules.
- **Phase 1 Req:** `OUT-01`, `OUT-03`, `ERR-03`, `ENG-15`, `QUAL-03`, Section 14.2 (`COMPLETED_PARTIAL`).
- **Options:** (a) Automatically switch large `FS=None` batches to compact `<symbol>` sprite sheets; (b) Emit truncated XML stubs (`<!-- ... -->`); (c) Phased `FS=None` delivery locking Set Style Contract + full *N*-item `NCName` ID Reservation Ledger in Phase 1, emitting complete verified slices with `COMPLETED_PARTIAL` (`Emitted k of N; Pending N-k`), and verifying cross-phase continuity on subsequent turns.
- **Reasoning:** Options (a) and (b) directly violate `OUT-01`. Option (c) guarantees copy-ready completeness of every emitted SVG, prevents cross-turn ID collisions (`ENG-15`) and style drift (`QUAL-03`), and maps cleanly onto `COMPLETED_PARTIAL` precedence (`§14.2`).
- **Selection:** Option (c).
- **Trade-offs:** Multi-turn batch delivery relies on conversation context carrying Phase 1's Set Style Contract and ID Reservation Ledger into Phase `2..m`.
- **Failure Conditions:** Emitting `<!-- ... -->` placeholders, switching to `<symbol>` without user request, or colliding IDs between slice 1 and slice 2.
- **Verification Method:** Benchmark Category 8 (`FS=None` large-batch simulation testing Phase 1 reservation ledger, `COMPLETED_PARTIAL` state, and Phase 2 ID/style continuity).
- **Residual Limits:** If host conversation compacts/drops earlier turns mid-batch, the user must re-supply Phase 1's emitted Set Style Contract and ID Reservation Ledger to resume safely.

### `ADR-LA-06` — `TQ-05` Layer A Size Budget & Tiered Lite-Bundle Degradation
- **Problem:** Expanding Layer A from 11 to 13 files across 77 requirements risked inflating `dist/iconography-lite.md` beyond chat/knowledge context caps (`TQ-05`).
- **Phase 1 Req:** `PORT-01`, `OUT-01`, `RPT-03`, `AUTO-01`, `OD-P2-01`.
- **Options:** (a) Allow unconstrained Layer A prose growth across files; (b) Collapse `operations/` and `workflows/` back into `SKILL.md`; (c) Enforce strict zero-duplication per-file line ceilings totaling ~2,460 lines (~24.5k tokens, cap 2,890 lines) paired with an explicit 5-tier stripping order (`optimize` -> `batch`+`variations`+`design-language` -> `typography`+`inspect-and-audit` -> `SKILL.md` floor) tagged with `<!-- iconography-bundle: profile=...; omitted=... -->`.
- **Reasoning:** Option (a) breaks progressive disclosure and tight chat windows; Option (b) violates the Agent Skills specification (`SKILL.md < 500` lines) and `OD-S0-02`. Option (c), verified against `@portability` `#24` `TQ-08` vendor data, fits full Tier 0 Lite across primary target hosts while providing an honest, deterministic fallback (`OD-P2-01`) that never silently drops `SAFE-*`, `ENG-*`, `AUTO-*`, or `RPT-*` safety/honesty rules.
- **Selection:** Option (c).
- **Trade-offs:** Requires discipline during Phase 3 authoring to keep `svg-engineering.md` <= 450 lines and `SKILL.md` <= 250 lines without repeating standards across files.
- **Failure Conditions:** `SKILL.md` > 250 lines, full Layer A > 2,890 lines without Phase 2 owner escalation, or silent feature omission without `<!-- iconography-bundle: ... -->` disclosure.
- **Verification Method:** Automated line/token/byte measurement gate (`AC-LA-06`) and stripped-bundle degradation tests (`AC-LA-11`).
- **Residual Limits:** Actual token counts depend on final Phase 3 wording and host tokenizer variance (`~10%` margin reserved between 2,460 target and 2,890 cap).
