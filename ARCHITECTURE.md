# ICONOGRAPHY — System Architecture Specification (Phase 2)

| Field | Value |
| :--- | :--- |
| **Project** | ICONOGRAPHY — Cross-Platform SVG Engineering Skill for AI Agents |
| **Document Role** | Master Phase 2 System Architecture (Implementation-Ready Blueprint) |
| **Authoritative Spec** | [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) — **Version 2.0** (`OD-01`–`OD-07` Ratified; `77` Requirements across `15` Families) |
| **Stage 0 Audit Baseline** | [`docs/audit/`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_STAGE_0_RECOVERY_AUDIT.md) (`OD-S0-01`–`OD-S0-03` Ratified; `CF-01`–`CF-24` Reconciled) |
| **Supporting Architecture Specs** | [`CORE_LAYER_A_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/CORE_LAYER_A_ARCHITECTURE.md) · [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md) · [`SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md) · [`QA_VERIFICATION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/QA_VERIFICATION_ARCHITECTURE.md) · [`EXECUTION_TOOLING_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md) · [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md) · [`product-alignment/PRODUCT_ARCHITECTURE_ALIGNMENT.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/product-alignment/PRODUCT_ARCHITECTURE_ALIGNMENT.md) |
| **Consolidated Companion Artifacts** | [`ARCHITECTURE_MATRICES.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/ARCHITECTURE_MATRICES.md) (`10` Matrices, `77/77` Traceability) · [`TECHNICAL_DECISION_RECORD.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/TECHNICAL_DECISION_RECORD.md) (`TQ-01`–`TQ-09`) |

Normative keywords follow RFC 2119 / [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md): **MUST**, **SHOULD**, **MAY**. All retired Phase 1 v1.x tokens (`L1–L5`, `CAP-*`, `MODE-06`, `D-04`, `D-09`, `BA-01..08`, `TOOL-03`, `SE-45`, `QC-54`, `PIPE-01`, `QA-02`, `Critical/Minor/Note`) are permanently excluded from normative skill architecture.

---

## 1. System Boundaries & Product Alignment

### 1.1 Scope Boundaries (`OD-02`, `OD-06`, `Section 15`, `Section 16`)
ICONOGRAPHY V1 is a reusable, tool-neutral SVG engineering skill delivering **static, self-contained standalone `.svg` XML** (or fenced `<svg>` snippets, plus requested deterministic `<symbol>` sprite bundles) across three explicit **Asset Profiles** (`OUT-02`):
1. **`Profile 1` — `Portable UI Icon & Geometric Mark`:** System/product icons, favicons, geometric marks, and `1–3` character geometric sans-serif monograms. Mandatory **`Strict SVG 1.1 Baseline`** (`OD-04`). Strictly **zero `<text>`**, **zero `<filter>`**, **zero `<mask>`** (uses `ENG-05` cutouts or flat `<clipPath>`).
2. **`Profile 2` — `Bounded Geometric Spot Graphic`:** Grid-anchored spot illustrations, badges, and empty-state graphics built from finite canonical shapes, layered gradients, `<clipPath>`, and optional bounded `<mask>`/`<filter>`. Text-free by default; optional short badge/lockup labels obey `ENG-13`. Defaults to **`Modern Static Baseline`** (`OD-04`), with opt-in `Strict SVG 1.1`.
3. **`Profile 3` — `Simple Static Labeled Schematic`:** Manually grid-positioned static diagrams and labeled callouts with portable `<text>`/`<tspan>` (`>= 20%` H / `>= 25%` V clearances, `0.35em` `dy`, `role="graphics-document"`). Defaults to **`Modern Static Baseline`**, with opt-in `Strict SVG 1.1`.

**Hard Non-Goal Boundary (`AUTO-04`, `Section 16`, `OD-06`):** ICONOGRAPHY V1 rejects and offers valid standalone SVG alternatives for: direct edits inside `.tsx`/`.vue`/`.html` host files (`TYPE_MISMATCH` / `OD-06`), photographic auto-tracing, animation authoring (pre-existing animations are preserved under `PRES-01`), interactive `<script>` authoring, painterly/unbounded shading, `<meshgradient>`/`conic-gradient()`/`context-*`, statistical charts, automated multi-node graph routing, arbitrary prose outlining, font compilation, raster editing, remote URL scraping, print CMYK/ICC profiles, and standalone non-SVG primary outputs (optional `PNG`/`WebP` companions require `RENDER != None` alongside a primary SVG per `PORT-03`).

### 1.2 Primary Operating Modes vs. Supporting Capabilities (`OD-01`)
ICONOGRAPHY exposes strictly **five primary user-facing operating modes** backed by **four non-mode supporting capabilities** (never creating Mode 6 or Mode 7):

| Identifier | Classification | Intent & Cardinality | Canonical Owner | Key Isolation Rule |
| :--- | :--- | :--- | :--- | :--- |
| **`Mode 1`** (`MODE-01`) | Primary Mode | `Create from Reference` (`0 -> 1`, `1A` spec/tokens or `1B-Exact` / `1B-Metaphor` visual ref) | `workflows/create-from-reference.md` | Distinguishes `1B-Exact` vs `1B-Metaphor`; Tier 3 on ambiguous ownership (`INP-03`/`MODE-01`). |
| **`Mode 2`** (`MODE-02`) | Primary Mode | `Modify Existing SVG` (`1 -> 1` surgical delta) | `workflows/modify-existing-svg.md` | Must respect CSS cascade precedence, `PRES-01..03`, and Tier 3 `viewBox`-overflow pause. |
| **`Mode 3`** (`MODE-03`) | Primary Mode | `Create Variations` (`1 -> 1..N` non-destructive sibling derivation) | `workflows/create-variations.md` | Canonical source remains byte-identical; enforces canonical-defect gate, `lockup` profile transitions, and global `NCName` IDs. |
| **`Mode 4`** (`MODE-04`) | Primary Mode | `Batch Generation` (`0 -> N` coordinated set) | `workflows/batch-generation.md` | Locks Set Style Contract; `1–2` pilot gate if unanchored; `ERR-03` `Halt-Before-First-Overwrite` (`atomic-all` default). |
| **`Mode 5`** (`MODE-05`) | Primary Mode | `Debug & Repair` (`1 -> 1`, or `1 -> 0` `NO_DEFECTS_FOUND`) | `workflows/debug-and-repair.md` | Fixes Confirmed Defects in dependency order ONLY; **never** silently optimizes or mutates valid bloated SVGs. |
| **`SUP-01`** | Supporting Operation | `Optimize` (`1 -> 1` opt-in cleanup/minification) | `operations/optimize.md` | Executes **only** on explicit cleanup request (`Level 1 Hook-Safe Lossless` vs Tier 3 `Level 2 Lossy` + `VER-04`). |
| **`SUP-02`** | Supporting Capability | `Inspect & Audit` (`1..N -> 0` writes, read-only diagnostics) | `operations/inspect-and-audit.md` | Strictly zero file writes; emits `Asset Audit Verdict` + `Outcome State` + `RPT-06` findings without pausing for edit consent. |
| **`SUP-03`** | Internal Mechanism | `Compound Execution Routing` (`Intent[] x Input Context x Cardinality`) | `SKILL.md` | Executes union of active invariants; immediately delivers completed read-only Phase 1 diagnostics (`compound_phases[0]`) if Phase 2 pauses at Tier 3. |
| **`SUP-04`** | Supporting Capability | `Brownfield Exemplar Extraction & Design-Token Alignment` | `references/design-language.md` | Loaded conditionally by `Modes 1–4` & multi-file `SUP-02`; exemplars never modified; `OUT-04` token traceability summary emitted on delivery. |

### 1.3 Product Identity, Local-First Operation & Open-Source Separation (`PROD-01`–`PROD-08`, `TDR-13`)
*(Authoritative alignment specs: [`PRODUCT_ARCHITECTURE_ALIGNMENT.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/product-alignment/PRODUCT_ARCHITECTURE_ALIGNMENT.md), [`LOCAL_FIRST_AND_PRIVACY_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/product-alignment/LOCAL_FIRST_AND_PRIVACY_ARCHITECTURE.md), [`OPEN_SOURCE_DISTRIBUTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/product-alignment/OPEN_SOURCE_DISTRIBUTION_ARCHITECTURE.md).)*
- **General-Purpose & Horizon-Free (`PROD-01`):** ICONOGRAPHY is a reusable open-source SVG engineering skill for any end user and contains zero Horizon-specific styles, workflows, or mandatory assets.
- **Local-First & Zero Backend (`PROD-02`, `PROD-04`):** User SVGs, previews, manifests, staging, and history remain under user/workspace control with zero ICONOGRAPHY accounts, GitHub logins, cloud DBs, telemetry, or automatic uploads. Skill-controlled offline behavior is explicitly distinguished from third-party host-platform cloud/chat retention policies.
- **GitHub-Free End-User Install & UX Isolation (`PROD-03`, `PROD-05`, `PROD-06`):** GitHub hosts strictly the developer's source repo and static releases (`OD-P2-03`); end users install `iconography/`, `dist/iconography.zip`, or `dist/iconography-lite.md` without GitHub auth or `git` binaries, and user-facing outputs never expose internal swarm, audit, branch, prototype, or external-origin names.

