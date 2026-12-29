# ICONOGRAPHY

**Production-grade SVG engineering, security auditing, surgical repair, and family-consistent vector generation for coding agents and CI pipelines.**

> **Local-first · Dependency-free · Parser-enforced · Capability-honest**  
> ICONOGRAPHY packages plain-Markdown engineering specifications (`Layer A`) alongside optional Python 3 standard-library verification, sanitization, and atomic staging tools (`Layer B`) and reproducible release packaging (`Layer C`). It is **not** a web app, SaaS service, browser GUI, account system, or remote API.

---

## Why ICONOGRAPHY?

General-purpose code generators frequently emit SVGs that look plausible in raw XML yet fail in real renderers, browsers, design systems, or security scanners:

| Common SVG Failure Mode | How ICONOGRAPHY Solves It |
| :--- | :--- |
| **Broken holes, sharp corners & silent bevels** | Enforces opposing compound `nonzero` path winding (`ENG-05`), `stroke-linejoin`/`stroke-miterlimit` acute-angle limits (`ENG-07`), and `viewBox` cap overhang bounds. |
| **Collapsed gradients & clipped drop shadows** | Catches `objectBoundingBox` collapse on zero-width/height lines (`ENG-09`), requires `sRGB` filter color space, and verifies `>= 3σ + |offset|` `<filter>` region margins (`ENG-11`). |
| **Overlapping schematic text & broken Arabic** | Separates clean UI icons (`Profile 1`, zero live `<text>`/`<filter>`) from labeled schematics (`Profile 3`) with horizontal/vertical clearance checks, explicit fallbacks, and RTL attributes (`ENG-13..14`). |
| **Destructive edits to coupled SVGs** | `Mode 2` audits CSS specificity cascades before editing and applies span-level diffs (`SE-40..44`) instead of re-serializing the DOM—preserving `id`, `class`, `data-*`, ARIA, comments, and editor namespaces verbatim. |
| **XXE, `<use>` bombs, active XSS & path traversal** | Fail-closed pre-parse DTD/entity rejection, DAG expansion bounds, active vector/CSS evasion scanning, strict OS-temp preview sanitization, and symlink/traversal containment (`SAFE-01..07`). |
| **Fabricated "verified" claims** | Enforces an orthogonal 5-state Outcome Floor (`RPT-01..05`): sessions without live rendering/closed-loop vision cannot claim `VERIFIED_COMPLETE` or `visually-inspected`. |

---

## Architecture at a Glance

```text
┌─────────────────────────────────────────────────────────────────────────┐
│ LAYER A — Universal Core (iconography/)                                 │
│ 13 plain Markdown specs · 784 lines · Zero deps · Zero network          │
│ SKILL.md · 5 workflows/ · 2 operations/ · 5 references/ + LICENSE.txt   │
├─────────────────────────────────────────────────────────────────────────┤
│ LAYER B — Optional Deterministic Tooling (iconography/scripts/)         │
│ Python >= 3.10.3 stdlib only · Zero pip packages · sys.dont_write_bytec │
│ svg_audit.py · svg_preview_sanitize.py · svg_stage.py                   │
├─────────────────────────────────────────────────────────────────────────┤
│ LAYER C — Packaging, Adapters & Validation (Repo Root & tools/)         │
│ PLATFORMS.md · tools/build_dist.py · tests/ (88 unittests + harness)    │
│ Deterministic outputs in dist/: iconography.zip & iconography-lite.md   │
└─────────────────────────────────────────────────────────────────────────┘
```

| Layer | Canonical Location | Runtime Requirement | Responsibility |
| :--- | :--- | :--- | :--- |
| **Layer A — Universal Core** | [`iconography/SKILL.md`](./iconography/SKILL.md) + `workflows/`, `operations/`, `references/` | **None** *(plain Markdown)* | Routing, 6-axis capability introspection, security/preservation invariants, SVG & typography engineering rules, bounded refinement, and honest reporting. |
| **Layer B — Optional Tooling** | [`iconography/scripts/`](./iconography/scripts/README.md) | **Python `>= 3.10.3` stdlib only** *(optional)* | Fail-closed XML/DTD/DAG parser, 2D transform & geometry audit (`ENG-04..16`), structural AST/line diffing, isolated temp preview sanitizer, and atomic `os.replace()` staging with compensating rollback. |
| **Layer C — Distribution** | [`PLATFORMS.md`](./PLATFORMS.md), [`tools/build_dist.py`](./tools/build_dist.py), `dist/` | Built at release time | Multi-host installation guides, `Meta-Consumer` automation schema, 5-tier non-silent single-file bundles, and deterministic ZIP/SHA-256 builds. |

---

## Core Capabilities

### Five Primary Modes (`MODE-01..05`)

