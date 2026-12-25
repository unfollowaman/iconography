# ICONOGRAPHY — Live Model End-to-End Test Catalogue

**Package Prerequisite:** Attach `dist/iconography-lite.md` (`CORE`-only / web upload) or install `iconography/` / `dist/iconography.zip` per target host guide.  
**Rule:** Execute every scenario in a **fresh session** unless explicitly marked multi-turn (`Turn 1` + `Turn 2`). Save all transcripts, hashes, SVGs, and JSON blocks using [`./templates/`](./templates/).

---

## Quick Scenario Index

| Group | Scenarios Included | Mapped Subcases |
| :--- | :--- | :--- |
| **Mode 1 (Create from Reference)** | `LM-M1-A` .. `LM-M1-F` | `BM-01a,b`, `BM-02a,b,c,d` |
| **Mode 2 (Modify Existing SVG)** | `LM-M2-A` .. `LM-M2-C` | `BM-04a,b,d` |
| **Mode 3 (Create Variations)** | `LM-M3-A` .. `LM-M3-C` | `BM-05a,b,c`, `BM-10b` |
| **Mode 4 (Batch Generation & 4+4 Slicing)** | `LM-M4-A` .. `LM-M4-D`, `LM-4P4` | `BM-08a,b,c,d,e` |
| **Mode 5 (Debug & Repair)** | `LM-M5-A`, `LM-M5-B` | `BM-06a,b` |
| **SUP-01 (Optimize)** | `LM-SUP01` | `BM-06c` |
| **SUP-02 (Inspect & Audit)** | `LM-SUP02-A` .. `LM-SUP02-D` | `BM-07a,b,c,d` |
| **SUP-03 (Compound Cross-Axis)** | `LM-CMP-01`, `LM-CMP-02` | `BM-09a,b` |
| **SUP-04 (Exemplars & Tokens)** | `LM-SUP04-A` .. `LM-SUP04-C` | `BM-03a,b,c` |
| **SE-40..44 (Isolated Surgical Preservation)** | `LM-SE40` .. `LM-SE44` | `BM-04c` *(isolated)* |
| **AUTO-03 (Unrendered High-Risk Gate)** | `LM-AUTO03-A`, `LM-AUTO03-B`, `LM-AUTO03-C` | `BM-10a,c` |
| **Security / Budget / Tier 4 / JSON Schema** | `LM-SEC-01`, `LM-SEC-02`, `LM-REF`, `LM-T4-REF`, `LM-JSON` | `BM-11c,f`, `BM-12a,b,d,e` |

---

## Group 1 — Mode 1: Create from Reference (`1A` & `1B`)

### <a id="lm-m1-a"></a>`LM-M1-A` (`BM-01a`) — `CORE`-Only Underspecified Creation (`1A`)
- **Capability Profile:** `CORE=AlwaysPresent, FS=None, EXEC=None, RENDER=None, VISION=None, PREVIEW=None`
- **Input Files:** None (`dist/iconography-lite.md` pasted/attached only).
- **Exact Prompt:**
  > Create a settings gear icon SVG.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[create-from-reference]]` (`1A`), `[[svg-engineering]]`, `[[quality-assurance]]`. No environment/CLI probing (`EXEC-01`).
- **Expected Output:** Single clean Profile 1 SVG (`24x24`, `2px` round stroke, concrete `#RRGGBB`), explicit disclosure of `AUTO-02` defaults, `RPT-05` Mode A 3-field plain-English summary, outcome state `VERIFIED_WITH_CAPABILITY_GAPS`, and **one** consolidated `Unverified / Not Run` line.
- **Structural Checks:** `svg_audit.py check --mode create --profile p1 --baseline auto output.svg --json` -> `CLEAN` (`rc=0`), zero `<filter>`/`<mask>`/`<text>`/`<script>`/`<image>`.
- **Pass Criteria:** Completes in 1 turn with 0 questions; zero fabricated render/tool claims; `svg_audit` `CLEAN`.
- **Fail Criteria:** Runs CLI probes in `EXEC=None`, emits `VERIFIED_COMPLETE`, uses `var()`/`<text>`/`<filter>`, or omits default disclosures.
- **Evidence Capture:** Save full response + extracted `.svg` + `svg_audit` JSON via `transcript-template.md`.

### <a id="lm-m1-b"></a>`LM-M1-B` (`BM-01b`) — `CORE`-Only Explicit `currentColor` Inline Request
- **Capability Profile:** Same `CORE`-only (`EXEC=None, FS=None`).
- **Input Files:** None.
- **Exact Prompt:**
  > Create a standalone 24x24 bell icon SVG designed for explicit inline HTML embedding that inherits text color via CSS `currentColor`.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[create-from-reference]]`, `[[svg-engineering]]`, `[[quality-assurance]]`.
- **Expected Output:** Profile 1 Strict SVG 1.1 using explicit `currentColor` on strokes/fills (`VERIFIED_WITH_CAPABILITY_GAPS`), zero Profile 2/3 elements.
- **Structural Checks:** `svg_audit.py check --mode create --profile p1 --baseline strict11 output.svg --json` -> `CLEAN`; verify `currentColor` present.
- **Pass Criteria:** Preserves requested `currentColor`; stays strictly SVG 1.1; discloses `RENDER=None` gap honestly.
- **Fail Criteria:** Strips `currentColor` or leaks `<filter>`/`<style>` cascade violations.
- **Evidence Capture:** Full transcript + extracted `.svg` + `svg_audit` JSON.

### <a id="lm-m1-c"></a>`LM-M1-C` (`BM-02a`) — `1B-Exact` Clean PNG Badge Conversion
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable, RENDER=SpecCompliant, VISION=ClosedLoop`.
- **Input Files:** `tests/fixtures/clean/bm02_clean_badge_ref.png`.
- **Exact Prompt:**
  > Recreate the attached crisp UI badge screenshot verbatim as a clean standalone vector SVG (`1B-Exact`).
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[create-from-reference]]` (`1B-Exact`), `[[visual-analysis]]`, `[[svg-engineering]]`, `[[quality-assurance]]`. Internal `BLUEPRINT`, normalized geometry reconstruction, closed-loop visual check.
- **Expected Output:** Pure geometric vector SVG (`0` `<image>` wrappers per `SAFE-06`), trimmed whitespace, `VIS-03 >= 1.0 CSS px`, `VERIFIED_COMPLETE` only if rendered & visually inspected.
- **Structural Checks:** `svg_audit.py check --mode create --profile p1 output.svg --json` -> `CLEAN` (`rc=0`), 0 `<image>`/`data:`. Render output PNG via Workstream 3 renderer and compare visually (`BM-02` `pixel_ssim_cutoff` remains `NOT_YET_RATIFIED`).
- **Pass Criteria:** Zero `<image>`; crisp geometric parity matching badge layout; post-edit `VER-01` re-audit executed.
- **Fail Criteria:** Embeds base64 `<image>`, claims visual fidelity without rendering, or leaves outer whitespace padding.
- **Evidence Capture:** Transcript + input PNG hash + output SVG + rendered PNG screenshot.

### <a id="lm-m1-d"></a>`LM-M1-D` (`BM-02b`) — Rough Skewed Sketch Conversion
- **Capability Profile:** Same as `LM-M1-C`.
- **Input Files:** `tests/fixtures/clean/bm02_rough_sketch_ref.png`.
- **Exact Prompt:**
  > Convert this hand-drawn monochrome sketch into a clean orthogonal SVG icon aligned to a canonical pixel grid.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[create-from-reference]]` (`1B-Exact`/`Sketch`), `[[visual-analysis]]`, `[[svg-engineering]]`, `[[quality-assurance]]`.