---

## 2. Three-Layer Architecture & Dependency Rules

ICONOGRAPHY enforces a strict three-layer architecture reconciling Principles A, B, and C (`PORT-01..04`, `OD-S0-02`, `OD-S0-03`):

```text
Layer C (Portability & Distribution): PLATFORMS.md, dist/{iconography.zip, iconography-lite.md}
   │  packages verbatim (DEP-05); never alters behavior (PLAT-03)
   ▼
Layer B (Enhanced Execution, Optional): iconography/scripts/{README.md, svg_audit.py, svg_preview_sanitize.py, svg_stage.py}
   │  implements checks/isolation/staging defined by Layer A; defines 0 new standards (DEP-04)
   ▼
Layer A (Universal Core, Mandatory): iconography/{SKILL.md, references/*, workflows/*, operations/*}
      100% self-sufficient on CORE = AlwaysPresent (DEP-01); zero platform/tool/script dependencies (DEP-02)
```

### Normative Layer & Dependency Rules (`DEP-01`–`DEP-07`, `PLAT-01`–`PLAT-05`, `BUNDLE-01`–`BUNDLE-03`)
- **`DEP-01` (Core Completeness):** Layer A MUST execute every mode and supporting capability completely when Layer B (`scripts/`) and Python/shell/FS/render/browser/network tools are absent (`PORT-01`).
- **`DEP-02` (Tool & Platform Neutrality):** Layer A MUST NOT name host platforms (`Claude`, `Codex`, `Antigravity`, `Gemini`) or external binaries (`resvg`, `inkscape`, `chromium`, `Playwright`). Capabilities are evaluated strictly via the six abstract axes (`CORE`, `FS`, `EXEC`, `RENDER`, `VISION`, `PREVIEW`) using five abstract slots (`[Parse-Audit]`, `[Raster-Render]`, `[Visual-Observe]`, `[Sanitized-Preview]`, `[Staged-Write]`).
- **`DEP-03` & `DEP-06` (Single Discovery Hook):** Exactly **one** conditional discovery pointer in `SKILL.md` directs an `EXEC != None` or `RENDER != None` agent to `scripts/README.md`. Workflows, operations, and references never reference `scripts/` or CLI flags.
- **`DEP-04` (No Shadow Standards in Tooling):** Layer B scripts enforce invariants and `TQ-02` bounds defined in the architecture; tooling never invents aesthetic or mode policies.
- **`DEP-05` & `PLAT-03` (Zero-Fork Distribution):** Layer C builds `dist/iconography.zip` and `dist/iconography-lite.md` strictly as verbatim assemblies from `iconography/` (`BUNDLE-01`–`03`).
- **`DEP-07` (Stdlib-Only Optional Tooling):** Layer B scripts use **Python 3 standard library only (`Python >= 3.10.3` / `expat >= 2.4.0`, verified on `Python 3.14.10` / `expat_2.9.0`)** (`xml.parsers.expat`, `struct`, `zlib`, `os`, `tempfile`, `hashlib`, `json`, `urllib.parse`), zero network sockets, zero `pip install` (`EXEC-04`), and `sys.dont_write_bytecode = True` to prevent `__pycache__/` pollution in read-only install directories (`TDR-TL-01`).

