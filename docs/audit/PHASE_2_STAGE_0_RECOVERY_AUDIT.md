# ICONOGRAPHY — Phase 2, Stage 0: Recovery & Architecture Reconciliation Audit

**Audit Stage:** Phase 2, Stage 0 (Audit & Planning Only — Zero Architecture Implementation Performed)  
**Authoritative Baseline:** [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) — Version 2.0 (`OD-01`–`OD-07` Ratified)  
**Audit Date:** 2026-12-14  
**Deliverables Suite:**
- Deliverable A (this report): [`PHASE_2_STAGE_0_RECOVERY_AUDIT.md`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_STAGE_0_RECOVERY_AUDIT.md)
- Deliverable B: [`PHASE_2_REQUIREMENT_RECONCILIATION_MATRIX.md`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_REQUIREMENT_RECONCILIATION_MATRIX.md)
- Deliverable C: [`PHASE_2_CONFLICT_AND_DECISION_REGISTER.md`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_CONFLICT_AND_DECISION_REGISTER.md)
- Deliverable D: [`PHASE_2_PROPOSED_ARCHITECTURE_OUTLINE.md`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_PROPOSED_ARCHITECTURE_OUTLINE.md)
- Deliverable E: [`PHASE_2_SOURCE_INVENTORY.md`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_SOURCE_INVENTORY.md)

---

## 1. Executive Findings