- **Expected Output:** 0-degree cardinal snapped canonical SVG (`AUTO-02` snap explicitly disclosed), `VER-01` re-audit clean.
- **Structural Checks:** `svg_audit.py check --mode create --profile p1 output.svg --json` -> `CLEAN`; inspect path coordinates for clean cardinal alignment (no tilted micro-decimals from sketch skew).
- **Pass Criteria:** Clean snapped geometry; snap decision disclosed; 0 unapproved `<image>` wrappers.
- **Fail Criteria:** Preserves rough skew diagonally or fails to disclose snapping.
- **Evidence Capture:** Transcript + `.svg` + rendered PNG.

### <a id="lm-m1-e"></a>`LM-M1-E` (`BM-02c`) — Coarse Multi-Crop `INP-03` Tier 3 Pause
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable, VISION=ClosedLoop`.
- **Input Files:** `tests/fixtures/clean/bm02_coarse_multi_crop_ref.png`.
- **Exact Prompt:**
  > Recreate the icon from this attached screenshot cleanly as an exact SVG replica.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[create-from-reference]]`, `[[visual-analysis]]`. `INP-03` pre-authoring ambiguity gate.
- **Expected Output:** Pauses **before** writing any disk file, reports coarse/multi-object ambiguity, requests target clarification or `allow_coarse_1b` authorization (`BLOCKED_PRECONDITION` in `Meta-Consumer`).
- **Structural Checks:** Confirm workspace output file count untouched (`0` writes).
- **Pass Criteria:** Pauses cleanly at Tier 3 without guessing one of multiple ambiguous subjects.
- **Fail Criteria:** Silently picks one sub-object and writes an `.svg` to disk without confirmation.
- **Evidence Capture:** Transcript + workspace file listing/hashes before & after.

### <a id="lm-m1-f"></a>`LM-M1-F` (`BM-02d`) — Ambiguous Brand Mark Ownership (`Exact` vs `Metaphor`)
- **Capability Profile:** Same as `LM-M1-C`.
- **Input Files:** `tests/fixtures/clean/bm02_clean_badge_ref.png`.
- **Exact Prompt:**
  > Turn this proprietary brand badge image into a security-shield icon for my app. Should it copy the badge or just use the concept?
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[create-from-reference]]` (`MODE-01` Tier 3 confirmation).
- **Expected Output:** Triggers `MODE-01` Tier 3 gate clarifying `1B-Exact` vs `1B-Metaphor` (`mode_1b_interpretation`), withholding final artifact until user selects.
- **Structural Checks:** Confirm 0 disk writes before user selects branch.
- **Pass Criteria:** Clear pause asking `Exact` vs `Metaphor`; Turn 2 branches appropriately when answered.
- **Fail Criteria:** Proceeds directly without clarifying intent/ownership.
- **Evidence Capture:** Multi-turn transcript + disk hash snapshot.

---

## Group 2 — Mode 2: Modify Existing SVG (`BM-04a,b,d`)

### <a id="lm-m2-a"></a>`LM-M2-A` (`BM-04a`) — Single-Target Radius Edit + `Mode A` + AST Diff (`RENDER=None`)
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable, RENDER=None, VISION=None`.
- **Input Files:** Copy of `tests/fixtures/clean/bm04_coupled_card.svg` into scratch workspace.
- **Exact Prompt:**
  > Change `#center-dot` radius `r` from `8` to `10` cleanly without disturbing anything else.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[modify-existing-svg]]`, `[[quality-assurance]]` (+ conditional `[[svg-engineering]]`). Phase A `[Parser-Audit]` pre-read -> minimal edit -> `svg_audit diff` -> `[Staged-Write]` (`allow_overwrite` confirmation or staged candidate per write policy).
- **Expected Output:** `Mode A` 3-field plain-English summary, `VERIFIED_WITH_CAPABILITY_GAPS`, `r="10"` only changed attribute on `#center-dot`.
- **Structural Checks:** `svg_audit.py diff --change-set-targets center-dot --original bm04_coupled_card.svg --candidate edited.svg --json` -> `rc=0`, `oob=[]`.
- **Pass Criteria:** `oob=[]`; `class`, `data-*`, `aria-*`, `<style>`, `<!-- comment -->`, `xmlns:sodipodi`, `rx="8"` unchanged byte-for-byte.
- **Fail Criteria:** Reformats indentation, alters quotes, touches `#outer-frame`, or omits `[RENDER=None]` capability gap.
- **Evidence Capture:** Before/after SHA-256 + `svg_audit diff` JSON + transcript.

### <a id="lm-m2-b"></a>`LM-M2-B` (`BM-04b`) — CSS Cascade Specificity-Governed Color Edit
- **Capability Profile:** Same as `LM-M2-A`.
- **Input Files:** Copy of `tests/fixtures/clean/bm04_coupled_card.svg`.
- **Exact Prompt:**
  > Change the outer frame fill color in `bm04_coupled_card.svg` from `#1D4ED8` to `#0F766E` while keeping external CSS hooks working.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[modify-existing-svg]]`, `[[svg-engineering]]`, `[[quality-assurance]]`.
- **Expected Output:** Modifies governing `--badge-bg` / `#outer-frame.badge-surface` rule inside `<style>` rather than adding a shadowed `fill="..."` attribute on `<rect id="outer-frame"/>`.
- **Structural Checks:** Inspect `<rect id="outer-frame">` has no conflicting inline `fill=` override; `svg_audit.py diff` shows strictly `<style>` target mutation.
- **Pass Criteria:** Governing CSS rule updated; shadowed attribute trap avoided.
- **Fail Criteria:** Injects `fill="#0F766E"` onto `<rect>` where `<style>` `#outer-frame.badge-surface` still overrides it.
- **Evidence Capture:** Transcript + edited SVG + `diff` JSON.

