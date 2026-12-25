# ICONOGRAPHY — Platform Classification, Official Doc Check (`2026-12-25`) & D6 Matrix

**Policy:** Zero platforms are promoted to `TESTED_COMPATIBLE` until live installation, recognition, fresh-session invocation, and smoke-test evidence are recorded verbatim.

---

## 1. D6 Status Vocabulary

`TESTED_COMPATIBLE` · `TESTED_PARTIAL` · `TESTED_INCOMPATIBLE` · `DOCUMENTED_NOT_TESTED` · `BLOCKED_ACCESS` · `NOT_IN_SCOPE` · `REQUIRES_OWNER_DECISION`

---

## 2. Official Doc Verification Findings (`2026-12-25`)

| Vendor Docs Checked (`2026-12-25`) | Confirmed / Updated Behaviour | Verification Gate Retained Live |
| :--- | :--- | :--- |
| **Agent Skills (`agentskills.io`)** | `SKILL.md` YAML `name` (`<= 64`), `description` (`<= 1024`), `license`, optional `scripts/` / `references/` / `assets/` + progressive disclosure match ICONOGRAPHY (`74`-line `SKILL.md`, `328`-char `description`). | Confirm custom depth-1 subdirs `workflows/` and `operations/` across hosts that only scan standard subdir names. |
| **Claude.ai & Claude Platform API** | ZIP upload expects one top-level skill folder (`iconography/` — satisfied by `dist/iconography.zip`). Newer Claude.ai UI surfaces expose **Plugins > Add > Upload plugin** alongside **Settings > Capabilities > Customize > Skills**. Platform API `container` runs **offline with zero network access and zero `pip`/`npm` installs**, aligning directly with stdlib-only Layer B (`EXEC-04`). | Confirm live web ZIP uploader accepts `workflows/` + `operations/` subdirs (`RSK-02`) and `/v1/skills` mounts `iconography/scripts/`. |
| **Claude Code (CLI / IDE)** | Discovers `.claude/skills/<name>/SKILL.md` (and `.agents/skills/`), `~/.claude/skills/`, container seed dir `CLAUDE_CODE_PLUGIN_SEED_DIR`; workspace limits up to `100,000` files, `512 MiB` file, `1 GiB` total. | Live `/context` activation check & Python `-B` execution inside sandboxed bash tool. |
| **OpenAI Codex** | Discovers `$CWD/.agents/skills/` (or `.codex/skills/`), `$HOME/.agents/skills/`, `/etc/codex/skills/`; progressive disclosure via frontmatter; supports explicit `$iconography` or implicit task matching. | Live `$iconography` invocation + sandbox file containment check. |
| **Google Antigravity** | Uses `.agents/skills/` (or `~/.agents/skills/` / `~/.gemini/config/skills/` / `skills.json`) with frontmatter-first loading and skill pills UI. | Live discovery + `InteractiveDOM` + `ClosedLoop` capability slot check (`BM-12a`). |
| **Google Gemini Apps** | Standard web prompts cap `10` files (`100 MB` each); Code/folder import (`Add files -> More Uploads -> Import Code -> Upload folder`) caps `5,000` files / `100 MB`. Legacy/Workspace Gems remain capped at `10` Knowledge files -> `1`-file `dist/iconography-lite.md` required. | Confirm exact current Gemini Skills UI upload expectations (`.zip` vs extracted `iconography/` folder & `workflows/`/`operations/` loading). |

---

## 3. Master Platform Matrix (`0` Tested — Product Platforms vs Validation Infrastructure)

| Surface | Type | Target Classification | Distribution Form | Current D6 Status | Live Install & Smoke Guide |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **Claude Code (CLI / IDE)** | Product Platform | **Required target** | `iconography/` folder | **`BLOCKED_ACCESS`** | [`guides/claude-code-cli-ide.md`](./guides/claude-code-cli-ide.md) |
| **OpenAI Codex (CLI / IDE / Desktop)** | Product Platform | **Required target** | `iconography/` folder | **`BLOCKED_ACCESS`** | [`guides/openai-codex.md`](./guides/openai-codex.md) |
| **Claude.ai (Web & Desktop)** | Product Platform | **Required target** | `dist/iconography.zip` | **`BLOCKED_ACCESS`** | [`guides/claude-ai-web-desktop.md`](./guides/claude-ai-web-desktop.md) |
| **Google Antigravity (IDE / App / `agy`)** | Product Platform | **Required target** | `iconography/` folder | **`BLOCKED_ACCESS`** | [`guides/google-antigravity.md`](./guides/google-antigravity.md) |
| **Claude Platform API** | Product Platform | **Optional target** | `dist/iconography.zip` | **`BLOCKED_ACCESS`** | [`guides/claude-platform-api.md`](./guides/claude-platform-api.md) |
| **Google Gemini Apps — Skills** | Product Platform | **Optional target** | Extracted `iconography/` folder *(or `.zip` check)* | **`BLOCKED_ACCESS`** | [`guides/google-gemini-apps-skills-gems.md`](./guides/google-gemini-apps-skills-gems.md) |
| **Google Gemini Apps — Gems** | Product Platform | **Optional target** (`1`-file Lite fallback) | `dist/iconography-lite.md` | **`DOCUMENTED_NOT_TESTED`** / **`BLOCKED_ACCESS`** | [`guides/google-gemini-apps-skills-gems.md`](./guides/google-gemini-apps-skills-gems.md) |
| **ChatGPT Web & Mobile** | Product Platform | **Documented but untested** (`1`-file Lite; folder **`NOT_IN_SCOPE`**) | `dist/iconography-lite.md` | **`DOCUMENTED_NOT_TESTED`** | [`guides/chatgpt-web-mobile.md`](./guides/chatgpt-web-mobile.md) |
| **Claude Mobile App** | Product Platform | **Requires owner decision** *(direct upload unsupported; sync-only)* | Synced / `dist/iconography-lite.md` | **`REQUIRES_OWNER_DECISION`** | Confirm Owner priority before testing |
| **Google Gemini Mobile App** | Product Platform | **Requires owner decision** *(direct upload undocumented; sync-only)* | Synced Skill/Gem | **`REQUIRES_OWNER_DECISION`** | Confirm Owner priority before testing |
| **Headless Meta-Consumer CI / Offline Harness** | **Validation Infrastructure** | **Required validation infrastructure** | `iconography/` + `svg_audit.py` + `iconography.report.v1` | **`BLOCKED_ACCESS`** *(Live LLM loop; Layer B CLI offline verified)* | [`guides/headless-meta-consumer-ci.md`](./guides/headless-meta-consumer-ci.md) |
