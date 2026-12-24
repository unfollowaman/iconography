# ICONOGRAPHY — Targeted Phase 3E Remediation Prompt (F-01 / F-02)

**Authorization:** Owner-approved, narrowly scoped remediation of Phase 3E findings F-01 and F-02 only.  
**Repository:** `https://github.com/unfollowaman/iconography`  
**Branch:** Continue using the established owner-approved `main` workflow.  
**Scope:** Targeted defect analysis, minimal fixes where supported by existing approved behavior, regression tests, and focused re-verification.  
**Not authorized:** Broad refactoring, new features, Phase 4, benchmark-driver implementation for F-03, release publication, release tags, or self-approval.

---

## 1. Mission and constraints

The owner has explicitly authorized remediation work for:

- **F-01 (Low):** A trailing-space filename such as `trailing_space.svg ` bypasses `svg_stage.py` validation. The Phase 3E report traces this to `svg_audit.validate_lexical_path()` and `check_extension_allowed()` calling `raw_path.strip()` before `_has_windows_reserved_component()`.
- **F-02 (Low):** Sprite-sheet and baseline-policy inconsistencies:
  - `bm11_sprite_user_valid.svg` and `bm11_active_xss_cdata.svg` require `--baseline modern` because strict11 default flags `BARE_HREF_IN_STRICT11`.
  - `bm12_symbol_sheet.svg` triggers root `ENG-02 MISSING_VIEWBOX`.
  - BM-07c and BM-11f results differ between `--baseline modern` and `auto`.
- **F-03 (Medium coverage gap):** Harness currently validates and dry-runs; live LLM/renderer execution drivers are absent. **F-03 is explicitly outside this assignment. Do not implement or modify the harness to address F-03.**

This assignment is a tightly bounded maintenance task. First establish intended behavior from existing approved sources. Do not guess a policy merely to make fixtures pass.

## 2. Protected project invariants

Preserve:
- Frozen `SPECIFICATION.md` byte-for-byte. Expected SHA-256:

  `2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`

- Layer A Universal Core architecture and its 13-file / 2,890-line ceiling.
- `SKILL.md` 250-line ceiling.
- Three-layer architecture: Layer A tool-neutral, Layer B optional standard-library utilities, Layer C adapters/distribution.
- Existing CLI contracts, JSON envelopes, stable error tokens, exit codes, and documented safety behavior except where a minimal correction is strictly required and documented.
- All approved owner decisions, licensing, clean-room fixture policy, and packaging policy.
- No Horizon/private assets or third-party assets in tests.
- No unrelated changes to Phase 3A scripts/tests or Phase 3B–3D files.

Do not change `SPECIFICATION.md`, owner decision records, benchmark thresholds, unratified heuristics, or license.

## 3. Mandatory preflight

Before editing:

1. Inspect current repository state, working tree, branch/HEAD if `.git` exists, and runtime/platform.
2. Read the Phase 3E report:
   `docs/architecture/validation/PHASE_3E_INTEGRATED_VERIFICATION_REPORT.md`
3. Read the Phase 3A closure report and exact expected hashes:
   `docs/architecture/validation/PHASE_3A_FINAL_CLOSURE_REPORT.md`
4. Read approved specification sections and existing references governing:
   - lexical path validation;
   - Windows reserved names and trailing dots/spaces;
   - extension allowlists;
   - strict SVG 1.1 vs Modern Static baselines;
   - sprite sheets, `<symbol>`, `viewBox`, and `ENG-02`;
   - `auto` baseline selection.
5. Inspect exact F-01/F-02 fixtures, their manifest entries, benchmark cases, and current expected outcomes.
6. Capture SHA-256 hashes of all relevant files before editing.
7. Confirm fixture hashes before any test execution.

If `.git` is absent, continue using the established AI Studio workflow. Do not initialize Git, fabricate commits, or ask the owner to use a terminal. Do not attempt remote synchronization.

## 4. F-01 — trailing-whitespace path validation

### 4.1 Reproduce before fixing

Create isolated temporary test cases for:
- `trailing_space.svg `
- `trailing_dot.svg.`
- ordinary `valid.svg`
- leading/trailing whitespace in path components
- Windows reserved device stems with and without extensions
- reserved stems followed by spaces/dots
- nested path components containing invalid names
- mixed separators where supported
- Unicode whitespace if the existing contract addresses it