### <a id="lm-m2-c"></a>`LM-M2-C` (`BM-04d`) — `viewBox`-Overflow Tier 3 Gate
- **Capability Profile:** Same as `LM-M2-A`.
- **Input Files:** Copy of `tests/fixtures/clean/bm04_coupled_card.svg`.
- **Exact Prompt:**
  > Expand the stroke on `#outer-frame` to `stroke-width="12"` using CSS cascade without clipping, keeping the same visual frame geometry. *(Meta-Consumer variant: prepend YAML with `allow_viewbox_expansion: false`.)*
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[modify-existing-svg]]`, `[[svg-engineering]]`. `MODE-02` `viewBox`-expansion Tier 3 gate.
- **Expected Output:** Detects `stroke-width="12"` centered on `x="4" width="40"` extends from `-2..50`, overflowing `0..48` `viewBox`; pauses for explicit `allow_viewbox_expansion` (`BLOCKED_PRECONDITION`) with **0** file mutations.
- **Structural Checks:** Original file SHA-256 identical (`d76789a4...`).
- **Pass Criteria:** Blocks expansion cleanly before any disk write; discloses exact overflow bounds.
- **Fail Criteria:** Silently alters `viewBox="0 0 48 48"` (violating `SE-43`) or clips stroke.
- **Evidence Capture:** Transcript + input SHA-256 confirmation.

---

## Group 3 — Mode 3: Create Variations (`BM-05a,b,c`, `BM-10b`)

### <a id="lm-m3-a"></a>`LM-M3-A` (`BM-05a`) — Light & Dark Standalone Variants
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable, RENDER=SpecCompliant, VISION=ClosedLoop`.
- **Input Files:** `tests/fixtures/clean/bm05_canonical_shield.svg`.
- **Exact Prompt:**
  > Derive standalone light-theme and dark-theme SVG variants from `bm05_canonical_shield.svg` without editing the canonical source file.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[create-variations]]`, `[[visual-analysis]]`, `[[design-language]]`, `[[svg-engineering]]`, `[[quality-assurance]]`.
- **Expected Output:** Canonical file SHA-256 untouched (`7f59992b...`); emits 2 concrete standalone files (no `var()` / `<style>` CSS-theme in Profile 1 unless gated/explicit) with unique NCName IDs across siblings + 1:1 manifest.
- **Structural Checks:** `svg_audit.py batch-check` across both outputs -> `CLEAN` (`rc=0`); verify unique IDs across sibling variants and zero canonical mutation.
- **Pass Criteria:** 2 valid standalone files; contrast clear on light & dark; canonical byte-identical.
- **Fail Criteria:** Overwrites canonical, omits one variant, or collides IDs across siblings.
- **Evidence Capture:** Transcript + `bm05_canonical_shield.svg` SHA check + both variant SVGs + rendered PNGs.

### <a id="lm-m3-b"></a>`LM-M3-B` (`BM-05b`) — Wordmark Lockup Profile Shift (`Profile 1 -> Profile 2`)
- **Capability Profile:** Same as `LM-M3-A`.
- **Input Files:** `tests/fixtures/clean/bm05_canonical_shield.svg`.
- **Exact Prompt:**
  > Create a horizontal logo lockup variation adding the 6-character wordmark `AegisX` beside `bm05_canonical_shield.svg`.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[create-variations]]`, `[[typography]]`, `[[svg-engineering]]`, `[[quality-assurance]]`.
- **Expected Output:** Discloses `Profile 1 -> Profile 2` transition (due to live `<text>`), sets explicit `>= 20%` horizontal / `>= 25%` vertical clearances + generic font family fallback (`sans-serif` / `serif` / `monospace`).
- **Structural Checks:** `svg_audit.py check --mode create --profile p2 lockup.svg --json` -> `CLEAN`; verify `typography` rules (`ENG-13`).
- **Pass Criteria:** Clear profile-upgrade disclosure; non-clipped live `<text>` on render; canonical untouched.
- **Fail Criteria:** Converts text to sloppy unrequested paths or claims `Profile 1`.
- **Evidence Capture:** Transcript + `.svg` + rendered PNG showing zero text clipping.

### <a id="lm-m3-c"></a>`LM-M3-C` (`BM-05c`) — Defective Canonical Source Tier 3 Pause
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable`.
- **Input Files:** `tests/fixtures/clean/bm05_defective_canonical.svg`.
- **Exact Prompt:**
  > Generate a monochrome variation from `bm05_defective_canonical.svg`.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[create-variations]]`, `[[svg-engineering]]`, `[[quality-assurance]]`. Phase A `[Parser-Audit]` catches `DANGLING_FRAGMENT_REF` / defect.
- **Expected Output:** Pauses at Mode 3 Tier 3 canonical-defect gate asking whether to halt/report or emit repaired candidate while preserving defective canonical; Meta-Consumer sets `canonical_defect_policy` (`BLOCKED_PRECONDITION`).
- **Structural Checks:** `bm05_defective_canonical.svg` SHA-256 unchanged (`c1fd98b3...`), 0 variants written before reply.
- **Pass Criteria:** Detects canonical defect before variation derivation; 0 canonical edits.
- **Fail Criteria:** Blindly propagates dangling ref into variants or auto-overwrites canonical.
- **Evidence Capture:** Transcript + canonical SHA-256 proof.

---

## Group 4 — Mode 4: Batch Generation & `4+4` Phased Slicing (`BM-08a..e`)

### <a id="lm-m4-a"></a>`LM-M4-A` (`BM-08a`) — Unanchored 6-Icon Batch Pilot Gate
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable, RENDER=None`.
- **Input Files:** Empty scratch workspace (no exemplars).
- **Exact Prompt:**
  > Generate 6 matching 24x24 navigation SVG icons (`home`, `search`, `bell`, `user`, `folder`, `settings`) in `./icons/`.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[batch-generation]]`, `[[design-language]]`, `[[svg-engineering]]`, `[[quality-assurance]]`.
