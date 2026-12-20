# ICONOGRAPHY — Open-Source Distribution & Licensing Architecture (Phase 2.1 Alignment)

| Field | Value |
| :--- | :--- |
| **Workstream** | Phase 2.1 Agent 3 — Open-Source & Distribution Architect (`@portability`) |
| **Status** | Phase 2.1 Stage C Draft (Pre-Implementation Architecture Specification — NOT Phase 3) |
| **Authoritative Baseline** | [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) (v2.0, `OD-01`–`OD-07` Ratified, SHA-256 `2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`) |
| **Governing Contracts** | [`ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/ARCHITECTURE.md) · [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md) · [`PRODUCT_ARCHITECTURE_ALIGNMENT.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/product-alignment/PRODUCT_ARCHITECTURE_ALIGNMENT.md) (`PROD-01`–`PROD-08`) |
| **Owner Decision Baseline** | [`PHASE_2_OWNER_DECISION_REGISTER.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_OWNER_DECISION_REGISTER.md) (`OD-P2-01` `CONDITIONAL`; `OD-P2-02`, `OD-P2-03`, `OD-P2-04` **`PENDING_OWNER_DECISION`** — **zero pre-selection**) |
| **Phase Boundary Lock** | Zero modifications to `SPECIFICATION.md`, `docs/audit/*`, `E:\New\*`, `Horizon`, or prototype `.py` scripts. Zero `.git`, `iconography/`, `tests/`, `dist/`, `PLATFORMS.md`, or `LICENSE` created. |

---

## 1. Executive Distribution Determination (`PROD-02`, `PROD-03`, `PROD-05`–`08`)

Direct verification across [`ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/ARCHITECTURE.md#L54-L127) and [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L14-L256) confirms that ICONOGRAPHY's Layer C distribution architecture supports **public open-source release via GitHub alongside strictly GitHub-auth-free and Git-binary-free end-user installation** with zero structural redesign:

1. **GitHub Is Developer Infrastructure Only (`PROD-03`, `PROD-06`):** GitHub hosts developer version control (`OD-P2-03`), issue/PR review, CI verification, and static release downloads (`iconography/` folder, `dist/iconography.zip`, `dist/iconography-lite.md`). End users install and execute ICONOGRAPHY completely offline without a GitHub account, GitHub token, `git` CLI binary, or `git init`.
2. **Strict Developer vs. End-User Artifact Boundary (`§4.E`, `PROD-05`, `PROD-07`):** Development governance (`SPECIFICATION.md`, `docs/audit/`, `docs/architecture/`, `tests/`, `.git/`, prototype scripts, build helpers) never enters `iconography/` (`17` files, or `18` if `iconography/LICENSE.txt` is approved under `OD-P2-04`) or `dist/`.
3. **Zero Third-Party Asset Redistribution (`PROD-08`, `OD-P2-02`):** `tests/fixtures/` defaults strictly to **synthetic cleanroom fixtures** (`Option B2` architectural default). External samples (`Horizon`, `E:\New\svgs\`, `#freepik--*`, `Storyset`, `Icons8`, `RealFaviconGenerator`) never ship inside `iconography/`, `dist/`, or public open-source releases without separate provenance and rights clearance.
4. **Strict Non-Pre-Selection of `OD-P2-04` (`§4.F`):** Section 5 analyzes `MIT`, `Apache-2.0`, dual-scope packaging, and proprietary options neutrally without selecting or publishing any license prior to explicit Project Owner sign-off.

---

## 2. GitHub Developer Channel vs. GitHub-Free End-User Distribution (`PROD-03`, `PROD-06`)

| Concern | Developer / Maintainer Role *(GitHub / Repo)* | End-User Consumer Role *(Local / Host Runtime)* | Invariant Enforced |
| :--- | :--- | :--- | :--- |
| **Source Hosting & History** | Optional Git repository (`OD-P2-03`) hosted on GitHub with `main` / release tags (`vX.Y.Z`) and `.gitignore` (`__pycache__/`, `*.pyc`, `.DS_Store`, `Thumbs.db`). | Zero `.git/` directory inside installed `iconography/`; zero `git clone` or `git init` required or instructed in user docs (`PROD-06`). | `PROD-03`, `PROD-06`, `TREE-03` |
| **Release Publishing** | CI builds verified release assets (`dist/iconography.zip`, `dist/iconography-lite.md`, and outside-package `CHECKSUMS.sha256`) and attaches them to public release pages / tarballs. | Downloads ZIP/Markdown directly via browser or package archive (or copies extracted `iconography/` folder) with zero GitHub login, API token, or `gh` CLI. | `PROD-03`, `PROD-07`, `BUNDLE-02` |
| **Skill Installation** | Maintains `PLATFORMS.md` install paths verified against live vendor docs (`2026-12-15`+, all currently `Not Tested` per `PLAT-02`). | **Folder:** copies `iconography/` to `.agents/skills/` or `.claude/skills/` or `~/.gemini/config/skills/` or Gemini Apps Skills upload.<br>**ZIP:** uploads `dist/iconography.zip` (`Claude.ai` / API).<br>**Lite:** pastes/attaches `dist/iconography-lite.md` (Gems / web chat / CI prompt). | `PORT-01`, `PORT-02`, `PLAT-01..05` |
| **Runtime Execution & Updates** | Releases immutable versioned bundles logged in `CHANGELOG.md` (`EXT-01`). | Executes 100% locally/offline (`CORE` zero-dep or Python 3 stdlib `-B` Layer B); zero runtime GitHub polling, auto-update fetches, or telemetry (`PROD-02`, `PROD-04`, `EXEC-04`). | `PROD-02`, `EXEC-04`, `DEP-07` |
| **User Repo Protection** | Developer CI tests `.git/` rejection (`SAFE-07`). | If a user happens to edit SVGs inside their own Git project, `svg_audit.py` and `svg_stage.py` block any `.git` path segment (`PATH_VIOLATION`) and never invoke `git` commands (`PROD-06`). | `SAFE-07`, `PROD-06` |

### 2.1 Zero-Auth Installation Flows by Distribution Form

1. **Form 1 — Extracted Skill Folder (`iconography/`):** User copies the extracted `iconography/` folder directly into host-local skill discovery paths (`.claude/skills/`, `.agents/skills/`, `~/.claude/skills/`, `~/.agents/skills/`, `~/.gemini/config/skills/`, or Gemini Apps Skills folder upload). Requires zero GitHub credentials, zero `git`, and zero `pip install`.
2. **Form 2 — Offline Archive (`dist/iconography.zip`):** User downloads the static `.zip` archive directly and uploads it to `Claude.ai` (`< 200 MB`), `Claude Platform API` (`<= 30 MB`), or extracts `iconography/` locally (`Gemini Apps Skills` `< 100 MB`, `<= 100` files, `SKILL.md` in uploaded root folder).
3. **Form 3 — Single-File Pure-Markdown Lite Bundle (`dist/iconography-lite.md`):** User attaches or pastes one standalone Markdown file into Workspace/legacy Gemini Gems (`<= 10` Knowledge files), ChatGPT Web/Mobile custom instructions, or toolless LLM CI pipelines (`FS = None`, `EXEC = None`).

---

## 3. Strict Developer vs. End-User Artifact Boundary (`§4.E`, `PROD-05`, `PROD-07`)

Every file planned across the repository is partitioned cleanly so development, audit, test, and third-party boundary artifacts never leak into public runtime packages (`TREE-01..05`, `DIST-01`):

| Artifact / Directory | Environment Class | Ships in `iconography/` Folder & `dist/iconography.zip`? | Ships in `dist/iconography-lite.md`? | Ships in Public GitHub Source Repo? | Hygiene & Exclusion Rule |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `iconography/SKILL.md` (`1`) | End-User (Layer A) | **Yes** | **Yes** (root) | **Yes** | `<= 250` lines; `description <= 450` chars; `name: iconography`; optional `license:` pending `OD-P2-04`. |
| `iconography/references/*.md` (`5`) | End-User (Layer A) | **Yes** | **Yes** (`## [[<stem>]]`) | **Yes** | Strictly `CORE`-only, zero vendor/tool names, zero Horizon/dev leaks (`§4.G`). |
| `iconography/workflows/*.md` (`5`) | End-User (Layer A) | **Yes** | **Yes** (`## [[<stem>]]`) | **Yes** | Strictly 5 primary modes (`OD-01`), depth 1 (`TREE-04`). |
| `iconography/operations/*.md` (`2`) | End-User (Layer A) | **Yes** | **Yes** (`## [[<stem>]]`) | **Yes** | `optimize.md` & `inspect-and-audit.md` (`OD-S0-02`). |
| `iconography/scripts/*` (`4`: `README.md` + 3 `.py`) | End-User Optional (Layer B) | **Yes** | **No** (excluded) | **Yes** | Python 3 stdlib only, zero network, `dont_write_bytecode = True`, zero `__pycache__/`. |
| `iconography/LICENSE.txt` *(Conditional `OD-P2-04`)* | End-User Legal Notice | **Conditional (`OD-P2-04`)** | **No** *(uses optional header notice)* | **Conditional (`OD-P2-04`)** | Pending Owner choice (`Option C1` adds 18th file at depth 1; `Option C2`/`C4` keep `17` files). |
| `SPECIFICATION.md`, `ARCHITECTURE.md`, `PLATFORMS.md`, `README.md`, `CHANGELOG.md` | Developer & Release Docs | **No** (`TREE-03`) | **No** | **Yes** | Kept at repo root outside `iconography/` (`DIST-01`). |
| Root `LICENSE` *(Pending `OD-P2-04`)* | Developer Repo License | **No** (`TREE-03`) | **No** | **Conditional (`OD-P2-04`)** | Governs source repo once Owner selects SPDX terms (`OD-P2-04`). |
| `docs/audit/*`, `docs/architecture/*` | Developer Engineering Records | **No** (`TREE-03`) | **No** | **Yes** *(or dev-docs policy)* | Phase 0/2/2.1 design, review & integration records; never shipped inside user skill packages. |
| `tests/{fixtures,cases}/` | Developer QA Suite | **No** (`TREE-03`, `AC-14`) | **No** | **Yes** *(Synthetic Cleanroom Default `OD-P2-02`)* | Synthetic cleanroom fixtures default (`PROD-08`). External `Horizon` / `#freepik--*` / `Storyset` / `Icons8` / `RealFaviconGenerator` excluded unless separately cleared (`OD-P2-02` + `OD-P2-04`). |
| `dist/` build outputs & `CHECKSUMS.sha256` | Release Build Artifacts | **No** (`TREE-03`) | **No** | Release assets *(git-ignored in branch per `OD-P2-03` A1)* | Built deterministically from `iconography/` via `BUNDLE-01..03`. |
| `.git/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `Thumbs.db`, `scratch/` | Local Tooling / Cache | **Strictly Excluded** | **Strictly Excluded** | **Strictly Excluded** (`.gitignore`) | Mandatory Gemini Apps Skills & reproducible ZIP exclusion gate (`PORT-AC-01`). |

---

## 4. Versioning, `CHANGELOG.md`, Reproducibility & Provenance (`EXT-01`, `BUNDLE-01..03`)

1. **Semantic Versioning (`SemVer 2.0.0`) Alignment:**
   - Release artifacts track a single synchronized `MAJOR.MINOR.PATCH` version across `CHANGELOG.md`, GitHub release tags (`vX.Y.Z`, developer-only `OD-P2-03`), optional `SKILL.md` `metadata.version`, and optional `dist/iconography-lite.md` bundle metadata.
   - `MAJOR` increments on breaking Layer A workflow/schema/Meta-Consumer changes (`iconography.report.v1` -> `v2`); `MINOR` increments on backward-compatible platform routes, checks, or non-breaking capabilities; `PATCH` increments on bug fixes, prose clarifications, or documentation corrections.
2. **`CHANGELOG.md` Provenance Contract (`EXT-01`, `CF-24`):**
   - Located strictly at repository root (never inside `iconography/`).
   - Records: (a) Phase 1 v1.x -> v2.0 requirement ID migrations and the retired-identifier table per `WORKSTREAM_LEDGER.md`, (b) canonical `SPECIFICATION(1).md` -> `SPECIFICATION.md` provenance equivalence (`CF-24`), (c) Stage 0 `OD-S0-01..03` splits (`operations/`, 3-script Layer B), and (d) exact release manifest (`17` or `18` package files, `dist/` SHA-256 digests).
3. **Deterministic Build Reproducibility (`BUNDLE-01..03`, `ARCH-REV-04`):**
   - **Lite Bundle (`dist/iconography-lite.md`):** Strict UTF-8 (no BOM), LF (`\n`) line endings, fixed 13-file concatenation order (`SKILL.md` + `5` `workflows/` + `2` `operations/` + `5` `references/`) under `<!-- [[doc-id:<stem>]] -->` / `## [[<stem>]]` dividers, plus `<!-- iconography-bundle: profile=tier-0-full; files=13; scripts_included=false; omitted=none -->` banner (`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md` §5.2).
   - **Clean Archive (`dist/iconography.zip`):** Built via `python -B` stdlib `zipfile` normalizing `ZipInfo.date_time = (1980, 1, 1, 0, 0, 0)` and sorted member paths (`0644`/`0755`), guaranteeing **byte-identical SHA-256 checksums across Windows, macOS, and Linux** (`PORT-DEC-04`). Native `zip -r -X` and PowerShell `Compress-Archive` remain documented strictly as non-SHA-256-identical fallbacks when Python is absent.
   - **Verification Checksums (`CHECKSUMS.sha256`):** Release automation publishes SHA-256 digests for `dist/iconography.zip` and `dist/iconography-lite.md` outside `iconography/` so air-gapped or non-GitHub consumers can verify downloaded files locally.
4. **Zero-Runtime-Provenance Guarantee:** Neither `dist/iconography.zip` nor `dist/iconography-lite.md` embeds machine-local paths (`E:\...`, `C:\Users\...`), build timestamps, author hostnames, or internal swarm/audit chatter (`§4.G`).

---

## 5. Open-Source Licensing & Third-Party IP Analysis (`§4.F`, `OD-P2-04` — Zero Pre-Selection)

> [!IMPORTANT]
> **Strict `OD-P2-04` Non-Pre-Selection Rule:** Licensing remains **`PENDING_OWNER_DECISION`** per [`PHASE_2_OWNER_DECISION_REGISTER.md` §5](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_OWNER_DECISION_REGISTER.md#L129-L156). Nothing in this section selects, recommends as final, or publishes any license. It provides an objective legal-technical comparison so the Project Owner can decide cleanly prior to Phase 3 release packaging.

### 5.1 Licensing Candidate Comparison (`MIT` vs. `Apache-2.0` vs. Dual-Scope vs. Proprietary)

| Evaluation Dimension | Candidate A: **`MIT`** *(Permissive)* | Candidate B: **`Apache-2.0`** *(Permissive + Patent Grant)* | Candidate C: **Dual-Scope (`MIT`/`Apache-2.0` Skill + Restricted/Excluded Dev Fixtures)** | Candidate D: **Proprietary / Private (`All Rights Reserved`)** |
| :--- | :--- | :--- | :--- | :--- |
| **Rights Granted** | Unrestricted use, copy, modify, merge, publish, distribute, sublicense, sell. | Same permissive rights **plus explicit patent license** (`§3`) with patent-retaliation termination. | Public SPDX grant (`MIT` or `Apache-2.0`) covers `iconography/` + root docs; `tests/fixtures/` either synthetic or excluded/separate notice. | Zero public redistribution or derivative rights unless explicitly granted by Owner. |
| **Distribution Obligations** | Retain copyright notice and permission notice in all copies or substantial portions. | Retain copyright notice, license text, `NOTICE` attribution file (if any), and mark modified files (`§4(b)`). | Clean separation prevents external fixture licenses from tainting `iconography/` package reuse. | Enforces private/internal access controls; incompatible with public OSS registry catalogs. |
| **Agent Skills Ecosystem Fit (`agentskills.io`)** | Universally recognized short SPDX tag (`license: MIT`). | Universally recognized (`license: Apache-2.0`); slightly longer full license text (`~11 KB`, still negligible vs `< 100 MB` limit). | `iconography/` carries clean single SPDX (`license: MIT` or `Apache-2.0`). | `license: Proprietary` allowed by `agentskills.io`, restricts community sharing/forking. |
| **Lite-Bundle (`dist/iconography-lite.md`) Traceability** | 2-line header (`<!-- SPDX-License-Identifier: MIT -->` + copyright line). | 2-line header (`<!-- SPDX-License-Identifier: Apache-2.0 -->` + copyright + pointer to `LICENSE`). | Same clean SPDX header inside `dist/iconography-lite.md` (no third-party notices needed). | Optional `<!-- Copyright (c) <Year> <Owner>. All rights reserved. -->` header. |
| **Impact on `OD-P2-02` (`tests/fixtures/`)** | **Requires 100% IP-clean repo** (`Option B2` pure synthetic cleanroom default, or cleared first-party assets). | Same — **requires 100% IP-clean repo** (`Option B2` synthetic cleanroom default). | Allows `iconography/` to be OSS even if un-cleared reference SVGs remain local/excluded via `.gitignore` (still barred from public GitHub). | Permits private internal testing with owner's existing assets (still honoring third-party Freepik/Storyset/Icons8 boundaries). |
| **Key Trade-Off** | Simplest notice (`~1 KB`), zero `NOTICE` file ceremony; no explicit patent grant/retaliation clause. | Strongest corporate/patent clarity (`§3`) and `NOTICE` hygiene; requires marking modified files (`§4(b)`). | Slightly more complex contributor licensing prose in root `README.md` / `LICENSE` if private fixtures exist locally. | Prevents open-source adoption and community contributions. |

### 5.2 Third-Party Dependency, Font & External Asset IP Inventory

| Asset / Dependency Category | Observed Count / Provenance (`PHASE_2_OWNER_DECISION_REGISTER.md` §4–§5) | Distribution Impact & Required Exclusion |
| :--- | :--- | :--- |
| **Runtime Software Dependencies** | **`0` external packages** (`Layer A` = Markdown; `Layer B` = Python 3 stdlib only, `EXEC-04`). | Zero third-party Python/Node/npm license bundling or `THIRD_PARTY_NOTICES` overhead for code. |
| **Bundled Fonts** | **`0` font files** (`references/typography.md` specifies OS generic fallback stacks only). | Zero SIL/OFL/proprietary font redistribution issues. |
| **Recovered `E:\New\*.md` Specs** | Author's pre-v2.0 project artifacts (`2026-12-14` mtime, never shipped inside `iconography/`). | Retained read-only outside distribution; Phase 2/3 specs are authored cleanroom against `SPECIFICATION.md` v2.0. |
| **`Horizon` & `E:\New\svgs\` Candidates** | `Horizon/package.json` (`"private": true, "license": null`); `14/19` Group C SVGs contain `#freepik--*` IDs; `Horizon/src/pages/attribution/Attribution.tsx` (`L55–L145`) credits **Storyset** and **Icons8**; `Horizon/src/services/syllabusService.ts` (`L159–L217`) pairs `*-svg.svg` paths with **Storyset** attribution; `Horizon/dist/assets/favicon/favicon.svg` embeds `RealFaviconGenerator` RDF metadata; `E:\New\svgs\{english,hindi}-svg.svg` carry `Horizon` comments. | **MUST NOT** be bundled into `iconography/`, `dist/`, or any public OSS repo under `MIT`/`Apache-2.0` (`PROD-01`, `PROD-08`). Phase 2.1 enforces **synthetic cleanroom fixtures (`Option B2`) as default** (`OD-P2-02`) so public distribution stays 100% free of third-party vector IP claims. |

### 5.3 Package Topology & File-Count Impact of License Artifacts (`OD-P2-04`)

1. **Root `LICENSE` (Developer Repo Root):** Governs all repository source files (`SPECIFICATION.md`, `docs/`, `tests/`, `iconography/`). Never copied automatically into `iconography/` (`TREE-03`).
2. **Conditional `iconography/LICENSE.txt` (`17 -> 18` Files):**
   - If Owner selects `Option C1` (including `LICENSE.txt` inside the distributable `iconography/` folder so standalone ZIP/folder recipients receive full license terms alongside `SKILL.md`), `iconography/` cleanly contains **`18` files** at depth `1` (`TREE-04` preserved; still `82` files below Gemini Apps Skills' `100`-file limit; Layer B remains `4` files; Layer A remains `13` Markdown files so `dist/iconography-lite.md` line count does **not** increase).
   - If Owner selects `Option C2` or `C4` (no `iconography/LICENSE.txt`), `iconography/` stays at **`17` files**.
   - Accordingly, [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L166) and `PORT-AC-01` track `17` canonical files (`18` when `iconography/LICENSE.txt` is enabled by `OD-P2-04`).
3. **`SKILL.md` Frontmatter `license:` Field:** `agentskills.io/specification` defines `license` as an optional YAML frontmatter field (free text / SPDX identifier). Populated strictly in Phase 3 **after** Owner resolves `OD-P2-04`.
4. **`dist/iconography-lite.md` Single-File Header:** Single-file pure-Markdown distributions do not carry companion `LICENSE.txt`; prepending a 1–2 line comment (`<!-- SPDX-License-Identifier: <OWNER_CHOICE> -->`) preserves license traceability without inflating `SKILL.md` or breaking `[[doc-id]]` concatenation (`BUNDLE-01..03`).

---

## 6. Phase 2.1 Mandatory Gate Records (`§8` Required 7-Field Format)

> **Reporting Boundary (`PLAT-02`):** Phase 3 authoring, `dist/` builds, and live platform uploads have **NOT started**. Gates below record Phase 2.1 **Architecture & Specification Verification** alongside explicit Phase 3 runtime checks — keeping `0` platforms marked `Tested`.

### 6.1 Gate 2 — Local-First & Zero-Backend Distribution (`PROD-02`)

- **Applicable scope:** All 3 distribution forms (`iconography/`, `dist/iconography.zip`, `dist/iconography-lite.md`), `SKILL.md` frontmatter/discovery hook, and Layer B offline scripts (`EXEC-04`).
- **Observable invariant:** All distributed skill packages and install paths execute completely locally without ICONOGRAPHY accounts, remote API endpoints, cloud storage, telemetry pings, `pip` package installs, or network calls.
- **Verification method:** Static dependency/network audit across `ARCHITECTURE.md` and `PORTABILITY_DISTRIBUTION_ARCHITECTURE.md`, plus Phase 3 AST/import scan of `iconography/scripts/*.py` and offline sandbox execution (`BM-01`, `BM-12`).
- **Evidence location:** [`ARCHITECTURE.md:L65-L70`](file:///E:/Antigravity/Projects/Iconography/ARCHITECTURE.md#L65-L70); [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md:L178`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L178), [`:L242`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L242); [`EXECUTION_TOOLING_ARCHITECTURE.md:L19`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md#L19).
- **Result:** **DESIGN_VERIFIED_RUNTIME_PENDING_PHASE_3** — All 3 package forms contain zero remote endpoints, zero auth requirements, and zero external dependencies (`PORT-01`, `EXEC-04`); live offline packaging execution is `NOT_RUN (Phase 3)`.
- **Falsification condition:** Any distribution artifact invokes `pip install`, phones a remote backend/telemetry URL, requires an ICONOGRAPHY account/API key, or fails offline execution in `CORE`-only or local `EXEC` environments.
- **Capability degradation rule:** When `EXEC = None` / `FS = None` / `RENDER = None` (or `dist/iconography-lite.md` is used in web chat), Layer A runs offline on `CORE = AlwaysPresent` with `VERIFIED_WITH_CAPABILITY_GAPS` and `SECURITY_UNVERIFIED_NO_PARSER` disclosures (`RPT-01`, `RPT-03`).

### 6.2 Gate 3 — GitHub-Auth-Free & Git-Free Installation (`PROD-03`, `PROD-06`)

- **Applicable scope:** End-user install documentation (`PLATFORMS.md` plan, `PORTABILITY_DISTRIBUTION_ARCHITECTURE.md` §2–§4), ZIP/folder/lite-bundle artifacts, and `.git/` containment under `SAFE-07`.
- **Observable invariant:** Zero end-user installation routes or runtime workflows require GitHub authentication, `github.com` runtime connectivity, `git` CLI binaries, or `git init`; Git/GitHub remains exclusively developer-facing (`OD-P2-03`).
- **Verification method:** Audit of `PORTABILITY_DISTRIBUTION_ARCHITECTURE.md` §2.2–§4.3 and `PHASE_3_ENTRY_READINESS_CHECKLIST.md` Gate 5, plus Phase 3 clean-environment install tests with no `git` binary or GitHub credentials present.
- **Evidence location:** [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md:L166-L199`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L166); §2 above; [`PRODUCT_ARCHITECTURE_ALIGNMENT.md:L82-L86`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/product-alignment/PRODUCT_ARCHITECTURE_ALIGNMENT.md#L82-L86).
- **Result:** **DESIGN_VERIFIED_INSTALL_TESTS_PENDING_PHASE_3** — Every documented platform route consumes local directories, standalone ZIP archives, or single-file Markdown without Git/GitHub auth. Clean-VM Phase 3 install tests: `NOT_RUN (Phase 3)`.
- **Falsification condition:** Any end-user doc instructs `git clone`/`git init` as a prerequisite, requires GitHub login to load skills, or relies on `.git/` to perform rollback.
- **Capability degradation rule:** Hosts without filesystem/ZIP support (`FS = None`, `EXEC = None`) consume single-file `dist/iconography-lite.md` via direct text/knowledge attachment with zero Git or archive tools required.

### 6.3 Gate 6 — Cross-Platform Packaging Readiness & `PLAT-02` Honesty (`TQ-05`, `TQ-08`)

- **Applicable scope:** Target platforms in `PORTABILITY_DISTRIBUTION_ARCHITECTURE.md` §2–§3 (`agentskills.io`, Claude.ai/API/Code, Codex, Antigravity, Gemini Apps Skills & Legacy Gems, Meta-Consumer CI) and `TQ-05` 5-tier lite-bundle ladder.
- **Observable invariant:** `iconography/` depth-1 layout (`<= 18` files with optional `LICENSE.txt`), `SKILL.md` budget (`<= 250` lines, `description <= 450` chars front-loaded in first `200–250`), and `dist/iconography-lite.md` (`~2,460` lines <= `2,890` cap) satisfy verified `2026-12-15` vendor constraints; **zero** platforms claim `Tested` status prior to Phase 3 execution (`PLAT-02`).
- **Verification method:** Cross-check `PORTABILITY_DISTRIBUTION_ARCHITECTURE.md` §2.2/§3/§6 (`2026-12-15` live URLs) and `CORE_LAYER_A_ARCHITECTURE.md` §9 line budgets, followed by Phase 3 live platform upload & Golden Benchmark runs (`PHASE_3_ENTRY_READINESS_CHECKLIST.md` Gate 5.2).
- **Evidence location:** [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md:L118`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L118), [`:L141`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L141), [`:L257`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L257); [`ARCHITECTURE_MATRICES.md:L228-L245`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/ARCHITECTURE_MATRICES.md#L228-L245); [`PHASE_3_ENTRY_READINESS_CHECKLIST.md:L79-L88`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_3_ENTRY_READINESS_CHECKLIST.md#L79-L88).
- **Result:** **DESIGN_VERIFIED_ALL_PLATFORMS_NOT_TESTED** — Live vendor constraints (`agentskills.io`, Gemini Apps Skills `<100 MB` / `<=100` files, Claude `<200 MB` UI / `30 MB` API, Claude Code `2%`/`16k` listing budget) are reconciled cleanly; live platform testing: `0/12 Tested` (`Not Tested`, pending Phase 3).
- **Falsification condition:** Any Phase 2/2.1 document claims a platform is "supported" or "tested" without Phase 3 benchmark artifacts, or `workflows/`/`operations/` ZIP validation fails in Phase 3 without activating `PORT-DEC-01` Layer C contingency.
- **Capability degradation rule:** Tight chat contexts (`<= 32k` tokens / instruction caps) step down explicitly through Tiers 1–4 (`~2,350` -> `~1,860` -> `~1,580` -> `~220` lines) via `<!-- iconography-bundle: ...; omitted=... -->` banners forcing `RPT-03` disclosure while keeping `SAFE-*`/`ENG-*`/`AUTO-*`/`RPT-*` floors intact.

### 6.4 Gate 9 — Open-Source Release Boundary, Reproducibility & `OD-P2-04` Non-Pre-Selection (`PROD-07`, `PROD-08`)

- **Applicable scope:** Public release packaging (`iconography/`, `dist/iconography.zip`, `dist/iconography-lite.md`, `CHANGELOG.md`, `CHECKSUMS.sha256`), build recipes (`BUNDLE-01..03`), `tests/fixtures/` defaults (`OD-P2-02`), and `OD-P2-04` licensing options.
- **Observable invariant:** Release packages contain strictly clean runtime files (zero `tests/`, `docs/`, `.git/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `Horizon`, `#freepik--*`, `Storyset`, `Icons8`, `RealFaviconGenerator`), `python -B` `zipfile` fixed-timestamp `(1980, 1, 1, 0, 0, 0)` + LF-only bundle builds yield cross-OS SHA-256 identity, `OD-P2-02` defaults to synthetic cleanroom fixtures, and `OD-P2-04` remains strictly `PENDING_OWNER_DECISION`.
- **Verification method:** Structural audit against [`PHASE_2_OWNER_DECISION_REGISTER.md` §4–§5](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_OWNER_DECISION_REGISTER.md#L79-L156), `PORT-AC-01` & `PORT-AC-04`, plus Phase 3 cross-OS SHA-256 rebuild checks and ZIP allowlist inspection.
- **Evidence location:** §3, §4, and §5 of this document; [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md:L166`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L166), [`:L208`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L208), [`:L242`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L242), [`:L363`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L363); [`PHASE_2_OWNER_DECISION_REGISTER.md:L33-L35`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_OWNER_DECISION_REGISTER.md#L33-L35), [`:L79-L156`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_OWNER_DECISION_REGISTER.md#L79-L156).
- **Result:** **DESIGN_VERIFIED_PENDING_OWNER_OD_P2_02_03_04** — Packaging separation, reproducibility rules, third-party IP exclusions, and neutral license comparison are verified cleanly without pre-deciding `OD-P2-02`, `OD-P2-03`, or `OD-P2-04`.
- **Falsification condition:** Any pre-selected SPDX license is written before `OD-P2-04` sign-off, any third-party `#freepik--*` / `Storyset` / `Icons8` / `RealFaviconGenerator` / `Horizon` asset is shipped in public packages or default fixtures, or `dist/` builds diverge across Windows and POSIX.
- **Capability degradation rule:** On build hosts lacking Python 3 (`zipfile` unavailable), release builds fall back to LF-normalized shell scripts + `zip -r -X` (or `Compress-Archive` on Windows) with explicit disclosure that `.zip` container header timestamps differ across runs while uncompressed contents remain identical (`ARCH-REV-04`).
