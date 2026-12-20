# ICONOGRAPHY — Phase 2 Layer C: Portability & Distribution Architecture

**Milestone:** Phase 2 — Architecture Engineering & Design Validation  
**Owner:** Agent 6 — Portability and Distribution Architect (`portability`)  
**Authoritative Baseline:** [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) (v2.0, `OD-01`–`OD-07` Ratified, SHA-256 `2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`)  
**Shared Contract:** [`WORKSTREAM_LEDGER.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/WORKSTREAM_LEDGER.md) (`OD-S0-01`–`OD-S0-03`)  
**Scope:** Layer C (`PLATFORMS.md` + `dist/` packaging separation), live platform verification (`TQ-08`), size/token-budget strategy (`TQ-05`), reproducible bundle generation (`BUNDLE-01..03`), Meta-Consumer CI/orchestration invocation profile, and Layer C portability acceptance criteria.  
**Live Vendor Verification Date:** `2026-12-15`  

---

## 1. Layer C Architecture & Distribution Separation

### 1.1 Architectural Mandate & Non-Interference Invariants

ICONOGRAPHY separates domain engineering intelligence (**Layer A**), optional deterministic helper tooling (**Layer B**), and packaging/platform distribution (**Layer C**) across a strict two-level repository layout (`TREE-01..05`, `DEP-01..07`, `PLAT-01..05`, `SPECIFICATION.md` §5 Principles B & C):

```text
<project-root>/                         # Development, specs, audit, tests, Layer C docs/builds (NOT packaged)
├── SPECIFICATION.md                    # Authoritative Phase 1 v2.0 baseline (immutable)
├── ARCHITECTURE.md                     # Consolidated Phase 2 architecture (root doc)
├── PLATFORMS.md                        # Layer C SSOT: verified install steps, statuses, CI Meta-Consumer notes
├── README.md                           # User entry point; links to PLATFORMS.md (never duplicates install paths)
├── CHANGELOG.md                        # Version & ID provenance log
├── docs/                               # Stage 0 audit + Phase 2 architecture/validation records
├── tests/                              # Golden Benchmarks (§17.2) fixtures & cases (never packaged)
├── dist/                               # Layer C generated artifacts (unversioned): ZIP + Lite Bundle(s)
│
└── iconography/                        # ◀── DISTRIBUTABLE SKILL PACKAGE (17 baseline files; 18 if OD-P2-04 approves LICENSE.txt, max depth 1)
    ├── SKILL.md                        # Layer A entry point, router, 6-axis introspection, load map, B hook
    ├── references/                     # Layer A (5 files): visual-analysis, design-language, svg-engineering, typography, quality-assurance
    ├── workflows/                      # Layer A (5 files): create-from-reference, modify-existing-svg, create-variations, batch-generation, debug-and-repair
    ├── operations/                     # Layer A (2 files): optimize, inspect-and-audit
    └── scripts/                        # Layer B (4 files, optional): README.md, svg_audit.py, svg_preview_sanitize.py, svg_stage.py
```

#### Layer C Structural Rules (`PLAT-01..05`, `DEP-05`)

| Rule ID | Normative Constraint | Rationale & Enforcement |
| :--- | :--- | :--- |
| **`PLAT-01`** | Every platform row in this architecture and in `PLATFORMS.md` MUST carry an explicit verification status from the canonical key (`Tested`, `Documented`, `Reported (Third-Party)`, `Not Tested`, `Unverified`, `Unsupported`) plus exact source URLs and access date (`2026-12-15`) for every `Documented` claim. | Eliminates ungrounded compatibility assumptions and resolves Stage 0 `CF-23` stale `2026-11-05` data. |
| **`PLAT-02`** | **No platform may be described as "supported", "verified", or "compatible" in any document until `iconography/` (or its generated `dist/` package) has been installed on that platform and a benchmark task executed end-to-end.** Until Phase 3+ execution evidence exists, every `Documented` platform remains explicitly marked **`Not Tested`**. | Mirrors `RPT-02` / `RPT-04` anti-claim-inflation discipline at the distribution layer. |
| **`PLAT-03`** | Layer C NEVER modifies, overrides, or injects behavioral rules into Layer A (`SKILL.md`, `references/*`, `workflows/*`, `operations/*`) or Layer B (`scripts/*`). Platform differences are recorded in `PLATFORMS.md` strictly as factual host constraints and packaging routes. | Keeps `iconography/` single-sourced (`DEP-05`) and prevents vendor drift. |
| **`PLAT-04`** | Layer A and Layer B NEVER infer runtime capabilities (`FS`, `EXEC`, `RENDER`, `VISION`, `PREVIEW`) from host platform brand names (`PORT-02`, `EXEC-01`). Layer C capability notes in `PLATFORMS.md` are informational for human installers and CI operators only. | Prevents brittle platform-name branching when user settings vary (e.g., Claude.ai code execution toggled off, or Antigravity terminal sandbox disabled). |
| **`PLAT-05`** | Platform-specific optional metadata files (e.g., Codex `agents/openai.yaml` UI policy or Antigravity `.agents/skills.json` registration) MUST be documented as optional post-install steps in `PLATFORMS.md`, NEVER committed inside core `iconography/` unless explicitly ratified. | Preserves Principle B minimal footprint and `TREE-04` / `TREE-05` cleanliness. |
| **`DIST-01`** | `PLATFORMS.md`, `README.md`, `CHANGELOG.md`, `docs/`, `tests/`, and `dist/` MUST stay strictly outside `iconography/` (`TREE-03`) so folder copies and ZIP archives never ship development material into agent context windows. | Prevents specification/fixture bloat and style leakage into runtime prompts. |
| **`DIST-02`** | End-user installation and execution MUST remain strictly GitHub-auth-free, `git`-binary-free, and Node/npm-free (`PROD-03`, `PROD-06`, `PROD-07`); GitHub is strictly a developer source and public release-asset channel. See [OPEN_SOURCE_DISTRIBUTION_ARCHITECTURE.md](file:///E:/Antigravity/Projects/Iconography/docs/architecture/product-alignment/OPEN_SOURCE_DISTRIBUTION_ARCHITECTURE.md). | Ensures non-developer users and locked-down sandboxes install `iconography/`, `dist/iconography.zip`, or `dist/iconography-lite.md` without developer tooling or accounts. |

### 1.2 Meta-Consumer CI & Multi-Agent Orchestration Invocation Profile

`SPECIFICATION.md` §4.1 defines **Automated Host Agent Workflows (Meta-Consumer)** as programmatic callers operating inside CI pipelines, multi-agent orchestrations, or restricted execution sandboxes. `AUTO-01`, `RPT-01`, `RPT-05`, and `OUT-03` impose strict requirements: zero interactive stalls, deterministic fail-closed Tier 3 blocking, and machine-extractable reporting without polluting human single-asset output.

#### A. Meta-Consumer Mounting & Delivery Topologies

| Topology | Host Capability Context | Packaging Form Used | Execution Characteristics |
| :--- | :--- | :--- | :--- |
| **1. Agent-Skills CLI / CI Runner** (Claude Code headless, Codex CLI, Antigravity `agy` / SDK) | `FS = ReadOnly \| ReadWrite`, `EXEC = Isolated \| WorkspaceWritable`, `RENDER = None \| Limited \| SpecCompliant`, `VISION = None \| ClosedLoop`, `PREVIEW = None \| InteractiveDOM` | Folder `iconography/` mounted in `.agents/skills/iconography/` or `.claude/skills/iconography/` | Full progressive disclosure (`SKILL.md` -> workflow/refs -> optional Layer B `scripts/svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py`). |
| **2. Hosted API Skills Container** (e.g., Claude Messages API `/v1/skills` + `container.skills`) | `EXEC = Isolated`, `FS = ReadWrite` (ephemeral container), `VISION = None \| ClosedLoop` | `dist/iconography.zip` (`< 30 MB` API limit; counts as `1` of max `20` skills per request) | Container executes Layer A + optional Python 3 stdlib Layer B scripts (`EXEC-04` offline); caller retrieves output artifacts and `iconography.report.v1` JSON. |
| **3. Toolless / Prompt-Only LLM Pipeline** (CI step calling raw model API with SVG text input/output) | `FS = None`, `EXEC = None`, `RENDER = None`, `VISION = None \| UserSuppliedOnly`, `PREVIEW = None` | `dist/iconography-lite.md` injected as system/developer instructions | `CORE = AlwaysPresent` executes manual structural checks (`VER-02` `[manual]`), caps Outcome State at `VERIFIED_WITH_CAPABILITY_GAPS`, emits `SECURITY_UNVERIFIED_NO_PARSER` on untrusted SVG inputs, and returns fenced XML + `iconography.report.v1`. |
| **4. Deterministic Pre-Commit / CI Gate (Zero-LLM Static Stage)** | `FS = ReadOnly`, `EXEC = Isolated`, zero LLM inference | Direct invocation of Layer B `iconography/scripts/svg_audit.py` | Pure Python 3 stdlib CLI (`check --json`, `batch-check --json`, `diff --json`) enforcing `INP-01`, `SAFE-01..07`, `OD-07` sprites, and `ENG-*` rules offline (`EXEC-04`). |

#### B. Meta-Consumer Non-Interactive Invocation Contract

To eliminate interactive clarifying stalls (`AUTO-01`) while supporting pre-authorized automation (`ERR-03`, `PRES-01`, `PRES-03`, `SAFE-01`, `SUP-01`), Meta-Consumer callers pass a structured invocation directive header (YAML/JSON preamble or prompt control block) alongside the task payload:

```yaml
iconography_meta_invocation:
  caller_mode: meta-consumer          # Triggers deterministic machine envelope (iconography.report.v1)
  asset_profile: p1 | p2 | p3         # Optional explicit override; otherwise classified per OUT-02
  interop_baseline: strict11 | modern # Optional explicit override; default per OD-04
  min_render_size_px: 16              # Optional explicit target min CSS px for VIS-03
  embed_context: standalone | inline-informative | inline-decorative | inline-schematic | unknown
  pre_authorizations:                 # Canonical 12-key Stage G contract (10 boolean gates + 2 policy keys)
    allow_overwrite: false            # Single-target Mode 2/5 non-lossy allowed by PRES-03; true required for >=2 bulk overwrites
    allow_partial_commit: false       # ERR-03: false -> atomic-all default; true -> commit-valid-with-ledger
    allow_w3c_doctype_strip: false    # SAFE-01: true permits literal strip of entity-free W3C SVG DOCTYPE only
    allow_lossy_optimize: false       # SUP-01 Level 2 Lossy Simplification / hook/metadata stripping
    strip_hazards: false              # PRES-01: true permits stripping active hazards in mutating modes (note: svg_stage.py --allow-preserved-hazards maps to strip_hazards: false + preserve-consent)
    allow_viewbox_expansion: false    # MODE-02: true resolves viewBox-overflow edits without Tier 3 block
    allow_coarse_1b: false            # INP-03: true permits coarse geometric approximation on low-res 1B input
    dominant_style_match: false       # SUP-04: true adopts disclosed majority grammar on inconsistent exemplars
    allow_unrendered_high_risk: false # AUTO-03: true waives interactive pause when HasVisualLoop=false on Profile 2 filter/mask/text or Profile 3
    include_machine_report: true      # TQ-04 / RPT-05: emits deterministic fenced iconography.report.v1 JSON envelope
    canonical_defect_policy: null     # MODE-03 Tier 3: null (fail closed) | "halt_report" | "emit_candidate_preserve_canonical"
    mode_1b_interpretation: null      # MODE-01 Tier 3: null (fail closed on ambiguity) | "Exact" | "Metaphor"
```

**Fail-Closed Escalation Rules (`AUTO-01`, aligned with `@qa-arch` `#21` & `@core-arch` `#12`/`#43`):**
1. **Un-preauthorized Tier 3 Gate:** Whenever any Tier 3 condition (`SPECIFICATION.md` §10.1 items 1–9) triggers without its matching `pre_authorizations` gate satisfied (`true` for boolean flags, or explicit non-null `"halt_report"|"emit_candidate_preserve_canonical"` / `"Exact"|"Metaphor"` for mode-policy keys), the agent MUST **NOT** emit interactive questions or partial mutations. It immediately halts with `outcome_state: "BLOCKED_PRECONDITION"`, sets `blocking_reason`, and populates `required_authorizations[]` inside the fenced `iconography.report.v1` JSON block.
2. **Compound `SUP-03` Read-Only Phase Delivery:** When `Inspect & Audit` (Phase 1) completes before a mutating phase (Phase 2: `Mode 2`, `Mode 5`, or `Optimize`) hits an un-preauthorized Tier 3 gate, top-level `outcome_state` is `BLOCKED_PRECONDITION` (zero writes), while `compound_phases[0]` immediately delivers the complete Phase 1 `phase_outcome` (`VERIFIED_COMPLETE | VERIFIED_WITH_CAPABILITY_GAPS`), `asset_audit_verdict`, and `findings[]` (`RPT-06`) so CI callers get full diagnostic value in one pass.
3. **Machine Envelope Isolation (`TQ-04`, aligned with `@qa-arch` `#21` & `#41`):** Human interactive sessions default to concise plain-English 3-field summaries (`RPT-05` Mode A) for routine single-asset tasks and Mode B tables for complex/audit/batch tasks. When `caller_mode: meta-consumer` or `pre_authorizations.include_machine_report: true` (or CI/JSON/structured automation framing) is active, the output appends the deterministic fenced `iconography.report.v1` JSON block containing all canonical fields: `schema`, `script_schema_version`, `mode`, `compound_phases[]`, `asset_profile`, `interop_baseline`, `capability_context`, `outcome_state`, `asset_audit_verdict`, `exit_code`, `status_tokens[]`, `script_evidence`, `claims[]` (using `diff_mode` enum `"structural-ast-and-line-diff" | "structural-ast-diff" | "line-text-diff" | "manual-located-diff" | null` with `scope_covers[]` / `scope_excludes[]`), `unverified[]`, `findings[]`, `refinement_budget`, `manifest[]` (carrying canonical `OUT-03` states `COMMITTED | STAGED_ROLLED_BACK | ROLLBACK_FAILED | SKIPPED_BLOCKED | SKIPPED_FAILED | SKIPPED_IO_ABORTED | IO_ABORTED | UNTOUCHED | EMITTED | PENDING`), `token_traceability[]`, `blocking_reason`, and `required_authorizations[]`.
4. **Direct Layer B CI Exit-Code Mapping (aligned with `@tooling` `#22` & `#41`):** When a CI pipeline runs `python -B iconography/scripts/svg_audit.py` or `svg_stage.py` directly, exit codes map deterministically without LLM parsing:
   - `0`: Clean / Verified (`CLEAN` / `NO_DEFECTS_FOUND` / `COMMITTED`)
   - `2`: Verification/Audit findings (`DEFECTS_FOUND` / `HAZARD_DETECTED` / `DEFECTS_AND_HAZARDS` / `FAILED_VERIFICATION`)
   - `3`: Fail-closed precondition block (`BLOCKED_PRECONDITION` — `DTD_FORBIDDEN`, `TYPE_MISMATCH`, `RESOURCE_LIMIT_EXCEEDED`, `CIRCULAR_REFERENCE`, `PATH_VIOLATION`, `HASH_MISMATCH`, `AUTHORIZATION_REQUIRED`)
   - `4`: Partial batch commit (`COMPLETED_PARTIAL` under explicitly authorized `--policy commit-valid-with-ledger`)
   - `5`: Commit/rollback I/O failure (`FAILED_VERIFICATION` — `IO_COMMIT_ABORTED` / `IO_ROLLBACK_FAILED`, inspect JSON ledger `OUT-03` states for exact per-file disk truth)
   - `64`: CLI invocation/usage error.

---

## 2. Live Platform Verification Evidence (`TQ-08`)

> [!IMPORTANT]
> **Stale-Data Replacement (`CF-23`):** All platform paths, upload mechanics, and limits from `E:\New\ARCHITECTURE.md` §7.2 (dated `2026-11-05`) were treated as untrusted until re-verified on **`2026-12-15`** via live `search_web` queries against current vendor documentation and local Antigravity host customization guides. **Critical ecosystem shift discovered:** Google has transitioned personal Gemini accounts from standalone **Gems** to **Gemini Apps Skills** (`SKILL.md` / folder / `.zip` packages up to `100 MB` / `100` files), while Workspace/Education and unmigrated accounts retain Gems.

### 2.1 Strict Evidence Classification Key (`PLAT-01`, `PLAT-02`)

| Status Token | Exact Meaning | Allowed Compatibility Phrasing |
| :--- | :--- | :--- |
| **`Tested`** | `iconography/` (or `dist/` build) was actually installed on that target platform and at least one Golden Benchmark task executed end-to-end with recorded pass/fail artifacts. | *"Tested on `<platform>` (`<date>`, `<scope>`)."* (**0 platforms currently hold this status in Phase 2.**) |
| **`Documented`** | Install route, directory convention, and/or limits were explicitly observed in official vendor documentation accessed on `2026-12-15` (with exact canonical URL recorded). | *"Documented by `<vendor>` as of `2026-12-15`; Not Tested."* Never claimed "supported" or "verified". |
| **`Reported (Third-Party)`** | Observed only in third-party guides/ecosystem summaries or inferred across general Gemini prompt docs, not directly verified in vendor's own skill-spec documentation. | *"Reported (third-party only); Unverified officially."* |
| **`Not Tested`** | Target route has not yet been exercised with the real `iconography/` package (mandatory status for all platforms until Phase 3+ live integration testing). | Mandatory companion tag on every `Documented` / `Proposed` row in Phase 2. |
| **`Unverified`** | Official documentation either omits the capability/constraint or exposes an open ambiguity (e.g., whether a specific web ZIP validator enforces an allowlist on custom depth-1 directories like `workflows/` and `operations/`). | Explicitly listed as an open Phase 3 test gate; never filled in by assumption. |
| **`Unsupported`** | Explicitly stated by vendor docs not to support local skill directories/ZIP uploads, or excluded by `SPECIFICATION.md` §16. | Document fallback (`dist/iconography-lite.md` or decline). |

### 2.2 Live Verification Audit Log (Accessed `2026-12-15`)

| # | Vendor / Target | Exact Canonical URL(s) Verified | Access Date | Observed Official Facts & Limits | Specific Gaps / `Unverified` Items |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | **Agent Skills Open Standard** | `https://agentskills.io/specification` | `2026-12-15` | Directory `<skill-name>/` with mandatory `SKILL.md` YAML frontmatter: `name` (required, `<= 64` chars, lowercase `a-z0-9-`, no leading/trailing `-`, matches parent folder name), `description` (required, `1–1024` chars), optional `license`, `compatibility` (`<= 500` chars), `metadata` (KV map), `allowed-tools` (experimental). Body recommended **`< 500` lines** and **`< 5,000` tokens** (`~100` tokens metadata at startup; progressive disclosure). Subdirectories explicitly list `scripts/`, `references/`, `assets/`, **plus `... # Any additional files or directories`** (confirming `workflows/` and `operations/` at depth 1 are spec-valid). | Specification is advisory/structural; individual host ZIP validators may still impose stricter checks (`Not Tested`). |
| **2** | **Claude.ai (Web & Desktop)** | `https://support.claude.com/en/articles/12512180-using-skills-in-claude` (`Using skills in Claude`); `https://support.claude.com/en/articles/12512198-how-to-create-custom-skills` (`How to create custom skills`) | `2026-12-15` | Uploaded as `.zip` under **Settings > Capabilities** / **Customize > Skills > `+` > Create skill > Upload a skill** (or Plugins). Requires **Code execution and file creation** toggled **ON** (Pro, Max, Team, or Enterprise). ZIP MUST have the skill folder (`iconography/`) as its single top-level root entry (`iconography/SKILL.md`, NOT loose files at ZIP root and NOT double-nested). Claude Help Center documents ZIP archive size **`< 200 MB`** for custom skill/plugin uploads (and Claude Projects / Code Execution environment caps individual files at `30 MB`). | Live upload behavior on `workflows/` and `operations/` subdirectories inside ZIP is **`Unverified` / `Not Tested`** (docs show `SKILL.md`, `REFERENCE.md`, `resources/` examples without confirming or prohibiting custom depth-1 dir names). |
| **3** | **Claude Platform API** | `https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview` | `2026-12-15` | API (`/v1/skills`, Messages API `container.skills`) enforces **max `20` skills per request** and **max `30 MB` skill upload size** (total across all files combined, uncompressed). | API runtime execution with `iconography/` is **`Not Tested`**. |
| **4** | **Claude Code (CLI / IDE)** | `https://code.claude.com/docs/en/skills` | `2026-12-15` | Folder-based (no ZIP). Scans `.claude/skills/<name>/SKILL.md` (project), `~/.claude/skills/<name>/SKILL.md` (personal), and **`.agents/skills/<name>/SKILL.md`** (shared Agent Skills path!). Recommends `SKILL.md` `< 500` lines. Skill listing metadata budget scales dynamically at **`2%` of context window** with **`16,000`-character** fallback threshold (overridable via `SLASH_COMMAND_TOOL_CHAR_BUDGET`; inspectable via `/context`). Individual listing descriptions are capped (`~250` chars reported/configured in listing display/cap controls, `skillListingMaxDescChars` up to `1536`). | Live skill activation & `/context` budget check with `iconography/` is **`Not Tested`**. |
| **5** | **OpenAI Codex (CLI / IDE / ChatGPT Desktop)** | `https://developers.openai.com/codex/skills`; `https://developers.openai.com/codex`; `https://learn.chatgpt.com/docs/build-skills` | `2026-12-15` | Folder-based (no ZIP). Scans `$CWD/.agents/skills`, parent dirs up to `$REPO_ROOT/.agents/skills`, `$HOME/.agents/skills` (Windows user profile & WSL supported), and `/etc/codex/skills` (admin/system). Optional `agents/openai.yaml` supports UI metadata, `allow_implicit_invocation`, and MCP deps. Discovery metadata budget caps around `~2%` of context window / **`8,000` chars** fallback (`### Available skills` truncates tail items if exceeded). | Exact `8,000`-char ceiling reported in community/deepwiki analyses vs official Codex UI docs; live Codex loading of `iconography/` is **`Not Tested`**. |
| **6** | **Google Antigravity (IDE, Antigravity 2.0 App, `agy` CLI)** | `https://antigravity.google/docs/skills` (and `https://antigravity.google/docs/skills.md` + local host `agy-customizations/SKILL.md`, `docs/skills.md`, `docs/json_configs.md`, `antigravity_guide/references/cli.md`) | `2026-12-15` | **Resolves `CF-23` path variance:** Workspace discovery scans `.agents/skills/*/SKILL.md` (recommended; walks CWD up to repo root; `.agent/`, `_agents/`, `_agent/` supported for compatibility). Global/machine-local primary path is **`~/.gemini/config/skills/`** (also scans cross-tool `~/.agents/skills/` and legacy CLI paths `~/.gemini/skills/` or `~/.gemini/antigravity-cli/skills/`; CLI settings at `~/.gemini/antigravity-cli/settings.json`). Explicit registration supported via `.agents/skills.json` or `~/.gemini/config/skills.json` (`1`-level scan). Frontmatter `description` required (loaded upfront), `name` optional (defaults to folder name; keep required `name` for `agentskills.io`). | Local Antigravity discovery rules observed directly in host built-in docs; live execution of the unbuilt `iconography/` skill itself is **`Not Tested`**. |
| **7** | **Google Gemini Apps — Skills** | `https://support.google.com/gemini/answer/18977944` (`Transfer skills from other platforms to Gemini Apps`); `https://support.google.com/gemini/` (`Create & use skills in Gemini Apps`) | `2026-12-15` | **Major 2026 change vs `2026-11-05`:** Google rolled out a transition from personal Gems to **Gemini Skills** (`SKILL.md`-based, triggered via `/` or `@`). Accepts uploaded folder or `.zip` archive (`1` skill per upload) with **`SKILL.md` directly in the root folder** being uploaded (guide instructs extracting `.zip` / `.skill` archives so `SKILL.md` sits in the uploaded root folder). Strict limits documented: total package **`< 100 MB`**, max **`100 files`**, `SKILL.md` **`< 10 MB`**. Rejects `__pycache__/`, `.pyc`, nested archives, and unsupported extensions (`.cs`, `.kt`, `.kts`, `.php`, `.r`, `.rb`, `.scala`, `.swift`, `.ts`, `.jsx`); `.py`/`.sh`/`.js` scripts cannot require internet access or external API calls. | Whether Gemini Skills ZIP upload rejects a wrapped `iconography/SKILL.md` ZIP (requiring flat-root or folder extraction) and whether it accepts `workflows/`/`operations/` subdirs is **`Not Tested` / `Unverified`** until Phase 3 test. |
| **8** | **Google Gemini Apps — Legacy / Workspace Gems** | `https://support.google.com/gemini/answer/15235603` (`Use Gems in Gemini Apps`) | `2026-12-15` | Legacy/Workspace/Education Gems (where not yet transitioned to Skills) accept **Instructions** + **Knowledge** files (device upload or Google Drive). General Gemini prompt/attachment limits cap at **`10 files`** (`100 MB` per document; video up to `2 GB`). No hard published instruction character limit documented (`Google.dev` notes context-window governed). | Exact 10-file limit specifically on Gem Knowledge panel is **`Documented` for Gemini chat prompts / `Reported (Third-Party)` for Gems**; exact instruction box char ceiling if any is **`Unverified`**. |

### 2.3 Delta Summary vs. Recovered `E:\New\ARCHITECTURE.md` (`2026-11-05` -> `2026-12-15`)

1. **Gemini Apps Evolved from Gems-Only to Native `SKILL.md` Skills:** `2026-11-05` assumed Gemini consumer apps could only take `dist/iconography-lite.md` in a Gem. As of `2026-12-15`, personal Gemini Apps natively import `SKILL.md` folders/packages (capped at `< 100 MB`, `<= 100` files, `< 10 MB` `SKILL.md`, zero internet scripts, zero `__pycache__`/`.pyc`), while Workspace/legacy Gems and small chat contexts still require `dist/iconography-lite.md`.
2. **Claude Code Added `.agents/skills/` Support & Explicit Metadata Budgets:** `code.claude.com/docs/en/skills` now recognizes `.agents/skills/` alongside `.claude/skills/` and `~/.claude/skills/`, and exposes explicit listing budgets (`2%` context / `16,000` chars fallback via `SLASH_COMMAND_TOOL_CHAR_BUDGET`, truncated descriptions above `~250` chars).
3. **Claude.ai vs. Claude Platform API Limits Clarified:** Help Center documents `< 200 MB` ZIP upload for Claude.ai skills/plugins (with `30 MB` per-file Code Execution / Projects cap), while Claude Platform API (`/v1/skills`) enforces `30 MB` uncompressed total per skill and `20` skills per request.
4. **Antigravity Paths Disambiguated:** Confirmed `.agents/skills/` (project, walking CWD to repo root; `.agent/` legacy fallback) and `~/.gemini/config/skills/` + `~/.agents/skills/` (global) plus `.agents/skills.json` / `~/.gemini/config/skills.json` explicit manifests, explaining why `2026-11-05` saw `~/.gemini/antigravity/skills/` vs `~/.gemini/config/skills/` variance across CLI/IDE versions.
5. **Agent Skills Custom Subdirectories Confirmed Spec-Legal:** `agentskills.io/specification` explicitly permits `... # Any additional files or directories` alongside `scripts/`, `references/`, `assets/` — validating `workflows/` and `operations/` at depth 1 (`OD-S0-02`).

---

## 3. Platform Compatibility Register

All rows reflect status as of `2026-12-15`. Per `PLAT-02`, **zero platforms claim runtime compatibility until Phase 3+ executes live install + Golden Benchmark runs**.

| Platform / Surface | Packaging Form | Install Route / Location | Verification Status (`PLAT-01/02`) | Typical Runtime Capability Tendency *(Informational Only — `PLAT-04`)* | Documented Constraints & Phase 3 Test Gate |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Agent Skills Open Standard** (`agentskills.io`) | Folder `iconography/` | `<scope>/skills/iconography/SKILL.md` (1-level subdirs) | **`Documented` / `Not Tested`** | N/A (spec baseline) | `name <= 64` (`iconography`), `description <= 1024` (use `<= 450`), `SKILL.md < 500` lines / `< 5,000` tokens; arbitrary depth-1 subdirs valid. |
| **Claude.ai (Web & Desktop)** | ZIP (`dist/iconography.zip`) | **Settings > Capabilities** (enable Code execution & file creation) -> **Customize > Skills > `+` > Create skill > Upload a skill** | **`Documented` / `Not Tested`** | `EXEC = Isolated`, `FS = ReadWrite` (ephemeral), `RENDER` varies, `VISION` varies, `PREVIEW = PassiveArtifact \| None` | Single top-level `iconography/` folder inside ZIP; `< 200 MB` ZIP (`30 MB` Code Execution file limit). **Phase 3 gate:** Verify custom `workflows/` & `operations/` dir acceptance in live ZIP upload (`Unverified`). |
| **Claude Platform API** (`/v1/skills`) | ZIP (`dist/iconography.zip`) or skill bundle | `/v1/skills` upload + Messages API `container.skills` | **`Documented` / `Not Tested`** | `EXEC = Isolated`, `FS = ReadWrite` (container), `VISION = UserSuppliedOnly \| ClosedLoop` | `<= 30 MB` uncompressed per skill; `<= 20` skills per request. Ideal Meta-Consumer API mount. |
| **Claude Mobile App** | Unknown / `dist/iconography-lite.md` fallback | Synced account skills (upload path `Unverified`) | **`Unverified` / `Not Tested`** | `FS = None`, `EXEC = None`, `RENDER = None` | No official mobile ZIP upload doc found. Fallback: upload on desktop/web or paste `dist/iconography-lite.md`. |
| **Claude Code (CLI / IDE)** | Folder `iconography/` | `.claude/skills/iconography/` or `.agents/skills/iconography/` (project); `~/.claude/skills/iconography/` (personal) | **`Documented` / `Not Tested`** | `FS = ReadWrite`, `EXEC = WorkspaceWritable`, `RENDER` via CLI if installed, `VISION` varies | `2%` / `16,000`-char listing budget (`SLASH_COMMAND_TOOL_CHAR_BUDGET`); `~250`-char description snippet cap -> front-load triggers in first `200` chars. |
| **OpenAI Codex (CLI / IDE Extension / ChatGPT Desktop)** | Folder `iconography/` | `$CWD/.agents/skills/iconography/` up to `$REPO_ROOT/.agents/skills/`; `$HOME/.agents/skills/`; `/etc/codex/skills/` | **`Documented` / `Not Tested`** | `FS = ReadWrite`, `EXEC = Isolated \| WorkspaceWritable`, `RENDER` via CLI if present | Windows + WSL supported; `~2%` / `8,000`-char discovery metadata ceiling (`Reported (Third-Party)`); paths & optional `agents/openai.yaml` (`Documented`, `PLAT-05`). |
| **ChatGPT Web & Mobile** | Lite Bundle (`dist/iconography-lite.md`) | System/Project instructions or chat paste (no raw `.agents/skills/` folder drop) | **`Unsupported`** *(raw folder)* / **`Proposed` / `Not Tested`** *(lite bundle)* | `FS = None` (or `EXEC = Isolated` code interpreter), `RENDER = None` unless Python/tool present | ChatGPT web/mobile skills route through Plugins/connectors, not local skill folders; check custom-instruction character caps before pasting Tier 0 vs Tier 2/3 lite bundle. |
| **Google Antigravity (IDE, 2.0 App, `agy` CLI)** | Folder `iconography/` | Project: `.agents/skills/iconography/` (`.agent/` compat). Global: `~/.gemini/config/skills/iconography/` or `~/.agents/skills/iconography/`; or `skills.json` | **`Documented` / `Not Tested`** | `FS = ReadWrite`, `EXEC = WorkspaceWritable`, `PREVIEW = InteractiveDOM` (browser tool), `VISION = ClosedLoop` | `description` required and loaded upfront; `1`-level scan via `skills.json`. Path precedence documented in `agy-customizations`. |
| **Google Gemini Apps (Skills)** | Folder `iconography/` (unzipped) or flat-root check (`dist/iconography.zip`) | **Customize > Skills > Upload** (`1` skill per upload; `SKILL.md` directly in uploaded root folder) | **`Documented` / `Not Tested`** | `FS = None` (chat) or sandboxed script execution (offline `.py` allowed), `VISION` varies | `< 100 MB` total, `<= 100` files, `SKILL.md < 10 MB`; zero network in scripts; zero `__pycache__`/`.pyc`/nested archives. **Phase 3 gate:** Test folder vs ZIP root layout (`18977944`) and `workflows/`/`operations/` acceptance. |
| **Google Gemini Apps (Workspace / Legacy Gems)** | Lite Bundle (`dist/iconography-lite.md`) | Gem **Instructions** + **Knowledge > Add files** (`1` single `.md` file `<= 100 MB`) | **`Documented` / `Reported (Third-Party)` / `Not Tested`** | `FS = None`, `EXEC = None`, `RENDER = None` | `10`-file Knowledge/prompt limit (`Documented` prompt / `Reported` Gem) makes 13-file Layer A impossible unbundled; `1`-file `dist/iconography-lite.md` solves this cleanly. |
| **Google Gemini Mobile App** | Synced Skill / Gem | Invoke synced Skills (`/` or `@`) or Gems created on web | **`Documented`** *(use)* / **`Unverified`** *(mobile upload)* / **`Not Tested`** | `FS = None`, `EXEC = None`, `RENDER = None` | Create/upload skill or Gem on web (`gemini.google.com`); invoke on mobile. |
| **Headless Meta-Consumer (CI / Orchestrations)** | Folder `iconography/`, `dist/iconography.zip`, `dist/iconography-lite.md`, or standalone `svg_audit.py` | CI workspace mount, API `/v1/skills`, system prompt injection, or `python iconography/scripts/svg_audit.py` | **`Proposed` / `Not Tested`** | Varies from `CORE`-only (`EXEC=None`) to `FS=ReadWrite + EXEC=WorkspaceWritable + RENDER=SpecCompliant` | Uses `iconography_meta_invocation` preamble + `iconography.report.v1` JSON (`TQ-04`) + fail-closed `BLOCKED_PRECONDITION` (`AUTO-01`). |

---

## 4. Installation & Packaging Strategy

Layer C produces strictly **three canonical distribution forms** (`AD-01`, `AD-14`, `SPECIFICATION.md` Principle B), avoiding per-platform instruction forks:

### 4.1 Form 1: Distributable Skill Folder (`iconography/`)
- **Contents:** **17 baseline files**, maximum subdirectory depth **1** (`OD-S0-02`, `OD-S0-03`, `TREE-04`), expanding to **18 files** solely if `OD-P2-04` (still `PENDING_OWNER_DECISION`) approves an open-source license requiring a packaged notice file:
  - `SKILL.md` (1)
  - `references/{visual-analysis,design-language,svg-engineering,typography,quality-assurance}.md` (5)
  - `workflows/{create-from-reference,modify-existing-svg,create-variations,batch-generation,debug-and-repair}.md` (5)
  - `operations/{optimize,inspect-and-audit}.md` (2)
  - `scripts/{README.md,svg_audit.py,svg_preview_sanitize.py,svg_stage.py}` (4)
  - `LICENSE.txt` (`0` or `1` conditional on `OD-P2-04` owner decision; never pre-selected)
- **Packaging Hygiene Gates (Mandatory Pre-Dist Checks):**
  1. Zero `__pycache__/`, `*.pyc`, `.pyo`, `.DS_Store`, `Thumbs.db`, `.git*`, or nested `.zip`/`.tar` archives inside `iconography/` (mandatory for Gemini Apps Skills rejection rules + clean repo copies).
  2. Zero root files (`SPECIFICATION.md`, `ARCHITECTURE.md`, `PLATFORMS.md`, `README.md`, `CHANGELOG.md`, `docs/`, `tests/`, `dist/`) inside `iconography/` (`TREE-03`).
  3. Zero `assets/` directory in V1 (`TREE-05`), and zero `.tsx`/`.jsx`/`.ts`/`.php` files (compatible with Gemini Skills extension allowlist).
  4. All Layer B scripts remain strictly Python 3 stdlib-only and offline (`EXEC-04`, compatible with Gemini Skills' offline-script rule and Claude/Codex sandboxes).

### 4.2 Form 2: Archive (`dist/iconography.zip`)
- **Structure:** Single top-level wrapper directory `iconography/` containing the clean 17-file baseline (18 files if conditional `iconography/LICENSE.txt` is approved under `OD-P2-04`):
  ```text
  dist/iconography.zip
  └── iconography/
      ├── SKILL.md
      ├── references/*.md
      ├── workflows/*.md
      ├── operations/*.md
      └── scripts/{README.md,*.py}
  ```
- **Target Use Cases & Platform-Specific Upload Instructions in `PLATFORMS.md`:**
  - **Direct End-User Acquisition (`PROD-03`, `PROD-06`, `PROD-07`):** Users download `dist/iconography.zip` or `dist/iconography-lite.md` directly as static release artifacts without requiring a GitHub account, `git` CLI, or developer runtime; `iconography/` and `dist/` also require zero network access after download.
  - **Claude.ai & Claude Platform API:** Upload `dist/iconography.zip` directly (satisfies `support.claude.com` requirement that `iconography/` is the direct root directory inside the ZIP and stays `~180–220 KB << 30 MB` API / `200 MB` UI limit).
  - **Gemini Apps Skills (`support.google.com/gemini/answer/18977944`):** Instruct users to **extract `dist/iconography.zip` and upload the extracted `iconography/` folder** so `SKILL.md` sits directly in the uploaded root folder (preventing nested-root upload rejection while keeping only ONE canonical ZIP file in `dist/`!).
- **Phase 3 Subdirectory Risk & Pre-Planned Contingency:**
  - While `agentskills.io/specification` explicitly permits `... # Any additional files or directories` (validating `workflows/` and `operations/`), live ZIP uploaders for **Claude.ai** and **Gemini Apps Skills** remain **`Not Tested`**.
  - **Contingency if Phase 3 live testing reveals a host validator rejecting `workflows/` or `operations/` directory names:** Do **NOT** break Layer A's `OD-S0-02` layout in source! Instead, evaluate whether a Layer C platform-specific packaging rule (e.g., mapping `workflows/` & `operations/` under `references/` ONLY if a target validator refuses non-standard directory names, updating the `SKILL.md` load map cleanly at build time or routing via owner decision) is required, rather than weakening `OD-S0-02` prematurely without evidence.

### 4.3 Form 3: Lite Bundle (`dist/iconography-lite.md`)
- **Purpose:** Serves environments that cannot load skill directories/ZIPs or cap uploaded Knowledge files below 13:
  - Legacy / Workspace / Education **Gemini Gems** (`<= 10` Knowledge files limit),
  - **ChatGPT Web/Mobile** or generic web chat interfaces without Agent Skills directory loading,
  - **Headless Meta-Consumer LLM API calls** lacking filesystem/skill mounts (`FS = None`, `EXEC = None`).
- **Contents:** Concatenation of **Layer A only** (all **13** Markdown files). Layer B (`scripts/*`) is excluded because chat/Gem knowledge uploads lack the Layer A `SKILL.md` filesystem hook environment; `CORE` gracefully degrades via `SKILL.md`'s existing absent-`scripts/` fallback (`VER-02` `[manual]`, `SECURITY_UNVERIFIED_NO_PARSER` on untrusted SVGs, `VERIFIED_WITH_CAPABILITY_GAPS`).

---

## 5. Bundle-Generation Architecture (`BUNDLE-01..03`)

### 5.1 Governance Rules (`BUNDLE-01..03`)

1. **`BUNDLE-01` (Zero Hand Edits):** `dist/iconography-lite.md` (and any Tier 1–3 degraded profile variant) is generated exclusively by deterministic concatenation from `iconography/` Layer A files. No instruction prose may exist solely in a bundle.
2. **`BUNDLE-02` (Byte-for-Byte Reproducibility):** Regenerating from identical Layer A sources across Windows, macOS, or Linux MUST produce **byte-identical** UTF-8 output (same file order, `\n` LF line endings, no UTF-8 BOM, normalized single trailing newline per section, zero OS-locale-dependent `glob` ordering, and matching SHA-256).
3. **`BUNDLE-03` (Upstream-Only Fix Policy):** All instruction fixes occur strictly inside `iconography/` Layer A source files, followed by full regeneration of `dist/iconography-lite.md` and `dist/iconography.zip`.

### 5.2 Exact Layer A Concatenation Order & `[[doc-id]]` Wrapping

Because every Layer A file cross-references sibling documents strictly by stem token (`[[visual-analysis]]`, `[[svg-engineering]]`, `[[quality-assurance]]`, etc., `AD-12`) rather than relative filesystem paths, concatenating the 13 files under `## [[doc-id]]` section anchors leaves every cross-reference valid without rewriting a single word of Layer A (`DEP-05`)!

| Order | Source File in `iconography/` | Embedded Bundle Heading | Layer A Role |
| :---: | :--- | :--- | :--- |
| `1` | `SKILL.md` | *(Root top-level file; carries frontmatter + `[[doc-id]]` bundle-resolution rule + load map)* | Universal entry point & router |
| `2` | `workflows/create-from-reference.md` | `<!-- [[doc-id:create-from-reference]] -->` + `## [[create-from-reference]]` | Primary Mode 1 (`MODE-01`) |
| `3` | `workflows/modify-existing-svg.md` | `<!-- [[doc-id:modify-existing-svg]] -->` + `## [[modify-existing-svg]]` | Primary Mode 2 (`MODE-02`) |
| `4` | `workflows/create-variations.md` | `<!-- [[doc-id:create-variations]] -->` + `## [[create-variations]]` | Primary Mode 3 (`MODE-03`) |
| `5` | `workflows/batch-generation.md` | `<!-- [[doc-id:batch-generation]] -->` + `## [[batch-generation]]` | Primary Mode 4 (`MODE-04`) |
| `6` | `workflows/debug-and-repair.md` | `<!-- [[doc-id:debug-and-repair]] -->` + `## [[debug-and-repair]]` | Primary Mode 5 (`MODE-05`) |
| `7` | `operations/optimize.md` | `<!-- [[doc-id:optimize]] -->` + `## [[optimize]]` | Supporting Operation `SUP-01` |
| `8` | `operations/inspect-and-audit.md` | `<!-- [[doc-id:inspect-and-audit]] -->` + `## [[inspect-and-audit]]` | Supporting Capability `SUP-02` |
| `9` | `references/visual-analysis.md` | `<!-- [[doc-id:visual-analysis]] -->` + `## [[visual-analysis]]` | Reference: Visual analysis & `VIS-01` |
| `10` | `references/design-language.md` | `<!-- [[doc-id:design-language]] -->` + `## [[design-language]]` | Reference: `SUP-04` & `Mode 3/4` contracts |
| `11` | `references/svg-engineering.md` | `<!-- [[doc-id:svg-engineering]] -->` + `## [[svg-engineering]]` | Reference: `ENG-01..16`, `OD-04`, `PRES-01/02` |
| `12` | `references/typography.md` | `<!-- [[doc-id:typography]] -->` + `## [[typography]]` | Reference: Profiles 2–3 `<text>` (`ENG-13`) |
| `13` | `references/quality-assurance.md` | `<!-- [[doc-id:quality-assurance]] -->` + `## [[quality-assurance]]` | Reference: 4 Layers, 5 Outcomes, 7 Claims, `RPT-*` |

**Concatenation Separator & Metadata Header Contract:**
- Immediately following `SKILL.md` (before section `2`), insert a deterministic single-line bundle metadata banner:
  `<!-- iconography-bundle: profile=tier-0-full; files=13; scripts_included=false; omitted=none -->`
- Separate each subsequent document with `\n\n---\n\n<!-- [[doc-id:<stem>]] -->\n\n## [[<stem>]]\n\n` (where `<stem>` is the exact file stem from items `2–13` above) followed by the verbatim source file normalized strictly to UTF-8 (no BOM) and LF (`\n`).
- Because Layer A files use `H1`/`H2` headings internally (`# ...`), placing `## [[<stem>]]` under an explicit HTML comment marker preserves unmodified Layer A body text while letting both models and deterministic verification scripts locate every section unambiguously.

### 5.3 Cross-OS Reproducible Build Commands (Zero Build Dependencies — `AD-14`, `ARCH-REV-04`)

Consistent with `AD-14` and Principle B (zero extra maintained build tool inside `iconography/`), `PLATFORMS.md` documents canonical POSIX and Windows recipes using standard shell or preinstalled Python 3 stdlib (when available), guaranteeing identical LF bytes, clean ZIP hygiene, and cross-OS SHA-256 parity:

- **Primary Cross-OS Clean ZIP Builder (`python -B` stdlib `zipfile`, Preferred Across Windows & POSIX):**
  - Walk the explicit 17-file `iconography/` allowlist (or 18-file allowlist if `OD-P2-04` approves `iconography/LICENSE.txt`) in sorted order excluding `__pycache__/`, `*.pyc`, `*.pyo`, `.DS_Store`, `Thumbs.db`, and `.git*`, normalize `ZipInfo` timestamps to fixed `(1980, 1, 1, 0, 0, 0)` with deterministic permissions (`0644`/`0755`), and write `dist/iconography.zip`. Guarantees **cross-OS byte-identical SHA-256 `.zip` hashes** across Windows, macOS, and Linux.
- **POSIX Shell Alternative (`sh` + `zip`, When Python Is Absent):**
  - **Lite Bundle:** Normalize `\r\n` -> `\n` across the explicit 13-file list in exact order into `dist/iconography-lite.md` (`tr -d '\r'`).
  - **Clean ZIP:** `zip -r -X dist/iconography.zip iconography -x "*/__pycache__/*" "*.pyc" "*.pyo" "*/.DS_Store" "*/Thumbs.db" "*/.git*"` (`-X` strips extra UID/GID attributes; note container timestamps still vary across builds compared to the Python `zipfile` fixed-timestamp recipe).
- **Windows PowerShell `5.1+` Alternative (When Python Is Absent):**
  - **Lite Bundle:** Read each of the 13 files in explicit array order using `[System.IO.File]::ReadAllText($p, (New-Object System.Text.UTF8Encoding($false)))` -> ``.Replace("`r`n", "`n").TrimEnd("`n")`` -> write with `New-Object System.Text.UTF8Encoding($false)` so Windows CRLF checkouts produce **byte-identical** LF output to Linux/macOS!
  - **Clean ZIP (Convenience-Only Fallback When Python Is Unavailable):** Stage `iconography/` into a clean temp folder excluding `__pycache__`, `*.pyc`, `.DS_Store`, `Thumbs.db`, then run `Compress-Archive`. *Warning (`ARCH-REV-04`):* `Compress-Archive` embeds OS file timestamps inside `.zip` entry headers, so container SHA-256 checksums will differ across runs/OSes even on identical contents; always use the primary `python -B` `zipfile` fixed-timestamp builder whenever cross-OS ZIP hash parity is asserted.

---

## 6. Size & Token-Budget Strategy (`TQ-05`)

### 6.1 Projected Layer A Budgets vs. Verified Platform Limits

Using `@core-arch`'s Layer A estimates (`#12`) reconciled against `TQ-08` live vendor limits (`2026-12-15`):

| Artifact / Budget Target | Projected Size (`@core-arch` `#12`) | Relevant Live Vendor Limit (`TQ-08`) | Margin & Compliance Assessment |
| :--- | :--- | :--- | :--- |
| **`SKILL.md` Frontmatter `description`** | `<= 450` chars (**first `200–250` chars front-loaded** with core SVG authoring/edit/vary/batch/repair/audit triggers) | `agentskills.io`: `<= 1,024` chars; Claude Code: `2%` / `16,000`-char listing budget + `~250`-char snippet cap; Codex: `2%` / `8,000`-char metadata cap | **COMPLIANT** (`2.2x` under spec max; front-loading protects against Claude Code `~250`-char listing snippet clipping and Codex multi-skill truncation). |
| **`SKILL.md` Frontmatter `name`** | `iconography` (`11` chars, lowercase hyphen-safe) | `agentskills.io` & Gemini Skills: `<= 64` chars, `[a-z0-9-]`, matches parent directory (`TREE-01`) | **COMPLIANT.** |
| **`SKILL.md` Body** | Target `220` lines, hard cap **`250` lines** (`~2,300` tokens, `~11–13 KB`) | `agentskills.io` & Claude Code: `< 500` lines / `< 5,000` tokens; Gemini Skills `SKILL.md`: `< 10 MB` | **COMPLIANT** (`~50%` headroom below `500`-line / `5,000`-token ceiling). |
| **Full Package (`iconography/`, 17 baseline; 18 if `OD-P2-04` approves `LICENSE.txt`)** | `~2,460` lines Layer A + 4 Layer B files (`~180–250 KB` total) | Gemini Skills: `< 100 MB`, `<= 100` files; Claude API: `<= 30 MB` (`20` skills/req); Claude.ai UI ZIP: `< 200 MB` | **COMPLIANT** (`> 120x` size margin on API `30 MB`, `~5.5–6x` file-count margin on Gemini's `100`-file cap). |
| **Tier 0 Full Lite Bundle (`dist/iconography-lite.md`, 13 Layer A files)** | Target `~2,460` lines (`~24.5k` tokens, `~120–145 KB`); hard cap **`2,890` lines / `~29k` tokens** (`~165 KB`) | Gemini Skills single file: `< 10 MB`; Gemini Gem Knowledge: `1` file (`<= 10` files, `< 100 MB`); Claude Projects: `<= 30 MB`; Modern 128k–1M context chat: fits cleanly (`~19%` of 128k, `~2.5%` of 1M) | **COMPLIANT** for Gemini Skills, legacy Gems Knowledge files, Claude Projects, and 128k+ API/chat windows. **RISK** only on small `<= 32k`-token free-tier chats or character-capped custom instruction fields (`8k–32k` chars). |

### 6.2 Evidence-Based Degradation Ladder (`TQ-05` / `OD-P2-01`)

If Phase 3 empirical line/byte measurement exceeds `2,890` lines / `~29k` tokens OR a user targets a constrained instruction box / `<= 32k` context chat host, Layer C applies the **5-Tier Evidence-Based Degradation Ladder** coordinated with `@core-arch` (`#12`, `#24`).

**Non-Negotiable Safety & Honesty Floor:** No degradation tier may ever drop `SAFE-01..07` security invariants, `ENG-01..16` static engineering rules, `PRES-01..03` preservation/write-safety contracts, `AUTO-01..04` gates, or `RPT-01..05` anti-claim-inflation & negative-disclosure rules. **Silently dropping files under the default filename `dist/iconography-lite.md` is strictly forbidden.**

| Bundle Profile Tier | Target Filename in `dist/` | Embedded Banner (`<!-- iconography-bundle: ... -->`) | Files Included / Stripped | Est. Size | Behavior & Honest Degradation Disclosure (`RPT-03`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier 0: Full Lite** *(Default)* | `dist/iconography-lite.md` | `profile=tier-0-full; files=13; scripts_included=false; omitted=none` | All **13 Layer A** files | `~2,460` lines / `~24.5k` tokens (`<= 2,890` cap) | Zero Layer A instructions lost; only Layer B `scripts/` absent (`VER-02` `[manual]`, `SECURITY_UNVERIFIED_NO_PARSER` on untrusted SVGs). |
| **Tier 1: Compact Multi-Mode** *(Only if Tier 0 > target ceiling)* | `dist/iconography-lite-no-opt.md` | `profile=tier-1-no-opt; files=12; scripts_included=false; omitted=optimize` | Drops `operations/optimize.md` (`SUP-01`, `110` target lines) | `~2,350` lines / `~23.5k` tokens | `Modes 1–5` & `Inspect & Audit` (`SUP-02`) remain 100% intact. Explicit `Optimize` requests decline cleanly (`BLOCKED_PRECONDITION` / missing workflow disclosure — never routed silently into `Mode 5`). |
| **Tier 2: Single-Asset Core** *(Tight chat/Gem contexts)* | `dist/iconography-lite-single.md` | `profile=tier-2-single; files=9; scripts_included=false; omitted=optimize,batch-generation,create-variations,design-language` | Drops `optimize.md`, `batch-generation.md` (`130`), `create-variations.md` (`120`), `design-language.md` (`240`) | `~1,860` lines / `~18.6k` tokens | Preserves full single-asset `Mode 1`, `Mode 2`, `Mode 5`, `Inspect & Audit`, `visual-analysis`, `svg-engineering`, `typography`, `quality-assurance`. `Mode 3`, `Mode 4`, `Optimize`, and multi-exemplar `SUP-04` refuse/degrade cleanly via `SKILL.md` minimal summary + `RPT-03` gap notice. |
| **Tier 3: Profile-1 Icon/Edit Core** *(`< 32k` token windows)* | `dist/iconography-lite-p1.md` | `profile=tier-3-p1; files=7; scripts_included=false; omitted=optimize,batch-generation,create-variations,design-language,typography,inspect-and-audit` | Drops `typography.md` (`160`) + `inspect-and-audit.md` (`120`) in addition to Tier 2 | `~1,580` lines / `~15.8k` tokens | Preserves full `Profile 1` creation (`Mode 1`), surgical editing (`Mode 2`), repair (`Mode 5`), `svg-engineering`, `visual-analysis`, `quality-assurance`. `Profile 2/3` live `<text>` and standalone `Inspect & Audit` degrade to `SKILL.md` minimum rules or decline cleanly (`OUT-02`). |
| **Tier 4: `SKILL.md` Emergency Floor** *(Instruction-box `8k–16k` char caps)* | `iconography/SKILL.md` (standalone) | `profile=tier-4-skill-only; files=1; scripts_included=false; omitted=all-subdocs` | `SKILL.md` only (`220` target lines) | `~220` lines / `~2.3k` tokens (`<= 250` cap, `~12 KB`) | Matches `ARCHITECTURE.md` §6.5 *"Everything except `SKILL.md` missing"*. Enforces all safety/honesty gates (`SAFE-01/04/06`, `PRES-02`, `RPT-03/04`, `VERIFIED_WITH_CAPABILITY_GAPS`), emitting concise conservative defaults and explicitly disclosing that detailed workflow/reference guides were unavailable. |

---

## 7. Technical Decisions (9-Field Evidence Format)

### `PORT-DEC-01` — Single Canonical Skill Folder + Explicit `OD-S0-02` Depth-1 Subdirectories
- **Problem:** Determine whether Layer A's `workflows/` and `operations/` directories (`OD-S0-02`) are valid under the current Agent Skills standard and host loaders without breaking `TREE-04` or forcing per-platform package forks.
- **Phase 1 Requirement(s):** `PORT-01`, `PORT-02`, `OD-01`, Principle B & C.
- **Options Considered:** (a) Keep `OD-S0-02` 17-file layout (`SKILL.md`, `references/`, `workflows/`, `operations/`, `scripts/`) at depth 1; (b) Merge `workflows/` and `operations/` into `references/` globally; (c) Maintain separate platform-specific folder trees.
- **Reasoning:** Live verification of `https://agentskills.io/specification` (`2026-12-15`) explicitly allows `scripts/`, `references/`, `assets/`, `... # Any additional files or directories`, confirming depth-1 `workflows/` and `operations/` are spec-compliant. Option (b) weakens semantic separation between passive engineering specs (`references/`) and procedural modes (`workflows/`/`operations/`) established by `OD-S0-02`. Option (c) violates `AD-01`/`DEP-05`.
- **Selection:** Option (a), keeping a documented Layer C contingency ONLY if Phase 3 live ZIP tests on Claude.ai or Gemini Apps Skills reject non-standard directory names.
- **Trade-offs:** Preserves clean architecture while deferring live ZIP validator verification to Phase 3 (`Not Tested`).
- **Failure Conditions:** A host ZIP uploader strictly whitelists only `references/`, `scripts/`, `assets/`.
- **Verification Method:** Live upload tests against Claude.ai (`support.claude.com`) and Gemini Apps Skills (`support.google.com/gemini/answer/18977944`) in Phase 3.
- **Residual Limits:** Live ZIP upload acceptance remains `Unverified` / `Not Tested` in Phase 2.

### `PORT-DEC-02` — Dual-Audience Gemini Apps Packaging (Skills Upload Route + Gems Lite-Bundle Fallback)
- **Problem:** Reconcile `E:\New\ARCHITECTURE.md` §7.2 (`2026-11-05` "Gemini Gems 10-file limit only") against `2026-12-15` Google documentation showing personal accounts migrating from Gems to `SKILL.md`-based Gemini Apps Skills.
- **Phase 1 Requirement(s):** `PORT-01`, `PORT-02`, `OUT-01`, `RPT-02`.
- **Options Considered:** (a) Drop `dist/iconography-lite.md` assuming all Gemini users have Skills; (b) Retain `dist/iconography-lite.md` exclusively and ignore Gemini Skills; (c) Document **both** Gemini Apps Skills (`iconography/` unzipped folder from `dist/iconography.zip`, `< 100 MB` / `<= 100` files) AND legacy/Workspace Gems (`dist/iconography-lite.md` single Knowledge file).
- **Reasoning:** Official `support.google.com/gemini/answer/18977944` confirms personal Gemini Apps now support `SKILL.md` packages, whereas `answer/15235603` & Workspace/Education policies keep Gems active for institutional accounts (and pure chat web UIs like ChatGPT Web still need a single-file bundle).
- **Selection:** Option (c).
- **Trade-offs:** Slightly larger `PLATFORMS.md` section for Gemini, zero added build complexity (no extra ZIP artifact needed if users extract `dist/iconography.zip` to upload `iconography/`).
- **Failure Conditions:** Users uploading `dist/iconography.zip` directly to Gemini Skills without verifying whether Gemini accepts a wrapped `iconography/SKILL.md` ZIP root vs flat root.
- **Verification Method:** Phase 3 test uploading extracted `iconography/` folder AND testing wrapped `dist/iconography.zip` directly on `gemini.google.com`.
- **Residual Limits:** Gemini ZIP-wrapper root tolerance (`iconography/SKILL.md` vs `SKILL.md` at archive root) is `Unverified` until tested.

### `PORT-DEC-03` — `SKILL.md` Description Front-Loading (`<= 450` Chars, Top-`200` Signal)
- **Problem:** Prevent skill discovery truncation across hosts that trim long frontmatter descriptions when multiple skills are installed.
- **Phase 1 Requirement(s):** `PORT-01`, `PORT-02`, `MODE-01..05`, `SUP-01..03`.
- **Options Considered:** (a) Use up to `1,024`-char `agentskills.io` ceiling; (b) Cap at `<= 450` chars with triggers spread evenly; (c) Cap at `<= 450` chars while front-loading all primary triggers (`create, edit, vary, batch, repair, audit, optimize standalone SVGs`) in the first `200–250` chars.
- **Reasoning:** Live checks (`2026-12-15`) confirm Claude Code enforces a `2%` / `16,000`-char listing budget and caps individual listing descriptions around `~250` chars, and Codex enforces a `~2%` / `8,000`-char discovery block.
- **Selection:** Option (c) (`<= 450` chars total, core activation signal inside first `200` chars).
- **Trade-offs:** Less room for secondary nuance in frontmatter (moved cleanly into `SKILL.md` body).
- **Failure Conditions:** Co-installing dozens of oversized skills exhausts global listing budget regardless of per-skill optimization.
- **Verification Method:** Automated frontmatter byte/char linter + `/context` check in Claude Code during Phase 3.
- **Residual Limits:** Codex exact truncation formula varies across CLI updates.

### `PORT-DEC-04` — Reproducible Cross-OS Bundle Generation Without External Build Tools
- **Problem:** Generate `dist/iconography-lite.md` (`13` Layer A files) and `dist/iconography.zip` (`17` clean baseline files, or `18` if `OD-P2-04` approves `iconography/LICENSE.txt`) deterministically across Windows and POSIX without violating Principle B / `AD-14`.
- **Phase 1 Requirement(s):** Principle B, `PORT-01`, `BUNDLE-01..03`.
- **Options Considered:** (a) Add a Node/Makefile/Poetry build pipeline inside `iconography/`; (b) POSIX-only `cat` snippet + native Windows `Compress-Archive`; (c) Promote a zero-dependency `python -B` stdlib `zipfile` fixed-timestamp (`1980-01-01`) builder + explicit ordered LF-only UTF-8 concatenation recipes (with POSIX `sh`/`zip -r -X` and PowerShell `Compress-Archive` convenience fallbacks strictly when Python is absent) + explicit `__pycache__`/`.pyc` exclusions + SHA-256 verification.
- **Reasoning:** Option (a) adds tool bloat rejected by `AD-14` and Gemini Skills' Makefile exclusion. Option (b) fails cross-OS byte-reproducibility on Windows CRLF checkouts and embeds live OS timestamps inside `Compress-Archive` `.zip` headers (`ARCH-REV-04`). Option (c) guarantees cross-OS SHA-256 parity whenever Python 3 stdlib exists while preserving pure-shell fallbacks on Python-less hosts.
- **Selection:** Option (c).
- **Trade-offs:** Slightly longer commands documented in `PLATFORMS.md`; cross-OS `.zip` hash assertions require the primary Python `zipfile` fixed-timestamp path (`zip -r -X` and `Compress-Archive` verify member contents cleanly, not container timestamp identity).
- **Failure Conditions:** Contributors hand-editing `dist/iconography-lite.md` (`BUNDLE-01` violation), asserting `.zip` SHA-256 parity over `Compress-Archive` outputs, or bundling `__pycache__/`.
- **Verification Method:** Run both POSIX and Windows generation recipes in Phase 3+ and assert matching SHA-256 checksums on `dist/iconography-lite.md` + `dist/iconography.zip` (`python -B` builder) and exact `17`-file (or `18`-file with `OD-P2-04` `LICENSE.txt`) ZIP member allowlist.
- **Residual Limits:** Hosts lacking Python 3 rely on `Compress-Archive` or `zip -r -X` (100% identical archive file payloads, container header timestamps vary).

### `PORT-DEC-05` — Non-Silent 5-Tier Lite-Bundle Degradation Ladder (`TQ-05` / `OD-P2-01`)
- **Problem:** Layer A expands from 11 to 13 files (`~2,460` lines / `~24.5k` tokens, hard cap `2,890` lines / `~29k` tokens) to satisfy 77 v2.0 requirements. Decide if `dist/iconography-lite.md` fits live platform limits and how to degrade if constrained.
- **Phase 1 Requirement(s):** `PORT-01`, `OUT-01`, `SAFE-01..07`, `RPT-01..05`.
- **Options Considered:** (a) Truncate files mid-file or silently drop workflows under `dist/iconography-lite.md`; (b) Always split into 2+ files; (c) Ship **Tier 0 Full Lite (`dist/iconography-lite.md`, all 13 files)** as sole default (since it fits Gemini Skills, Gem Knowledge `100 MB`, Claude Projects `30 MB`, and `128k+` chats), backed by explicit Tier 1–4 suffixed profiles (`OD-P2-01`: `~2,350` / `~1,860` / `~1,580` / `~220` lines) tagged with `<!-- iconography-bundle: profile=<tier>; files=<n>; scripts_included=false; omitted=<...> -->` preserving `SAFE-*`/`ENG-*`/`AUTO-*`/`RPT-*` floors.
- **Reasoning:** Splitting into 2+ files hits the 10-file Gem / single-paste ergonomics friction without cause; silent truncation corrupts instructions (`RPT-04`). Tier 0 fits all major primary surfaces while Tiers 1–4 handle `<= 32k` chat / custom-instruction char caps safely and transparently with exact arithmetic alignment to `CORE_LAYER_A_ARCHITECTURE.md` §9.1–9.2.
- **Selection:** Option (c).
- **Trade-offs:** If `OD-P2-01` is ever triggered by a small instruction box, user must pick the explicitly named tier file.
- **Failure Conditions:** Layer A exceeds `2,890` lines during Phase 3 drafting, forcing Tier 1/2 review, or an agent ignores the `<!-- iconography-bundle: ...; omitted=... -->` banner.
- **Verification Method:** Automated line/token counter gate on finalized Phase 3 Layer A + `CORE`-only `RPT-03` tests on Tier 1–4 stripped bundles.
- **Residual Limits:** Actual exact token count remains an estimate (`~24.5k`) until Phase 3 Layer A Markdown files are authored.

### `PORT-DEC-06` — Meta-Consumer Pre-Authorization Preamble & `iconography.report.v1` Wire Profile
- **Problem:** Ensure automated CI/orchestrator callers never stall on Tier 3 interactive prompts while preserving concise plain-English 3-field UX (`RPT-05`) for human users.
- **Phase 1 Requirement(s):** §4.1 Meta-Consumer, `AUTO-01`, `ERR-03`, `RPT-01`, `RPT-05`.
- **Options Considered:** (a) Always emit heavy JSON blobs for all users; (b) Emit human prose only (unparseable by CI); (c) Dual-mode activation via explicit `caller_mode: meta-consumer` / `include_machine_report: true` (or CI/structured signal) emitting `@qa-arch` `iconography.report.v1` JSON + deterministic Tier 3 `BLOCKED_PRECONDITION` (`required_authorizations[]` across the canonical 12-key `pre_authorizations` set), alongside zero-LLM `svg_audit.py --json` CLI gates.
- **Reasoning:** Option (a) violates `RPT-05` human readability; Option (b) violates §4.1 Meta-Consumer determinism.
- **Selection:** Option (c), aligned with `@qa-arch` (`#21`) and `@tooling` (`#22`).
- **Trade-offs:** Requires documenting exact preamble schema in `PLATFORMS.md` and testing Meta-Consumer fail-closed behavior in Benchmark Category 12 (§17.2).
- **Failure Conditions:** Orchestrator sends ambiguous prompt without `caller_mode: meta-consumer` and treats a human Tier 3 question as stalled hang.
- **Verification Method:** Golden Benchmark Category 12 automated tests (Meta-Consumer fail-closed Tier 3 + pre-authorized `allow_partial_commit`/`allow_overwrite` runs).
- **Residual Limits:** Individual LLM host platforms vary in how they wrap tool outputs; fenced `json` block with `"schema": "iconography.report.v1"` minimizes parser fragility.

---

## 8. Portability Acceptance Criteria (Phase 1 §17.1 #4 Compliant)

Every Phase 2/3+ Layer C criterion below states scope, observable invariant, verification method, falsification condition, and capability degradation rule:

| Criterion ID | Scope | Observable Invariant | Verification Method | Falsification Condition | Degradation Rule |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`PORT-AC-01`** | Repository Separation (`TREE-03/04`, `DIST-01/02`) | `iconography/` contains **17 baseline files** (or **18** solely if `OD-P2-04` approves `iconography/LICENSE.txt`), max directory depth **1** (`SKILL.md`, `5` `references/`, `5` `workflows/`, `2` `operations/`, `4` `scripts/`), zero `__pycache__/`, `*.pyc`, `.DS_Store`, `tests/`, `docs/`, `PLATFORMS.md`, `SPECIFICATION.md`, or `dist/` files. | Deterministic directory walk & ZIP entry manifest inspection in CI / build check. | Any extra dev/test/cache file, depth `>= 2` directory, or missing required Layer A/B file inside `iconography/` or `dist/iconography.zip`. | `scripts/` optional at runtime (`PORT-01`); missing `scripts/` in lite bundle degrades `EXEC` checks to `[manual]` + `SECURITY_UNVERIFIED_NO_PARSER`. |
| **`PORT-AC-02`** | `SKILL.md` Frontmatter & Size Budget (`TQ-05`) | `name` == `"iconography"` (`<= 64` chars); `description <= 450` chars with primary mode triggers inside first `250` chars; `SKILL.md` body `<= 250` lines and `< 5,000` tokens; full 13-file Layer A `<= 2,890` lines. | Automated frontmatter validator + line/byte/token counter run post-Layer-A authoring. | `name` invalid/mismatched, `description > 450` chars, triggers buried past char `250`, `SKILL.md > 250` lines, or Layer A `> 2,890` lines without `OD-P2-01` resolution. | If `description` truncates on multi-skill host, first `200–250` chars still trigger skill correctly. |
| **`PORT-AC-03`** | Layer A Tool/Platform Neutrality (`DEP-02/03/06`) | Searching all 13 Layer A files yields **zero** hits for vendor product names (`Claude`, `Codex`, `Antigravity`, `Gemini`, `ChatGPT`) or external renderers (`resvg`, `inkscape`, `Playwright`) and **only one** conditional pointer to `scripts/README.md` inside `SKILL.md`. | Case-insensitive regex audit across `iconography/{SKILL.md,references/*,workflows/*,operations/*}`. | Any vendor product name or renderer binary appears in Layer A, or any `workflows/*`/`operations/*`/`references/*` file names `scripts/*.py`. | Ignored Layer B hook degrades cleanly to manual `CORE` workflows (`PORT-01`). |
| **`PORT-AC-04`** | Reproducible Bundle Integrity (`BUNDLE-01..03`) | Regenerating `dist/iconography-lite.md` across Windows and POSIX produces byte-identical LF-only UTF-8 (no BOM) output containing `SKILL.md` + all 12 `## [[<stem>]]` section headings matching every Layer A internal `[[doc-id]]` reference 1:1 (`python -B` `zipfile` fixed-timestamp builder also yields cross-OS SHA-256 parity on `dist/iconography.zip`). | Fresh rebuild diff + SHA-256 comparison + `[[doc-id]]` cross-reference closure check. | Any non-zero diff vs fresh Layer A generation, CRLF divergence, dangling `[[doc-id]]`, or manual bundle-only prose. | If Tier 1–3 stripped bundle is built (`OD-P2-01`), suffixed filename + `<!-- iconography-bundle: ...; omitted=... -->` banner MUST match omitted sections 1:1 and trigger `RPT-03` disclosure. |
| **`PORT-AC-05`** | Live Platform Honesty (`PLAT-01/02`, `TQ-08`) | Every row in `PLATFORMS.md` states one canonical status (`Tested` / `Documented` / `Reported (Third-Party)` / `Not Tested` / `Unverified` / `Unsupported`), cites canonical URLs verified `2026-12-15`+, and **never** calls a platform "supported" or "compatible" without recorded Phase 3+ execution evidence. | Audit `PLATFORMS.md` against status key, URL validity, and `tests/cases/` platform execution logs. | Any platform called "supported" while `Not Tested`, or any unverified `2026-11-05` path/limit repeated without `2026-12-15`+ source check. | Unknown/untested platforms default to `Unverified` / `Not Tested` and route conservatively via `iconography/` or `dist/iconography-lite.md`. |
| **`PORT-AC-06`** | Non-Interactive Meta-Consumer Determinism (§4.1, §17.2 Cat 12) | Meta-Consumer runs with missing Tier 3 `pre_authorizations` halt immediately with `outcome_state: "BLOCKED_PRECONDITION"`, `0` file mutations, valid `iconography.report.v1` JSON, and populated `required_authorizations[]` (`SUP-03` also delivers completed Phase 1 audit findings). | Golden Benchmark Category 12 automated behavioral tests + `svg_audit.py --json` exit-code suite (`0, 2, 3, 4, 5, 64`). | Interactive prompt stall in `caller_mode: meta-consumer`, unparseable report JSON, or any file overwrite before Tier 3 block. | Under `EXEC=None` / `FS=None` Meta-Consumer pipelines, `CORE` still emits `iconography.report.v1` fenced JSON with `VERIFIED_WITH_CAPABILITY_GAPS` + `SECURITY_UNVERIFIED_NO_PARSER`. |
| **`PORT-AC-07`** | Clean `CORE`-Only Execution (`PORT-01`, §17.2 Cat 1) | Installing only `dist/iconography-lite.md` in an `FS=None, EXEC=None, RENDER=None, VISION=None, PREVIEW=None` session executes Benchmark Category 1 cleanly with zero missing-tool errors and concise 3-field plain-English summary (`VERIFIED_WITH_CAPABILITY_GAPS`). | Benchmark Category 1 capability-stripped evaluation run using `dist/iconography-lite.md` only. | Tool invocation attempts, crash/refusal due to absent `scripts/`, or false `rendered`/`visually-inspected` claims. | N/A — `CORE` is the universal floor. |
