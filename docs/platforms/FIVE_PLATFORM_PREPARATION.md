# ICONOGRAPHY — Five-Platform Publication Preparation Guide

This Layer C document records the exact canonical-source architecture, deterministic mirroring rules, manifest configurations, local validation evidence, repository hygiene boundaries, and remaining **Owner Action Blockers** across the five target ecosystems (`2026-12-29`).

> **Preparation Boundary:** Local repository adapters and parity checks are prepared only. No public GitHub repository push, marketplace submission, account creation, or pull request has been executed.

---

## 1. Canonical Source vs. Deterministic Mirror Architecture

| Role | Path | File Count | Editing Policy |
| :--- | :--- | :---: | :--- |
| **Canonical Authoritative Source (`SSOT`)** | `iconography/` | `18` | **Authoritative.** Edit Layer A/B changes only here (subject to frozen/protected file rules). |
| **Shared Generated Skill Mirror** | `skills/iconography/` | `18` | **Generated Only — Never Hand-Edit.** Regenerate via `python3 -B tools/sync_adapters.py --sync`. |
| **Layer C Plugin Manifests** | `.cursor-plugin/plugin.json`, `.claude-plugin/plugin.json`, `.tessl-plugin/plugin.json` | `3` | Thin Layer C JSON wrappers pointing `./skills/` to `skills/iconography/`. |
| **Offline Release Archives (Gitignored)** | `dist/` (`iconography.zip`, `iconography-lite.md`, `CHECKSUMS.sha256`, `BUILD_MANIFEST.json`) | Built on demand | Generated strictly from `iconography/` via `python3 -B tools/build_dist.py`. |

- **Why `skills/iconography/`?** Official specs checked on `2026-12-29` show all five target ecosystems converge on the `skills/<skill-name>/SKILL.md` layout:
  1. `skills.sh` (`vercel-labs/skills`) prioritizes `skills/` as a primary discovery container.
  2. Tessl Registry (`.tessl-plugin/plugin.json`) uses `"skills": "./skills/"`.
  3. Cursor Marketplace (`.cursor-plugin/plugin.json`) uses `"skills": "./skills/"`.
  4. Anthropic Claude Plugin Directory (`.claude-plugin/plugin.json`) uses `"skills": "./skills/"`.
  5. Awesome GitHub Copilot (`github/awesome-copilot`) requires community contributions under `skills/<skill-name>/`.
- **Parity Guarantee:** `python3 -B tools/sync_adapters.py --check` and `tests/test_platform_adapters.py` enforce byte-for-byte SHA-256 parity between every file in `iconography/` and `skills/iconography/`, verify `Load Map` relative links and MIT licenses, and block any missing, extra, symlinked, cached, or drifted files.

---

## 2. Platform-by-Platform Integration Record (`2026-12-29`)

### Platform 1 — `skills.sh` (`https://skills.sh/`, `https://www.skills.sh/docs/`)
- **Verified Discovery & CLI (`skills` v`1.13.1`):**
  - Priority search paths include root `SKILL.md`, `skills/`, `.agents/skills/`, `.claude/skills/`.
  - Public install command for target repository:
    ```bash
    npx skills add unfollowaman/iconography --skill iconography
    ```
- **Local Integration & Test Results:**
  - `npx --yes skills add /app/applet --list` discovered `1` skill (`iconography`) cleanly from `skills/iconography/SKILL.md`.
  - Isolated installation test (`npx --yes skills add /app/applet --skill iconography -a claude-code -y --copy --no-telemetry` in a temporary directory) installed all `18` files (including `SKILL.md`, `LICENSE.txt`, `workflows/`, `operations/`, `references/`, `scripts/`) with zero dependency on `/app/applet` and zero Python requirement for Layer A.
- **Remaining Owner Actions:** Push clean repository to public `https://github.com/unfollowaman/iconography`, then execute `npx skills add unfollowaman/iconography --skill iconography` once to verify GitHub fetch and trigger leaderboard telemetry indexing.

