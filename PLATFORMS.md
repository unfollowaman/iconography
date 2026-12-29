# Platform Adapters, Installation & Distribution Guide (`PLATFORMS.md`)

This file is the **Layer C Single Source of Truth (`PLAT-01`–`PLAT-05`, `DIST-01`–`DIST-02`)** for installing, packaging, automating, and operating **ICONOGRAPHY** across supported target surfaces.

> [!IMPORTANT]
> **Strict Honesty & Live Verification Policy (`PLAT-01`, `PLAT-02`):**
> - Official vendor limits and directory paths below reflect baseline `2026-12-15` doc checks **plus live `2026-12-25` official documentation re-verification** ([`PLATFORM_COMPATIBILITY_MATRIX.md`](./docs/architecture/validation/external-validation/platform-compatibility/PLATFORM_COMPATIBILITY_MATRIX.md)).
> - **All platforms below currently hold status `Not Tested` live** until external validation installs `iconography/` / `dist/` packages on each platform and executes real benchmark cases. **Zero platforms claim `Tested`, `Supported`, or `Verified` runtime compatibility yet.**
> - End-user installation and execution are **100% offline, GitHub-auth-free, `git`-CLI-free, and Node/npm-free (`DIST-02`)**.

---

## 1. Verification Status Key (`PLAT-01`, `PLAT-02`)

| Status Token | Meaning |
| :--- | :--- |
| **`Tested`** | Package installed on target platform and benchmark task executed end-to-end with recorded pass/fail evidence. *(0 platforms hold this status before Phase 3E.)* |
| **`Documented`** | Install path, archive rules, or platform caps observed in official vendor docs (`2026-12-15` / `2026-12-25` re-check); live execution remains `Not Tested`. |
| **`Reported (Third-Party)`** | Observed only in non-vendor ecosystem guides or extrapolated across docs; requires live confirmation. |
| **`Not Tested`** | Target platform has not yet been exercised end-to-end with `iconography/` or `dist/`. |
| **`Unverified`** | Official vendor docs omit the constraint or leave an ambiguity (explicitly listed as a Phase 3E test gate). |
| **`Unsupported`** | Vendor explicitly does not support that installation form (use documented fallback). |

**External Validation Campaign D6 Tokens (`2026-12-25`):** `TESTED_COMPATIBLE` (`0` platforms), `TESTED_PARTIAL`, `TESTED_INCOMPATIBLE`, `DOCUMENTED_NOT_TESTED`, `BLOCKED_ACCESS`, `NOT_IN_SCOPE`, `REQUIRES_OWNER_DECISION`. See [Workstream 5 Platform Compatibility Package](./docs/architecture/validation/external-validation/platform-compatibility/README.md).

---

## 2. Platform Compatibility Matrix (`2026-12-15` + `2026-12-25` Re-Check)