---

## 3. Repository Topology & Zero-Duplication File Ownership

### 3.1 Two-Level Repository Structure (`TREE-01`–`TREE-05`, `OD-S0-02`, `OD-S0-03`)
Project development, audit, test, and distribution artifacts remain outside `iconography/` so user skill installs never load specifications or test fixtures (`TREE-03`):

```text
E:\Antigravity\Projects\Iconography\     # Project Root (Developer Source & Release Repo — Not Packaged; Git optional dev-only OD-P2-03)
├── SPECIFICATION.md                     # Authoritative Phase 1 v2.0 baseline (immutable)
├── ARCHITECTURE.md                      # This master Phase 2 architecture specification
├── PLATFORMS.md                         # Layer C: verified install steps (GitHub-free), statuses, CI Meta-Consumer notes
├── README.md                            # User intro & install guide linking PLATFORMS.md
├── CHANGELOG.md                         # Version history & v1.x -> v2.0 ID retirement provenance
├── LICENSE                              # Root repo license file (pending Owner OD-P2-04 approval)
├── docs/
│   ├── audit/                           # Stage 0 recovery & reconciliation suite (5 immutable files)
│   └── architecture/                    # Phase 2/2.1 specs, matrices, TDR, product-alignment/ & validation/
├── tests/                               # Golden Benchmark suites (§17.2) + Layer B tests (never packaged)
│   ├── fixtures/                        # Default synthetic cleanroom SVGs + XSS/XXE/DoS/sprite sets (OD-P2-02)
│   └── cases/                           # Automated & rubric test definitions (BM-01..BM-12)
├── dist/                                # Unversioned build artifacts: iconography.zip & iconography-lite.md
│
└── iconography/                         # ◀── DISTRIBUTABLE SKILL PACKAGE (17 files, or 18 w/ OD-P2-04 LICENSE.txt; max depth = 1)
    ├── LICENSE.txt                      # Conditional package license copy ONLY if approved under OD-P2-04
    ├── SKILL.md                         # Entry point, frontmatter, router, load map, capability check, B hook
    ├── references/                      # Passive domain engineering & QA knowledge (5 files)
    │   ├── visual-analysis.md           # Observation, [O/I/R/U], Depth 0-2, blueprint->VIS-01, SVG §6
    │   ├── design-language.md           # SUP-04 exemplars/tokens, OUT-04, Style Profiles, DL-07..09, DQ-01..12
    │   ├── svg-engineering.md           # ENG-01..16, OD-04 matrix, SE-40..44, SE-50..61, PRES-01..02
    │   ├── typography.md                # Profiles 2-3 live <text> (ENG-13), Profile 1 monogram gate, a11y link
    │   └── quality-assurance.md         # 4 Layers, 5 Outcomes, Verdict, 7 Claims, TQ-03/04/06, RPT-01..06
    ├── workflows/                       # Strictly the 5 Primary User-Facing Modes (5 files)
    │   ├── create-from-reference.md     # MODE-01
    │   ├── modify-existing-svg.md       # MODE-02
    │   ├── create-variations.md         # MODE-03
    │   ├── batch-generation.md          # MODE-04
    │   └── debug-and-repair.md          # MODE-05
    ├── operations/                      # Supporting Non-Mode Operations (2 files, OD-S0-02)
    │   ├── optimize.md                  # SUP-01 (Level 1 Lossless vs Tier 3 Level 2 Lossy)
    │   └── inspect-and-audit.md         # SUP-02 (Read-only 1..N -> 0 writes, Verdict, RPT-06)
    └── scripts/                         # Layer B Optional Python 3 Stdlib Tooling (4 files, OD-S0-03)
        ├── README.md                    # EXEC-01..03 capability probing, smoke checks, sandboxed renderer recipes
        ├── svg_audit.py                 # Strictly 0-write parser, security, OD-07 sprite, bounds, outline, diff
        ├── svg_preview_sanitize.py      # Ephemeral out-of-workspace sanitized preview copy ONLY (SAFE-03)
        └── svg_stage.py                 # Authorized SVG/raster workspace staging & per-file os.replace() commit
```

**Topology Constraints:**
- `TREE-01`: Package directory name (`iconography`) matches `SKILL.md` frontmatter `name: iconography` (`<= 64` chars).
- `TREE-02`: Entry file is exact uppercase `SKILL.md`.
- `TREE-03`: Zero root docs, specs, tests, or fixtures inside `iconography/`.
- `TREE-04`: Every subdirectory under `iconography/` stays strictly at depth `1` (validated spec-legal by live check of `https://agentskills.io/specification` on `2026-12-15`).
- `TREE-05`: Zero `assets/` directory in V1.
- **Cross-Reference Rule (`AD-12`):** All Layer A files cite sibling Layer A docs solely via `[[doc-id]]` stems (never relative file paths). Only `SKILL.md`'s Load Map resolves `[[doc-id]]` to `references/`, `workflows/`, or `operations/`.