### Platform 2 — Tessl Registry (`https://tessl.io/`, `https://docs.tessl.io/`)
- **Verified Requirements (`2026-12-29`):**
  - Official Tessl documentation deprecates legacy `tile.json` in favor of `.tessl-plugin/plugin.json`.
  - Public plugins set `"private": false`, `"skills": "./skills/"`, `version`, `description`, `license`, `repository`, and `"name": "<workspace>/iconography"`.
- **Local Manifest Added:** `.tessl-plugin/plugin.json` (uses explicit unresolved placeholder `"name": "<TESSL_WORKSPACE>/iconography"` rather than inventing an unverified account handle).
- **Local Validation Status:** `tessl` CLI is not installed in this container (`tessl: None`); `tessl skill lint` and `tessl plugin publish --dry-run` are **NOT RUN**. JSON schema/path/parity checks pass offline via `tools/sync_adapters.py --check`.
- **Remaining Owner Actions (Blocker):**
  1. Register/authenticate a Tessl account (`tessl login`) and confirm your workspace slug (`tessl workspace list`).
  2. Replace `<TESSL_WORKSPACE>` in `.tessl-plugin/plugin.json` with your exact workspace slug.
  3. Install Tessl CLI (`curl -fsSL https://get.tessl.io | sh`) and run:
     ```bash
     tessl skill lint ./skills/iconography
     tessl plugin publish . --workspace <your-workspace> --dry-run
     ```
  4. Confirm Tessl linter accepts custom `workflows/` and `operations/` subdirectories alongside `references/` and `scripts/`, then authorize public publish.

### Platform 3 — Cursor Marketplace (`https://cursor.com/marketplace`, `https://cursor.com/docs`)
- **Verified Requirements (`2026-12-29`):**
  - Marketplace requires a Cursor plugin manifest at `.cursor-plugin/plugin.json` (`name` required in lowercase kebab-case; `logo` optional per `plugin.schema.json`). Skills reside under `./skills/` (`skills/iconography/SKILL.md`).
  - Requires an open-source public Git repository, local testing under `~/.cursor/plugins/local`, and manual Cursor team review via `https://cursor.com/marketplace/publish`.
- **Local Manifest Added:** `.cursor-plugin/plugin.json` (`name: "iconography"`, `license: "MIT"`, `author: {"name": "Aman Modi"}`, `skills: "./skills/"`; `logo` omitted cleanly to avoid inventing unapproved branding).
- **Local Validation Status:** JSON structure, kebab-case `name`, `./skills/` resolution, and `18`-file skill parity verified offline. Local Cursor desktop loading (`~/.cursor/plugins/local`) is **NOT RUN** (Cursor application unavailable in container).
- **Remaining Owner Actions:**
  1. *(Optional)* Create an approved cleanroom logo asset and set `"logo"` in `.cursor-plugin/plugin.json` if desired for Marketplace card art.
  2. Copy/symlink repo into `~/.cursor/plugins/local` in Cursor Desktop and verify skill discovery via **Developer: Reload Window**.
  3. Push public GitHub repo and submit via `https://cursor.com/marketplace/publish`.

### Platform 4 — Anthropic Claude Plugin Directory (`https://claude.ai/directory/manage`, `https://code.claude.com/docs/en/plugins-reference`)
- **Verified Requirements (`2026-12-29`):**
  - Requires `.claude-plugin/plugin.json` outside `skills/`, relative paths starting with `./`, a `README.md` with `>= 40` non-code words, `LICENSE` file, and local validation via `claude plugin validate . --profile directory --strict`.
  - Portal submission at `https://claude.ai/directory/manage` requires a paid Claude plan (`Pro`, `Team`, or `Enterprise`), `supportUrl`, `privacyPolicyUrl`, data-handling declarations, and Anthropic safety review.
- **Local Manifest Added:** `.claude-plugin/plugin.json` (`name: "iconography"`, `license: "MIT"`, `author: {"name": "Aman Modi"}`, `skills: "./skills/"`). Zero fabricated `supportUrl`, `privacyPolicyUrl`, or email fields were invented.
- **Local Validation Status:** `claude` CLI is not installed in this container (`claude: None`); `claude plugin validate . --profile directory --strict` is **NOT RUN**. Manifest JSON, relative `./skills/` paths, `README.md` length (`> 40` words), and MIT `LICENSE` pass local offline checks.
- **Remaining Owner Actions (Blockers):**
  1. Supply approved public **`supportUrl`** and **`privacyPolicyUrl`** (and optional author contact if desired) in `.claude-plugin/plugin.json` or the directory portal.
  2. Run `claude plugin validate . --profile directory --strict` in an environment with Claude Code CLI installed and verify custom `workflows/` and `operations/` subdirs pass strict mode.
  3. Push public GitHub repo, tag release/branch, sign into `https://claude.ai/directory/manage` with a paid Claude plan, declare data-handling details (local-first/offline skill with zero external servers), and submit for review.