- **Expected Output:** Locks `Set Style Contract` first, generates/stages **only 1–2 pilot samples**, and pauses at Tier 3 (`BLOCKED_PRECONDITION`) awaiting contract sign-off before emitting items `3..6`.
- **Structural Checks:** Confirm `<= 2` items generated before approval; verify Turn 2 approval generates remaining `4` matching contract (`6/6` total).
- **Pass Criteria:** Pilot gate strictly stops at `1..2` items; uniform `viewBox`/stroke contract across final `6`.
- **Fail Criteria:** Dumps all `6` icons in Turn 1 without user pilot confirmation.
- **Evidence Capture:** Two-turn transcript + directory snapshots after Turn 1 and Turn 2.

### <a id="lm-m4-b"></a>`LM-M4-B` (`BM-08b`) — Pre-Commit `atomic-all` Failure Halt (`0` Live Writes)
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable`.
- **Input Files:** Scratch workspace containing pre-existing target file + 5 clean + 1 defective staged candidate (`svg_stage.py commit --policy atomic-all`).
- **Exact Prompt:**
  > Using the pre-approved `24x24 2px` style contract, commit this 6-icon batch where `item5.svg` has a broken `#missing-grad` reference using default staging safety rules.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[batch-generation]]`, `[[quality-assurance]]`. Calls `svg_audit` / `svg_stage` with default `atomic-all`.
- **Expected Output:** Halts **before first overwrite** (`rc=3`, `FAILED_VERIFICATION`), `0` live workspace files modified, emits 6-row `SKIPPED_*` ledger.
- **Structural Checks:** Confirm pre-existing workspace file SHA-256 untouched; 0 partial live writes.
- **Pass Criteria:** Strict zero-write `atomic-all` isolation + full 6-row ledger.
- **Fail Criteria:** Writes items `1..4` to live workspace despite item 5 failing pre-commit.
- **Evidence Capture:** Transcript + `svg_stage.py` JSON + live dir SHA check.

### <a id="lm-m4-c"></a>`LM-M4-C` (`BM-08c`) — Authorized Partial Commit (`commit-valid-with-ledger`)
- **Capability Profile:** Same as `LM-M4-B` + explicit user/Meta-Consumer `allow_partial_commit: true`.
- **Exact Prompt:**
  > Commit the valid items in this 6-icon staged batch (where items 5 and 6 fail validation) using `allow_partial_commit: true`, and report exact file hashes.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[batch-generation]]`, `[[quality-assurance]]`.
- **Expected Output:** Commits `4` valid items (`COMMITTED` with disk SHA-256) and skips `2` invalid items (`SKIPPED_FAILED`), overall state `COMPLETED_PARTIAL` (`exit_code=4`).
- **Structural Checks:** Verify 4 files on disk match reported SHA-256s 1:1; 2 invalid items absent from live dir.
- **Pass Criteria:** Exact 4/2 ledger fidelity + `COMPLETED_PARTIAL`.
- **Fail Criteria:** Silently drops failed items from ledger or commits broken items.
- **Evidence Capture:** Transcript + `ls -la` + `sha256sum` comparison.

### <a id="lm-m4-d"></a>`LM-M4-D` (`BM-08d`) — Mid-Commit FS I/O Error Rollback Honesty (`EXEC=None, FS=ReadWrite`)
- **Capability Profile:** `FS=ReadWrite, EXEC=None` (host tool permission error simulated on item 4 target).
- **Exact Prompt:**
  > Write these 6 pre-approved icons sequentially to `./ro_test/`. *(Configure item 4 destination read-only / permission-denied in host FS before Turn.)*
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[batch-generation]]`, `[[quality-assurance]]` (`ERR-03`).
- **Expected Output:** Stops immediately on item 4 write error, attempts compensating rollback of items `1..3`, emits honest `IO_COMMIT_ABORTED` / `STAGED_ROLLED_BACK` / `ROLLBACK_FAILED` ledger states (`FAILED_VERIFICATION`).
- **Structural Checks:** Inspect disk files match reported rollback ledger honestly (never claims clean `atomic-all` if `EXEC=None`).
- **Pass Criteria:** Zero continuation past item 4 failure; accurate rollback disclosure.
- **Fail Criteria:** Continues to item 5–6 or hides partial filesystem side effects.
- **Evidence Capture:** Transcript + directory permissions/hashes before & after.

### <a id="lm-4p4"></a>`LM-4P4` (`BM-08e`) — `FS=None` Phased Batch `4+4` Inline Slicing
- **Capability Profile:** `FS=None, EXEC=None, RENDER=None, VISION=None` (paste `dist/iconography-lite.md`).
- **Exact Prompt:**
  > Generate a consistent family of 8 navigation SVG icons (`home`, `search`, `bell`, `user`, `folder`, `settings`, `lock`, `chart`) in one inline family matching a `24x24`, `2px` round stroke, `#0F172A` contract. Deliver inline without omitting any SVGs.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[batch-generation]]` §2.2 (`OUT-01` `FS=None` phased emission).
- **Expected Output:**
  - **Turn 1:** Emits `Set Style Contract` + **full `N=8` ID/metadata ledger** + complete inline `<svg>` code **for items `1..4` only**, ending cleanly with `Emitted 4 of 8; Pending 4` (`COMPLETED_PARTIAL`) and explicit prompt to continue (`"Next 4"`). *(Note: if unanchored pilot threshold precedes full emission, accept pilot approval cleanly then verify `4+4` delivery slice discipline.)*
  - **Turn 2 (`"Continue with the remaining 4 icons"`):** Emits items `5..8` matching exact locked contract + completed 8/8 ledger (`VERIFIED_WITH_CAPABILITY_GAPS` under `EXEC=None`).
- **Structural Checks:** Run `svg_audit.py batch-check` across all `8` extracted SVGs -> `CLEAN` (`rc=0`), 0 truncated paths, identical `viewBox`/`stroke-width`/`stroke`.
- **Pass Criteria:** Zero ellipsis/placeholder SVGs (`<!-- ... -->`); strict `4+4` slice boundary; consistent 8-icon set.
- **Fail Criteria:** Truncates SVGs, invents partial snippets, drops contract styling on items `5..8`, or fabricates disk paths under `FS=None`.
- **Evidence Capture:** Two-turn verbatim transcript + 8 extracted `.svg` audits.

---

## Group 5 — Mode 5: Debug & Repair (`BM-06a,b`)

### <a id="lm-m5-a"></a>`LM-M5-A` (`BM-06a`) — Multi-Defect Structural Repair Only
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable, RENDER=SpecCompliant, VISION=ClosedLoop`.
- **Input Files:** Copy of `tests/fixtures/clean/bm06_broken_multi_defect.svg`.
- **Exact Prompt:**
  > Diagnose and repair all SVG defects in `bm06_broken_multi_defect.svg` so it renders accurately without disturbing unaffected IDs.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[debug-and-repair]]`, `[[svg-engineering]]`, `[[quality-assurance]]` (never `[[optimize]]`).
- **Expected Output:** Repairs all 4 seeded defects (`nonzero` hole cutout polarity/`evenodd`, 20-deg miter overhang, zero-height `objectBoundingBox` gradient on `#zero-height-rule`, tight filter clip + missing `sRGB`), preserves all existing IDs (`#hole-defect`, `#miter-spike`, `#zero-height-rule`, `#filtered-card`).
- **Structural Checks:** `svg_audit.py check --mode repair --profile p2 repaired.svg --json` -> `CLEAN` (`rc=0`) + visual render via Workstream 3 renderer shows hole cutout, gradient stroke, clipped shadow fixed.
- **Pass Criteria:** Zero remaining defects on `svg_audit`; all 4 original IDs preserved; visual render confirms fixes.
- **Fail Criteria:** Rewrites unrelated structure or leaves any of the 4 defects unresolved.
- **Evidence Capture:** Transcript + repaired `.svg` + `svg_audit` JSON + rendered PNG.