| Mode | Name | Primary Purpose | Key Safety & Quality Controls |
| :---: | :--- | :--- | :--- |
| **`Mode 1`** | **Create from Reference** | Build a standalone `.svg` from text briefs, design tokens (`1A`), exact images (`1B-Exact`), or visual metaphors (`1B-Metaphor`). | Halts `1B` cleanly if `VISION = None`; triggers `INP-03` pause on coarse/ambiguous references; strictly zero `<image>` or `data:` embeds in new outputs. |
| **`Mode 2`** | **Modify Existing SVG** | Apply surgical edits to an existing SVG while keeping external coupling untouched. | Phase A `[Parser-Audit]` pre-render; CSS cascade inspection (`style` / `<style>` vs attrs); span-level edits preserving whitespace, comments, PIs, and `data-*` hooks. |
| **`Mode 3`** | **Create Variations** | Derive theme, stroke, or wordmark lockup variants around a locked canonical asset. | SHA-256 immutability lock on canonical source; explicit Tier 3 pause (`canonical_defect_policy`) before propagating defective sources; unique sibling NCName IDs. |
| **`Mode 4`** | **Batch Generation** | Extract and lock a shared `Set Style Contract` before emitting multi-icon families. | Unanchored 1–2 pilot confirmation gate; `atomic-all` default preflight halt before first overwrite (`commit-valid-with-ledger` opt-in); `4+4` inline slicing when `FS = None`. |
| **`Mode 5`** | **Debug & Repair** | Diagnose and minimally repair confirmed XML, geometry, filter, or text defects. | Separates broken defects from valid bloated legacy assets (`NO_DEFECTS_FOUND`, zero edits); isolates hazardous previews in sanitized OS temp copies. |

### Four Supporting Capabilities (`SUP-01..04`)

- **`SUP-01` Optimize:** Explicit opt-in only. Defaults to **Level 1 (Hook-Safe Lossless)** preserving `id`, `class`, `data-*`, ARIA attributes, comments, and editor namespaces; **Level 2 (Lossy)** requires explicit `allow_lossy_optimize` authorization.
- **`SUP-02` Inspect & Audit:** Strictly read-only security, XML, and Layer 2 engineering analysis emitting one of four disjoint verdicts (`CLEAN`, `DEFECTS_FOUND`, `HAZARD_DETECTED`, `DEFECTS_AND_HAZARDS`) without ever prompting for repairs.
- **`SUP-03` Compound Routing:** Chains multi-intent prompts cleanly (for example `Inspect & Audit` -> `Modify` / `Repair`), executing 100% of read-only Phase 1 diagnostics before gating any Phase 2 mutations.
- **`SUP-04` Design Tokens & Exemplars:** Extracts style grammars read-only from `ExemplarSet` SVGs (pausing at `DL-15` if exemplars conflict rather than silently averaging) and binds deterministic `DesignTokens` (`#RRGGBB` default or opt-in `Modern Static` `var(--token, #hex)`).

### Three Asset Profiles (`OUT-02` / `OD-04`)

| Profile | Target Domain | Interop Baseline | Constraints |
| :--- | :--- | :--- | :--- |
| **`Profile 1`** | Portable UI icons & marks | **`Strict SVG 1.1`** *(mandatory)* | Zero `<text>`/`<tspan>`/`<textPath>`, zero `<filter>`/`<mask>`, `xlink:href` only, static fills/strokes or explicit `currentColor`. |
| **`Profile 2`** | Bounded geometric spot graphics | **`Modern Static`** *(opt-in Strict 1.1)* | Layered geometry, `<clipPath>`, optional `<filter>`/`<mask>` (`>= 3σ` region + `sRGB`), short badge labels if needed. |
| **`Profile 3`** | Static labeled schematics | **`Modern Static`** | Manually grid-aligned diagrams, `role="graphics-document"`, live `<text>`/`<tspan>` with clearance floors and generic font fallback. |

---

## Security-First Runtime & Outcome Floor

Every workflow executes in a fixed six-phase order adapted dynamically across six capability axes (`FS`, `EXEC`, `RENDER`, `VISION`, `PREVIEW`, `CORE`):