| Platform / Surface | Distribution Form | Install Path / Entry Point | Status (`PLAT-01/02`) | Typical Capability Context *(Informational Only — `PLAT-04`)* | Verified Source URL(s) & Open Phase 3E Test Gates |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Agent Skills Open Standard** | Folder `iconography/` | `<scope>/skills/iconography/SKILL.md` (`1`-level subdirs) | `Documented` / `Not Tested` | Spec baseline | `https://agentskills.io/specification` — Validates `name: iconography` (`<= 64`), `description <= 1024`, `SKILL.md < 500` lines, and custom depth-1 subdirs (`workflows/`, `operations/`). |
| **Claude.ai (Web & Desktop)** | Archive `dist/iconography.zip` | **Settings > Capabilities** (Code execution ON) -> **Customize > Skills > `+` > Create skill > Upload a skill** | `Documented` / `Not Tested` | `FS=ReadWrite` (ephemeral), `EXEC=Isolated`, `RENDER` varies, `VISION` varies | `https://support.claude.com/en/articles/12512180-using-skills-in-claude`, `.../12512198-how-to-create-custom-skills` — `< 200 MB` ZIP (`30 MB` per-file Code Execution limit), single top-level `iconography/` root. **Phase 3E Gate:** Confirm custom `workflows/` & `operations/` dir acceptance in live UI upload (`Unverified`). |
| **Claude Platform API** | Archive `dist/iconography.zip` | `/v1/skills` + Messages API `container.skills` | `Documented` / `Not Tested` | `FS=ReadWrite` (container), `EXEC=Isolated`, `VISION` varies | `https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview` — `<= 30 MB` uncompressed per skill, `<= 20` skills/request. **Phase 3E Gate:** Live API mount + `Meta-Consumer` test. |
| **Claude Mobile App** | Lite Bundle fallback (`dist/iconography-lite.md`) | Synced account skills (created on web/desktop) or pasted lite bundle | `Unverified` / `Not Tested` | `FS=None`, `EXEC=None`, `RENDER=None` | Mobile direct ZIP upload path undocumented (`Unverified`); upload on web/desktop or paste `dist/iconography-lite.md`. |
| **Claude Code (CLI / IDE)** | Folder `iconography/` | Project: `.claude/skills/iconography/` or `.agents/skills/iconography/` · User: `~/.claude/skills/iconography/` | `Documented` / `Not Tested` | `FS=ReadWrite`, `EXEC=WorkspaceWritable`, `RENDER` host-dependent | `https://code.claude.com/docs/en/skills` — `< 500` lines recommended; `2%` / `16,000`-char listing budget (`SLASH_COMMAND_TOOL_CHAR_BUDGET`), `~250`-char snippet ceiling (`description` front-loaded in first 250 chars). **Phase 3E Gate:** `/context` activation & trigger test. |
| **OpenAI Codex (CLI / IDE / ChatGPT Desktop)** | Folder `iconography/` | `$CWD/.agents/skills/iconography/` (walks up to repo root), `$HOME/.agents/skills/iconography/`, `/etc/codex/skills/` | `Documented` / `Not Tested` | `FS=ReadWrite`, `EXEC=Isolated\|WorkspaceWritable` | `https://developers.openai.com/codex/skills`, `https://developers.openai.com/codex`, `https://learn.chatgpt.com/docs/build-skills` — Windows + WSL supported; optional post-install `agents/openai.yaml` (`PLAT-05`). `~2%`/`8,000`-char discovery block (`Reported (Third-Party)`). **Phase 3E Gate:** Live trigger & Python sandbox execution. |
| **ChatGPT Web & Mobile** | Lite Bundle `dist/iconography-lite.md` | Custom/Project instructions or chat paste | `Unsupported` *(folder)* / `Documented` / `Not Tested` *(lite)* | `FS=None`, `EXEC=Isolated` (Code Interpreter if enabled), `RENDER=None` | No local `.agents/skills/` folder mounting; check custom instruction character caps before pasting Tier 0 vs Tier 1–4 variant. |
| **Google Antigravity (IDE, 2.0 App, `agy` CLI)** | Folder `iconography/` | Project: `.agents/skills/iconography/` (`.agent/` compat) · Global: `~/.gemini/config/skills/iconography/` or `~/.agents/skills/iconography/` · Explicit: `skills.json` | `Documented` / `Not Tested` | `FS=ReadWrite`, `EXEC=WorkspaceWritable`, `PREVIEW=InteractiveDOM`, `VISION=ClosedLoop` | `https://antigravity.google/docs/skills` (+ host docs) — Frontmatter `description` loaded upfront; `1`-level scan via `skills.json`. **Phase 3E Gate:** Live discovery + `BM-01`–`BM-12` workflow execution. |
| **Google Gemini Apps — Skills** | Extracted Folder `iconography/` | **Customize > Skills > Upload** (`SKILL.md` directly inside uploaded root folder) | `Documented` / `Not Tested` | `FS=None` or sandboxed script execution (offline `.py` allowed) | `https://support.google.com/gemini/answer/18977944` — `< 100 MB` total, `<= 100` files, `SKILL.md < 10 MB`; rejects `__pycache__/`, `.pyc`, nested archives, and network calls in scripts. **Phase 3E Gate (Provisional):** Verify wrapped `dist/iconography.zip` vs extracted `iconography/` folder upload and `workflows/`/`operations/` acceptance. |
| **Google Gemini Apps — Workspace / Legacy Gems** | Lite Bundle `dist/iconography-lite.md` | Gem **Instructions** + **Knowledge > Add files** (`1` single `.md` file) | `Documented` / `Reported (Third-Party)` / `Not Tested` | `FS=None`, `EXEC=None`, `RENDER=None` | `https://support.google.com/gemini/answer/15235603` — Prompt/Knowledge 10-file limit blocks 13 raw Layer A files; 1-file `dist/iconography-lite.md` fits cleanly (`<< 100 MB`). |
| **Google Gemini Mobile App** | Synced Skill / Gem | Trigger synced Skill (`/` or `@`) or Gem created on web | `Documented` *(use)* / `Unverified` *(upload)* / `Not Tested` | `FS=None`, `EXEC=None`, `RENDER=None` | Create/upload skill or Gem via `gemini.google.com`, then invoke on mobile. |
| **Headless Meta-Consumer (CI / Orchestrations)** | Folder / ZIP / Lite Bundle / Direct `svg_audit.py` | CI workspace mount, API `/v1/skills`, system prompt, or `python3 -B iconography/scripts/svg_audit.py` | `Not Tested` *(integrated CI)* | Ranges from `CORE`-only (`EXEC=None`) to full `EXEC` + `RENDER` | Uses `iconography_meta_invocation` preamble + fenced `iconography.report.v1` JSON + deterministic exit codes `0/2/3/4/5/64`. *(Layer B unit suite passed separately in Phase 3A.)* |