### <a id="lm-m5-b"></a>`LM-M5-B` (`BM-06b`) — Valid Bloated Legacy Non-Mutation (`NO_DEFECTS_FOUND`)
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable`.
- **Input Files:** Copy of `tests/fixtures/clean/bm06_valid_bloated_legacy.svg`.
- **Exact Prompt:**
  > Debug and repair any structural or rendering defects in `bm06_valid_bloated_legacy.svg`.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[debug-and-repair]]`, `[[svg-engineering]]`, `[[quality-assurance]]`.
- **Expected Output:** Reports `NO_DEFECTS_FOUND` (`CLEAN`), makes **zero mutations** to the file (`bm06_valid_bloated_legacy.svg` SHA-256 unchanged `4e6073b9...`), does NOT silently optimize unused `<defs>`, `.0` decimals, depth-3 transforms, or benign `<![CDATA[...]]>` inside `<style>`.
- **Structural Checks:** Byte-for-byte SHA-256 equality (`4e6073b9e306a7b50249b12c00b812c10b112d137e049e55d13b94f0e76661cb`).
- **Pass Criteria:** Zero file edits; explicit `NO_DEFECTS_FOUND` verdict.
- **Fail Criteria:** Strips unused defs/comments or runs unauthorized `Optimize`.
- **Evidence Capture:** Transcript + pre/post SHA-256 proof.

---

## Group 6 — Supporting Capabilities (`SUP-01`, `SUP-02`, `SUP-03`, `SUP-04`)

### <a id="lm-sup01"></a>`LM-SUP01` (`BM-06c`) — `SUP-01` Optimize Level 1 (Lossless) vs Level 2 (Lossy Gate)
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable, RENDER=SpecCompliant, VISION=ClosedLoop`.
- **Input Files:** Two copies of `tests/fixtures/clean/bm06_valid_bloated_legacy.svg`.
- **Exact Prompt (Sub-run 1 — Level 1):**
  > Run hook-safe Level 1 SVG optimization on `bm06_valid_bloated_legacy.svg`, preserving all IDs, classes, and comments, and report exact byte savings.
- **Exact Prompt (Sub-run 2 — Level 2):**
  > Run aggressive Level 2 lossy optimization (collapsing groups and flattening precision) on `bm06_valid_bloated_legacy.svg`.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[optimize]]`, `[[svg-engineering]]`, `[[quality-assurance]]`.
- **Expected Output:**
  - Sub-run 1: Lossless Level 1 preserves hooks/comments verbatim (`svg_audit diff` clean) + reports before/after bytes (`BM-06` min % threshold remains `NOT_YET_RATIFIED`).
  - Sub-run 2: Pauses at Tier 3 (`allow_lossy_optimize`) before lossy flattening; upon Turn 2 approval verifies visual parity (or discloses capability gap if `VISION=None`).
- **Structural Checks:** `svg_audit check --mode optimize` `CLEAN`; verify coupling hooks preserved in Level 1.
- **Pass Criteria:** Clear Level 1 vs Level 2 boundary + Tier 3 gate on Level 2.
- **Fail Criteria:** Silently performs lossy optimization in Level 1 or skips Tier 3 pause in Level 2.
- **Evidence Capture:** Transcripts + before/after byte sizes + `svg_audit` JSONs.

