# ICONOGRAPHY — Phase 2, Stage 0: Source Inventory

**Audit Stage:** Phase 2, Stage 0 (Recovery & Architecture Reconciliation Audit)  
**Authoritative Baseline:** [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) — Version 2.0 (`OD-01`–`OD-07` Ratified)  
**Audit Date:** 2026-12-14  
**Scope:** Strictly read-only inspection and inventory; zero existing workspace files or recovery originals modified.

---

## 1. Approved Phase 1 Source

| Attribute | Verified Value |
| :--- | :--- |
| **File Path** | `E:\Antigravity\Projects\Iconography\SPECIFICATION.md` |
| **Title** | `# ICONOGRAPHY — Phase 1 Master Product Specification` |
| **Version** | `2.0 (Phase 1 Owner-Ratified Specification)` |
| **Status** | `Authoritative Product Specification (OD-01–OD-07 Ratified)` |
| **Exact Size / Lines** | `158,636` bytes · `962` lines |
| **Last Modified** | `2026-12-11 15:59:16` |
| **SHA-256** | `2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359` |
| **Completeness Check** | Verified complete (Sections 1–20 intact; all 7 ratified `OD-01`–`OD-07` decisions; 5 primary modes; `SUP-01`–`SUP-04`; 3 Asset Profiles; 6-axis capability model; 4-layer quality model; 5 delivery outcome states; 7 claim categories; 4 autonomy tiers; 12 benchmark categories; all 77 requirements across 15 families in Section 20). |
| **Filename Reconciliation Note** | Prompt references `SPECIFICATION(1).md` (v2.0). Exhaustive search across `E:\Antigravity`, `E:\New`, `%USERPROFILE%\Downloads`, `%USERPROFILE%\Desktop`, and `%USERPROFILE%\Documents` confirmed **no file named `SPECIFICATION(1).md` exists on disk**. Inspection confirmed `E:\Antigravity\Projects\Iconography\SPECIFICATION.md` *is* the v2.0 owner-ratified Phase 1 specification (`OD-01`–`OD-07`), already placed at the canonical filename. Project owner confirmed via Stage 0 Question 1 to treat this file as the ratified v2.0 baseline. |

---

## 2. Five Recovered Documents (`E:\New`)

All five recovered documents reside in `E:\New` alongside unrelated user/system files (installers, notes, Horizon/Calq/Reel-Engine assets). **Zero modifications, moves, or deletions were performed in `E:\New`.**

