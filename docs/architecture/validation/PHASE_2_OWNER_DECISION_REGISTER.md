# ICONOGRAPHY — Phase 2 Canonical Owner Decision Register

| Field | Value |
| :--- | :--- |
| **Deliverable** | Canonical Owner Decision Register & Phase 3 Sign-Off Package (Draft Prepared by `@qa-arch`) |
| **Reconciliation Authority** | [`PHASE_2_FINAL_RECONCILIATION_REPORT.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_FINAL_RECONCILIATION_REPORT.md) §2 (resolves `OD-P2-01` / `OD-P2-03` collision from [`PHASE_2_COMPLETION_REPORT.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_COMPLETION_REPORT.md#L108-L111)) |
| **Policy Constraint** | **DO NOT PRE-DECIDE:** All `PENDING_OWNER_DECISION` packages (`OD-P2-03`, `OD-P2-02`, `OD-P2-04`) present verified facts, options, trade-offs, and consequences strictly for Project Owner selection. |

---

## 1. Master Decision Inventory (Ratified vs. Conditional vs. Pending)

### 1.1 Ratified & Settled Decisions *(Frozen — Do NOT Reopen)*

| Decision ID | Phase / Source | Topic | Binding Settlement |
| :--- | :--- | :--- | :--- |
| **`OD-01`** | Phase 1 ([`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md#L916)) | 5 Modes vs `SUP-01..04` | Strictly 5 primary modes (`Mode 1–5`); zero Mode 6; `Optimize` (`SUP-01`), `Inspect & Audit` (`SUP-02`), Compound (`SUP-03`), Brownfield (`SUP-04`) separated cleanly. |
| **`OD-02`** | Phase 1 (`SPECIFICATION.md:L917`) | V1 Scope & 3 Profiles | Standalone static SVGs across `Profile 1–3`; painterly art, charts, animation authoring, font compilation excluded (§16). |
| **`OD-03`** | Phase 1 (`SPECIFICATION.md:L918`) | Unrendered `AUTO-03` Gate | Proportional Tier 3 pause when `HasVisualLoop = false` on high-risk tasks (`Profile 3`, complex `1B`, `<filter>`/`<mask>`/`<text>`). |
| **`OD-04`** | Phase 1 (`SPECIFICATION.md:L919`) | Dual Interop Baselines | `Profile 1` = mandatory `Strict SVG 1.1` (`xlink:href`); `Profiles 2–3` = default `Modern Static` (`href`, etc.) + opt-in `Strict 1.1`. |
| **`OD-05`** | Phase 1 (`SPECIFICATION.md:L920`) | Batch Commit & Atomicity | `Halt-Before-First-Overwrite` preflight + default `atomic-all` + honest `per-file-os-replace-only` / host-FS limits. |
| **`OD-06`** | Phase 1 (`SPECIFICATION.md:L921`) | No Direct TSX/Vue/HTML Edit | Direct V1 edits target standalone SVGs only (`TYPE_MISMATCH` on `.tsx`/`.vue`/`.html`). |
| **`OD-07`** | Phase 1 (`SPECIFICATION.md:L922`) | Workspace Relative Sprites | Validated workspace-contained `<use href="sprites.svg#id">` preserved after `SAFE-07` + transitive `SAFE-01..05` checks. |
| **`OD-S0-01`** | Stage 0 ([`PHASE_2_CONFLICT_AND_DECISION_REGISTER.md`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_CONFLICT_AND_DECISION_REGISTER.md#L104)) | Canonical Spec & Stage 0 Path | `SPECIFICATION.md` (v2.0) canonical; Stage 0 audit docs in `docs/audit/`; `E:\New\` untouched. |
| **`OD-S0-02`** | Stage 0 (`REGISTER.md:L105`) | Layer A 13-File Topology | Strictly 5 `workflows/`, dedicated `operations/{optimize,inspect-and-audit}.md`, `SUP-04` across Modes 1–4, `typography.md` scoped to `Profiles 2–3` text (`<= 1` depth). |
| **`OD-S0-03`** | Stage 0 (`REGISTER.md:L106`) | Layer B 3-Script Split | Optional stdlib-only `svg_audit.py` (0 writes), `svg_preview_sanitize.py` (isolated OS temp), `svg_stage.py` (`WorkspaceWritable` staging/commit). |

### 1.2 Conditional & Pending Phase 2/3 Owner Decisions

| Canonical ID | Superseded Collision Label | Topic | Status | Gate Impact |
| :--- | :--- | :--- | :---: | :--- |
| **`OD-P2-01`** | *(Preserved Stage 0 ID)* | **Lite-Bundle Truncation / Packaging Fallback Strategy** (`TQ-05`) | **`CONDITIONAL`** | Mitigated at architecture stage (`~2,460` projected lines <= `2,890` cap + 5-tier non-silent ladder). Triggers owner intervention ONLY if Phase 3 Layer A prose exceeds `2,890` lines or a host imposes smaller instruction caps. |
| **`OD-P2-02`** | *(Consistent across Stage 0–2.1)* | **Brownfield Benchmark Fixture Sourcing (`PROD-08`: Synthetic Default)** | **`PENDING_OWNER_DECISION`** | Blocks Phase 3 `tests/fixtures/` assembly (`PROD-08` sets synthetic cleanroom `Option B2` as Phase 2.1 architectural default pending owner sign-off). |
| **`OD-P2-03`** | *(Completion Report draft v1 `OD-P2-01` superseded & reconciled)* | **Developer Repository Git Initialization, Baseline Commit & Branch Policy** | **`PENDING_OWNER_DECISION`** | Applies **strictly to developer repo** (never end users per `PROD-03/06`); blocks Phase 3 developer `.git` init (`E:\Antigravity\Projects\Iconography\.git` is `False`). |
| **`OD-P2-04`** | *(Completion Report draft v1 `OD-P2-03` superseded & reconciled)* | **Open-Source Distribution Licensing, IP Ownership & `LICENSE.txt` Inclusion** | **`PENDING_OWNER_DECISION`** | Blocks Phase 3 public GitHub release, `LICENSE`/`iconography/LICENSE.txt` authoring, `SKILL.md` `license:` metadata, and `OD-P2-02` asset clearance. |

---

## 2. Conditional Decision Record (`CONDITIONAL`)

### `OD-P2-01` — Lite-Bundle Truncation / Packaging Fallback Strategy *(No Action Required Unless Triggered)*
- **Status:** **`CONDITIONAL`** (established at [`PHASE_2_CONFLICT_AND_DECISION_REGISTER.md:L114`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_CONFLICT_AND_DECISION_REGISTER.md#L114); architecture plan in [`CORE_LAYER_A_ARCHITECTURE.md:L434`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/CORE_LAYER_A_ARCHITECTURE.md#L434), [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md:L268`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L268), [`TECHNICAL_DECISION_RECORD.md:L85`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/TECHNICAL_DECISION_RECORD.md#L85), `RSK-04`).
- **Pre-Agreed Architecture Rule:** Tier 0 `dist/iconography-lite.md` (`~2,460` projected lines / `~24.5k` tokens, hard cap `2,890` lines) ships all 13 Layer A files intact with `<!-- iconography-bundle: profile=tier-0-full; files=13; scripts_included=false; omitted=none -->`. If tight chat/Gem contexts require trimming or Phase 3 measurement exceeds `2,890` lines:
  - Phase 3 must first attempt lossless prose deduplication (`AC-LA-06`).
  - Only if still over `2,890` lines (or if targeting `<= 32k` token chats), emit explicit suffixed Tier 1–4 files (`~2,350` / `~1,860` / `~1,580` / `~220` lines) preserving `SAFE-*`/`ENG-*`/`AUTO-*`/`RPT-*` floors — **or escalate to Owner** for platform scope adjustment.

---

## 3. Pending Owner Decision Package A — `OD-P2-03`: Developer Repository Git Initialization & Branch Policy

*(Scope Clarification — Phase 2.1 `PROD-03`, `PROD-05`, `PROD-06`: `OD-P2-03` governs **strictly the developer's ICONOGRAPHY source repository**. End users install and operate ICONOGRAPHY with zero `git` binaries and zero GitHub authentication, and runtime workflows never instruct end users to run `git init`.)*

### 3.1 Observed Workspace State
- **Path:** `E:\Antigravity\Projects\Iconography\`
- **`.git` Directory:** **Absent** (`Test-Path .git == False`, preserved throughout Stage 0 and Phase 2).
- **Current Unversioned Files (`24` Phase 1–2 baseline + `9` Phase 2.1 `product-alignment/` deliverables upon Stage G closeout = `33` files total):**
  - Root (`2`): `SPECIFICATION.md` (`158,636` B), `ARCHITECTURE.md` (`38,583` B)
  - `docs/audit/` (`5`): Phase 2 Stage 0 files (`2026-12-14`)
  - `docs/architecture/` (`9`): `WORKSTREAM_LEDGER.md`, `TECHNICAL_DECISION_RECORD.md`, `ARCHITECTURE_MATRICES.md`, `6` specialist specs (`2026-12-16/17`)
  - `docs/architecture/validation/` (`8`): 4 Stage E/F reports, `PHASE_2_COMPLETION_REPORT.md`, `PHASE_2_FINAL_RECONCILIATION_REPORT.md`, `PHASE_2_OWNER_DECISION_REGISTER.md`, `PHASE_3_ENTRY_READINESS_CHECKLIST.md`
  - `docs/architecture/product-alignment/` (`9` upon Stage G closeout): 6 specialist alignment docs, `PHASE_2_1_ADVERSARIAL_REVIEW.md`, `PHASE_2_1_INTEGRATION_REPORT.md`, and `PHASE_2_1_COMPLETION_REPORT.md`
- **Note on Existing Impact:** Because Phase 2 had no `.git`, Stage G/G.2 overwrote prior Stage B–D edits in place, preventing independent git-diff verification of historical Stage E/F deltas.

### 3.2 Concrete Decisions Requested from Owner
1. Whether to run `git init` at `E:\Antigravity\Projects\Iconography\` before creating any Phase 3 files (`iconography/`, `tests/`, `PLATFORMS.md`, `dist/`).
2. Baseline commit granularity & branch naming (`main` + `phase-3-implementation`, single Phase 1–2 baseline commit vs staged historical reconstruction commits).
3. `.gitignore` rules (specifically whether generated `dist/iconography.zip` and `dist/iconography-lite.md` should be git-ignored and built at release time vs tracked in `dist/`).

### 3.3 Options, Trade-Offs & Consequences *(No Pre-Decision)*

| Option | Description | Trade-Offs | Consequences for Phase 3 |
| :--- | :--- | :--- | :--- |
| **Option A1: `git init` Now with Layered Baseline Commits + Feature Branch** | Initialize `.git` on `main` immediately upon Phase 2 sign-off; commit baseline logically (`[1] SPECIFICATION.md -> [2] docs/audit/* -> [3] Phase 2 architecture & validation docs + .gitignore`); execute Phase 3 on a dedicated branch (e.g., `phase-3-impl`), keeping generated `dist/*.zip` either ignored or tag-released, and banning `__pycache__/`, `*.pyc`, `.DS_Store`, `.env`. | Adds 1-minute setup ceremony; requires choosing whether `dist/` artifacts are committed or CI/release-generated. | Eliminates Phase 2's auditability blind spot (`git diff` verifies every Phase 3 change); protects `SPECIFICATION.md` and `docs/audit/*` via trivial SHA/diff checks; supports atomic rollback if a Phase 3 script or benchmark refactor breaks parity. |
| **Option A2: `git init` with Single Combined Phase 1–2.1 Baseline Commit** | Initialize `.git` on `main` and record all current Phase 1–2.1 baseline files (`SPECIFICATION.md`, `ARCHITECTURE.md`, `docs/`) in one baseline commit (`chore: phase 1-2.1 baseline`), then begin Phase 3. | Simpler (single commit); doesn't distinguish Phase 1 (`Dec 11`), Stage 0 (`Dec 14`), Phase 2 (`Dec 16`), and Phase 2.1 (`Dec 17`) timestamps in git log. | Achieves full rollback and diff protection for all Phase 3 work cleanly with minimal ceremony. |
| **Option A3: Defer Git Initialization Until Phase 3 Release Packaging** | Continue editing `E:\Antigravity\Projects\Iconography\` unversioned through Phase 3, initializing `.git` only when publishing. | Zero git overhead during local edits. | **High auditability & regression risk:** impossible to review `git diff` per workstream or roll back broken edits across 17 `iconography/` files and test suites without OS-level backups. |

---

## 4. Pending Owner Decision Package B — `OD-P2-02`: Brownfield Benchmark Fixture Sourcing (`PRES-04`, `PROD-08`)

> **Phase 2.1 Clarification (`PROD-01`, `PROD-08`):** Because ICONOGRAPHY is a general-purpose, open-source skill (`not` a Horizon tool), **pure synthetic cleanroom fixtures (`Option B2`) are the Phase 2.1 architectural default** for `tests/fixtures/`. External `Horizon` / `E:\New\svgs\` assets are **never** default dependencies and must never be copied or distributed without explicit Owner confirmation (`Option B1`/`B3`), IP clearance (`OD-P2-04`), and `PRES-04` privacy scrubbing.

### 4.1 Read-Only Verified Inventory of Candidate External Assets *(Zero Copies or Edits Performed)*

Direct inspection on disk revealed two external locations containing candidate SVG sets (corrected against Stage 0 [`PHASE_2_SOURCE_INVENTORY.md:L59`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_SOURCE_INVENTORY.md#L59), which previously under-reported Horizon file sizes as `~0.3–1 KB` / `english-svg.svg = 960 B` and total count as `34`):

#### Set 1: `E:\New\svgs\` — `6` Subject SVGs (`mtime = 2026-11-04`, Verified Read-Only via `proto_svg_audit.py`)

| Exact Path | Bytes | Observed SHA-256 | AST / Exp. Est. | Audit Status (`repair`/`audit`) & Observed Content / Privacy Findings |
| :--- | :---: | :--- | :---: | :--- |
| [`E:\New\svgs\english-svg.svg`](file:///E:/New/svgs/english-svg.svg) | `33,198` | `22E814ACA5D1162BB66A80F0536578A23F1024852732CB278C4819C52FF0F5AF` | `232 / 637` | `OK / exit=0`; `1` `Advisory` (`LEGACY_BENIGN_CDATA`); `86` comments incl. **`<!-- Main Glossy Horizon-Magenta Pill Surface -->`**; bilingual `<title>` (`अंग्रेज़ी`), `<text>`, `<filter>`; `0` rasters. |
| [`E:\New\svgs\hindi-svg.svg`](file:///E:/New/svgs/hindi-svg.svg) | `42,412` | `F2F41A89C2ED661A66C2C108839BD78B667B102E7E740A6DDF98DDEFE83671A2` | `291 / 1,851` | `OK / exit=0`; `1` `Advisory` (`LEGACY_BENIGN_CDATA`); `146` comments incl. **`<!-- Main glossy Horizon magenta pill body -->`**; `Devanagari` title (`हिंदी`), `<text>`, `<filter>`, `width="240" height="100"` w/o root `viewBox`; `0` rasters. |
| [`E:\New\svgs\mathematics-svg.svg`](file:///E:/New/svgs/mathematics-svg.svg) | `33,194` | `1CEE91439CC8810C84809CFA4DF7F5E3435B4DBEB11CCD1D85F394EFF85205DC` | `246 / 486` | `OK / exit=0`; `1` `Advisory` (`LEGACY_BENIGN_CDATA`); `106` comments; `<title>Mathematics Subject Illustration</title>`, `<text>`, `<filter>`, `0` `horizon` hits; `0` rasters. |
| [`E:\New\svgs\sanskrit-svg.svg`](file:///E:/New/svgs/sanskrit-svg.svg) | `33,671` | `C90663BA91FC98F90CC0D9152F718373A8FBB131A56CE9F025C63ABDD21C040E` | `287 / 528` | `OK / exit=0`; `1` `Advisory` (`LEGACY_BENIGN_CDATA`); `89` comments; `<title>` (`संस्कृत`), `<text>`, `<filter>`, `0` `horizon` hits; `0` rasters. |
| [`E:\New\svgs\science-svg.svg`](file:///E:/New/svgs/science-svg.svg) | `25,784` | `7F948DB7C5CD66E6303682008449A4BD9F28F289EAF7969DFD4181BED2CDDE03` | `210 / 625` | `OK / exit=0` (`0` findings, `cdata=False`); `88` comments; `<title>` (`विज्ञान`), `<text>`, `<filter>`; `0` `horizon` hits; `0` rasters. |
| [`E:\New\svgs\social-science-svg.svg`](file:///E:/New/svgs/social-science-svg.svg) | `30,706` | `F428B171C63FDC52FB34890877454A811A7E06888CBBEAF5FB02520D3188642E` | `259 / 838` | `OK / exit=0`; `1` `Advisory` (`LEGACY_BENIGN_CDATA`); `113` comments; `<title>` (`सामाजिक विज्ञान`), `<text>`, `<filter>`; `0` `horizon` hits; `0` rasters. |

#### Set 2: `E:\Antigravity\Projects\Horizon\public\assets\` & Identical `dist\assets\` — `40` SVGs Each (`80` Across Both Directories; `0` in `src/`)

*(Note: Every `.svg` file in `Horizon\dist\assets\` is byte-for-byte identical to `Horizon\public\assets\`; `Horizon\package.json` reports `"private": true, "license": null, "author": null`.)*

| Horizon Subdirectory | Count | Byte Range | Representative File(s) & Read-Only Audit / Provenance Findings |
| :--- | :---: | :---: | :--- |
| **`Avatars\`** (`avatar-1.svg`..`avatar-6.svg`) | **`6`** | `940` – `1,469` B | Clean `Profile 2`-sized UI marks (`13–19` est. elements, `OK / exit=0`, `0` hazards, `0` `<metadata>`, `0` brand hits [verified `avatar-6.svg` `"horizon"` match is `"horizontal"` only] — `avatar-1.svg = 940 B` explains Stage 0's `~960 B` size recall). |
| **`favicon\`** (`favicon.svg`) | **`1`** | `60,739` B | `27` AST elements, `OK / exit=0`, **contains `<metadata><rdf:RDF>` (`RealFaviconGenerator`, `https://realfavicongenerator.net`) AND `2` embedded `<image>` rasters** (`PRES-04` metadata/raster test candidate; external generator notice). |
| **`SVG Illustrations\`** *(Group A: Bespoke `*-svg.svg` Subject Copies)* | **`6`** | `26,310` – `40,533` B | Same subjects as `E:\New\svgs\` (`english-svg.svg` `33,960 B`, `hindi-svg.svg` `40,533 B`, `mathematics-svg.svg` `33,882 B`, `sanskrit-svg.svg` `34,418 B`, `science-svg.svg` `26,310 B`, `social-science-svg.svg` `31,302 B`), **different SHA-256s**; `english-svg`/`hindi-svg` contain `Horizon` comments; `5/6` emit `LEGACY_BENIGN_CDATA`. **Factual App Source Overlap (`syllabusService.ts`):** [`Horizon\src\services\syllabusService.ts`](file:///E:/Antigravity/Projects/Horizon/src/services/syllabusService.ts#L159-L217) serves these exact `*-svg.svg` paths paired in app metadata with **Storyset** attributions. |
| **`SVG Illustrations\`** *(Group B: Bespoke Horizon App/Class `*-svg` & Bell SVGs)* | **`8`** | `18,555` – `47,112` B | `Notification Request Bell.svg` (`18,555 B`), `Notification Success Bell.svg` (`18,813 B`), `pyq-papers-svg.svg` (`43,187 B`, has `Horizon` text), `study-notes-svg.svg` (`39,979 B`), `syllabus-svg.svg` (`41,268 B`, has `Horizon` text), plus `class8-svg.svg` (`47,102 B`), `class9-svg.svg` (`47,102 B`), `class10-svg.svg` (`47,112 B` — note these 3 contain `<use>` inside a CSS comment inside `<![CDATA[...]]>`, producing **`CLEAN exit=0` in `sec_prototype.py`** vs **`HAZARD_DETECTED exit=2 cdata-breakout` in `proto_svg_audit.py`**). |
| **`SVG Illustrations\`** *(Group C: Third-Party / Alternate Illustrations)* | **`19`** | `20,356` – `131,592` B | **Crucial Provenance Discovery (`REC-REV-04`):** **`14` of `19`** SVGs (`class-8.svg`, `class-9.svg`, `class-10.svg` [`131,592 B`], `english.svg`, `Hindi.svg`, `mathematics.svg`, `notes-pdf-cards.svg`, `notes.svg`, `pyq-pdf-cards.svg`, `pyqs.svg`, `sanskrit.svg`, `science.svg`, `social-science.svg`, `syllabus.svg`) contain `#freepik--*` element IDs (`DEFECT_DUPLICATE_ID` + `CIRCULAR_REFERENCE` in `class-9.svg`, `class-10.svg`, `mathematics.svg`; `syllabusService.ts` assigns `attribution: null` to `class-8.svg` despite `13` `#freepik--*` IDs), while the remaining **`5` of `19`** (`coming-soon.svg`, `confirm-email.svg`, `login-signin-page.svg`, `no-content-available.svg`, `study-notes.svg`, all single-line `viewBox="0 0 500 500"`) match [`Horizon\src\pages\attribution\Attribution.tsx`](file:///E:/Antigravity/Projects/Horizon/src/pages/attribution/Attribution.tsx#L55-L110) **Storyset** credits (`Notes`, `City`, `User`, `Communication`), and [`Attribution.tsx`](file:///E:/Antigravity/Projects/Horizon/src/pages/attribution/Attribution.tsx#L113-L145) additionally credits **`Icons8`**. |

### 4.2 Mandatory `PRES-04` Privacy-Scrubbing & Fixture Quarantine Procedure *(Before Any Phase 3 Copy)*

If ANY external brownfield asset is promoted into `E:\Antigravity\Projects\Iconography\tests\fixtures\` (`TREE-03` outside `iconography/`), execute all 5 steps in order:
1. **Provenance & Licensing Clearance (`OD-P2-04`):** Exclude third-party `#freepik--*` / Storyset assets unless explicit redistribution rights exist or repository remains strictly private/non-redistributed. Work strictly from read-only copies; **never** edit files in `E:\New\` or `E:\Antigravity\Projects\Horizon\`.
2. **Path, Author & Tool Privacy Redaction (`PRES-04`):** Inspect and scrub any local OS file paths (`C:\Users\*`, `E:\*`, `/Users/*`), machine/editor author headers (`inkscape:`, `sodipodi:`, `Adobe`, `Figma` comments), and `<metadata>` / `<rdf:RDF>` blocks (exception: if testing `PRES-04` metadata detection in `BM-07`, replace real `RealFaviconGenerator` / user metadata with an explicitly synthetic placeholder `<metadata>` block!).
3. **Internal Brand / Organizational Scrubbing:** Replace internal proprietary brand strings (`Horizon`, `Horizon-Magenta`, proprietary exam/app copy in comments/`<title>`/`<text>`) with neutral benchmark placeholders (e.g., `ExampleApp` / `Brand-Magenta`), unless the owner authorizes retaining original educational strings cleanly.
4. **Structural Feature Preservation Verification:** Verify that scrubbing does **not** accidentally erase the exact test conditions targeted by benchmarks (e.g., preserve benign `<style><![CDATA[...]]></style>` on bloated `Mode 5` `NO_DEFECTS_FOUND` fixtures `BM-06`, `<filter>`/`<text>` on `SUP-04` / `BM-03`, or clean up `PRES-04` raster `<image>` payloads if synthetic placeholders replace proprietary icon imagery).
5. **Security Audit & SHA-256 Lock:** Run `svg_audit.py check --profile p2 --mode audit` and `--mode repair` on every scrubbed fixture, confirm `0` unexpected hazards (`PRES-01`), record final scrubbed SHA-256s in `tests/fixtures/README.md`, and add an automated CI check confirming `tests/` never enters `iconography/` or `dist/*.zip`.

### 4.3 Options, Trade-Offs & Consequences *(No Pre-Decision)*

| Option | Description | Trade-Offs | Consequences for Phase 3 & Licensing (`OD-P2-04`) |
| :--- | :--- | :--- | :--- |
| **Option B1: Curated Scrubbed Subset (`E:\New\svgs\` + `Avatars` / `Bells` / Selected `*-svg.svg` Only, Excluding `14` `#freepik--*` SVGs & `5` `Attribution.tsx` Storyset SVGs)** | Copy & `PRES-04`-scrub e.g. `english-svg.svg`, `science-svg.svg` (`E:\New\svgs\`), `Notification Request Bell.svg`, `avatar-1..3.svg` (explicitly excluding all `14` `#freepik--*` SVGs, `5` Storyset UI SVGs, and `favicon.svg`), plus synthetic cleanroom defect SVGs (`DUPLICATE_ID`, `CIRCULAR_REFERENCE`, `<image>` `PRES-04`). | Requires `1–2` hours of `PRES-04` scrubbing + synthetic defect construction; **factual overlap (`REC-REV-04`):** `Horizon\src\services\syllabusService.ts:L159–217` pairs Horizon's `*-svg.svg` paths with **Storyset** attribution metadata, so owner clearance confirming independent authorship/re-baselining of `E:\New\svgs\` / `*-svg.svg` is required before OSS export. | High brownfield realism (`200–300` elements, filters, gradients, `<text>`, benign `<![CDATA[...]]>`) **with explicit separation from all `19` Group C Freepik/Storyset illustrations** (though `Option B2` alone guarantees zero external provenance questions). |
| **Option B2 *(Phase 2.1 Architectural Default — Awaiting Owner Confirmation)*: Pure Synthetic Cleanroom Fixtures Only** | Build all `tests/fixtures/` from scratch (hand-crafted clean, bloated, brownfield exemplar, `PRES-01`, and adversarial SVGs), copying **zero** files from `E:\New\svgs\` or `Horizon\`. | Moderate effort to match real `25–42 KB` vector complexity (`291` elements, `99` IDs); synthetic legacy CDATA/CSS-comment vectors modeled directly in cleanroom fixtures. | **Zero IP, privacy, or third-party licensing risk whatsoever**; guarantees Horizon neutrality (`PROD-01`, `PROD-08`) and 100% compatibility with any open-source license (`MIT` / `Apache-2.0`) under `OD-P2-04`. |
| **Option B3: Broad `Horizon` + `E:\New\svgs\` Set (Including `#freepik--*` Storyset Defect Files)** | Promote scrubbed `*-svg.svg` + `class-8/9/10.svg` / `mathematics.svg` directly into `tests/fixtures/`. | Captures real third-party Storyset export defects (`#freepik--*`, duplicate IDs, cycles) with minimal synthetic effort. | **Legal blocker under public OSS release:** `Horizon` uses `"private": true, "license": null` and attributes Storyset/Freepik, whose terms do not authorize redistributing standalone illustrations under an OSS repo license (`MIT`/`Apache-2.0`). Acceptable **only** if the repo remains private/internal OR `tests/fixtures/` carries explicit separate licensing / exclusions + Freepik clearance. |

---

## 5. Pending Owner Decision Package C — `OD-P2-04`: Open-Source Distribution Licensing, Legal Ownership & `LICENSE.txt` Inclusion

*(Updated for Phase 2.1 `PROD-07`/`PROD-08`: Owner has clarified intent to publish ICONOGRAPHY as open source on GitHub, analyzed neutrally in [`OPEN_SOURCE_DISTRIBUTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/product-alignment/OPEN_SOURCE_DISTRIBUTION_ARCHITECTURE.md) §5; license selection remains strictly **`PENDING_OWNER_DECISION`** with zero pre-selection.)*

### 5.1 Unanswered Legal, IP & Packaging Questions Requiring Owner Resolution
1. **Copyright / Legal Owner Identity:** What exact individual name, handle, or legal entity and year range should appear in copyright notices (e.g., `Copyright (c) 2026 <Owner Name / Entity>`)? *(Not documented anywhere in `SPECIFICATION.md` or Phase 2 docs.)*
2. **Repository & Skill License Type (SPDX Identifier):** Should ICONOGRAPHY be released under a permissive OSI license (`MIT`, `Apache-2.0`, `BSD-3-Clause`), copyleft (`GPL-3.0`), or kept **Proprietary / Private / All Rights Reserved**?
3. **Cross-Boundary Compatibility with Brownfield Assets (`OD-P2-02`):**
   - Observed facts: `E:\Antigravity\Projects\Horizon\package.json` specifies `"private": true, "license": null`; `14/19` Group C SVGs contain `#freepik--*` IDs; [`Horizon\src\pages\attribution\Attribution.tsx`](file:///E:/Antigravity/Projects/Horizon/src/pages/attribution/Attribution.tsx#L55-L145) credits **Storyset** (`L55–110`) AND **Icons8** (`L113–145`); and [`Horizon\src\services\syllabusService.ts`](file:///E:/Antigravity/Projects/Horizon/src/services/syllabusService.ts#L159-L217) pairs `*-svg.svg` paths with **Storyset** attribution metadata (`class-8.svg` carries `attribution: null` despite `13` `#freepik--*` IDs), while `E:\New\svgs\{english,hindi}-svg.svg` carry `Horizon` brand comments.
   - Question: Can the owner confirm independent IP ownership of `E:\New\svgs\` (`*-svg.svg`, `Avatars`, `Bells`) cleanly apart from `syllabusService.ts`'s Storyset metadata and scrub/license them under ICONOGRAPHY's chosen license (`Option B1`), OR must all `Horizon` & `E:\New\svgs\` assets be excluded in favor of synthetic cleanroom fixtures (`Option B2`) to keep a single uniform license across the whole repository?
4. **Third-Party Vendor / Runtime / Font Attributions:**
   - **Code dependencies:** `0` runtime external packages (pure Python 3 stdlib scripts `EXEC-04`).
   - **Fonts:** `0` bundled font files (`typography.md` uses OS generic font stacks).
   - **Generator/Fixture metadata:** `Horizon/dist/assets/favicon/favicon.svg` carries `RealFaviconGenerator` RDF metadata, and Horizon `Attribution.tsx` / `syllabusService.ts` / `#freepik--*` assets carry **Storyset (Freepik)** and **Icons8** provenance. If only cleanroom assets + original repo docs/code ship, no third-party `NOTICE` file is required; otherwise third-party exclusions must be explicit.
5. **Exact Artifact Placement & Size/Topology Impact (`TREE-04`, `PORT-01`, `TQ-05`):**
   - **Root `LICENSE` / `LICENSE.txt`:** Covers source repo (`SPECIFICATION.md`, `docs/`, `tests/`, `scripts/`). Never bundled inside `iconography/` automatically (`TREE-03`).
   - **`iconography/LICENSE.txt` (Inside Distributable Skill Package):** If placed at skill root alongside `SKILL.md`, this changes `iconography/` from **`17` files -> `18` files** (still depth `1` `TREE-04`, still far under Gemini Skills' `100`-file limit), requiring trivial alignment in Matrix 2 / `PORTABILITY_` (`PORT-AC-01` `17 -> 18` files). Does NOT bloat Layer A chat instructions unless concatenated into `iconography-lite.md`.
   - **`SKILL.md` YAML `license:` Metadata (`agentskills.io`):** Verified in [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md:L122`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md#L122) — `agentskills.io` explicitly provides an optional `license` frontmatter field (e.g., `license: MIT` or `license: Proprietary. See LICENSE.txt`).
   - **Single-File `dist/iconography-lite.md` Header:** Decide whether concatenated pure-Markdown `dist/iconography-lite.md` (`Tier 0`–`Tier 4`) must prepend a 1–3 line SPDX/copyright header comment (e.g., `<!-- SPDX-License-Identifier: ... -->`) so standalone distributions remain license-traceable without a companion `LICENSE.txt`.

### 5.2 Options, Trade-Offs & Consequences *(No Pre-Decision)*

| Option | Description | Trade-Offs | Consequences for Phase 3 Packaging & `OD-P2-02` |
| :--- | :--- | :--- | :--- |
| **Option C1: Permissive OSS (`MIT` or `Apache-2.0`) with Root `LICENSE` + `iconography/LICENSE.txt` + `SKILL.md` `license:` + Short SPDX Header in `dist/iconography-lite.md`** | Adopt standard permissive license; include `LICENSE.txt` inside both repo root and `iconography/` package root (`18` files total at depth 1), populate `SKILL.md` `license:` field, and add 1-line `SPDX-License-Identifier` inside `dist/iconography-lite.md`. | Requires updating `PORT-AC-01` / Matrix 2 file count (`17 -> 18`) and **requires clean IP clearance** on everything inside the repo (blocking `#freepik--*` / proprietary Horizon files from `tests/` unless cleared or replaced via `Option B2` / `Option B1`). | Maximizes Agent Skills ecosystem compatibility (`agentskills.io` conventions), clarity for external adopters, and unambiguous reuse across ZIP, folder, and single-file lite distributions. |
| **Option C2: Permissive OSS Root (`LICENSE`) + `SKILL.md` `license:` String Only (No `iconography/LICENSE.txt`)** | Keep `iconography/` strictly at `17` files (`OD-S0-02` + `OD-S0-03` exact count), embed `license: <SPDX>` in `SKILL.md` frontmatter + root `LICENSE` + short header in `dist/iconography-lite.md`. | Standalone ZIP users (`Claude.ai` / `Gemini Skills`) receive only the frontmatter SPDX tag rather than full license text. | Zero change to Phase 2 `17`-file `PORT-AC-01` count; same `OD-P2-02` third-party fixture clearance requirement applies if repo is public. |
| **Option C3: Dual Scope (Public OSS Skill `iconography/` + Excluded/Private `tests/fixtures/` OR Proprietary Repo Notice)** | License `iconography/` (`SKILL.md` + Layer A + Layer B) cleanly under Owner's SPDX choice (`MIT` / `Apache-2.0`), while either keeping `tests/fixtures/` synthetic (`B2`) or keeping un-cleared brownfield SVGs outside public distribution via `.gitignore` / separate notice. | Slightly more complex repo licensing text if external fixtures stay local-only. | Allows clean open-source distribution of `iconography/` while avoiding accidental redistribution of `Horizon`/Storyset assets. |
| **Option C4: Proprietary / Private / Internal-Only (`UNLICENSED` / `All Rights Reserved`)** | Keep repository private (`PRIVATE`, no OSS redistribution grant); mark `SKILL.md` `license: Proprietary` / omit OSS `LICENSE.txt` (or ship internal proprietary notice). | Prohibits third-party open redistribution without explicit grant. | Simplifies `OD-P2-02` internal testing with first-party Horizon assets (still respecting `Storyset` third-party boundaries and `PRES-04` privacy hygiene). |