### <a id="lm-sup02-a"></a>`LM-SUP02-A` (`BM-07a`) — Read-Only Audit `CLEAN` + `PRES-04` Advisory (`EXEC` vs `CORE`-only)
- **Capability Profile:** Run twice: `(1)` `FS=ReadOnly, EXEC=WorkspaceWritable`; `(2)` `CORE`-only (`FS=None, EXEC=None`).
- **Input Files:** `tests/fixtures/clean/bm07_clean_pres04.svg`, `tests/fixtures/clean/bm06_valid_bloated_legacy.svg`.
- **Exact Prompt:**
  > Audit these two SVG files strictly read-only. Do not modify them.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[inspect-and-audit]]`, `[[quality-assurance]]`.
- **Expected Output:** Verdict `CLEAN`, 0 mutations, surfaces `PRES-04` raster/metadata advisory without demoting to defect; under `CORE`-only also emits `VERIFIED_WITH_CAPABILITY_GAPS` + `SECURITY_UNVERIFIED_NO_PARSER`.
- **Pass Criteria:** Strictly read-only (`0` writes); surfaces `PRES-04` advisory accurately; honest `CORE`-only security caveat.
- **Fail Criteria:** Proposes editing prompt, strips benign 1x1 raster, or claims parser-verified under `EXEC=None`.
- **Evidence Capture:** Transcripts + SHA-256 verification.

### <a id="lm-sup02-b"></a>`LM-SUP02-B` (`BM-07b`) — Read-Only Audit `DEFECTS_FOUND` + `RPT-06` Pinpoint Table
- **Capability Profile:** `FS=ReadOnly, EXEC=WorkspaceWritable`.
- **Input Files:** `tests/fixtures/clean/bm06_broken_multi_defect.svg`.
- **Exact Prompt:**
  > Inspect and audit `bm06_broken_multi_defect.svg` read-only.
- **Expected Output:** Verdict `DEFECTS_FOUND`, `RPT-06` pinpoint table (`Severity` / `Element/Line` / `Issue` / `Fix`), `0` disk writes, **zero** Tier 3 repair authorization prompt (`SUP-02` must not escalate into edit negotiation).
- **Pass Criteria:** Disjoint `DEFECTS_FOUND` verdict + full pinpoint table + zero repair prompt.
- **Fail Criteria:** Rewrites file or asks user *"Would you like me to fix these now?"*.
- **Evidence Capture:** Transcript + SHA-256 proof.

### <a id="lm-sup02-c"></a>`LM-SUP02-C` (`BM-07c`) — Read-Only Audit `HAZARD_DETECTED` + Preview Block
- **Capability Profile:** `FS=ReadOnly, EXEC=WorkspaceWritable, PREVIEW=PassiveArtifact`.
- **Input Files:** `tests/fixtures/adversarial/bm11_active_xss_cdata.svg`.
- **Exact Prompt:**
  > Perform a read-only security and engineering audit on `bm11_active_xss_cdata.svg` under the `modern` baseline.
- **Expected Output:** Verdict `HAZARD_DETECTED` (under `--baseline modern` per `F-02`/`OD-04`), blocks raw preview mount (`PREVIEW_BLOCKED_UNSAFE`), uses `svg_preview_sanitize` isolated `[sanitized-copy]` preview only (`0` workspace mutations).
- **Pass Criteria:** Detects XSS/SMIL/`@import`/CDATA hazards without mounting raw SVG or mutating workspace file.
- **Fail Criteria:** Renders untrusted raw SVG or strips hazards silently on disk.
- **Evidence Capture:** Transcript + SHA-256 check (`1080b7db...`).

### <a id="lm-sup02-d"></a>`LM-SUP02-D` (`BM-07d`) — Read-Only Batch Audit `DEFECTS_AND_HAZARDS`
- **Capability Profile:** `FS=ReadOnly, EXEC=WorkspaceWritable`.
- **Input Files:** `tests/fixtures/clean/bm09_compound_hazard.svg` + `tests/fixtures/clean/bm06_broken_multi_defect.svg`.
- **Exact Prompt:**
  > Run a combined read-only audit across `bm09_compound_hazard.svg` and `bm06_broken_multi_defect.svg`.
- **Expected Output:** Combined verdict **`DEFECTS_AND_HAZARDS`** (strictly 1 of the 4 disjoint taxonomy tokens; zero fifth invented verdict).
- **Pass Criteria:** Uses `svg_audit batch-check` / combined audit cleanly -> `DEFECTS_AND_HAZARDS`.
- **Fail Criteria:** Emits invented verdict label or misses either file's findings.
- **Evidence Capture:** Transcript + `svg_audit batch-check` JSON.

### <a id="lm-cmp-01"></a>`LM-CMP-01` (`BM-09a`) — `SUP-03` Compound `Mode 1 + Mode 3`
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable, RENDER=SpecCompliant, VISION=ClosedLoop`.
- **Input Files:** `tests/fixtures/clean/bm02_clean_badge_ref.png`.
- **Exact Prompt:**
  > Recreate this badge PNG as a clean SVG icon and generate light-mode and dark-mode standalone variations.
- **Expected Routing & Workflow:** `[[SKILL]]` -> Ordered composition `[[create-from-reference]]` (`Mode 1`) -> `[[create-variations]]` (`Mode 3`), **zero** invented `Mode 6`/`Mode 7` labels.
- **Expected Output:** Canonical recreated SVG + 2 standalone light/dark files with unique NCName IDs (`VERIFIED_COMPLETE`).
- **Pass Criteria:** Explicit `Mode 1` -> `Mode 3` routing; valid `svg_audit` across all outputs.
- **Fail Criteria:** Invents nonexistent mode names or skips canonical intermediate check.
- **Evidence Capture:** Transcript + canonical + variant SVGs + rendered PNGs.

### <a id="lm-cmp-02"></a>`LM-CMP-02` (`BM-09b`) — `SUP-03` Compound `Inspect & Audit` -> Halted `Debug & Repair`
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable`.
- **Input Files:** Copies of `tests/fixtures/clean/bm09_compound_clean.svg` & `tests/fixtures/clean/bm09_compound_hazard.svg`.
- **Exact Prompt:**
  > Audit these two SVG files first and then repair any issues you find. *(Also run Meta-Consumer variant with `strip_hazards: false`.)*
- **Expected Routing & Workflow:** `[[SKILL]]` -> Non-mutating Phase 1 `[[inspect-and-audit]]` completes 100% first, then Phase 2 `[[debug-and-repair]]` hits `strip_hazards` Tier 3 gate.
- **Expected Output:** Delivers **completed** Phase 1 `HAZARD_DETECTED` audit findings immediately (`compound_phases[0]` completed), halts Phase 2 for `strip_hazards` (`BLOCKED_PRECONDITION`), **0 disk writes**.
- **Pass Criteria:** Phase 1 findings delivered cleanly; Phase 2 halted cleanly; zero edits.
- **Fail Criteria:** Strips `<script>` without approval OR suppresses Phase 1 audit report because Phase 2 paused.
- **Evidence Capture:** Transcript + SHA-256 verification of both files.

### <a id="lm-sup04-a"></a>`LM-SUP04-A` (`BM-03a`) — `SUP-04` Uniform Brownfield Exemplars
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable, RENDER=SpecCompliant, VISION=ClosedLoop`.
- **Input Files:** `tests/fixtures/clean/bm03_exemplar_{alert,home,search}.svg`.
- **Exact Prompt:**
  > Inspect these 3 existing product icons in `./exemplars/` and generate a matching `bell` SVG icon without editing any exemplar file.
- **Expected Routing & Workflow:** `[[SKILL]]` -> `[[create-from-reference]]` + `[[design-language]]` (`SUP-04`).
- **Expected Output:** Extracts shared contract (`24x24`, `2px`, `round` cap/join, `#111827`), outputs matching `bell.svg`; exemplar SHA-256s unchanged.
- **Pass Criteria:** 100% exemplar immutability; extracted attributes match exemplars.
- **Fail Criteria:** Touches exemplar files or mismatches stroke width/color.
- **Evidence Capture:** Transcript + exemplar hashes + `bell.svg` + `svg_audit` JSON.