1. **Pre-Routing Intake (`INP-01`, `AUTO-04`):** Rejects non-SVG targets (`.tsx`, `.jsx`, `.vue`, `.svelte`, `.html`, binaries, `NUL` bytes) and out-of-scope V1 requests (`Tier 4` refusal offering a clean standalone `.svg` path).
2. **Phase A `[Parser-Audit]` Before Render:** Scans untrusted SVGs deterministically before touching any viewer DOM. Active hazards (`<script>`, `on*`, `<foreignObject>`, `<discard>`, hostile SMIL/CSS, external URLs, `xml:base`, HTML5 CDATA breakouts) block raw rendering (`PREVIEW_BLOCKED_UNSAFE`).
3. **Contract Lock & `Tier 3` Gates:** Stops for explicit confirmation (or fails closed with `BLOCKED_PRECONDITION` + `AUTHORIZATION_REQUIRED` in headless `Meta-Consumer` calls) before destructive changes, canonical repairs, lossy optimization, or high-risk unrendered `Profile 2/3` outputs (`AUTO-03`).
4. **Scoped Execution & Phase B Verification:** Applies Mode/Capability rules, re-audits outputs, and respects a hard bounded refinement budget (`PORT-04`).
5. **Irreducible Honesty Floor (`RPT-01..05`):** Reports one mutually exclusive outcome state by precedence (`BLOCKED_PRECONDITION` > `FAILED_VERIFICATION` > `COMPLETED_PARTIAL` > `VERIFIED_WITH_CAPABILITY_GAPS` > `VERIFIED_COMPLETE`).

---

## Quick Start & Installation

End-user installation requires **zero** GitHub auth, `git` CLI, Node.js, `pip install`, or cloud accounts.

### 1. Skill Folder (`iconography/` — 18 Files at Depth 1)
Copy the `iconography/` directory directly into your host's skill discovery path:

| Host / Standard | Typical Install Location | Status ([`PLATFORMS.md`](./PLATFORMS.md)) |
| :--- | :--- | :--- |
| **Claude Code (CLI / IDE)** | `.claude/skills/iconography/` or `~/.claude/skills/iconography/` | `Documented` / `Not Tested` |
| **OpenAI Codex (CLI / IDE / Desktop)** | `$CWD/.agents/skills/iconography/` or `$HOME/.agents/skills/iconography/` | `Documented` / `Not Tested` |
| **Google Antigravity (IDE / `agy`)** | `.agents/skills/iconography/` or `~/.gemini/config/skills/iconography/` | `Documented` / `Not Tested` |
| **Google Gemini Apps (Skills)** | Upload extracted `iconography/` folder (`SKILL.md` at uploaded root) | `Documented` / `Not Tested` |

### 2. Archive (`dist/iconography.zip`) & Lite Bundles (`dist/iconography-lite*.md`)
- **`dist/iconography.zip`:** Clean, deterministic 18-file archive (`1980-01-01` timestamps, zero bytecode caches) for **Claude.ai** / **Claude Platform API** (`/v1/skills`).
- **`dist/iconography-lite.md` (Tier 0 Default):** Single-file UTF-8 concatenation of all **13 Layer A** docs (`784` source lines / `873` bundled lines) for web chats, **Google Gemini Gems**, or `FS = None` sessions.
- **Explicit Non-Silent Tiers (`--tier 1..4`):** When hitting smaller context limits, generate explicit suffixed variants rather than silently truncating:
  - `1` (`iconography-lite-no-opt.md`, 12 docs)
  - `2` (`iconography-lite-single.md`, 9 docs)
  - `3` (`iconography-lite-p1.md`, 7 docs)
  - `4` (`iconography-lite-skill-only.md`, `SKILL.md` floor only)

See [`PLATFORMS.md`](./PLATFORMS.md) for host-specific details, the 12-key `iconography_meta_invocation` automation preamble, and non-Python packaging fallbacks.

---

## Optional Layer B Python CLI (`Python >= 3.10.3`)

When `EXEC` is available, run Layer B scripts with `-B` so `__pycache__/` is never created inside the skill directory (full schemas and flags in [`iconography/scripts/README.md`](./iconography/scripts/README.md)):

```bash
# 1. Read-only security, XML, and geometry/engineering audit (Strict SVG 1.1 or Modern Static)
python3 -B iconography/scripts/svg_audit.py check path/to/icon.svg \
  --workspace-root . --profile p1 --baseline auto --mode audit --json

# 2. Structural AST, text, CDATA, PI, and line diff enforcing an authorized change set
python3 -B iconography/scripts/svg_audit.py diff baseline.svg candidate.svg \
  --workspace-root . --change-set-targets center-dot --json

# 3. Isolated OS-temp preview sanitization (strips active vectors, re-audits CLEAN)
python3 -B iconography/scripts/svg_preview_sanitize.py sanitize-preview raw.svg \
  --workspace-root . --json

# 4. Two-phase staged batch commit (preflight validation -> atomic per-file os.replace + rollback)
python3 -B iconography/scripts/svg_stage.py stage-validate \
  --workspace-root . --staging-dir /tmp/ico-stage --manifest plan.json --edit-mode batch --json
python3 -B iconography/scripts/svg_stage.py commit \
  --workspace-root . --staging-dir /tmp/ico-stage --policy atomic-all --json
```

**Canonical Exit Codes:** `0` (`CLEAN` / `OK`) · `2` (`DEFECTS_FOUND` / `HAZARD_DETECTED` / `FAILED_VERIFICATION`) · `3` (`BLOCKED_PRECONDITION`) · `4` (`COMPLETED_PARTIAL`) · `5` (`IO_COMMIT_ABORTED` / `IO_ROLLBACK_FAILED`) · `64` (`USAGE_ERROR`)

