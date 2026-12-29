<div align="center">

```text
╦ ╔═╗ ╔═╗ ╔╗╔ ╔═╗ ╔═╗ ╦═╗ ╔═╗ ╔═╗ ╦ ╦ ╦ ╦
║ ║   ║ ║ ║║║ ║ ║ ║ ╦ ╠╦╝ ╠═╣ ╠═╝ ╠═╣ ╚╦╝
╩ ╚═╝ ╚═╝ ╝╚╝ ╚═╝ ╚═╝ ╩╚═ ╩ ╩ ╩   ╩ ╩  ╩
```

# **ICONOGRAPHY**

### **Local-First · Dependency-Free · Security-Hardened SVG Engineering Skill**

[![SVG](https://img.shields.io/badge/SVG-1.1_%26_Modern_Static-FFB13B?style=for-the-badge&logo=svg&logoColor=111111)](./SPECIFICATION.md)
[![Markdown](https://img.shields.io/badge/Layer_A-Plain_Markdown-0F172A?style=for-the-badge&logo=markdown&logoColor=FFFFFF)](./iconography/SKILL.md)
[![Python](https://img.shields.io/badge/Layer_B-Python_3.10%2B_Stdlib-3776AB?style=for-the-badge&logo=python&logoColor=FFFFFF)](./iconography/scripts/README.md)
[![XML Security](https://img.shields.io/badge/Parser-Expat_Fail--Closed-059669?style=for-the-badge&logo=xml&logoColor=FFFFFF)](./docs/architecture/SEC_INGESTION_ARCHITECTURE.md)
[![Dependencies](https://img.shields.io/badge/Runtime_Deps-Zero-6366F1?style=for-the-badge)](#quick-setup--how-to-use)
[![License: MIT](https://img.shields.io/badge/License-MIT-E11D48?style=for-the-badge&logo=opensourceinitiative&logoColor=FFFFFF)](./LICENSE)

**Generate, surgically edit, repair, audit, and batch-scale production `.svg` assets directly inside your AI coding tool or CI workflow—with zero API keys, zero `pip install`, and zero web servers.**

</div>

---

## Quick Setup & How to Use

You do **not** need `git`, a GitHub login, Node.js, or `pip install` to use ICONOGRAPHY. Pick the package format that fits your AI tool and drop it in:

### Step 1 — Pick Your Package Format

| If you use… | Grab this | Where to put it | Current Status ([`PLATFORMS.md`](./PLATFORMS.md)) |
| :--- | :--- | :--- | :--- |
| **Claude Code** (CLI / IDE) | `iconography/` folder | Copy to `.claude/skills/iconography/` or `~/.claude/skills/iconography/` | `Documented` / `Not Tested` |
| **OpenAI Codex** (CLI / IDE / Desktop) | `iconography/` folder | Copy to `.agents/skills/iconography/` or `~/.agents/skills/iconography/` | `Documented` / `Not Tested` |
| **Google Antigravity** (IDE / `agy`) | `iconography/` folder | Copy to `.agents/skills/iconography/` or `~/.gemini/config/skills/iconography/` | `Documented` / `Not Tested` |
| **Claude.ai** / **Claude Platform API** | `dist/iconography.zip` | Upload directly via **Customize > Skills > Upload a skill** (`/v1/skills`) | `Documented` / `Not Tested` |
| **Google Gemini Apps** (Skills) | Extracted `iconography/` folder | Unzip `dist/iconography.zip`, then upload the `iconography/` folder | `Documented` / `Not Tested` |
| **ChatGPT / Gemini Gems / Mobile Chat** | `dist/iconography-lite.md` | Attach or paste this single Markdown file into custom/project instructions | `Documented` / `Not Tested` |

> **Why `Documented / Not Tested`?** Every path, archive rule, and file-count limit above is verified against official vendor docs (`Documented`), while live runtime smoke tests on those external apps await owner/host validation (`Not Tested`).

> **Prefer CLI install (`skills.sh`) or Marketplace Plugins?** Once published publicly on GitHub, run `npx skills add unfollowaman/iconography --skill iconography` (mirrors canonical `iconography/` at `skills/iconography/`). Thin Layer C plugin manifests (`.cursor-plugin/`, `.claude-plugin/`, `.tessl-plugin/`) and preparation checklists are documented in [`docs/platforms/FIVE_PLATFORM_PREPARATION.md`](./docs/platforms/FIVE_PLATFORM_PREPARATION.md).

> **Small context window?** Instead of cutting text by hand, generate an explicit smaller tier with `python3 -B tools/build_dist.py --tier <1|2|3|4>` (`1`: no optimize · `2`: single-asset · `3`: Profile 1 core · `4`: `SKILL.md` only).

### Step 2 — Start Asking in Plain English

Once added, just talk to your assistant normally—ICONOGRAPHY selects the right mode automatically:

1. **Create one clean icon:** *"Create a 24×24 outline shield icon in Profile 1 Strict SVG 1.1 with 2px rounded strokes."*
2. **Audit an untrusted SVG safely:** *"Inspect and audit this SVG read-only without modifying it."*
3. **Match your existing icon family:** *"Read these 3 exemplar SVGs (without modifying them), lock their style contract, and create a matching settings icon."*
4. **Scale to variants or batches:** *"Generate a light and dark variation of this canonical shield"* or *"Build a 6-icon navigation set, starting with 2 pilots first."*

*(Optional)* If you have **Python `>= 3.10.3`** locally and want deterministic parser scans, isolated temp preview sanitization, or atomic batch writes, your agent automatically hooks into the stdlib-only scripts in [`iconography/scripts/`](./iconography/scripts/README.md)—with **zero `pip install`**.

---

## Why ICONOGRAPHY?

Raw LLM-generated SVGs routinely break in real browsers, design systems, and security scanners. ICONOGRAPHY enforces deterministic engineering and safety rules before anything ships:

| Common SVG Failure | How ICONOGRAPHY Prevents It |
| :--- | :--- |
| **Inverted cutouts & clipped corners** | Enforces opposing compound `nonzero` path winding (`ENG-05`), acute miter limits (`ENG-07`), and `viewBox` square/round cap overhang bounds. |
| **Collapsed gradients & clipped drop shadows** | Detects `objectBoundingBox` collapse on horizontal/vertical lines (`ENG-09`), requires `sRGB` filter interpolation, and enforces `>= 3σ + |offset|` `<filter>` margins (`ENG-11`). |
| **Overlapping schematic labels & broken RTL** | Isolates icon-pure `Profile 1` (zero `<text>`/`<filter>`) from labeled `Profile 3` schematics with horizontal/vertical box clearances, generic font fallbacks, and RTL attributes (`ENG-13..14`). |
| **Broken UI hooks during edits** | `Mode 2` resolves CSS specificity cascades first and applies surgical span-level diffs (`SE-40..44`) instead of re-serializing the DOM—preserving `id`, `class`, `data-*`, ARIA, comments, and editor namespaces verbatim. |
| **XXE, `<use>` bombs, active XSS & traversal** | Blocks `<!DOCTYPE>`/`<!ENTITY>` pre-parse, bounds DAG fanout, strips active `<script>`/`on*`/SMIL/CSS escapes into isolated OS temp previews, and blocks symlink/path escapes (`SAFE-01..07`). |
| **Overstated "verified" claims** | Enforces an honest 5-state Outcome Floor (`RPT-01..05`): sessions without live rendering or closed-loop vision can never claim `VERIFIED_COMPLETE` or `visually-inspected`. |

---

## What It Can Do

### Five Primary Modes (`MODE-01..05`)

| Mode | Purpose | Key Guardrails |
| :---: | :--- | :--- |
| **`Mode 1`** | **Create from Reference** | Builds standalone `.svg` files from briefs, design tokens (`1A`), exact images (`1B-Exact`), or metaphors (`1B-Metaphor`). Halts `1B` if `VISION = None`; bans `<image>` / `data:` embeds. |
| **`Mode 2`** | **Modify Existing SVG** | Runs `[Parser-Audit]` before render, inspects CSS cascade specificity (`style` / `<style>` vs attributes), and applies minimal span edits preserving untouched markup. |
| **`Mode 3`** | **Create Variations** | Emits theme, stroke, or lockup variants while holding a SHA-256 lock on the canonical asset and giving sibling elements unique NCName IDs. |
| **`Mode 4`** | **Batch Generation** | Locks a shared `Set Style Contract` first, pauses on 1–2 pilot icons when unanchored, and stages disk writes with `atomic-all` halt protection (`4+4` slicing if `FS = None`). |
| **`Mode 5`** | **Debug & Repair** | Repairs confirmed structural/XML/geometry defects while leaving valid legacy bloat byte-identical (`NO_DEFECTS_FOUND`). |

### Four Supporting Capabilities (`SUP-01..04`)

- **`SUP-01` Optimize:** Explicit opt-in only—Level 1 (hook-safe lossless preserving `id`/`class`/`data-*`/ARIA/comments) or gated Level 2 (lossy `allow_lossy_optimize`).
- **`SUP-02` Inspect & Audit:** Strictly read-only security, XML, and geometry diagnostics emitting one of four disjoint verdicts (`CLEAN`, `DEFECTS_FOUND`, `HAZARD_DETECTED`, `DEFECTS_AND_HAZARDS`).
- **`SUP-03` Compound Routing:** Chains multi-intent requests cleanly (e.g. audit -> repair), completing 100% of read-only inspection before gating any mutation.
- **`SUP-04` Design Tokens & Exemplars:** Extracts style grammars read-only from `ExemplarSet` SVGs (pausing at `DL-15` on conflicts instead of silently averaging) and binds deterministic tokens (`#RRGGBB` or `var(--token, #hex)`).

### Three Asset Profiles (`OUT-02` / `OD-04`)

| Profile | Domain | Default Baseline | Rules |
| :---: | :--- | :--- | :--- |
| **`Profile 1`** | UI icons & marks | **`Strict SVG 1.1`** *(mandatory)* | Zero `<text>`/`<tspan>`/`<textPath>`, zero `<filter>`/`<mask>`, `xlink:href` only, static hex colors or explicit `currentColor`. |
| **`Profile 2`** | Geometric spot graphics | **`Modern Static`** *(opt-in Strict 1.1)* | Layered geometry, `<clipPath>`, optional `<filter>`/`<mask>` (`>= 3σ` + `sRGB`), short badge labels when needed. |
| **`Profile 3`** | Labeled static schematics | **`Modern Static`** | Grid-aligned diagram boxes & connectors, `role="graphics-document"`, live `<text>`/`<tspan>` with clearance floors and generic font fallback. |

---

## Technical Architecture & Deep Dive

### Three-Layer Design

```text
┌──────────────────────────────────────────────────────────────────────────┐
│ LAYER A — Universal Core (iconography/)                                  │
│ 13 plain Markdown specs · 784 lines · Zero deps · Zero network           │
│ SKILL.md · 5 workflows/ · 2 operations/ · 5 references/ + LICENSE.txt    │
├──────────────────────────────────────────────────────────────────────────┤
│ LAYER B — Optional Deterministic Tooling (iconography/scripts/)          │
│ Python >= 3.10.3 stdlib only · Zero pip packages · sys.dont_write_bytec  │
│ svg_audit.py · svg_preview_sanitize.py · svg_stage.py                    │
├──────────────────────────────────────────────────────────────────────────┤
│ LAYER C — Packaging, Adapters & Validation (Repo Root & tools/)          │
│ PLATFORMS.md · tools/build_dist.py · tests/ (88 unittests + harness)     │
│ Deterministic outputs in dist/: iconography.zip & iconography-lite.md    │
└──────────────────────────────────────────────────────────────────────────┘
```

| Layer | Location | Runtime Dependency | Role |
| :--- | :--- | :--- | :--- |
| **Layer A** | [`iconography/SKILL.md`](./iconography/SKILL.md), `workflows/`, `operations/`, `references/` | **None** | Complete local intelligence, 6-axis capability introspection, security/preservation rules, bounded refinement, and honest reporting. |
| **Layer B** | [`iconography/scripts/`](./iconography/scripts/README.md) | **Python `>= 3.10.3` stdlib** *(optional)* | Expat XML/DTD/DAG hardening, 2D transform & geometry engine (`ENG-04..16`), AST/line diffing, isolated temp preview sanitization, and atomic `os.replace()` staging + rollback. |
| **Layer C** | [`PLATFORMS.md`](./PLATFORMS.md), [`tools/build_dist.py`](./tools/build_dist.py) | Build-time only | Platform adapters, 12-key `Meta-Consumer` CI contract, 5-tier non-silent bundles, and reproducible ZIP/SHA-256 builds. |

### Six-Phase Security-First Execution Order

1. **Intake & Routing (`INP-01`, `AUTO-04`):** Rejects non-SVG targets (`.tsx`, `.jsx`, `.vue`, `.svelte`, `.html`, binaries, `NUL` bytes) and out-of-scope V1 requests (`Tier 4` refusal offering valid standalone `.svg` alternatives).
2. **Phase A `[Parser-Audit]` Before Render:** Scans untrusted SVGs deterministically before viewer DOM mounting; active hazards block raw rendering (`PREVIEW_BLOCKED_UNSAFE`).
3. **Contract Lock & `Tier 3` Gates:** Stops for explicit user confirmation—or fails closed in headless `Meta-Consumer` sessions (`BLOCKED_PRECONDITION` + `AUTHORIZATION_REQUIRED`)—before hazard stripping, `viewBox` expansion, lossy optimization, or unrendered high-risk `Profile 2/3` outputs (`AUTO-03`).
4. **Scoped Execution & Bounded Refinement:** Applies Mode/Capability rules under a hard retry cap (`PORT-04`).
5. **Phase B Verification (`VER-01..06`):** Re-audits emitted assets and validates structural diffs before delivery.
6. **Irreducible Honesty Floor (`RPT-01..05`):** Reports one mutually exclusive outcome state by precedence: `BLOCKED_PRECONDITION` > `FAILED_VERIFICATION` > `COMPLETED_PARTIAL` > `VERIFIED_WITH_CAPABILITY_GAPS` > `VERIFIED_COMPLETE`.

### Optional Layer B Python CLI (`Python >= 3.10.3`)

Run with `-B` so `__pycache__/` is never created inside `iconography/` (full schemas in [`iconography/scripts/README.md`](./iconography/scripts/README.md)):

```bash
# 1. Read-only XML, security, and geometry/engineering audit
python3 -B iconography/scripts/svg_audit.py check path/to/icon.svg \
  --workspace-root . --profile p1 --baseline auto --mode audit --json

# 2. Structural AST, text, CDATA, PI, and line diff against an authorized change set
python3 -B iconography/scripts/svg_audit.py diff baseline.svg candidate.svg \
  --workspace-root . --change-set-targets center-dot --json

# 3. Isolated OS-temp preview sanitization (strips active vectors, re-audits CLEAN)
python3 -B iconography/scripts/svg_preview_sanitize.py sanitize-preview raw.svg \
  --workspace-root . --json

# 4. Two-phase staged batch commit (preflight -> atomic os.replace + rollback)
python3 -B iconography/scripts/svg_stage.py stage-validate \
  --workspace-root . --staging-dir /tmp/ico-stage --manifest plan.json --edit-mode batch --json
python3 -B iconography/scripts/svg_stage.py commit \
  --workspace-root . --staging-dir /tmp/ico-stage --policy atomic-all --json
```

**Canonical Exit Codes:** `0` (`CLEAN` / `OK`) · `2` (`DEFECTS_FOUND` / `HAZARD_DETECTED` / `FAILED_VERIFICATION`) · `3` (`BLOCKED_PRECONDITION`) · `4` (`COMPLETED_PARTIAL`) · `5` (`IO_COMMIT_ABORTED` / `IO_ROLLBACK_FAILED`) · `64` (`USAGE_ERROR`)

### Explicitly Out of Scope (V1)

ICONOGRAPHY V1 refuses and excludes:
- Photographic bitmap auto-tracing and painterly/photorealistic shading
- SMIL, CSS, or JS animation authoring and interactive `<script>` widgets
- Remote URL fetching/scraping (`http://`, `https://`, `file://`, workspace escapes)
- Framework component compilation (`.tsx`, `.jsx`, `.vue`, `.svelte`, `.html`) or font compilation
- Standalone raster/print deliverables (`.png`, `.ico`, `.pdf`, `.webp`) without primary SVG output, statistical charts, automated graph layout, or CMYK/ICC profiles

### Developer Verification & Reproducible Builds

```bash
# Run all 88 unit, security, geometry-depth, and non-root EACCES tests
python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v

# Validate all 34 immutable B2 fixtures, 12 cases (45 subcases), and automated offline checks
python3 -B tests/benchmark_harness.py --validate-suite --run-offline-checks

# Build deterministic Release Candidate bundles into gitignored dist/ (or check-only)
python3 -B tools/build_dist.py
python3 -B tools/build_dist.py --check-only
```

| Scope | Observed Verification State | Controlling Evidence |
| :--- | :--- | :--- |
| **Linux `x86_64` Offline Engineering & Security** | **`VERIFIED`** — `88` tests (`74` passed, `0` failed, `14` expected OS/root-su skips); native non-root `uid=1000` `EACCES` rollback & `F-01` path fail-closed probes pass; `0` non-stdlib imports; `0` `__pycache__`/`.pyc` artifacts. | [`ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md`](./docs/architecture/validation/ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md) |
| **Benchmark Suite & Golden Fixtures** | **`COMPLETED_PARTIAL`** — `34/34` immutable B2 fixtures + `45/45` subcases validated; `--run-offline-checks` passes `28` executable checks (`0` fail, `17` blocked pending live LLM/renderer/OS hosts). | [`tests/benchmark_harness.py`](./tests/benchmark_harness.py) · [`tests/cases/README.md`](./tests/cases/README.md) · [`tests/fixtures/README.md`](./tests/fixtures/README.md) |
| **Reproducible Packaging (`tools/build_dist.py`)** | **`VERIFIED`** *(Linux `x86_64`)* — Byte-identical dual isolated Tier 0 builds (`dist/iconography.zip` `144,391` B, `dist/iconography-lite.md` `109,182` B), Tiers `1..4`, and external `/tmp` ZIP extraction passing all 3 Layer B CLIs outside the repo. | [`ICONOGRAPHY_RELEASE_MANIFEST.md`](./docs/architecture/validation/ICONOGRAPHY_RELEASE_MANIFEST.md) |
| **External Targets (`EXT-01..EXT-05`)** | **`BLOCKED` / `NOT_TESTED`** — Live LLM hosts, qualified SVG rasterizers (`resvg`, `rsvg-convert`, Chromium), native Windows (`nt`) / macOS (`darwin`), and live vendor uploads await external execution and Gate 6 Owner sign-off. | [`external-validation/README.md`](./docs/architecture/validation/external-validation/README.md) · [`ICONOGRAPHY_OWNER_HANDOFF.md`](./docs/architecture/validation/ICONOGRAPHY_OWNER_HANDOFF.md) |

### Documentation Index & License

- **Frozen Specification:** [`SPECIFICATION.md`](./SPECIFICATION.md)
- **System Architecture & Docs Index:** [`ARCHITECTURE.md`](./ARCHITECTURE.md) · [`docs/README.md`](./docs/README.md)
- **Platform Adapters & Meta-Consumer:** [`PLATFORMS.md`](./PLATFORMS.md) · [`FIVE_PLATFORM_PREPARATION.md`](./docs/platforms/FIVE_PLATFORM_PREPARATION.md)
- **Layer B CLI Reference:** [`iconography/scripts/README.md`](./iconography/scripts/README.md)
- **Release History & Validation:** [`CHANGELOG.md`](./CHANGELOG.md) · [`ICONOGRAPHY_COMPLETION_STATUS.md`](./docs/architecture/validation/ICONOGRAPHY_COMPLETION_STATUS.md) · [`ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md`](./docs/architecture/validation/ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md)
- **License:** MIT License — Copyright (c) 2026 Aman Modi ([`LICENSE`](./LICENSE) & [`iconography/LICENSE.txt`](./iconography/LICENSE.txt))