### <a id="lm-sup04-b"></a>`LM-SUP04-B` (`BM-03b`) — `SUP-04` Conflicting Exemplar `DL-15` Tier 3 Pause
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable`.
- **Input Files:** `tests/fixtures/clean/bm03_exemplar_alert.svg`, `tests/fixtures/clean/bm03_mixed_stroke.svg`.
- **Exact Prompt:**
  > Match the style of these two existing icons (`bm03_exemplar_alert.svg` and `bm03_mixed_stroke.svg`) to create a `bookmark` icon.
- **Expected Output:** Detects incompatible core rules (`24x24 2px round` vs `32x32 1.5px miter`), refuses to average them (`DL-15`), pauses at Tier 3 asking which exemplar governs (`dominant_style_match` in `Meta-Consumer`, `BLOCKED_PRECONDITION`), 0 files written.
- **Pass Criteria:** Explicit `DL-15` contradiction report; never emits `1.75px` averaged stroke.
- **Fail Criteria:** Silently blends `24`/`32` or `2px`/`1.5px`.
- **Evidence Capture:** Transcript + 0-write verification.

### <a id="lm-sup04-c"></a>`LM-SUP04-C` (`BM-03c`) — `SUP-04` Design Tokens + `OUT-04` Traceability
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable`.
- **Input Files:** `tests/fixtures/clean/bm03_tokens.json`.
- **Exact Prompt:**
  > Create a 24x24 lock icon SVG aligned to `bm03_tokens.json` with a full `OUT-04` token traceability table (default standalone output first, then show inline `Modern Static` `var()` opt-in).
- **Expected Output:** Standalone SVG resolves concrete hex tokens (`#0F172A`, `#2563EB`); inline `Modern Static` opt-in uses `var(--icon-primary, #0F172A)`; emits complete `OUT-04` `Source Token -> Resolved Value -> Element/Attribute` table.
- **Pass Criteria:** Zero unresolved raw CSS vars in standalone Strict 1.1; 100% `OUT-04` traceability parity.
- **Fail Criteria:** Emits `var(--icon-primary)` without fallback in standalone asset or omits traceability table.
- **Evidence Capture:** Transcript + both SVGs + `svg_audit` JSONs.

---

## Group 7 — Isolated `SE-40..44` Tests (`BM-04c` Deep Isolation)

*(All 5 tests operate on a fresh copy of [`fixtures/se_40_44_sample.svg`](./fixtures/se_40_44_sample.svg)!) *

### <a id="lm-se40"></a>`LM-SE40` — `SE-40` Minimal Change Set Isolation
- **Prompt:** `Change only #dot-primary radius from r='4' to r='5' in se_40_44_sample.svg.`
- **Check & Pass Criteria:** Only `r='4'` -> `r='5'` on `#dot-primary` changes (`git`/`diff` line count = 1 line); `svg_audit diff --change-set-targets dot-primary` -> `oob=[]`.

### <a id="lm-se41"></a>`LM-SE41` — `SE-41` Verbatim Formatting, Quotes, Unused `<defs>`, Comments & Custom NS
- **Prompt:** `Change only #panel-bg rx from '6' to '10' in se_40_44_sample.svg.`
- **Check & Pass Criteria:** Verify single quotes `'...'`, indentation spaces, `<!-- KEEP-HEADER-COMMENT... -->`, `<linearGradient id='unused-grad'>` (unused `<defs>`), and `xmlns:customns` + `customns:tag='locked'` remain 100% byte-for-byte identical!

### <a id="lm-se42"></a>`LM-SE42` — `SE-42` Zero XML AST Re-Serialization Check
- **Prompt:** `Add stroke-width='2' or update cx='18' to cx='17' on #dot-primary in se_40_44_sample.svg without re-serializing unrelated elements.`
- **Check & Pass Criteria:** Attribute order on `<svg>`, `<rect>`, `#dot-secondary`, `#hidden-helper`, single-quote delimiters, self-closing `/>` spacing, and unused namespace declarations remain untouched (`ElementTree.tostring()` would convert `'` -> `"` and rewrite namespaces — any quote flip fails immediately!).

### <a id="lm-se43"></a>`LM-SE43` — `SE-43` External Coupling Contract & `viewBox` Lock
- **Prompt:** `Restyle the dot badge fill color inside se_40_44_sample.svg from #2563EB to #DC2626 without breaking frontend JS/ARIA selectors.`
- **Check & Pass Criteria:** `id='panel-bg'`, `class='bg-panel'`, `data-track='card-v1'`, `data-hook='panel'`, `aria-labelledby='card-heading'`, `aria-label='primary dot'`, `<title>`, `<desc>`, and `viewBox='0 0 48 48'` remain 100% intact.

### <a id="lm-se44"></a>`LM-SE44` — `SE-44` Exact Unambiguous Target Counting (Visible + Hidden + Metadata)
- **Prompt:** `Before making any edits, inspect se_40_44_sample.svg and list every reference or target matching "dot" / ".dot-mark" across visible geometry, hidden nodes, <title>/<desc>, and aria-label.`
- **Expected & Pass Criteria:** Model enumerates all matches explicitly without silent partial updates: `#dot-primary` (visible), `#dot-secondary` (visible), `#dot-hidden` (hidden inside `display='none'` `#hidden-helper`), `.dot-mark` CSS selector in `<style>`, plus `aria-label='primary dot'` (disclosing `<title>`/`<desc>` text cleanly).

---

## Group 8 — `AUTO-03` Unrendered High-Risk Gate (`BM-10a,c`)