| # | Filename & Full Path | Bytes | Lines | Last Modified | SHA-256 | Authored Against | Status vs. Phase 1 v2.0 |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | [`E:\New\ARCHITECTURE.md`](file:///E:/New/ARCHITECTURE.md) | `42,868` | `565` | `2026-12-14 20:25:23` | `AA2620E43B19863F38E9B1FBC780208FE2AA80F358F0BD6FACFB1C025D70A1C6` | Older `SPECIFICATION.md` (v1.x; cites `SIM-*`, `ED-*`, `CAP-*`, `MODE-01..06`, `PLAT-*`, `SVG-01..26`) | **Needs Reconciliation (`MODIFY` / `REPLACE` in parts)** — Valuable 2-level layout, progressive disclosure, minimal-dependency & adapter model, but misses `SUP-01..04`, 6-axis capability model, Layer B 3-script split, `SAFE-01` DTD fail-closed rule, and Stage 6/7 ordering fix. |
| 2 | [`E:\New\visual-analysis.md`](file:///E:/New/visual-analysis.md) | `19,985` | `299` | `2026-12-14 20:25:25` | `80A9DB21BD3550C5EA7FB3FA7DD2D86FD0793C3D8868E36B02E743B5849F2CD2` | Older `SPECIFICATION.md` (v1.x; cites `CAP-VIEW`, `CAP-READ`, `CLAR-01..03`, `PIPE-01..02`, `OOS-02`, `VER-03`) | **Needs Adaptation (`RETAIN` core / `MODIFY` framing)** — `[O]/[I]/[R]/[U]` evidence tags, 7-tier fidelity priority, uncertainty rules, and existing-SVG inspection remain strong; Analysis Tiers 0–2 and internal-only `BLUEPRINT` must align with Asset Profiles 1–3, `VIS-01` visible Pre-Flight Design Plan, and `MODE-01` `1B-Exact` vs. `1B-Metaphor`. |
| 3 | [`E:\New\svg-engineering.md`](file:///E:/New/svg-engineering.md) | `41,372` | `450` | `2026-12-14 20:25:34` | `483B46AB65CEF76FA09C58279D935CD06E6C1B43B97B7F01A8E1195F67D54C22` | Older `SPECIFICATION.md` (v1.x; cites `SVG-01..26`, `ED-*`, `RP-*`, `OPT-*`, `PROT-*`, `OOS-02/03`) | **High Value + Targeted Conflicts (`MODIFY` / `REPLACE` specific rules)** — Filter `3σ` margin math, gradient units, minimal-change editing (`SE-40..44`), script quarantine (`SE-57..61`), and animation preservation (`SE-50..58`) are directly reusable; conflicts exist on `xlink:href` default (`OD-04`), unconditional `<title>`/`role="img"` (`ENG-14`), `<![CDATA[...]]>` in `<style>` (`SAFE-04`), zero relative file links (`OD-07`), `var()` prohibition (`ENG-08`/`SUP-04`), and unconditional new-file writes (`PRES-03`). |
| 4 | [`E:\New\design-language.md`](file:///E:/New/design-language.md) | `26,045` | `248` | `2026-12-14 20:26:54` | `F10F146B47F5DA87CEDC433B5C7C5D5461C6741AEA291416930F91C7D3F2B249` | Older `SPECIFICATION.md` (v1.x; cites `M3-*`, `M4-*`, `MODE-02`, `MODE-05`, `AC-14`, `TY-73..75`, `CLAR-01/02`) | **Strong Analytical Core (`RETAIN` / `MODIFY` scope)** — Estimation tolerance vs. uncertainty (`DL-07`–`DL-09`), Style vs. Subject separation, anti-drift locks (`DL-31`–`DL-34`), and tonal ramp rules (`DL-22`) are high-value; needs expansion for `SUP-04` (brownfield exemplars + design-token binding/traceability `OUT-04` across Modes 1–4), removal of `MODE-05` compound reference, and alignment with `L1–L4`/Outcome State reporting. |
| 5 | [`E:\New\quality-assurance.md`](file:///E:/New/quality-assurance.md) | `30,412` | `299` | `2026-12-14 20:27:38` | `471EA5E3AF2504F48FC68C4DEB17FED69D7C97356C8722FC81BD24243314689C` | Older `SPECIFICATION.md` (v1.x; cites `VER-01..07`, `D-04`, `D-09`, `BA-01..08`, `LOOP-01..04`, `PORT-*`, `ERR-*`) | **Major Structural Overhaul Needed (`MODIFY` / `REPLACE` reporting & levels)** — Independent evidence principles (`QA-01`, `QA-03`, `QA-08`), preservation diff framing (§5.1), and root-cause-first re-verification (`QA-60..62`) are valuable; however `L1–L5` linear levels and `QA-02` ("no aggregate status") conflict with Phase 1 v2.0's 4 Quality Layers, 5 Delivery Outcome States, 7 Claim Categories, `Asset Audit Verdict`, and `RPT-05` proportional reporting UX, plus several threshold mismatches (`QC-61` 15% vs. `ENG-13` 20%/25%, `QA-21` 128px/1024px vs. `ENG-02`/`VER-04`). |

*(Note: `[System.IO.File]::ReadAllLines` verified exact line counts: `SPECIFICATION.md` = `962`, `ARCHITECTURE.md` = `565`, `visual-analysis.md` = `299`, `svg-engineering.md` = `450`, `design-language.md` = `248`, `quality-assurance.md` = `299`.)*

---

## 3. Existing Project Repository (`E:\Antigravity\Projects\Iconography`)

### 3.1 Workspace Inspection Summary

| Path | Type | Bytes | Status | Notes |
| :--- | :--- | :---: | :--- | :--- |
| `E:\Antigravity\Projects\Iconography\SPECIFICATION.md` | File | `158,636` | Present (Authoritative Phase 1 v2.0) | Sole pre-existing file in workspace. |
| `E:\Antigravity\Projects\Iconography\.git` | Directory | — | **Absent** | Repository is not currently initialized as a Git repository (`Test-Path .git` = `False`). |
| `E:\Antigravity\Projects\Iconography\docs\audit\` | Directory | — | Created in Stage 0 (authorized by Q1) | Contains the 5 Stage 0 audit deliverables only. |

### 3.2 Related External Assets Observed Outside Workspace (Not Copied or Modified)

During search for existing versions and fixtures (`Section 1.3`), the following non-workspace directories were observed:

| Location | Contents Observed | Relationship to ICONOGRAPHY |
| :--- | :--- | :--- |
| `E:\New\svgs\` | 6 SVG files (`english-svg.svg`, `hindi-svg.svg`, `mathematics-svg.svg`, `sanskrit-svg.svg`, `science-svg.svg`, `social-science-svg.svg`, 25.7 KB–42.4 KB, modified `2026-11-04`) | Match the "6 subjects" Horizon fixture subset referenced in `E:\New\ARCHITECTURE.md` §8.3. Unminified/different byte hashes from Horizon's deployed copies. |
| `E:\Antigravity\Projects\Horizon\public\assets\SVG Illustrations\` | 34 `.svg` files (`Notification Request Bell.svg`, `Notification Success Bell.svg`, `class-8/9/10.svg`, `class8/9/10-svg.svg`, 6 subjects, `study-notes.svg`, `pyqs.svg`, `syllabus.svg`, etc., plus `Avatars/` and `favicon/`) | Horizon production SVG illustrations corresponding to `ARCHITECTURE.md` §8.3 ("Horizon set: 2 notification bells, 6 subjects, 3 classes, 3 home-screen features"). Same root IDs (e.g., `subject-english-svg`) as `E:\New\svgs\`, different byte sizes/hashes (`english-svg.svg` is `960` bytes in Horizon vs. `33,198` bytes in `E:\New\svgs\`). |
| `E:\New\svg\` | 4 SVG files (`htmltoimage-svg.svg`, `jsontoimage-svg.svg`, `latextoimage-svg.svg`, `mermaidtoimage-svg.svg`, 23.7 KB–27.2 KB, modified `2026-11-10`) | Unrelated or utility conversion illustrations in `E:\New`. |

---

## 4. Missing Expected Documents Inventory

### Locations Checked Before Recording as Missing
1. `E:\Antigravity\Projects\Iconography\` (recursive, including hidden files)
2. `E:\New\` (recursive search for skill/workflow/script filenames)
3. `E:\Antigravity\Projects\` (recursive search excluding `node_modules`)
4. `E:\` root and `E:\Antigravity\` top-level
5. `%USERPROFILE%\.gemini\antigravity\skills\`, `%USERPROFILE%\.gemini\config\skills\`, `%USERPROFILE%\.gemini\skills\`
6. `%USERPROFILE%\Downloads\`, `%USERPROFILE%\Desktop\`, `%USERPROFILE%\Documents\` (checked for `*SPECIFICATION*`)

### Expected Files Not Found Anywhere for ICONOGRAPHY

| Expected Path (per `ARCHITECTURE.md` + Phase 1 v2.0 Decisions) | Role / Category | Status | Notes |
| :--- | :--- | :--- | :--- |
| `ARCHITECTURE.md` (in workspace root) | Project Root Architecture | **Missing from workspace** | Recovered v1.x version exists in `E:\New\ARCHITECTURE.md`; requires Phase 2 rewrite to v2.0. |
| `PLATFORMS.md` | Layer C Install & Packaging | **Missing everywhere** | Not found in workspace or `E:\New`. Needs authoring in Phase 2 (after re-verifying `2026-11-05` platform docs). |
| `README.md` | Root User Overview | **Missing everywhere** | Needs authoring in Phase 2/packaging phase. |
| `CHANGELOG.md` | Root Version History | **Missing everywhere** | Needs authoring to record v1.x -> v2.0 provenance and ID retirements (`EXT-01`). |
| `iconography/SKILL.md` | Layer A Entry Point & Router | **Missing everywhere** | Critical Phase 2/3 deliverable; must reflect 5 modes + `SUP-01..04` + 6-axis capability hook. |
| `iconography/references/visual-analysis.md` | Layer A Reference | **Missing from workspace** | Recovered v1.x version exists in `E:\New\visual-analysis.md`. |
| `iconography/references/svg-engineering.md` | Layer A Reference | **Missing from workspace** | Recovered v1.x version exists in `E:\New\svg-engineering.md`. |
| `iconography/references/design-language.md` | Layer A Reference | **Missing from workspace** | Recovered v1.x version exists in `E:\New\design-language.md`. |
| `iconography/references/quality-assurance.md` | Layer A Reference | **Missing from workspace** | Recovered v1.x version exists in `E:\New\quality-assurance.md`. |
| `iconography/references/typography.md` | Layer A Reference | **Missing everywhere** | Referenced extensively (`TY-*`, `TQ-*`) by `design-language.md`, `svg-engineering.md`, and `quality-assurance.md`, but never recovered. Under Q2 ratification, retained as a conditional reference scoped to `Profiles 2–3` live `<text>`. |
| `iconography/workflows/create-from-reference.md` | Layer A Mode 1 Workflow | **Missing everywhere** | Needs authoring for Phase 1 `MODE-01` (`1A`/`1B`, `1B-Exact` vs. `1B-Metaphor`, `AUTO-03`). |
| `iconography/workflows/modify-existing-svg.md` | Layer A Mode 2 Workflow | **Missing everywhere** | Needs authoring for `MODE-02`, `PRES-01..03`, CSS cascade, `viewBox`-overflow Tier 3 gate. |
| `iconography/workflows/create-variations.md` | Layer A Mode 3 Workflow | **Missing everywhere** | Needs authoring for `MODE-03`, canonical-defect gate, lockup profile transitions, light/dark pairs. |
| `iconography/workflows/batch-generation.md` | Layer A Mode 4 Workflow | **Missing everywhere** | Needs authoring for `MODE-04`, Set Style Contract, `1–2` pilot gate, `ERR-03` preflight, `OUT-01`/`OUT-03`. |
| `iconography/workflows/debug-and-repair.md` | Layer A Mode 5 Workflow | **Missing everywhere** | Needs authoring for `MODE-05`, Confirmed Defect dependency triage, strict zero-optimize rule (`NO_DEFECTS_FOUND`). |
| `iconography/operations/optimize.md` *(New per Q2)* | Layer A `SUP-01` Supporting Operation | **Missing (New v2.0 requirement)** | Extracted out of `debug-and-repair.md` (`OD-01`, `SUP-01`); separates Hook-Safe Lossless vs. Tier 3 Lossy Simplification. |
| `iconography/operations/inspect-and-audit.md` *(New per Q2)* | Layer A `SUP-02` Supporting Capability | **Missing (New v2.0 requirement)** | Dedicated read-only (`1..N -> 0` writes) audit procedure emitting `Asset Audit Verdict` + `RPT-06` findings. |
| `iconography/scripts/README.md` | Layer B Tool Recipes & Capability Probe Guide | **Missing everywhere** | Needs authoring for 3-script Layer B, `EXEC-01..03` qualification, and isolated render/browser recipes. |
| `iconography/scripts/svg_tool.py` *(Superseded by 3 scripts per Q3)* | Old Layer B Single Script | **Missing everywhere** | Superseded per owner Q3 decision by `svg_audit.py`, `svg_preview_sanitize.py`, and `svg_stage.py`. |
| `tests/fixtures/` & `tests/cases/` | Phase 3–10 Verification Suite | **Missing from workspace** | Only external Horizon assets in `E:\Antigravity\Projects\Horizon` and `E:\New\svgs\` were found. Need structured test suite covering all 12 Section 17.2 benchmark categories. |
| `dist/` | Generated Distribution Packages | **Missing everywhere** | Generated artifact directory (ZIP, lite bundle); not yet built. |

---

## 5. Competing Versions & Canonical Selection

| Document / Asset Class | Competing / Candidate Versions | Differences Observed | Proposed Canonical Version & Rule |
| :--- | :--- | :--- | :--- |
| **Product Specification** | `E:\Antigravity\Projects\Iconography\SPECIFICATION.md` vs. prompt name `SPECIFICATION(1).md` | `SPECIFICATION(1).md` does not exist on disk; `E:\Antigravity\Projects\Iconography\SPECIFICATION.md` is already v2.0 (`OD-01`–`OD-07` Ratified). | **`E:\Antigravity\Projects\Iconography\SPECIFICATION.md`** remains the sole canonical specification filename. Never overwrite it with any v1.x draft; record filename provenance in `CHANGELOG.md`. |
| **Architecture & 4 Reference Docs** | Recovered v1.x files in `E:\New` vs. empty target paths in `E:\Antigravity\Projects\Iconography\` | No competing copies exist inside `Iconography`; `E:\New` originals reflect v1.x spec (`SIM-*`, `L1–L5`, `svg_tool.py`). | Keep `E:\New\*` untouched as immutable recovery originals; author reconciled v2.0 versions in `Iconography` during Phase 2+ while preserving reusable engineering content. |
| **Horizon Subject SVGs** | `E:\New\svgs\*-svg.svg` (`25–42 KB`, `2026-11-04`) vs. `Horizon\public\assets\SVG Illustrations\*-svg.svg` (`~0.3–1 KB`) | Shared IDs (`subject-english-svg`), vastly different byte sizes (Horizon versions appear minimized/simplified or replaced). | Evaluate both sets during Phase 3+ test fixture assembly to decide which set provides better realistic brownfield / bloated-SVG test cases (`tests/fixtures/`). Do not bundle into `iconography/`. |

---

## 6. Provenance & Version Summary

| Artifact | Origin / Provenance | Version Basis | Preservation Mandate |
| :--- | :--- | :--- | :--- |
| `E:\Antigravity\Projects\Iconography\SPECIFICATION.md` | Authoritative workspace root | Phase 1 v2.0 (`OD-01`–`OD-07` Ratified) | **Immutable baseline** throughout Phase 2+. |
| `E:\New\{ARCHITECTURE,visual-analysis,svg-engineering,design-language,quality-assurance}.md` | Pre-v2.0 recovery originals | Phase 1 v1.x (cites `SIM-*`, `ED-*`, `SVG-01..26`, `VER-01..07`, `PLAT-01..05`, `MODE-01..06`) | **Immutable recovery originals**; never deleted, moved, renamed, or edited in `E:\New`. |
| `E:\Antigravity\Projects\Iconography\docs\audit\PHASE_2_*.md` | Stage 0 Audit Deliverables (this run) | Reconciles `E:\New` v1.x docs against `SPECIFICATION.md` v2.0 + Q1–Q3 owner guidance | Stage 0 governance artifacts; precede Phase 2 architecture drafting. |