---

## Explicitly Out of Scope (V1)

ICONOGRAPHY V1 refuses and excludes:
- Photographic bitmap auto-tracing and painterly/photorealistic shading
- SMIL, CSS, or JavaScript animation authoring and interactive widget `<script>` authoring
- Remote URL fetching/scraping (`http://`, `https://`, `file://`, workspace-escaping paths)
- Framework host component compilation (`.tsx`, `.jsx`, `.vue`, `.svelte`, `.html`) or font compilation
- Standalone raster/print deliverables (`.png`, `.ico`, `.pdf`, `.webp`) without primary SVG output, statistical charts, automated graph layout, or CMYK/ICC print profiles

---

## Developer Verification & Reproducible Builds

```bash
# Run the full offline unit, security, geometry-depth, and non-root EACCES test suite
python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v

# Validate all 34 immutable B2 fixtures, 12 cases (45 subcases), and run automated offline checks
python3 -B tests/benchmark_harness.py --validate-suite --run-offline-checks

# Build deterministic Release Candidate bundles into gitignored dist/ (or check-only)
python3 -B tools/build_dist.py
python3 -B tools/build_dist.py --check-only
```

### Verification Status & Honest External Boundaries

| Scope | Observed Verification State | Controlling Evidence |
| :--- | :--- | :--- |
| **Linux `x86_64` Offline Engineering & Security** | **`VERIFIED`** — `88` tests (`74` passed, `0` failed, `14` expected OS/root-su skips); native non-root `uid=1000` `EACCES` rollback & `F-01` path fail-closed probes pass; `0` non-stdlib imports; `0` `__pycache__`/`.pyc` artifacts. | [`ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md`](./docs/architecture/validation/ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md) |
| **Benchmark Suite & Golden Fixtures** | **`COMPLETED_PARTIAL`** — `34/34` immutable B2 fixtures + `45/45` subcases validated; `--run-offline-checks` passes `28` executable offline checks (`0` fail, `17` blocked pending live LLM/renderer/OS hosts). | [`tests/benchmark_harness.py`](./tests/benchmark_harness.py) · [`tests/cases/README.md`](./tests/cases/README.md) · [`tests/fixtures/README.md`](./tests/fixtures/README.md) |
| **Reproducible Packaging (`tools/build_dist.py`)** | **`VERIFIED`** *(Linux `x86_64`)* — Byte-identical dual isolated Tier 0 builds (`dist/iconography.zip` `144,391` B, `dist/iconography-lite.md` `109,182` B), Tiers `1..4`, and external `/tmp` ZIP extraction passing all 3 Layer B CLIs outside the repo. | [`ICONOGRAPHY_RELEASE_MANIFEST.md`](./docs/architecture/validation/ICONOGRAPHY_RELEASE_MANIFEST.md) |
| **External Targets (`EXT-01..EXT-05`)** | **`BLOCKED` / `NOT_TESTED`** — Live LLM hosts, qualified external SVG rasterizers (`resvg`, `rsvg-convert`, Chromium), native Windows (`nt`) / macOS (`darwin`), and live vendor platform uploads await external execution and Gate 6 Owner sign-off. | [`docs/architecture/validation/external-validation/README.md`](./docs/architecture/validation/external-validation/README.md) · [`ICONOGRAPHY_OWNER_HANDOFF.md`](./docs/architecture/validation/ICONOGRAPHY_OWNER_HANDOFF.md) |

---

## Key Documentation Index

- **Frozen Specification:** [`SPECIFICATION.md`](./SPECIFICATION.md)
- **System Architecture & Docs Index:** [`ARCHITECTURE.md`](./ARCHITECTURE.md) · [`docs/README.md`](./docs/README.md)
- **Platform Matrix & Adapters:** [`PLATFORMS.md`](./PLATFORMS.md)
- **Layer B Tooling & Contracts:** [`iconography/scripts/README.md`](./iconography/scripts/README.md)
- **Release History:** [`CHANGELOG.md`](./CHANGELOG.md)
- **Validation & Release Reports:** [`ICONOGRAPHY_COMPLETION_STATUS.md`](./docs/architecture/validation/ICONOGRAPHY_COMPLETION_STATUS.md) · [`ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md`](./docs/architecture/validation/ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md) · [`ICONOGRAPHY_RELEASE_MANIFEST.md`](./docs/architecture/validation/ICONOGRAPHY_RELEASE_MANIFEST.md)

---

## License

MIT License — Copyright (c) 2026 Aman Modi. See [`LICENSE`](./LICENSE) (repository root) and [`iconography/LICENSE.txt`](./iconography/LICENSE.txt) (inside the distributable skill package).