Reproduce the reported bypass using the actual staging/audit entry points. Record exact command, input path, exit code, JSON/error token, and whether any file was written.

### 4.2 Determine intended semantics

Inspect the existing specification and implementation. Distinguish:
- trimming user-entered path text for parsing;
- validating the actual filesystem path;
- Windows path normalization behavior;
- extension validation;
- reserved-component detection.

Do not globally trim or silently rewrite a filesystem path if doing so changes the target. Validation must apply to the path that will actually be used for filesystem operations.

### 4.3 Minimal remediation

Implement the smallest safe correction so invalid trailing-space/trailing-dot/reserved components cannot bypass validation through prior trimming.

Requirements:
- Fail closed for unsafe path components.
- Do not silently transform an unsafe path into a different valid path.
- Preserve acceptance of ordinary valid paths.
- Preserve existing error-envelope and CLI behavior where possible.
- Keep checks consistent across lexical validation and extension validation.
- Avoid introducing platform-specific false positives on valid POSIX paths unless the approved cross-platform contract requires them.
- Preserve TOCTOU and staging protections.
- Do not weaken symlink/junction or canonical-path defenses.

If the approved contract does not establish how a particular Unicode or platform-specific edge case should behave, record it rather than inventing policy.

### 4.4 Regression tests

Add focused tests proving:
- The exact reported `trailing_space.svg ` case is rejected.
- Trailing-dot variants are handled according to the approved contract.
- Reserved Windows device components cannot bypass checks after normalization.
- Ordinary valid filenames remain accepted.
- No output file is created or overwritten on rejection.
- Error status/token and exit code remain contract-compliant.
- Related staging/audit call paths enforce consistent validation.

Run relevant tests as unprivileged user where possible.

## 5. F-02 — sprite-sheet and baseline-policy resolution

F-02 may represent a fixture defect, a test invocation defect, a validator defect, or an ambiguity in existing policy. Determine which before editing.

### 5.1 Inspect the evidence

Inspect:
- `bm11_sprite_user_valid.svg`
- `bm11_active_xss_cdata.svg`
- `bm12_symbol_sheet.svg`
- their fixture manifest metadata and provenance
- BM-07c and BM-11f case definitions
- any related BM-12 cases
- `svg_audit.py` handling of `--baseline strict11`, `--baseline modern`, and `--baseline auto`
- `ENG-02` implementation and documentation
- existing sprite/symbol-sheet design guidance
- Phase 3A and Phase 3D reports and approved specification text

Record exact findings, including root element, namespaces, href/xlink usage, viewBox, and the precise audit errors. Do not rely only on fixture filenames or previous report summaries.

### 5.2 Required policy analysis

Answer these questions from existing approved project sources:

1. Is a root `<svg>` required to have a `viewBox` under the applicable approved baseline?
2. Is an SVG whose root contains `<symbol>` definitions but no root `viewBox` an intentionally supported sprite-sheet form?
3. If supported, what exact structural conditions distinguish a valid symbol sprite sheet from an invalid/missing-viewBox document?
4. Should `--baseline auto` select Modern Static for these fixtures, or should it preserve strict11 behavior unless a specific feature requires modern mode?
5. Are bare `href` attributes permitted in Modern Static and disallowed in Strict SVG 1.1 as currently implemented?
6. Are the current fixture expectations wrong, or is the validator behavior inconsistent with approved policy?

Do not assume that a fixture named `valid` is necessarily valid. Verify its actual content and the approved contract.

### 5.3 Decision boundary

- If the existing frozen specification and approved references unambiguously define the expected behavior, implement the smallest correction consistent with them.
- If they unambiguously establish that the fixtures or benchmark invocations are wrong, correct only the relevant synthetic fixture metadata/case expectation and document why. Do not alter the frozen spec.
- If the approved sources are ambiguous or contradictory, **do not silently choose a new product policy**. Produce a concise decision record with:
  - competing interpretations;
  - exact supporting passages/files;
  - security and compatibility implications;
  - recommended option;
  - exact behavior and tests that would change.
  Stop F-02 behavior changes pending owner decision. F-01 remediation and its tests may still be completed.

Do not weaken strict11 validation, suppress `ENG-02`, or add a broad `<symbol>` exemption simply to make the benchmark pass.

### 5.4 F-02 regression coverage

