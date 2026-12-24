# ICONOGRAPHY

**ICONOGRAPHY** is a local-first, tool-neutral skill and engineering toolkit for creating, modifying, varying, batch-generating, repairing, auditing, and optimizing standalone static **SVG** assets cleanly and safely.

ICONOGRAPHY is **not** a web application, SaaS service, browser SVG editor, account system, or hosted API. It packages plain-text workflow specifications and optional Python 3 stdlib helper scripts that run directly inside Agent Skills hosts, AI coding CLIs, or zero-tool prompt environments.

---

## Who It Is For

- **Product engineers, designers, and technical writers** generating or repairing standalone `.svg` icons, spot graphics, and labeled schematics without shipping brittle, clipped, or malformed vector markup.
- **Agent-skill and CI/orchestration operators** running deterministic SVG security checks, staged writes, and structured machine reports (`iconography.report.v1`) via headless automation (`Meta-Consumer` callers).

---

## Core Capabilities

### Five Primary Modes (`OD-01`)
1. **Create from Reference (`MODE-01`):** Generate one standalone `.svg` from text specifications, design tokens (`1A`), exact visual references (`1B-Exact`), or conceptual inspirations (`1B-Metaphor`).
2. **Modify Existing SVG (`MODE-02`):** Apply surgical span edits while inspecting CSS cascades, checking `viewBox` overflow, and preserving untouched formatting and external coupling contracts (`id`, `class`, `data-*`, ARIA, comments, editor namespaces).
3. **Create Variations (`MODE-03`):** Generate visual or parametric variations around a locked canonical asset whose content remains untouched and verified.
4. **Batch Generation (`MODE-04`):** Extract and lock a consistent set grammar before producing multi-icon collections (`<= 12` inline slice / disk-staged `>= 13`) with explicit collision control, pilot confirmation when unanchored, and per-item commit tracking.
5. **Debug & Repair (`MODE-05`):** Diagnose and minimally repair confirmed SVG defects (broken paths, `objectBoundingBox` collapse, inverted `nonzero` holes, `<filter>` clipping, `<text>` overlap) without altering valid legacy bloat.

### Four Supporting Capabilities (`SUP-01..04`)
- **`SUP-01` Optimize:** Explicit opt-in lossless cleanup (Level 1, hook-safe) or gated lossy simplification (Level 2).
- **`SUP-02` Inspect & Audit:** Read-only XML/security/geometry audit returning one of four strict verdicts (`CLEAN`, `DEFECTS_FOUND`, `HAZARD_DETECTED`, `DEFECTS_AND_HAZARDS`).
- **`SUP-03` Compound Routing:** Multi-intent chaining (for example `Inspect & Audit` -> `Modify`/`Repair`/`Optimize`) executing read-only inspection before any gated mutation.
- **`SUP-04` Exemplar & Design-Token Alignment:** Read-only extraction of shared visual grammars and deterministic token substitution (`DesignTokens` / `ExemplarSet`).

---

## Three-Layer Architecture

| Layer | Location | Dependency Model | Role |
| :--- | :--- | :--- | :--- |
| **Layer A — Universal Core** | `iconography/SKILL.md`, `references/`, `workflows/`, `operations/` | **Zero dependencies** (13 plain Markdown files) | Complete local engineering intelligence, security gates, bounded refinement, and honest capability-scoped reporting. |
| **Layer B — Optional Tooling** | `iconography/scripts/` (`README.md`, `svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py`) | **Python `>= 3.10.3` stdlib only** (zero `pip` packages, offline) | Deterministic `defusedxml`-style fail-closed XML/security parser, structural AST/line diffing, isolated preview sanitizer, and atomic rollback-capable staging. |
| **Layer C — Distribution & Adapters** | Root `README.md`, `PLATFORMS.md`, `CHANGELOG.md`, `LICENSE`, `tools/build_dist.py`, `dist/` | Built cleanly outside `iconography/` | Platform installation routes, licensing, and reproducible `.zip` / single-file Markdown `.md` release bundles. |