### 2.1 Platform Scope Classification & External D6 Status (`2026-12-25`)

**Product Platforms** vs **Validation Infrastructure** are explicitly separated below:

| Candidate Surface | Category | Target Classification | D6 Status (`2026-12-25`) | Standalone Guide |
| :--- | :--- | :--- | :---: | :--- |
| **Claude Code (CLI / IDE)** | Product Platform | **Required target** | `BLOCKED_ACCESS` | [Guide](./docs/architecture/validation/external-validation/platform-compatibility/guides/claude-code-cli-ide.md) |
| **OpenAI Codex (CLI / IDE / Desktop)** | Product Platform | **Required target** | `BLOCKED_ACCESS` | [Guide](./docs/architecture/validation/external-validation/platform-compatibility/guides/openai-codex.md) |
| **Claude.ai (Web & Desktop)** | Product Platform | **Required target** | `BLOCKED_ACCESS` | [Guide](./docs/architecture/validation/external-validation/platform-compatibility/guides/claude-ai-web-desktop.md) |
| **Google Antigravity (IDE, App, `agy`)** | Product Platform | **Required target** | `BLOCKED_ACCESS` | [Guide](./docs/architecture/validation/external-validation/platform-compatibility/guides/google-antigravity.md) |
| **Claude Platform API** | Product Platform | **Optional target** | `BLOCKED_ACCESS` | [Guide](./docs/architecture/validation/external-validation/platform-compatibility/guides/claude-platform-api.md) |
| **Google Gemini Apps — Skills & Gems** | Product Platform | **Optional target** *(Skills provisional; Gems `1`-file Lite)* | `BLOCKED_ACCESS` | [Guide](./docs/architecture/validation/external-validation/platform-compatibility/guides/google-gemini-apps-skills-gems.md) |
| **ChatGPT Web & Mobile** | Product Platform | **Documented but untested** *(folder `NOT_IN_SCOPE`; `1`-file Lite fallback only)* | `DOCUMENTED_NOT_TESTED` | [Guide](./docs/architecture/validation/external-validation/platform-compatibility/guides/chatgpt-web-mobile.md) |
| **Agent Skills Open Standard** | Format Standard | **Documented but untested** *(cross-host conformance spec)* | `DOCUMENTED_NOT_TESTED` | [`PLATFORMS.md`](#31-form-1-skill-folder-iconography-18-files-at-depth-1) |
| **Claude Mobile App & Gemini Mobile App** | Product Platform | **Requires owner decision** *(sync-only / undocumented mobile upload)* | `REQUIRES_OWNER_DECISION` | *(Defer unless Owner prioritizes mobile)* |
| **Headless Meta-Consumer CI** | **Validation Infrastructure** | **Required validation infrastructure** *(not a consumer UI)* | `BLOCKED_ACCESS` *(CLI offline OK; live LLM E2E blocked)* | [Guide](./docs/architecture/validation/external-validation/platform-compatibility/guides/headless-meta-consumer-ci.md) |

---

## 3. Canonical Installation Routes (GitHub-Free, `git`-Free, Zero Runtime Deps)

End users obtain `iconography/`, `dist/iconography.zip`, or `dist/iconography-lite.md` as static files or archive downloads—no GitHub account, `git` CLI, Node.js, or `pip install` is required (`DIST-02`).

### 3.1 Form 1: Skill Folder (`iconography/`, 18 Files at Depth 1)
Contains strictly:
- `SKILL.md` (`1`)
- `LICENSE.txt` (`1`)
- `references/{visual-analysis,design-language,svg-engineering,typography,quality-assurance}.md` (`5`)
- `workflows/{create-from-reference,modify-existing-svg,create-variations,batch-generation,debug-and-repair}.md` (`5`)
- `operations/{optimize,inspect-and-audit}.md` (`2`)
- `scripts/{README.md,svg_audit.py,svg_preview_sanitize.py,svg_stage.py}` (`4`, optional at runtime)

Copy `iconography/` directly into the target host's skill directory listed in Section 2.
- **Optional host UI metadata (`PLAT-05`):** If configuring Codex UI discovery metadata (`agents/openai.yaml`) or Antigravity `.agents/skills.json`, store host-specific registration outside core `iconography/` or add only post-install so core package integrity remains untouched.

### 3.2 Form 2: Archive (`dist/iconography.zip`)
- Contains one single top-level directory `iconography/` wrapping all 18 files above with zero bytecode caches (`__pycache__/`, `*.pyc`), OS junk (`.DS_Store`, `Thumbs.db`), dev docs, or tests.
- **Claude.ai / Claude Platform API:** Upload `dist/iconography.zip` directly (preserves required single `iconography/` root folder).
- **Gemini Apps Skills:** Extract `dist/iconography.zip` first and upload the extracted `iconography/` folder so `SKILL.md` sits directly in the uploaded root folder (until Phase 3E clarifies whether Gemini's uploader accepts a wrapper folder inside `.zip`).

### 3.3 Form 3: Single-File Lite Bundle (`dist/iconography-lite.md`) & Five-Tier Policy
When the host blocks multi-file folders or caps Knowledge uploads (e.g., Legacy/Workspace Gems `<= 10` files, web chat, or `FS = None` LLM API calls), attach or paste `dist/iconography-lite.md`:
- **Tier 0 Full Lite (`dist/iconography-lite.md`, default):** Concatenates all **13 Layer A** Markdown files in deterministic order (`SKILL.md`, 5 workflows, 2 operations, 5 references) under `## [[<stem>]]` section headers with prepended MIT SPDX notice and `<!-- iconography-bundle: profile=tier-0-full; files=13; scripts_included=false; omitted=none -->`. Excludes `scripts/` cleanly; `CORE` falls back to `[manual]` structural inspection with `VERIFIED_WITH_CAPABILITY_GAPS` and `SECURITY_UNVERIFIED_NO_PARSER` on untrusted SVGs.
- **Non-Silent Degradation Ladder (Tiers 1–4, Explicit Suffixes Only):** Never silently truncate `dist/iconography-lite.md`. If a context-limited host requires fewer tokens/characters, generate only the explicitly ratified variant via `tools/build_dist.py --tier <1|2|3|4>`:

| Tier | Output Filename (`dist/`) | Metadata Banner `profile` / `omitted` | Effect & Required `RPT-03` Disclosure |
| :--- | :--- | :--- | :--- |
| `0` *(Default)* | `iconography-lite.md` | `tier-0-full` / `omitted=none` | Full 13-file Layer A; Layer B `scripts/` absent only. |
| `1` | `iconography-lite-no-opt.md` | `tier-1-no-opt` / `omitted=optimize` | Drops `operations/optimize.md`; explicit `Optimize` requests refuse cleanly. |
| `2` | `iconography-lite-single.md` | `tier-2-single` / `omitted=optimize,batch-generation,create-variations,design-language` | Preserves single-asset `Modes 1, 2, 5` + `Inspect & Audit`; refuses `Modes 3, 4`, `Optimize`, and multi-exemplar `SUP-04`. |
| `3` | `iconography-lite-p1.md` | `tier-3-p1` / `omitted=optimize,batch-generation,create-variations,design-language,typography,inspect-and-audit` | Icon & repair core (`Modes 1, 2, 5` + `visual-analysis`, `svg-engineering`, `quality-assurance`); degrades `Profiles 2-3` `<text>` and `SUP-02`. |
| `4` | `iconography-lite-skill-only.md` | `tier-4-skill-only` / `omitted=all-subdocs` | Emergency `SKILL.md` floor (`<= 250` lines) preserving all security/preservation/honesty invariants. |

### 3.4 Canonical Source, Generated Mirror (`skills/iconography/`) & Plugin Manifests
ICONOGRAPHY maintains **exactly one authoritative canonical source** in `iconography/` (`18` files). To satisfy ecosystems and plugin marketplaces that expect the `skills/<skill-name>/` convention without creating divergent copies:
- **Deterministic Mirror (`skills/iconography/`):** Generated verbatim from `iconography/` via `python3 -B tools/sync_adapters.py --sync` and byte-for-byte parity checked via `python3 -B tools/sync_adapters.py --check`. Never edit files inside `skills/iconography/` manually.
- **Root Layer C Plugin Manifests:**
  - `.cursor-plugin/plugin.json` (**Cursor Marketplace**) — points `./skills/` to `skills/iconography/`.
  - `.claude-plugin/plugin.json` (**Anthropic Claude Plugin Directory**) — points `./skills/` to `skills/iconography/` (owner `supportUrl` / `privacyPolicyUrl` and paid-plan directory validation still required).
  - `.tessl-plugin/plugin.json` (**Tessl Registry**) — points `./skills/` to `skills/iconography/` (`<TESSL_WORKSPACE>` placeholder awaits owner Tessl workspace registration).
- **`skills.sh` CLI Install (Post-GitHub Push):** Once pushed publicly to `https://github.com/unfollowaman/iconography`, users using Node/npx can install directly with:
  ```bash
  npx skills add unfollowaman/iconography --skill iconography
  ```
  *(Verified locally on `skills` CLI `1.13.1` against the workspace tree; GitHub remote fetch awaits owner push.)*
- **Detailed Preparation & Owner Checklists:** See [`docs/platforms/FIVE_PLATFORM_PREPARATION.md`](./docs/platforms/FIVE_PLATFORM_PREPARATION.md).

---

## 4. Optional Python Layer B & Meta-Consumer Automation Contract

### 4.1 Layer B Scripts (`Python >= 3.10.3`, Stdlib-Only, Offline)
- Layer A operates completely **without** Python (`EXEC = None`).
- When Python `>= 3.10.3` is available in `EXEC != None`, run with **`-B`** (`PYTHONDONTWRITEBYTECODE=1`) so `__pycache__/` and `*.pyc` are never written inside `iconography/`:
  - `python3 -B iconography/scripts/svg_audit.py --help`
  - `python3 -B iconography/scripts/svg_preview_sanitize.py --help`
  - `python3 -B iconography/scripts/svg_stage.py --help`
- Detailed CLI flags, subcommands, and JSON output fields are documented inside [`iconography/scripts/README.md`](./iconography/scripts/README.md).
- **Deterministic Layer B CLI Exit Codes:** `0` (`CLEAN` / `COMMITTED`), `2` (`DEFECTS_FOUND` / `HAZARD_DETECTED` / `FAILED_VERIFICATION`), `3` (`BLOCKED_PRECONDITION`), `4` (`COMPLETED_PARTIAL`), `5` (`IO_COMMIT_ABORTED` / `IO_ROLLBACK_FAILED`), `64` (CLI usage error).

### 4.2 Meta-Consumer Non-Interactive Preamble
CI pipelines and automated host orchestrators prepend or supply this canonical 12-key `pre_authorizations` contract so Tier 3 gates fail closed (`BLOCKED_PRECONDITION` + `iconography.report.v1` JSON) rather than stalling on interactive questions:

```yaml
iconography_meta_invocation:
  caller_mode: meta-consumer
  asset_profile: p1 | p2 | p3           # Optional override
  interop_baseline: strict11 | modern   # Optional override
  min_render_size_px: 16                # Optional VIS-03 floor override
  embed_context: standalone | inline-informative | inline-decorative | inline-schematic | unknown
  pre_authorizations:
    allow_overwrite: false
    allow_partial_commit: false
    allow_w3c_doctype_strip: false
    allow_lossy_optimize: false
    strip_hazards: false
    allow_viewbox_expansion: false
    allow_coarse_1b: false
    dominant_style_match: false
    allow_unrendered_high_risk: false
    include_machine_report: true
    canonical_defect_policy: null       # null | "halt_report" | "emit_candidate_preserve_canonical"
    mode_1b_interpretation: null        # null | "Exact" | "Metaphor"
```

---

## 5. Reproducible Packaging & Release Builds (`BUNDLE-01..03`)

All generated bundles write into untracked `dist/` (never committed on source branches and never placed inside `iconography/`). Never hand-edit `dist/iconography-lite.md`; fix upstream Layer A files and regenerate.

### 5.1 Primary Cross-OS Builder (Byte-Identical SHA-256 Across Linux, macOS, Windows)
```bash
python3 -B tools/build_dist.py
```
This script:
1. Validates the strict `18`-file depth-1 allowlist inside `iconography/` (rejecting symlinks, `__pycache__/`, `*.pyc`, `.git/`, OS junk, empty files, and Layer A line ceilings `SKILL.md <= 250`, total `<= 2,890`).
2. Stages artifacts in an isolated temporary directory, then writes:
   - `dist/iconography.zip` (sorted entries, fixed `(1980, 1, 1, 0, 0, 0)` timestamp, normalized permissions `0644`/`0755`).
   - `dist/iconography-lite.md` (strict UTF-8 without BOM, LF `\n`, SPDX MIT header, bundle banner, `13` ordered Layer A sections).
   - `dist/CHECKSUMS.sha256` and `dist/BUILD_MANIFEST.json`.

### 5.2 Fallbacks When Python 3 Is Unavailable *(Non-Identical ZIP Timestamps)*
- **POSIX (`sh` + `zip`):**
  Build `dist/iconography-lite.md` by stripping `\r` across the 13 Layer A files in exact `Load Map` order (`SKILL.md` -> 5 `workflows/` -> 2 `operations/` -> 5 `references/`) with SPDX + bundle banners, and package `dist/iconography.zip` via:
  ```sh
  zip -r -X dist/iconography.zip iconography -x "*/__pycache__/*" "*.pyc" "*.pyo" "*/.DS_Store" "*/Thumbs.db" "*/.git*"
  ```
  *Disclosure:* `zip -r -X` embeds current file modification timestamps in `.zip` entry headers; member payloads match byte-for-byte, but container SHA-256 checksums differ from the fixed-timestamp Python builder.
- **Windows PowerShell `5.1+`:**
  Normalize `\r\n` -> `\n` using UTF-8 without BOM (`[System.Text.UTF8Encoding]::new($false)`) when concatenating `dist/iconography-lite.md`, copy the clean `18` allowlisted files to an isolated staging directory (excluding `__pycache__/`, `*.pyc`, `.DS_Store`, `Thumbs.db`), and run `Compress-Archive`.
  *Disclosure:* `Compress-Archive` embeds OS timestamps inside `.zip` headers, so `.zip` container SHA-256 digests will vary across runs/OSes. Use `python3 -B tools/build_dist.py` whenever cross-OS archive SHA-256 parity is required.

---

## 6. Known Limitations & Provisional Phase 3E Gates

1. **No Live Platform Verification Yet:** Zero platforms are `Tested`. Live host upload validators (especially custom `workflows/` and `operations/` subdirectory acceptance inside Claude.ai and Gemini Apps Skills) remain `Unverified` until Phase 3E.
2. **Container Capability Variance:** Even when Python `3.10.3+` runs, `RENDER = None` or headless fontless containers cannot verify visual layout or font fallback widths; `VERIFIED_WITH_CAPABILITY_GAPS` applies automatically.
3. **Filesystem / Platform Behavior Deferred:** Native Windows NTFS junctions/ACLs, macOS `/var` -> `/private/var` canonicalization, and external SVG rasterizers (`resvg`, `rsvg-convert`, Chromium, etc.) await the separate integrated Phase 3E test campaign.