### 3.2 Canonical Single-Source-of-Truth (SSOT) Ownership
*(Full matrix in [`ARCHITECTURE_MATRICES.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/ARCHITECTURE_MATRICES.md) Matrix 2.)*
- **`SKILL.md`:** Frontmatter (`description <= 450` chars, triggers in first `200–250` chars), `EXEC-01` 6-axis introspection, Routing Tuple, `Profile 1` zero-`<text>` / `1–3` char monogram boundary (avoiding loading `typography.md` on text-free icons), `Tier 1–4` & `AUTO-03`/`04` summaries, **exclusive Load Map**, irreducible `RPT-01/04/05` honesty floor, and single `scripts/README.md` hook. Target `220` lines (hard cap `250` lines, `~2,300` tokens).
- **`references/visual-analysis.md`:** `[O]/[I]/[R]/[U]` tags, `1000`-unit frame, internal-only `Analysis Depth (Depth 0–2)`, `INP-03` gating, `1B-Exact` 7-tier priority vs `1B-Metaphor`, internal `BLUEPRINT` template + projection to visible `VIS-01` Pre-Flight Design Plan, and existing-SVG §6 inventory.
- **`references/design-language.md`:** `SUP-04` empirical brownfield exemplar extraction & token resolution (`OUT-04` traceability across `Modes 1–4`), `Style Profile` / `Set Style Contract`, `DL-07..09` uncertainty vs estimation tolerance & overlap math, `DL-20..23` tonal ramps & scaling, `DL-30..34` anti-drift (subordinated to `ERR-03`), `DQ-01..12` set checks.
- **`references/svg-engineering.md`:** `ENG-01`–`ENG-12`, **unified 5-context `ENG-14` ARIA matrix**, `ENG-15`–`ENG-16`, `OD-04` compatibility matrix, `VIS-03`/`VIS-04`, `SAFE-04`/`SAFE-06` output allowlists, `OD-07` sprite mechanics, surgical editing (`SE-40..44`, `PRES-02`), and animation/script preservation (`SE-50..61`, `PRES-01`).
- **`references/typography.md`:** Strictly reconstructed from `SPECIFICATION.md` (`ENG-13`, `ENG-14` `graphics-document`, `QUAL-02`, §15, §16) and `E:\New\svg-engineering.md` §7 (`0.35em` `dy` vs `dominant-baseline`, `>= 20%` H / `>= 25%` V clearances, RTL/CJK margins, `Profile 1` `1–3` char monogram boundary) — zero invented thresholds.
- **`references/quality-assurance.md`:** 4 Quality Layers (`QCHK-1..4`), 5 Outcome States + `Asset Audit Verdict` + 7 Claim Categories, `VER-01..06` currency state machine, `TQ-03` finite refinement caps, calibrated `TOL-01..09` tolerances, and dual-density `RPT-05` + `iconography.report.v1` envelope (`TQ-04`).

---

## 4. Routing, Orthogonality & Capability Detection

### 4.1 Routing Tuple & Compound Execution (`SUP-03`)
`SKILL.md` classifies every request into a canonical tuple:
$$\text{RoutingTuple} = (\text{PrimaryIntents}[],\; \text{SupportingOps}[],\; \text{InputContexts}[],\; \text{Cardinality},\; \text{AssetProfile},\; \text{InteropBaseline},\; \text{CallerMode})$$
- **Pre-Routing Tier 4 Filter (`AUTO-04`, `INP-01`, `OD-06`):** Reject `.tsx`/`.vue`/`.html`, remote URL scraping, animation authoring, raster editing, auto-tracing, charts, or automated graph layout immediately with valid V1 standalone `.svg` alternatives (`BLOCKED_PRECONDITION` for Meta-Consumers).
- **Compound Execution (`SUP-03`):** Executes non-mutating inspection (`Inspect & Audit`) completely before mutating phases (`Mode 2`, `Mode 5`, `Optimize`). If Phase 2 pauses at Autonomy Tier 3, top-level `outcome_state` is `BLOCKED_PRECONDITION` (zero writes) while `compound_phases[0]` immediately delivers full Phase 1 `phase_outcome`, `asset_audit_verdict`, and `RPT-06` findings.

### 4.2 Strict Orthogonality of Profile, Autonomy & Analysis Depth (`TQ-07`)
Legacy `"Analysis tiers 0–2"` is renamed **`Analysis Depth (Depth 0, Depth 1, Depth 2)`** strictly internal to `references/visual-analysis.md`. It governs observation passes only (bounded to finite `Section 16` geometry at `Depth 2`) and **never overrides** `Asset Profile (1–3)` or `Autonomy Tier (1–4)`:
- **`VIS-01` Visible Pre-Flight Plan Predicate (`viewBox`, `safe_margin`, `components[]`, `palette_stroke_spec`, `text_posture`):**
  $$\text{Emit\_VIS01} \iff (\text{AutonomyTier} = 3) \lor \text{BatchPilotGate} \lor (\text{Profile} = 3) \lor \big(\text{Profile} = 2 \land (\langle\text{filter}\rangle \lor \langle\text{mask}\rangle \lor \text{layered\_gradient\_planes})\big)$$
- **`AUTO-03` Unrendered High-Risk Gate Predicate (when `HasVisualLoop == False`):**
  $$\text{Trigger\_AUTO03} \iff (\neg\text{HasVisualLoop}) \land \Big[\big(\text{Mode}=\text{1B} \land (\text{Profile}=3 \lor (\text{Profile}=2 \land \text{filter/mask/multiplane}))\big) \lor \big((\text{Mode}\in\{1,4\} \lor \text{Mode}=\text{3\_lockup}) \land ((\text{Profile}=2 \land \text{filter/mask/text}) \lor (\text{Profile}=3 \land (\text{text} \lor \text{filter/mask})))\big)\Big]$$
  Routine `Profile 1` icons, flat `Profile 2` graphics without `<filter>`/`<mask>`/`<text>`, and straightforward `Mode 2`/`5` edits remain **exempt** from `AUTO-03` regardless of `Analysis Depth`.

### 4.3 Six-Axis Capability Introspection & Graceful Degradation (`EXEC-01`–`03`, `PORT-02`, `CF-18`)
1. **Zero-Probe First (`EXEC-01`):** Infer baseline `FS`, `EXEC`, `RENDER`, `VISION`, `PREVIEW` purely from session tool declarations. When `EXEC = None` and `RENDER = None`, execute **zero** shell probes.
2. **Lazy Cross-OS Probing (`EXEC-02`):** Probe OS-neutrally (POSIX `shutil.which`/`fc-list`; Windows `where.exe`/Fonts registry; zero hardcoded OS paths; zero localhost probing `EXEC-04`) **only** when the active workflow actually requires Python parsing, preview temp isolation, workspace staging, or rendering.
3. **Smoke Qualification (`EXEC-03`):** Presence on `PATH` never certifies capability:
   - *Parser probe:* `python -B -c "import xml.parsers.expat as e; print(e.EXPAT_VERSION)"` + `StartDoctypeDeclHandler` sanity check.
   - *Rasterizer probe:* `16×16` solid rect -> stdlib `struct`+`zlib` PNG `IHDR`/`IDAT` non-empty check (failure downgrades `RENDER -> None`).
   - *Feature probe:* `32×32` CSS/clip/`feGaussianBlur` probe (drops filter/CSS -> downgrades `RENDER -> Limited` with `ERR-02` disclosure).
   - *Font & Vision probe:* Fontless containers stay `RENDER = SpecCompliant` for text-free `Profile 1/2` assets while flagging `fontless-container` on `<text>` runs; blind vision metadata pipelines downgrade `VISION -> None`.
4. **Degradation Invariants:**
   - `FS = None | ReadOnly` -> Complete untruncated fenced XML blocks; large batches use `OUT-01` phased slicing (Phase 1 locks Set Style Contract + full *N*-item ID Reservation Ledger + slice `1..k` with `COMPLETED_PARTIAL`).
   - `EXEC = None` -> `[manual]` source audit, `SECURITY_UNVERIFIED_NO_PARSER` on untrusted/sprite SVGs, lexical `SAFE-07` with host-symlink reliance note, `PREVIEW_BLOCKED_UNSAFE` on raw hazard preview, strict cap at `VERIFIED_WITH_CAPABILITY_GAPS`.

---

## 5. Corrected Security-First Pipeline & Ingestion Architecture (`CF-06`, `TQ-01`, `TQ-02`)

Fixing Stage 0 blocking defect `CF-06`, **no untrusted or pre-existing SVG may ever reach `RENDER`, `PREVIEW = InteractiveDOM`, or `PREVIEW = PassiveArtifact` prior to passing Phase A security clearance**:

```text
PHASE A — PRE-RENDER INPUT INTAKE & SECURITY GATE (Existing SVGs / OD-07 Sprites)
  A0 [EXEC-01 & SAFE-07 Path Guard]: Validate workspace-root lexical containment + (when EXEC!=None)
     ancestor os.lstat() symlinks & Windows NTFS junctions (isjunction + FILE_ATTRIBUTE_REPARSE_POINT)
     and os.path.realpath() -> fail closed [PATH_VIOLATION -> BLOCKED_PRECONDITION].
  A1 [INP-01 Bounded Byte & Encoding]: Check <= 5 MiB (2 MiB/sprite); reject .tsx/.vue/.html (OD-06),
     binary magic bytes (PNG/JPEG/GIF/WebP/BMP/ICO/PDF/ZIP/.svgz/PE/ELF), UTF-32 BOM, invalid UTF-8/16,
     U+0000, XML control chars -> [TYPE_MISMATCH -> BLOCKED_PRECONDITION].
  A2 [SAFE-01 Hardened Expat Parse (TQ-01)]: Prolog guard + xml.parsers.expat.ParserCreate("UTF-8", " ")
     (namespace_prefixes=True, all 8 DTD/entity handlers armed, SetParamEntityParsing=NEVER,
     SetBillionLaughs* hardened) -> fail closed [DTD_FORBIDDEN] unless explicit --allow-w3c-doctype-strip
     matches entity-free closed W3C SVG literal and passes strict re-parse.
  A3 [SAFE-02/05 Graph & Hazard Scan (TQ-02)]: Enforce depth<=64, ast<=10k, attrs<=128, DAG DP<=50k
     (marker-vertex weighted), ref_depth<=16, viewport<=8192px & 16,777,216px^2, stdDev<=256,
     filter_prims<=64, filter_area<=16x, timeout<=5s; check OD-07 sprites transitively (hops<=4,
     files<=16, total<=8MiB); detect Class B hazards (prefix aliasing, double-URL/Base64/MIME-spoofed
     data:, CSS escapes/@import, HTML5 <![CDATA[...]]> breakouts, SMIL triggers/mutations, PIs).
     Cycle handling: fail closed [CIRCULAR_REFERENCE]; Mode 5 / SUP-02 may use --unexpanded-ast-on-cycle.
  A4 [SAFE-03 Preview Isolation]:
     - Newly authored SAFE-04 clean or audited CLEAN -> eligible for isolated HasRenderEngine.
     - PRES-01 hazard-retaining + EXEC!=None -> MUST run svg_preview_sanitize.py (temp dir outside
       workspace) [rendered [sanitized-copy], caps Outcome at VERIFIED_WITH_CAPABILITY_GAPS].
     - Untrusted/PRES-01 + EXEC=None or PassiveArtifact -> BLOCK raw preview [PREVIEW_BLOCKED_UNSAFE].

[ANALYSIS -> PRE-FLIGHT PLAN (VIS-01) -> TIER 3 GATES -> AUTHOR / EDIT / VARY / BATCH / REPAIR / OPTIMIZE]
     (Mode 4 executes Halt-Before-First-Overwrite preflight across all N items per ERR-03.)

PHASE B — POST-FINAL-ARTIFACT VERIFICATION LOOP (VER-01..06, PORT-04)
  B1 [Parse & Structural Audit (VER-02)] -> B2 [Safe Live Render (VER-03)] ->
  B3 [Visual Inspect & Set/Ref Check (VER-04/05)] -> B4 [Baseline Diff (VER-06)] ->
  B5 [Bounded Refinement (PORT-04): any edit -> STALE_EDITED -> loop back to B1;
      exhaustion -> REFINEMENT_LIMIT_REACHED -> FAILED_VERIFICATION, WITHHOLD ALL LIVE WRITES] ->
  B6 [Currency Lock (CURRENT_VERIFIED) -> Capability-Scoped Staging/Commit -> RPT-01..06 Report]
```

**Why Stdlib `ElementTree` Is Prohibited for Security (`TQ-01`):** Empirical Python `3.14.10` (`expat_2.9.0`) tests (`probe_expat.py`, `test_sec_prototype.py`) proved `xml.etree.ElementTree.fromstring()` silently accepts plain `<!DOCTYPE>`, expands a `10^5` Billion Laughs payload to `300,000` characters, drops `<?xml-stylesheet?>`, and flattens `<![CDATA[...]]>` boundaries. Layer B mandates hardened `xml.parsers.expat.ParserCreate("UTF-8", " ")` (solving the `<?xml encoding="UTF-16"?>` UTF-8-reencoded Expat crash cleanly) with `XmlDeclHandler`, `StartDoctypeDeclHandler`, `StartCdataSectionHandler`, and `ProcessingInstructionHandler`.

---

## 6. Layer B Execution Architecture (`OD-S0-03`)

Optional Layer B (`iconography/scripts/`) partitions audit, ephemeral preview sanitization, and workspace commits into three stdlib-only scripts (`116/116` tooling prototype assertions passed in `3291.91 ms` and `23/23` security tests passed in `2.431s` on Python `3.14.10` / `expat_2.9.0`):

| Script | Required Axes | Permission Scope | Subcommands (`--json`, `schema_version: "1.0.0"`) |
| :--- | :--- | :--- | :--- |
| **`scripts/svg_audit.py`** | `EXEC != None` (`FS` or `--stdin`) | **Strictly 0 writes.** Opens read-only (`"rb"`); 0 temp files; 0 child procs; imports cleanly under `dont_write_bytecode` by sibling scripts (no 4th module). Emits `ast_summary{}`, 12-key `findings[]`, 9-key `hazards[]`, and `asset_audit_verdict` (`4` values or `null` pre-audit). | `check` (`--baseline auto\|strict11\|modern` default `auto`, `--min-size`, `--embed-context`, `--max-bytes`, `--timeout-ms`, `--allow-w3c-doctype-strip`, `--unexpanded-ast-on-cycle`), `outline`, `diff` (`--candidate-stdin`, `--change-set-targets`, `scope_covers[]`/`scope_excludes[]`), `batch-check` (`--manifest`, `<=100` files / `<=25 MiB`). |
| **`scripts/svg_preview_sanitize.py`** | `EXEC != None` + OS temp dir (`HasRenderEngine`) | **Reads read-only; writes strictly inside `tempfile.gettempdir()/iconography_preview_*` disjoint from `--workspace-root`.** Never mutates source (`--out-dir` in workspace -> `PATH_VIOLATION`; outside temp -> `PREVIEW_BLOCKED_UNSAFE`). | `sanitize-preview` (`<src>\|--stdin`, runs `INP-01`+`SAFE-01..02` preflight, strips active CSS comments/escapes/`cursor`/`url()`/SMIL/scripts, preserves verified benign PNG/JPEG/WebP `<image>`, MUST pass post-emit `CLEAN` re-audit or delete & fail), `cleanup` (`removed_dir`). |
| **`scripts/svg_stage.py`** | **`FS = ReadWrite` AND `EXEC = WorkspaceWritable`** | **SVG & `--allow-companion-raster` PNG/WebP ONLY (rejects `.tsx`/`.html`/`.py`).** Validates `^[A-Za-z0-9_-]{1,64}$` `item_id` inside `--staging-dir`, manifest `"candidate_bytes"`, `.git/`/reserved/symlink/NTFS-junction containment (`SAFE-07`), fail-closed `--authorized-overwrite-targets` (`AUTHORIZATION_REQUIRED`), and receipt-verified staging (`HASH_MISMATCH`). | `stage-validate` (`Halt-Before-First-Overwrite`, 0 live writes, stamps `_stage_receipt.json`), `commit --policy atomic-all \| commit-valid-with-ledger` (same-dir temp + `fsync` + `os.replace()` avoiding cross-drive `EXDEV`), `cleanup-stage` (requires `_stage_receipt.json` sentinel, returns `removed_dir`). |

**Critical Staging & Honesty Rules (`OD-05`, `ERR-03`, `PRES-03`):**
- `svg_stage.py` is **never** a general-purpose file writer and never silently executes or removes `<script>`/`on*`/SMIL (`PRES-01`).
- Every `commit` output explicitly stamps `"commit_guarantee": "per-file-os-replace-only (no multi-file OS transaction)"`. On mid-commit `OSError` at item `k`, `atomic-all` halts immediately, attempts compensating restoration of `0..k-1` from captured baselines, and reports exact per-item disk truth (`STAGED_ROLLED_BACK`, `ROLLBACK_FAILED`, `IO_ABORTED`, `UNTOUCHED`).
- When `EXEC != WorkspaceWritable` (`None` or `Isolated`) + `FS = ReadWrite`, Layer A runs full in-memory baseline/output validation before sequential host `FS` writes + post-write read-back diff (`PRES-03`), with explicit host-`FS` atomicity disclosure.

---

## 7. SVG Engineering, Quality, Verification & Reporting Architecture

### 7.1 SVG Engineering & Typography Standards (`ENG-01`–`ENG-16`, `OD-04`, `PRES-01`–`04`)
- **Dual Interoperability Baselines (`OD-04`):** `Strict SVG 1.1 Baseline` (mandatory `Profile 1`, opt-in `2–3`) requires `xlink:href` + `xmlns:xlink` and excludes `href`, `paint-order`, `vector-effect="non-scaling-stroke"`, `orient="auto-start-reverse"`, `feDropShadow`, `<radialGradient fr>`, `mask-type="alpha"`, CSS `var()`, and `<style>` blocks (so `Mode 3` single-file CSS `@media` adaptive dark/light on `Profile 1` triggers Tier 3 trade-off: two `Strict 1.1` files vs `Profile 2` `Modern Static`); `Modern Static Baseline` (default `Profiles 2–3`) permits them while banning `<meshgradient>`, `conic-gradient()`, `context-*`, newly authored `mix-blend-mode` (`Advisory` `PRES-01` on existing), `rgba()`/CSS Color 4, `<![CDATA[...]]>`, `data:`, and `<image>` in new assets (`SAFE-04`, `SAFE-06`), with `textLength` kept as `ENG-13` `Avoid` guidance.
- **Mode-Scoped Legacy Hygiene (`MODE-05`, `PRES-01/02`):** In `--mode repair|audit|edit|optimize`, valid pre-existing transform nesting `> 2`, unused `<defs>`, `.0` noise, editor namespaces, `OD-07` verified sprites, benign visual-only SMIL (`Advisory` `PRES-01` `exit=0`; hostile URI/event SMIL = `Blocking` `SAFE-05` `exit=2` / `error_code: null` in `svg_audit check` and `exit=3` in `svg_stage`/`svg_preview_sanitize`; new outputs = `Blocking` `SAFE-06`), and benign CSS `<style><![CDATA[...]]></style>` (zero `<` / zero CSS hazards; historically observed during Phase 2 diagnostics in external sample `E:\New\svgs\english-svg.svg` and tested via synthetic cleanroom fixtures in Phase 3) stay non-blocking so `Mode 5` returns `NO_DEFECTS_FOUND` unaltered. HTML5-breakout `<![CDATA[` stays `Blocking` `HAZARD_DETECTED` in all modes.
- **Preserved Engineering Formulas:** `0.5523r` cubic quarter-circles, two-arc `A` circles, `r / tan(θ/2)` corners, `ENG-07` acute miter spike (`half_w / sin(θ/2)` when `θ >= 2·arcsin(1/M)`) vs silent bevel fallback (`<`) + `square`-cap `√2` overhang, `ENG-09` 8 `objectBoundingBox` zero-span traps, `ENG-11` `>= 3σ + |offset|` filter padding + `sRGB` (`< 2σ + |offset|` = `Blocking`, `2σ..3σ + |offset|` = `Major` on new outputs), `VIS-03 >= 1.0 CSS px` legibility floor (`16px` UI check floor), `ENG-13` `0.35em` `dy` (no `dominant-baseline`) + `>= 20%` H / `>= 25%` V clearances, and `SE-40..44` zero-reserialization surgical edits (`PRES-03` allowing unambiguous single-file `Mode 2`/`5` updates).

### 7.2 Unified Quality, Outcomes, Claims & Retry Policy (`TQ-03`, `TQ-04`, `TQ-06`)
- **Single System (`CF-19` Fixed):** Retires `L1–L5`, `QA-02`/`D-04` permanently. Evaluates quality across **4 Ordered Quality Layers** (`QCHK-1..4`), assigns **1 of 5 Outcome States** in strict precedence (`BLOCKED_PRECONDITION` > `FAILED_VERIFICATION` > `COMPLETED_PARTIAL` > `VERIFIED_WITH_CAPABILITY_GAPS` > `VERIFIED_COMPLETE`), pairs `SUP-02` `Inspect & Audit` with **`Asset Audit Verdict`** (`CLEAN` | `DEFECTS_FOUND` | `HAZARD_DETECTED` | `DEFECTS_AND_HAZARDS`), gates **7 Semantic Claim Categories** by post-final-artifact evidence (`VER-01` `STALE_EDITED` invalidation), and classifies findings as `Blocking` | `Major` | `Advisory` (`RPT-06`).
- **Finite `PORT-04` Refinement Caps (`TQ-03`):** `MAX_VISUAL_RETRIES_PER_ASSET = 3` (single / `N <= 4`) or `2` (`N > 4`); `MAX_CONSECUTIVE_IDENTICAL_FAILURES = 2` (resets to `0` on Set Style Contract revision `DL-31`, while `MAX_SESSION_REFINEMENT_PASSES` decrements monotonically); `MAX_SESSION_REFINEMENT_PASSES = 3` (single), `min(3*N, 8)` (`2 <= N <= 4`), `min(2*N, 10) + 1` (`N > 4`). Protected by the Deterministic Geometric Priority Guard; exhaustion emits `FAILED_VERIFICATION` (`REFINEMENT_LIMIT_REACHED`) and **withholds all live writes** across `Modes 1–5`.
- **Calibrated Tolerances (`TQ-06`):** `TOL-01` (`<=2%/4%`), `TOL-02` (`<=5%/8%`, `0%` circles/squares/symmetry), `TOL-03` (`0°` cardinal, `<=3°/5°` arbitrary), `TOL-04` (`<=15%/25%` raster `1B`/`DL-07` only, `0%` Set Style Contract, hard-clamped by `VIS-03 >= 1.0 CSS px`), `TOL-05` (`exact`), `TOL-06` (`0%` hex tokens, `<=16/255` raster screen + sRGB `max-min<=4` / `C*ab<=~2–3` neutrality + WCAG `3:1`/`4.5:1`), `TOL-07` (`<=15°` octant-locked), `TOL-08` (`0%` SVG Style Sources, `<=25%` raster clamped by `ENG-11 >= 3σ+|offset|`), `TOL-09` (`HasVisualLoop` perceptual).
- **Dual-Density `RPT-05` & Meta-Consumer Envelope (`TQ-04`):**
  - **`Mode A` (Routine Human Single-Asset):** Plain-English 3-field summary (`Outcome (<OUTCOME_STATE>):`, `Unverified / Not Run:`, `Asset & Assumptions:`) with zero JSON/boilerplate.
  - **`Mode B` (Complex / Batch / Audit / Failure / Quarantine):** Full structured Markdown `RPT-06` findings table + `OUT-03` 1:1 Status Ledger + `VER-06` diff scope (`diff_mode`: `"structural-ast-and-line-diff | structural-ast-diff | line-text-diff | manual-located-diff | null"`, `scope_covers[]`, `scope_excludes[]`).
  - **`Meta-Consumer Machine Mode`:** Triggered by `iconography_meta_invocation` (canonical 12-key `pre_authorizations` incl. `canonical_defect_policy`, `mode_1b_interpretation`, `include_machine_report`) / CI / structured caller framing; emits fenced `iconography.report.v1` JSON harmonized 1:1 with Layer B script outputs (`exit_code`, `compound_phases[]`, `required_authorizations[]`, `manifest[]`, `findings[]`).

---

## 8. Portability, Packaging, Testing & Phase 3 Boundaries

### 8.1 Platform Verification & Packaging (`TQ-05`, `TQ-08`, `BUNDLE-01..03`)
Live vendor documentation verified on `2026-12-15` confirms `agentskills.io` depth-1 directory validity (`workflows/`, `operations/`), Claude Code (`2%` / `16k`-char listing + `~250`-char snippet truncation), Codex (`.agents/skills/` cascade), Antigravity (`.agents/skills/` project, `~/.gemini/config/skills/` + `~/.agents/skills/` global), Claude.ai / API (`< 200 MB` UI / `30 MB` API, single `iconography/` ZIP root), and Google Gemini Apps Skills (`SKILL.md` root upload `< 100 MB` / `<= 100` files, zero `__pycache__`, zero internet scripts; legacy Workspace Gems retaining `10`-file knowledge limits -> solved by `dist/iconography-lite.md`). **All platforms remain `Documented` / `Proposed` / `Unverified` and strictly `Not Tested` until Phase 3+ executes live Golden Benchmarks (`PLAT-02`).**

Projected 13-file Layer A (`~2,460` lines / `~24.5k` tokens / `~144 KB`; hard ceiling `2,890` lines) fits Tier 0 Full Lite (`dist/iconography-lite.md`) across modern hosts, backed by a non-silent 5-tier stripping ladder (`<!-- iconography-bundle: profile=<tier>; files=<n>; scripts_included=false; omitted=<...> -->`) preserving `SAFE-*`/`ENG-*`/`AUTO-*`/`RPT-*` floors (`TQ-05`).

### 8.2 Testing & Benchmark Strategy (`§17.2`)
`tests/fixtures/` and `tests/cases/` cover all **12 Golden Benchmark Categories (`BM-01`..`BM-12`)** across 6-axis Capability Context harnesses (`CORE`-Only, `Browser-Only`, `Headless-CLI-No-Vision`, `Full`, `Degraded/Fontless`, `Meta-Consumer`), plus cross-OS Layer B CI verification porting the `23` security and `116` tooling Phase 2 prototype tests. **Synthetic cleanroom fixtures are the canonical Phase 3 default (`OD-P2-02`, `PROD-08`)**; external `Horizon` and `E:\New\svgs\` samples remain untouched outside the workspace and excluded from public/CI packages unless separately cleared under `OD-P2-02`, `OD-P2-04`, and `PRES-04`.

### 8.3 Extension Rules (`EXT-01..03`) & Phase 3 Implementation Entry Conditions
- **`EXT-01`–`03`:** File names, `[[doc-id]]` stems, and Phase 1 v2.0 requirement IDs are stable; changes log in `CHANGELOG.md`; `SKILL.md` Load Map stays the sole routing table and stays `<= 250` lines (`AD-11`, `EXT-03`).
- **Phase 3 Entry Gate:** Zero Phase 3 implementation (`iconography/`, `PLATFORMS.md`, `tests/`) may start until Phase 2 passes Independent Adversarial Review (`@reviewer`), System Integration Review (`@integrator`), and explicit project-owner approval. Authoring order in Phase 3: (1) Layer B scripts + unit/security tests, (2) Layer A 13 Markdown files + lint/budget checks, (3) Layer C `PLATFORMS.md` + `dist/` reproducibility builds + live platform tests (`PLAT-02`), (4) 12 Golden Benchmark executions.