---

## Local-First Operating Model & Installation

- **Offline & Zero Auth:** Runtime use requires **zero** ICONOGRAPHY accounts, API keys, remote servers, telemetry, `git` CLI, or GitHub credentials.
- **Six-Axis Capability Introspection:** At runtime, ICONOGRAPHY adapts automatically to declared session capabilities (`FS`, `EXEC`, `RENDER`, `VISION`, `PREVIEW`), falling back cleanly to manual `CORE` workflows when execution, rendering, or filesystem access is absent—and never inflating verification claims.
- **Three Canonical Distribution Forms:**
  1. **Skill Folder (`iconography/`):** Copy directly into local Agent Skills discovery paths.
  2. **Skill Archive (`dist/iconography.zip`):** Offline archive bundling the 18 canonical package files.
  3. **Single-File Lite Bundle (`dist/iconography-lite.md`):** Pure-Markdown concatenation of all 13 Layer A files for file-count-limited or filesystem-free hosts.

See **[`PLATFORMS.md`](./PLATFORMS.md)** for full platform documentation, verified vendor constraints (as of `2026-12-15`, currently **`Not Tested`** live pending separate integrated testing), optional Python Layer B invocation, Meta-Consumer automation contracts, and reproducible `dist/` build commands.

---

## Explicitly Out of Scope (V1)

ICONOGRAPHY V1 strictly excludes and refuses: photographic bitmap auto-tracing, SMIL/CSS/JS animation authoring, interactive `<script>` widget authoring, remote URL fetching/scraping, standalone `.png`/`.ico`/`.pdf`/`.webp` deliverables, framework UI code compilation (`.tsx`, `.jsx`, `.vue`, `.svelte`, `.html`), font file compilation, multi-word prose path outlining, painterly shading, data charts, automated graph layout, and CMYK/ICC print profiles.

---

## Developer Building, Testing & Contribution

- **Authoritative Spec (Frozen):** [`SPECIFICATION.md`](./SPECIFICATION.md)
- **Architecture Docs:** [`ARCHITECTURE.md`](./ARCHITECTURE.md) and [`docs/architecture/`](./docs/architecture/)
- **Unit & Benchmark Suite:**
  - Full Layer B & cross-layer test suite (`69` tests; `65` pass on Linux, `4` native Windows/macOS skips): `python3 -B -W error::SyntaxWarning -m unittest discover -s tests -p "test_*.py"`
  - Phase 3D benchmark suite validation (`BM-01`–`BM-12` cleanroom fixtures & offline harness): `python3 -B tests/benchmark_harness.py --validate-suite`
- **Reproducible Packaging Build:** `python3 -B tools/build_dist.py` (writes untracked release bundles and SHA-256 checksums to `dist/`).
- **Important Status Note:** Offline engineering, security checks, Layer A/B/C verification, and Release Candidate `v2.0.0` packaging (`ENGINEERING COMPLETE — EXTERNAL VALIDATION / OWNER ACTION PENDING`) are verified on Linux `x86_64`, while native Windows/macOS hosts, qualified SVG renderers, live LLM runs, and live platform uploads await external validation; see [`PLATFORMS.md`](./PLATFORMS.md), [`CHANGELOG.md`](./CHANGELOG.md), [`ICONOGRAPHY_COMPLETION_STATUS.md`](./docs/architecture/validation/ICONOGRAPHY_COMPLETION_STATUS.md), [`ICONOGRAPHY_RELEASE_MANIFEST.md`](./docs/architecture/validation/ICONOGRAPHY_RELEASE_MANIFEST.md), and [`ICONOGRAPHY_OWNER_HANDOFF.md`](./docs/architecture/validation/ICONOGRAPHY_OWNER_HANDOFF.md).

---

## License

MIT License — Copyright (c) 2026 Aman Modi. See [`LICENSE`](./LICENSE) (repository root) and [`iconography/LICENSE.txt`](./iconography/LICENSE.txt) (distributable skill package).