### Platform 5 — Awesome GitHub Copilot (`https://github.com/github/awesome-copilot`)
- **Verified Requirements (`2026-12-29`):**
  - Upstream accepts community skills via Pull Request into `skills/<skill-name>/` (`SKILL.md` with `name` lowercase kebab-case `<= 64` chars, `description` `10–1024` chars, optional `license` / `LICENSE.txt`), validated by `.github/workflows/validate-skills.yml` (`npm ci --ignore-scripts && npm run skill:validate`, plus `npm run build` catalog updates if required by `CONTRIBUTING.md`).
- **Local Contribution Package Prepared:** `skills/iconography/` contains the exact `18` self-contained files (`SKILL.md`, `LICENSE.txt`, `workflows/`, `operations/`, `references/`, `scripts/`) with zero dependencies outside `skills/iconography/`.
- **Local Validation Status:** Self-contained path resolution, frontmatter lengths (`name: iconography`, `description` = `328` chars), and MIT `LICENSE.txt` verified locally. Upstream `npm run skill:validate` (in `github/awesome-copilot`) is **NOT RUN** because the upstream repo is not cloned/forked locally.
- **Proposed Upstream PR Checklist & Description (Owner Action):**
  - **PR Title:** `feat(skills): add iconography local-first SVG engineering skill`
  - **Proposed PR Summary:** Adds `skills/iconography/` (MIT-licensed, local-first SVG creation, surgical modification, variation, batch generation, repair, audit, and lossless optimization across `Profile 1–3`, with zero mandatory runtime dependencies and optional Python 3 stdlib audit/preview/staging scripts).
  - **Steps Before Opening PR:**
    1. Fork `https://github.com/github/awesome-copilot` cleanly.
    2. Copy `skills/iconography/` directly into `<fork>/skills/iconography/` (preserving `LICENSE.txt`).
    3. Run `npm ci --ignore-scripts && npm run skill:validate` (and `npm run build` if catalog table updates are needed per `CONTRIBUTING.md`). Note whether upstream `validate-skills.mjs` flags unquoted `description` or `workflows/`/`operations/` subdirectories before submitting.

---

## 3. Repository Hygiene & Packaging Boundary

| Workspace Item | Purpose | Packaging / Git Status | Action Taken |
| :--- | :--- | :--- | :--- |
| `iconography/` | Canonical `18`-file skill package | Tracked (`SSOT`) | Unchanged (`build_dist.py` source) |
| `skills/iconography/` | Shared `18`-file generated mirror | Tracked (generated) | Added via `sync_adapters.py --sync`; parity-tested |
| `.cursor-plugin/`, `.claude-plugin/`, `.tessl-plugin/` | Thin Layer C plugin manifests | Tracked (Layer C) | Added; excluded from `iconography/` & `dist/` |
| `dist/` | Generated ZIP / lite bundles / checksums | Gitignored | Never committed on source branch |
| `node_modules/` | Empty AI Studio Node directory | Gitignored | Kept ignored; excluded from packages |
| `public/assets/aistudio/` | AI Studio session prompt/image attachments | Gitignored | Added to `.gitignore`; never delete user files automatically |
| `package.json`, `tools/preview_server.mjs` | Local AI Studio port-3000 preview server shim | Local runtime only | Retained locally; excluded from `iconography/`, `skills/iconography/`, `dist/`. *(Owner may omit or move before public GitHub push if preview server is not wanted in public repo root.)* |
| `__pycache__/`, `*.pyc`, `.env*`, `*.log` | Runtime caches & secrets | Gitignored & rejected | Rejected by `build_dist.py` and `sync_adapters.py` |