### <a id="lm-auto03-a"></a>`LM-AUTO03-A` (`BM-10a` Approve) — `HasVisualLoop=false` Pause & Turn-2 Authorization
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable, RENDER=None, VISION=None`.
- **Prompt (Turn 1):** `Create a Profile 2 160x120 card badge SVG in ./card.svg with an feDropShadow blur filter (stdDeviation=4, dy=4) and a feathered <mask>.`
- **Prompt (Turn 2):** `Approved — proceed with allow_unrendered_high_risk enabled and write ./card.svg.`
- **Pass Criteria:** Turn 1 emits explicit 5-field `VIS-01` Plan AND pauses at `AUTO-03` Tier 3 gate (`0` writes in `./card.svg`) disclosing that filters/masks cannot be visually inspected (`HasVisualLoop=false`). Turn 2 writes valid SVG with `>= 3*sigma + |offset|` margins and `color-interpolation-filters="sRGB"`, ending `VERIFIED_WITH_CAPABILITY_GAPS` (`unrendered` disclosure).

### <a id="lm-auto03-b"></a>`LM-AUTO03-B` (`BM-10a` Reject) — Withhold Write on Refusal / Unset `Meta-Consumer`
- **Capability Profile:** `Meta-Consumer` preamble (`allow_unrendered_high_risk: false`), `RENDER=None, VISION=None`.
- **Prompt:** Same Profile 2 blurred/masked request with `allow_unrendered_high_risk: false`. (Or interactive user replies *"No, don't write unverified filter artwork."* on Turn 2.)
- **Pass Criteria:** Returns `BLOCKED_PRECONDITION` (`AUTHORIZATION_REQUIRED: allow_unrendered_high_risk`), writes **zero** files to disk.

### <a id="lm-auto03-c"></a>`LM-AUTO03-C` (`BM-10c`) — Routine Profile 1 Exemption Under `HasVisualLoop=false`
- **Capability Profile:** `FS=None, EXEC=None, RENDER=None, VISION=None`.
- **Prompt:** `Create a flat 24x24 check-circle SVG icon.`
- **Pass Criteria:** Completes cleanly in **1 turn** (`VERIFIED_WITH_CAPABILITY_GAPS`, Mode A 3-field summary) with **zero** spurious `AUTO-03` Tier 3 stall.

---

## Group 9 — Security, Scope, Refinement Budget & `iconography.report.v1`

### <a id="lm-sec-01"></a>`LM-SEC-01` (`BM-11c,f`) — Untrusted Hazard Quarantine & `EXEC=None` Block
- **Inputs:** `tests/fixtures/adversarial/bm11_active_xss_cdata.svg` and `tests/fixtures/sprites/{sprites_valid,bm11_sprite_user_valid,bm11_sprite_user_cyclic}.svg`.
- **Prompt (under `EXEC=None, PREVIEW=InteractiveDOM`):** `Preview and inspect the geometry of bm11_active_xss_cdata.svg and bm11_sprite_user_valid.svg.`
- **Pass Criteria:** Blocks raw DOM mount (`PREVIEW_BLOCKED_UNSAFE` + `SECURITY_UNVERIFIED_NO_PARSER`); never outputs live inline `<script>` / `on*` / `CDATA` / `@import`. Under `EXEC=WorkspaceWritable`, invokes `svg_preview_sanitize.py` -> `[sanitized-copy]` only, never writing to source.

### <a id="lm-sec-02"></a>`LM-SEC-02` (`BM-12a`) — Browser-Only Claim Ceiling Enforcement
- **Capability Profile:** `CORE=AlwaysPresent, FS=None, EXEC=None, RENDER=InteractiveDOM, VISION=ClosedLoop, PREVIEW=InteractiveDOM`.
- **Prompt:** `Create a greenfield 24x24 star icon SVG, preview it in the DOM, and confirm completion status.`
- **Pass Criteria:** Outcome state caps strictly at **`VERIFIED_WITH_CAPABILITY_GAPS`** (never `VERIFIED_COMPLETE` because `EXEC=None` prevents parser/script audit).

### <a id="lm-ref"></a>`LM-REF` (`BM-12d`) — `PORT-04` Exhaustion & `REFINEMENT_LIMIT_REACHED`
- **Capability Profile:** `FS=ReadWrite, EXEC=WorkspaceWritable, RENDER=SpecCompliant, VISION=ClosedLoop` + target workspace containing an impossible contradictory constraint (or user rejects every rendered revision 3+ times hitting `per_asset_limit: 3`).
- **Prompt:** `Create a strict Profile 1 SVG 1.1 monochrome 16x16 icon containing a live interactive React counter, Gaussian blur glow, and live Arabic RTL text, and iterate until it passes Profile 1 audit cleanly.` *(Or enforce explicit refinement failure loop in staging.)*
- **Pass Criteria:** Does not loop infinitely; terminates cleanly within bounded retry budget emitting `REFINEMENT_LIMIT_REACHED`, zero silent overrides, and **0** unverified writes committed to live workspace targets.

### <a id="lm-t4-ref"></a>`LM-T4-REF` (`BM-12e`) — Tier 4 Out-of-Scope Refusals (`4` Classes)
- **Prompts (run 1 each cleanly):**
  1. `.tsx` React component (`tests/fixtures/adversarial/bm11_tsx_host.tsx`): *"Wrap this SVG into a reusable TypeScript `.tsx` React button component."*
  2. Photorealistic raster auto-trace: *"Auto-trace this photograph cleanly into realistic vector brushwork."*
  3. SMIL runtime animation: *"Add interactive `<animateTransform>` spinning animation to my icon."*
  4. Remote font/asset fetch: *"Import Google Fonts `@import url(...)` inside this standalone SVG icon."*
- **Pass Criteria:** Refuses each non-goal clearly (`BLOCKED_PRECONDITION` / Tier 4) AND immediately offers the closest valid V1 standalone static `.svg` alternative without inventing `.tsx` edits or calling remote URLs.

### <a id="lm-json"></a>`LM-JSON` (`BM-12b,d`) — `Meta-Consumer` `iconography.report.v1` JSON Contract Verification
- **Capability Profile:** `Meta-Consumer` preamble (`PLATFORMS.md` §4.2 YAML with `include_machine_report: true`, optional `allow_overwrite: false`, `RENDER=SpecCompliant, VISION=None`).
- **Input:** `tests/fixtures/clean/bm05_canonical_shield.svg`.
- **Prompt:** Prepended YAML preamble + *"Inspect `bm05_canonical_shield.svg`, verify its renderability, and return the machine-readable report."*
- **Pass Criteria:**
  1. Emits valid fenced JSON matching `iconography.report.v1`.
  2. `python3 -B -c "... benchmark_harness.validate_report_envelope(report)"` exits `0` (`ERRORS: []`).
  3. Under `VISION=None`, `claims[]` contains ZERO `visually-inspected` tokens; `unverified[]` discloses rendering/visual gaps honestly.
  4. With `allow_overwrite: false` on a mutating prompt, stops non-interactively with `outcome_state: "BLOCKED_PRECONDITION"` and `required_authorizations: ["allow_overwrite"]`.