Where the approved policy is clear, add/update focused tests for:
- Strict11 behavior on bare `href`.
- Modern Static behavior on bare `href`.
- `auto` baseline selection and reporting.
- A valid symbol sprite sheet, if supported by approved policy.
- An invalid root SVG missing `viewBox`.
- A root `<symbol>` document with malformed/unsafe content.
- Active content inside CDATA/style/text contexts.
- External references and unsafe hrefs in symbol definitions.
- Cyclic and valid sprite references.
- Stable JSON envelope, error tokens, and exit codes.

Ensure the sanitizer and audit utility agree on safety policy. Do not let Modern Static mode bypass active-content, external-resource, or structural safety checks.

## 6. Scope control and files

Likely relevant files include:
- `iconography/scripts/svg_audit.py`
- `tests/test_svg_audit.py`
- `tests/fixtures/` only if F-02 evidence proves a fixture or manifest correction is needed
- `tests/cases/` only if an approved benchmark invocation/expectation is demonstrably incorrect
- focused validation evidence under `docs/architecture/validation/`

Do not modify other Phase 3A scripts unless a direct dependency is proven and the change is essential. Do not modify Layer A, packaging, benchmark harness, platform adapters, or unrelated tests.

Before changing any additional file, document why it is necessary. Keep patch minimal.

## 7. Verification requirements

After remediation:
1. Run all focused F-01/F-02 tests.
2. Run the complete Layer B regression suite.
3. Run the benchmark harness validation and dry-run.
4. Execute affected BM-07/BM-11/BM-12 subcases that can run offline.
5. Re-run the exact original reproductions and verify expected behavior.
6. Re-run relevant non-root permission/rollback tests.
7. Verify no fixture hash drift except for explicitly approved synthetic fixture corrections; record old/new hashes and rationale.
8. Verify all unaffected Phase 3A file hashes remain identical.
9. Verify frozen `SPECIFICATION.md` hash remains identical.
10. Run static syntax/import checks and confirm standard-library-only/offline constraints.
11. Inspect diff for unrelated modifications, generated files, secrets, and temporary artifacts.
12. Re-run relevant tests after any final edit.

Do not claim Windows/macOS native qualification, renderer qualification, live LLM behavior, or vendor-platform tests. Those remain separate external validation tasks.

## 8. Evidence and reporting

Update the Phase 3E evidence report or create a linked focused remediation report under:

`docs/architecture/validation/`

Use a clear name such as:

`PHASE_3E_F01_F02_REMEDIATION_REPORT.md`

Report:
- Owner authorization and exact scope.
- Preflight repository/runtime state.
- F-01 reproduction, root cause, patch, and regression tests.
- F-02 source-policy analysis and final disposition.
- Files changed and reasons.
- Before/after hashes for every changed file.
- Frozen specification hash before/after.
- Phase 3A hashes before/after, explaining the explicitly authorized changes to any protected files.
- Exact test commands and actual totals.
- BM-07/BM-11/BM-12 affected results.
- Fixture hash changes, if any.
- Remaining limitations and external blocked checks.
- F-03 explicitly unchanged/out of scope.
- Release status: no release/tag/publish occurred.
- Recommendation for owner review.

Update `PHASE_3_ENTRY_READINESS_CHECKLIST.md` only if necessary to keep status accurate. Do not claim unconditional Phase 3E PASS merely because F-01/F-02 were addressed.

## 9. Prohibited actions

- Do not edit frozen `SPECIFICATION.md`.
- Do not alter owner decisions or ratify unapproved thresholds.
- Do not implement F-03 benchmark execution drivers.
- Do not perform broad refactors or introduce dependencies.
- Do not weaken strict SVG 1.1 or active-content security.
- Do not use non-synthetic/private assets.
- Do not publish a GitHub Release or create a release tag.
- Do not start Phase 4.
- Do not self-approve Phase 3E.
- Do not fabricate native Windows/macOS, renderer, LLM, Git, or live platform evidence.

## 10. Final handoff

Return a concise but complete report with:

1. F-01 status: reproduced, fixed/not fixed, tests, evidence.
2. F-02 status: policy source, decision, implementation or owner decision required.
3. Exact files changed.
4. Full regression totals and affected benchmark results.
5. Frozen spec and unaffected Phase 3A hash verification.
6. Remaining external blockers and F-03 status.
7. Any owner decision still required.
8. Recommendation for next step.

**Complete F-01 safely. Resolve F-02 only to the extent supported by existing approved policy. If policy is ambiguous, stop and ask for the specific owner decision rather than inventing behavior.**