1. **Authoritative Baseline Verified:** [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) in the workspace root (`158,636` bytes, `962` lines, SHA-256 `2D619AC6C31F...`) is the complete, owner-ratified **Phase 1 Version 2.0** specification (`OD-01`–`OD-07` Ratified, `77` requirements across `15` families, `3` Asset Profiles, `6` capability axes, `4` quality layers, `5` outcome states, `7` claim categories, `4` autonomy tiers, `12` golden benchmark categories). No file named `SPECIFICATION(1).md` exists on disk; the v2.0 artifact already holds the canonical `SPECIFICATION.md` path (`OD-S0-01`).
2. **All Five Recovered Documents Are High-Value v1.x Artifacts:** [`E:\New\ARCHITECTURE.md`](file:///E:/New/ARCHITECTURE.md), [`E:\New\visual-analysis.md`](file:///E:/New/visual-analysis.md), [`E:\New\svg-engineering.md`](file:///E:/New/svg-engineering.md), [`E:\New\design-language.md`](file:///E:/New/design-language.md), and [`E:\New\quality-assurance.md`](file:///E:/New/quality-assurance.md) were authored against an older v1.x specification (`SIM-*`, `ED-*`, `SVG-01..26`, `VER-01..07`, `CAP-*`, `MODE-01..06`, `L1–L5`). Despite outdated requirement IDs and 24 specific conflicts, they contain deeply mature SVG engineering, observation taxonomy, interval-overlap style math, and evidence-boundary logic that **must be preserved** rather than discarded.
3. **Critical Blocking Conflicts Discovered:**
   - **Security & Ingestion Conflicts:** `ARCHITECTURE.md` `TOOL-03` accepts plain `<!DOCTYPE>` headers (violating `SAFE-01` fail-closed `DTD_FORBIDDEN`); both `ARCHITECTURE.md` §9.2 and `quality-assurance.md` §9 run rendering *before* XML/security parsing (exposing renderers/DOM previews to XXE/DoS/XSS); `svg-engineering.md` §2.3 recommends `<![CDATA[...]]>` inside `<style>` (prohibited in new outputs by `SAFE-04`); `svg-engineering.md` §10.4 allows `data:` raster `<image>` with reason (prohibited in new outputs by `SAFE-04`/`SAFE-06`) and bans relative links (`OD-07` preserves validated workspace sprites).
   - **Mode & Capability Conflicts:** `ARCHITECTURE.md` line 469 references a phantom `MODE-06`, `design-language.md` cites `MODE-05` for compound requests (`SUP-03`), `OPT-*` optimization sits inside `Mode 5` `debug-and-repair.md` (`OD-01`/`MODE-05` forbids silent optimization), `SUP-02` (`Inspect & Audit`) and `SUP-04` (brownfield/tokens in Modes 1–2) lack architectural homes, and `L1–L5` + `QA-02` (`D-04`) conflict with Phase 1 v2.0's 4 Quality Layers + 5 Outcome States + `Asset Audit Verdict` + 7 Claim Categories + `RPT-05` UX reporting.
4. **Reverse Coverage Gap:** Of the 77 requirements in `SPECIFICATION.md` Section 20, **28** have zero or severely contradicted coverage in `E:\New`, **46** have partial/outdated coverage needing targeted reconciliation, and **3** (`VIS-04`, `ENG-05`, `ENG-12`) are substantively aligned.
5. **Workspace State & Missing Artifacts:** Outside `SPECIFICATION.md` (and these 5 newly created `docs\audit\` files), the `E:\Antigravity\Projects\Iconography` workspace has **no** `.git`, `ARCHITECTURE.md`, `SKILL.md`, `PLATFORMS.md`, `README.md`, `CHANGELOG.md`, `typography.md`, workflow files, supporting operation files, scripts, tests, or `dist/` packages.
6. **Ratified Stage 0 Architecture Decisions:** Owner responses (`Q1`–`Q3`) established canonical `SPECIFICATION.md` + `docs\audit\` placement (`OD-S0-01`), dedicated `operations/{optimize,inspect-and-audit}.md` + `SUP-04` across Modes 1–4 + `typography.md` for `Profiles 2–3` (`OD-S0-02`), and splitting optional Layer B into three permission-isolated Python stdlib scripts: `svg_audit.py`, `svg_preview_sanitize.py`, and `svg_stage.py` (`OD-S0-03`).

---

## 2. Source Inventory Summary

Full byte sizes, exact line counts, modification timestamps, and SHA-256 digests are recorded in [`PHASE_2_SOURCE_INVENTORY.md`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_SOURCE_INVENTORY.md).

- **Authoritative Spec:** `E:\Antigravity\Projects\Iconography\SPECIFICATION.md` (`158,636` bytes, `962` lines, SHA-256 `2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`).
- **Recovered Originals (`E:\New`, untouched):**
  - `ARCHITECTURE.md` (`42,868` bytes, `565` lines)
  - `visual-analysis.md` (`19,985` bytes, `299` lines)
  - `svg-engineering.md` (`41,372` bytes, `450` lines)
  - `design-language.md` (`26,045` bytes, `248` lines)
  - `quality-assurance.md` (`30,412` bytes, `299` lines)

---

## 3. Document Provenance & Version Comparison

| Aspect | Phase 1 Baseline (`Iconography\SPECIFICATION.md`) | Five Recovered Docs (`E:\New\*.md`) | Reconciliation Conclusion |
| :--- | :--- | :--- | :--- |
| **Specification Generation** | Phase 1 **v2.0** (`OD-01`–`OD-07` Ratified) | Phase 1 **v1.x** (`SIM-*`, `ED-*`, `SVG-01..26`, `VER-01..07`, `D-04`, `D-09`, `BA-01..08`) | `SPECIFICATION.md` on disk supersedes all v1.x assumptions in `E:\New`. |
| **Mode Architecture** | 5 primary modes + `SUP-01..04` (`OD-01`) | 5 workflow files, but `MODE-01..06` cited (§9.2), `OPT-*` in Mode 5, `SUP-02` absent | Retire `MODE-06`; extract `SUP-01`/`SUP-02` to `operations/`; expand `SUP-04`. |
| **Capability Model** | 6 orthogonal axes (`CORE`, `FS`, `EXEC`, `RENDER`, `VISION`, `PREVIEW`) | `CAP-READ`, `CAP-WRITE`, `CAP-EXEC`, `CAP-PARSE`, `CAP-RENDER`, `CAP-VIEW`, `CAP-BROWSER` | Replace `CAP-*` codes with 6-axis predicates (`HasRenderEngine`, `HasVisualLoop`). |
| **Quality & Verification** | 4 Quality Layers + 5 Outcome States + `Asset Audit Verdict` + 7 Claims + `RPT-05` UX | `L1–L5` linear levels + `QA-02` ("no aggregate status") + fixed 10-line report | Retire `L1–L5` & `QA-02` labels; preserve `§2.1–2.2` / `§5.1` evidence distinctions inside v2.0 Claims. |
| **SVG Interop & Security** | `OD-04` (`Strict SVG 1.1` vs `Modern Static`), `SAFE-01..07`, `OD-07` sprites | Blanket `xlink:href`, `CDATA` in `<style>`, plain `<!DOCTYPE>` allowed, zero relative links | Enforce `SAFE-01..07`, `OD-04` profile baselines, `OD-07` workspace sprite rules. |

---

## 4. Existing Workspace Inventory

Prior to Stage 0 deliverable creation, `E:\Antigravity\Projects\Iconography` contained **exclusively** [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) (no `.git` directory, no `iconography/` package, no root docs, no `tests/`, no `dist/`). External Horizon SVG assets matching `ARCHITECTURE.md` §8.3 were observed in `E:\New\svgs\` (6 subject SVGs, 25–42 KB) and `E:\Antigravity\Projects\Horizon\public\assets\SVG Illustrations\` (34 SVGs, ~0.3–1 KB), left completely untouched outside the workspace.

---

## 5. Recovery Status

- **Recovered Intact (Requires v2.0 Reconciliation):** `ARCHITECTURE.md`, `visual-analysis.md`, `svg-engineering.md`, `design-language.md`, `quality-assurance.md` in `E:\New`.
- **Present & Authoritative in Workspace:** `SPECIFICATION.md` (v2.0).
- **Unrecovered / Missing From All Checked Paths:** `references/typography.md` (evidenced only indirectly via `TY-*`/`TQ-*` citations in `E:\New`), `SKILL.md`, all 5 `workflows/*.md`, `PLATFORMS.md`, `README.md`, `CHANGELOG.md`, `scripts/README.md`, Layer B Python tooling, `tests/fixtures/`, `tests/cases/`, and `dist/`. *(Plus `operations/{optimize,inspect-and-audit}.md`, newly required by Phase 1 v2.0 + `OD-S0-02`.)*

---

## 6. Missing-Document Inventory & Purpose Changes

| Missing Artifact | Purpose Status Under Phase 1 v2.0 |
| :--- | :--- |
| `iconography/SKILL.md` | **Expanded Scope** — Must add `SUP-01..04`, Asset Profiles 1–3, 6-axis capability routing (`EXEC-01`), `AUTO-03` unrendered gate summary, Meta-Consumer fail-closed routing, and 3-script Layer B hook. |
| `iconography/references/typography.md` | **Changed Scope (`OD-S0-02`)** — Must be reconstructed from `SPECIFICATION.md` (`ENG-13`, `ENG-14`, `QUAL-02`, §16) & `svg-engineering.md` §7, strictly scoped to `Profiles 2–3` live `<text>` (since `Profile 1` bans `<text>`) with `>= 20%` H / `>= 25%` V clearances. |
| `iconography/workflows/*.md` (5 files) | **Updated Contracts** — Align to `MODE-01..05` (`1B-Exact`/`1B-Metaphor`, `AUTO-03`, `PRES-03`, `MODE-03` canonical-defect & lockup gates, `ERR-03` `atomic-all` preflight, `MODE-05` zero-optimize `NO_DEFECTS_FOUND`). |
| `iconography/operations/optimize.md` & `inspect-and-audit.md` | **New Files (`OD-S0-02`)** — Cleanly house `SUP-01` (extracted from Mode 5) and `SUP-02` (read-only audit). |
| `iconography/scripts/svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py`, `scripts/README.md` | **Redesigned Layer B (`OD-S0-03`)** — Replaces unbuilt single `svg_tool.py` concept with 3 permission-separated stdlib scripts + `EXEC-03` qualification recipes. |
| `PLATFORMS.md`, `README.md`, `CHANGELOG.md`, `tests/*`, `dist/` | **New / Rebuilt** — Must reflect current verified platform docs (replacing `2026-11-05` entries), 12 Golden Benchmark Categories (§17.2), and v1.x -> v2.0 provenance. |

---

## 7. Valuable Engineering Content Preserved (Target Placement Map)

Every high-value engineering pattern from `E:\New` is mapped below to its single canonical home in the reconciled Phase 2 architecture (eliminating cross-file duplication):

### 7.1 From `E:\New\visual-analysis.md`
- **Evidence Tags `[O]`, `[I]`, `[R]`, `[U]` & `VA-01..06` (§1, §2.2):** Retain verbatim in `references/visual-analysis.md`; ensures `[I]`/`[R]` are never reported as direct observations (`RPT-02`).
- **`1000`-Unit Working Coordinate System & Ratios (§2.3):** Retain in `references/visual-analysis.md` as the scale-independent measurement scaffold for `1B` reconstruction.
- **Reference Fidelity 7-Tier Priority (§7):** Retain in `references/visual-analysis.md` explicitly scoped to `Mode 1` `1B-Exact` (`MODE-01`, `QUAL-01`).
- **Internal Design Blueprint Template (§8) & Uncertainty Rules (§5):** Retain internal `BLUEPRINT` scaffold in `references/visual-analysis.md`, adding a deterministic projection rule emitting the concise visible `VIS-01` Pre-Flight Design Plan when triggered; update §5 with Meta-Consumer `BLOCKED_PRECONDITION` (`AUTO-01`) and `1B` ownership disambiguation.
- **Existing SVG Analysis (§6):** Retain top-down outline -> subtree inspection, source vs. visual evidence split (§6.1), and animation detection (§6.4) in `references/visual-analysis.md`, extended with External Coupling Contract and `OD-07` sprite/hazard discovery for `Mode 2`, `Mode 5`, and `SUP-02`.

### 7.2 From `E:\New\svg-engineering.md`
- **Minimal-Change Surgical Editing (`SE-40..44`, §13.1–13.3):** Retain in `references/svg-engineering.md` (with `SE-45` replaced by `PRES-03` write rules and `MODE-02` `viewBox`-overflow Tier 3 gate).
- **Geometry, Bézier & Arc Calculations (§3):** Retain `0.5523r` quarter-circle handles, extrema node placement, two-arc `A` circle rule, `r / tan(θ/2)` corner arcs, and compound winding (`ENG-04`, `ENG-05`) in `references/svg-engineering.md`, augmented with `ENG-07` acute miter/bevel formulas and `SUP-04` `<path>`-only brownfield exception.
- **Filter-Region `3σ + offset` Math & Worked Example (§6, `SE-30..34`):** Retain in `references/svg-engineering.md` scoped strictly to `Profiles 2–3` (`ENG-11`, noting `Profile 1` bans `<filter>`).
- **Gradient & Mask Engineering (§4.4, §5.2–5.4):** Retain `objectBoundingBox` zero-span failure warning (`ENG-09`), `userSpaceOnUse` angle math, `stop-opacity="0"` fringe prevention, `fx`/`fy` containment, and `<clipPath>` vs. `<mask>` rules (`ENG-10`) in `references/svg-engineering.md`.
- **Responsive Scaling & Proportional `preserveAspectRatio` (§9):** Retain in `references/svg-engineering.md`, adding `ENG-02` fluid/intrinsic canvas rules and `VIS-03` `>= 1.0` CSS px legibility threshold.
- **Source-vs-Rendered Honesty Table (§12.3):** Retain in `references/svg-engineering.md` and cross-link to `quality-assurance.md` (`RPT-04`).
- **Script Safeguards (`SE-57..61`, §14.3) & Animation Preservation (`SE-50..58`, §14.1–14.2):** Retain core principles in `references/svg-engineering.md`, expanded with `SAFE-05` evasion vectors, `SAFE-03` preview quarantine, and `PRES-01` `Inspect & Audit` non-pausing rules.
- **Optimization Operation Classes (§11.1 table):** Move workflow authorization/execution to `operations/optimize.md` (`SUP-01`), keeping low-level coordinate precision/merge notes in `svg-engineering.md` and adjusting `Safe` tier so comments & editor metadata stay intact unless Tier 3 authorized (`PRES-02`).

### 7.3 From `E:\New\design-language.md`
- **Style Profile Record & 11 Property Categories (§2.1–2.2):** Retain in `references/design-language.md`, mapping `Mode 4` Set Style Contract fields and `SUP-04` brownfield exemplar metrics directly into the profile.
- **Uncertainty vs. Estimation Error vs. Estimation Tolerance & Interval Overlap (`DL-07`–`DL-09`, §2.3):** Retain verbatim in `references/design-language.md`—core analytical strength for brownfield multi-exemplar extraction (`SUP-04`).
- **Cross-Asset Anti-Drift & Tonal Ramp Rules (`DL-20..22`, `DL-30..32`, `DL-40`):** Retain in `references/design-language.md` (updating `DL-33` to defer to `ERR-03` `atomic-all` preflight and `DL-06` to permit `SUP-04` token input & `OUT-04` traceability).
- **Consistency Checks (`DQ-01..12`, §8):** Retain in `references/design-language.md`, updating claim strings to `VER-05` (`structurally-batch-checked` vs. `batch-verified`) and `ERR-03`.

### 7.4 From `E:\New\quality-assurance.md`
- **Independent Evidence Distinctions (`QA-01`, `QA-03`, `QA-08`, §2.1–2.2 "Does Not Establish" Matrix, `QA-10`, `QA-12`):** Retain all core reasoning inside `references/quality-assurance.md`, retiring `L1–L5` labels in favor of Phase 1 v2.0's 7 Claim Categories + 4 Quality Layers.
- **Preservation Diff Evidence Tiers (§5.1, `QA-30..31`):** Retain in `references/quality-assurance.md` to back `VER-06` (`modification-scoped` / `structurally-modification-scoped` vs. "by construction").
- **Root-Cause-First Correction & Re-Verification Matrix (`QA-60..62`, §8.3):** Retain verbatim in `references/quality-assurance.md` (`VER-01` post-edit currency + `MODE-05` dependency order).
- **Measurable vs. Perceptual Split (`QA-50..51`, `QT-01..09`, §7):** Retain `QA-50..51` anti-metric-substitution rules (`RPT-04`) in `references/quality-assurance.md`, adding explicit geometric/perceptual derivations for retained `QT-*` thresholds in Phase 2 (§17.1 #4).
- **Anti-Inflation & Honest Limitation Rules (`QA-70..72`):** Retain in `references/quality-assurance.md` integrated with `RPT-01..06`.

### 7.5 From `E:\New\ARCHITECTURE.md`
- **Two-Level Repository Structure (§1.2, `AD-02`, `TREE-01..05`):** Retain in Phase 2 `ARCHITECTURE.md`.
- **Universal Core vs. Optional Execution Separation (§2, `DEP-01..07`, `AD-05`):** Retain in Phase 2 `ARCHITECTURE.md` (adapted for `operations/` and 3-script Layer B).
- **Minimal Dependency & Rejection Rationale (§4.4, §5.2–5.4, Python stdlib vs. Node/lxml/Playwright/Pillow):** Retain in Phase 2 `ARCHITECTURE.md`.
- **Progressive Disclosure, Single Load-Map SSOT (`AD-11`), `[[doc-id]]` Linking (`AD-12`), & Generated Lite Bundle (`§7.4`, `BUNDLE-01..03`):** Retain in Phase 2 `ARCHITECTURE.md` (measuring line budgets post-drafting).
- **Distribution vs. Development Docs Separation (`TREE-03`, `PLAT-01..05`):** Retain in Phase 2 `ARCHITECTURE.md` & `PLATFORMS.md`.

---

## 8. Conflicts Discovered Summary

Detailed evidence for all **24 confirmed conflicts (`CF-01`–`CF-24`)** is logged in [`PHASE_2_CONFLICT_AND_DECISION_REGISTER.md`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_CONFLICT_AND_DECISION_REGISTER.md) and traced per requirement in [`PHASE_2_REQUIREMENT_RECONCILIATION_MATRIX.md`](file:///E:/Antigravity/Projects/Iconography/docs/audit/PHASE_2_REQUIREMENT_RECONCILIATION_MATRIX.md). Highlights:
- **9 Blocking Architecture/Security Conflicts:** `CF-01` (`MODE-06` phantom), `CF-02` (`MODE-02/05` ID collisions), `CF-03` (`Optimize` inside `Mode 5`), `CF-05` (`TOOL-03` plain `<!DOCTYPE>` acceptance vs `SAFE-01`), `CF-06` (render-before-validate pipeline inversion), `CF-07` (`CDATA` inside `<style>` vs `SAFE-04`), `CF-09` (`data:` raster allowance vs `SAFE-04`/`SAFE-06`), `CF-19` (`L1–L5`/`QA-02` vs Outcome States/Claims), and `CF-22` (`DL-33` item-independent failure vs `ERR-03` `atomic-all`) — alongside 14 `Major` conflicts (`CF-04`, `CF-08`, `CF-10`–`CF-18`, `CF-20`, `CF-21`, `CF-23`) and 1 resolved `Minor` filename discrepancy (`CF-24`).
- **3 Ratified Stage 0 Owner Decisions (`OD-S0-01..03`):** Canonical `SPECIFICATION.md` + `docs\audit\`, Layer A `operations/` + `SUP-04` + `typography.md`, and Layer B 3-script split (`svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py`).

---

## 9. Risks & Dependencies

1. **Lite-Bundle Token/Size Growth (`TQ-05`):** Expanding Layer A from 11 to 13 Markdown files covering 77 requirements may push `dist/iconography-lite.md` beyond `2,500` lines / chat knowledge limits; requires tight cross-reference discipline and post-draft measurement.
2. **Stdlib XML Security Hardening (`TQ-01`):** Python's `xml.etree.ElementTree` alone does not enforce `SAFE-01` `DTD_FORBIDDEN` or `SAFE-02` amplification limits without custom `xml.parsers.expat` handlers and explicit pre-parse bounds; must be designed and tested rigorously in Phase 2/3.
3. **Missing `typography.md` Reconstruction:** Must be authored purely from `SPECIFICATION.md` (`ENG-13`, `ENG-14`, `QUAL-02`, §16) and verified notes in `E:\New\svg-engineering.md` §7—no unverified reconstruction from memory.
4. **Stale `2026-11-05` Platform Data (`TQ-08`):** `ARCHITECTURE.md` §7.2 skill paths and Gem limits must be re-verified against current vendor docs before finalizing `PLATFORMS.md`.
5. **No Version Control Yet (`OD-P2-03`):** `E:\Antigravity\Projects\Iconography` lacks `.git`; initializing Git prior to Phase 2 drafting prevents accidental edits without rollback history.

---

## 10. Recommended Staging Plan (Do Not Execute in Stage 0)

Once the project owner approves proceeding to **Phase 2 Architecture Drafting**, execute this non-destructive staging sequence:

1. **Pre-Flight Check:** Verify `E:\Antigravity\Projects\Iconography\SPECIFICATION.md` SHA-256 (`2D619AC6C31F...`) is intact and initialize a local Git repository (`git init`) committing `SPECIFICATION.md` + `docs/audit/*` as the clean baseline commit.
2. **Preserve `E:\New` Untouched:** Never move, delete, rename, or modify any file in `E:\New`.
3. **Optional Read-Only Reference Staging (Only if Desired):** First verify `docs/recovery-v1/` does not exist in `E:\Antigravity\Projects\Iconography`. If the owner wants local read-only archival copies inside the repo for diffing during Phase 2, **copy** (never move) the five `E:\New\*.md` files into `docs/recovery-v1/` with a `RECOVERY_PROVENANCE.txt` recording their original paths, timestamps, and SHA-256 hashes—keeping them strictly outside `iconography/` (`TREE-03`). *Alternatively, reference `E:\New\*.md` read-only directly without duplicating them into the workspace.*
4. **Author Final Phase 2 `ARCHITECTURE.md` First:** Draft `E:\Antigravity\Projects\Iconography\ARCHITECTURE.md` from `PHASE_2_PROPOSED_ARCHITECTURE_OUTLINE.md`, resolving `TQ-01`–`TQ-09` before authoring `iconography/` files (`SKILL.md`, `references/*`, `workflows/*`, `operations/*`, `scripts/*`).
5. **Maintain Canonical Specification Filename:** Keep `E:\Antigravity\Projects\Iconography\SPECIFICATION.md` unchanged; document the `SPECIFICATION(1).md` -> `SPECIFICATION.md` provenance equivalence in `CHANGELOG.md`.

---

## 11. Recommended Next Steps

**STAGE 0 STOP GATE:** Per Stage 0 authorization boundaries, no architecture files, skill documents, workflows, scripts, or packages have been written or modified.

Upon explicit project-owner approval of this Stage 0 Audit suite:
1. Confirm any preferences on `OD-P2-01..03` (Git initialization and whether to mirror `E:\New` read-only into `docs/recovery-v1/` or read directly from `E:\New`).
2. Authorize **Phase 2 Architecture Drafting** (`ARCHITECTURE.md`, resolving `TQ-01`–`TQ-09` including `svg_audit.py` expat hardening prototype specs, `SAFE-02`/`PORT-04` calibrated budgets, `QT-*` derivations, Meta-Consumer wire envelope, and platform verification for `PLATFORMS.md`).
