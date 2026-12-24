# ICONOGRAPHY — Complete Phase-wise Development, Verification, and Release Plan

**Project:** ICONOGRAPHY  
**Repository:** https://github.com/unfollowaman/iconography  
**Owner:** Aman Modi  
**License:** MIT  
**Plan status:** Working roadmap for owner review; this document does not itself authorize implementation, release, or a new phase.  
**Current recorded state:** Phase 1, Stage 0, and Phase 2 closed; Phase 3A accepted; Phase 3B, 3C, and 3D implemented; Phase 3E conditionally passed; targeted F-01/F-02 remediation reported complete. External verification and final owner acceptance remain outstanding.

---

## 1. Purpose of this plan

This document is the operational roadmap for completing ICONOGRAPHY from its current state through release and a proposed post-release evolution cycle.

It explains:

- what each phase is responsible for;
- what work must be performed;
- the order in which work should happen;
- what evidence must be collected;
- how to handle failures and ambiguous requirements;
- what must not be changed;
- the exit criteria for each phase;
- which activities require explicit owner authorization.

This is a project execution plan, not permission to begin every listed activity. Existing phase gates and owner approvals remain controlling. A phase may begin only when its entry conditions are satisfied and the owner has authorized it.

## 2. Product definition and non-negotiable architecture

ICONOGRAPHY is a general-purpose, local-first, agentic SVG engineering skill. It is not a SaaS product, web application, browser editor, dashboard, or React/Vite workbench.

### 2.1 Three-layer architecture

| Layer | Responsibility | Requirements |
|---|---|---|
| Layer A — Universal Core | Tool-neutral skill instructions, workflows, and reference knowledge | Must work without Python, external CLIs, vendor-specific assumptions, or runtime dependencies |
| Layer B — Enhanced Execution | Optional Python standard-library utilities | Must be optional, offline-capable, fail-closed, and must not be required for basic Layer A use |
| Layer C — Platform Adapters & Distribution | Platform installation guidance, adapters, packaging, and release artifacts | Must accurately distinguish documented compatibility from live-tested support |

Users should be able to download and install the skill and use it without needing GitHub for ordinary operation. GitHub is the source, development, and distribution location—not a runtime dependency.

### 2.2 Primary modes

1. Create from Reference.
2. Modify Existing SVG.
3. Create Variations.
4. Batch Generation.
5. Debug & Repair.

### 2.3 Supporting capabilities

- SUP-01 — Optimize.
- SUP-02 — Inspect & Audit.
- SUP-03 — Compound Execution Routing.
- SUP-04 — Brownfield Exemplar Extraction & Design-Token Alignment.

### 2.4 Explicit exclusions

- Animation authoring.
- Automatic raster-to-vector tracing.
- Turning ICONOGRAPHY into a web app or SaaS.
- Making Python mandatory for the Universal Core.
- Claiming platform support without evidence.
- Introducing third-party assets into the clean-room benchmark corpus without clearance.

---

## 3. Current project baseline

### 3.1 Completed and accepted work

| Work | Recorded status | Notes |
|---|---|---|
| Phase 1 — Specification | Closed | `SPECIFICATION.md` v2.0 frozen |
| Stage 0 — Foundation | Closed | Initial architecture and conflicts reconciled |
| Phase 2 — Architecture and preparation | Closed | Requirements, decisions, prototypes, readiness |
| Phase 3A — Layer B | Accepted | Python utilities and security tests |
| Phase 3B — Layer A | Implemented | 13 Markdown files; reported 784 lines |
| Phase 3C — Layer C | Implemented | Documentation, adapters, build tool, bundles |
| Phase 3D — Benchmark suite | Implemented | 34 synthetic fixtures, 12 cases, 45 subcases |
| Phase 3E — Integrated verification | Conditional pass | Linux checks completed; external checks remain |
| F-01 remediation | Reported complete | Trailing-space/reserved-name path validation |
| F-02 remediation | Reported complete | Symbol sprite-sheet exemption and baseline case metadata |

### 3.2 Important baseline values

- Frozen specification: `SPECIFICATION.md`
- Expected SHA-256:

  `2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359`

- Phase 3A closure suite: 59 tests, 55 passed, 0 failed, 4 platform-gated skips before the targeted remediation.
- After F-01/F-02 remediation: 61 tests, 57 passed, 0 failed, 4 Windows/macOS skips, as reported by the implementation environment.
- Benchmark corpus: 34 B2 synthetic fixtures, 12 benchmark cases, 45 subcases.
- Layer A: 13 Markdown files, reported 784 lines against a 2,890-line ceiling.
- `SKILL.md`: reported 74 lines against a 250-line ceiling.
- Full ZIP and lite bundle are generated artifacts; `dist/` must remain excluded from normal Git tracking.
- No release tag or public release has been authorized.

### 3.3 Important repository workflow constraint

The established working workflow is Google AI Studio web UI for implementation, followed by the GitHub UI for review/synchronization. Do not instruct the owner to use local Antigravity, PowerShell, or terminal commands.

Repository branch instructions have appeared in different project records. Before any repository mutation, inspect the current repository state and the latest explicit owner-approved branch instruction. Do not infer that a missing `.git` directory means remote synchronization failed. Do not initialize Git, change branches, force-push, or rewrite history without explicit authorization.

The established release constraints include:
- MIT License.
- Copyright holder Aman Modi, 2026.
- Clean-room B2 synthetic benchmark fixtures only.
- Ignore generated `dist/`, caches, bytecode, and environment files.
- Publish ZIP/lite bundles as GitHub Release assets rather than tracking generated `dist/` artifacts in the source tree.

---

# PART I — REMAINING PHASE 3 WORK

## 4. Phase 3E — External verification and final integrated closure

**Status:** Conditional pass; targeted F-01/F-02 remediation reported complete.  
**Purpose:** Establish that the integrated product works beyond the Linux implementation environment and that documented platform claims are supported by evidence.

Phase 3E is not complete merely because the Linux test suite passes. Native operating-system behavior, actual SVG rendering, live agent behavior, and real platform installation/invocation need independent evidence.

### 4.1 Entry conditions

Before starting the remaining Phase 3E work:

1. Review `PHASE_3E_INTEGRATED_VERIFICATION_REPORT.md`.
2. Review `PHASE_3E_F01_F02_REMEDIATION_REPORT.md`.
3. Inspect the actual code diff and test diff for the F-01/F-02 changes.
4. Confirm the frozen specification hash remains unchanged.
5. Confirm the previously protected Phase 3A files are unchanged except for explicitly authorized F-01 changes to `svg_audit.py` and its related tests.
6. Confirm no unrelated Phase 3B/3C/3D files changed.
7. Confirm all benchmark fixture hashes remain stable unless a specifically justified and approved fixture correction is documented.
8. Record the actual repository branch/worktree state. If the AI Studio environment has no `.git`, record Git verification as unavailable—not passed.
9. Confirm owner authorization for the external verification assignment.

### 4.2 Workstream 3E.1 — Native Windows verification

**Objective:** Verify Windows-specific path, filesystem, permission, and packaging behavior on a genuine Windows environment.

Required checks:

- NTFS path handling and canonicalization.
- Trailing spaces and trailing dots.
- Reserved Windows device names, including names with extensions and deceptive suffixes.
- Case-insensitive path collisions.
- Alternate separators and drive-qualified paths.
- Junctions and symlink behavior.
- Reparse-point and path-escape defenses.
- ACL-denied writes and cleanup behavior.
- Multi-file `atomic-all` commit rollback.
- Staging and preview cleanup behavior after failures.
- ZIP creation and extraction parity.
- Stable package paths and expected file inventory.
- Windows-specific tests previously skipped in Linux.

Procedure:

1. Use a native Windows runner or maintainer-controlled Windows CI.
2. Record Windows version, filesystem, Python version, and account privilege level.
3. Run the complete Layer B suite.
4. Run explicit adversarial path cases.
5. Run permission-denial and rollback tests under a non-administrator account where practical.
6. Rebuild the ZIP and lite bundle using the approved build tool.
7. Compare output manifests and checksums with the Linux reproducible-build outputs. Explain any expected platform-specific metadata differences.
8. Preserve logs and machine-readable results.

Pass criteria:

- No path escape or reserved-name bypass.
- No partial output after a failed atomic commit.
- Cleanup remains bounded to the authorized directories.
- All required Windows-specific tests pass.
- Packaging behavior is deterministic according to the documented policy.

If any test fails, classify the failure as product defect, test defect, environment limitation, or specification ambiguity. Do not silently skip a failing test.

### 4.3 Workstream 3E.2 — Native macOS verification

**Objective:** Verify APFS and macOS filesystem behavior on a genuine macOS environment.

Required checks:

- APFS case sensitivity/case preservation behavior.
- Unicode normalization and canonical path behavior.
- `/var` and `/private/var` path relationships.
- Symlinks and path traversal.
- Permission-denied writes.
- Multi-file rollback and cleanup.
- Temporary directory and sentinel handling.
- ZIP reproducibility and extraction.
- Platform-gated macOS tests previously skipped in Linux.

Procedure:

1. Use a native macOS runner or maintainer-controlled CI.
2. Record macOS version, APFS configuration, Python version, and account privilege level.
3. Run the complete Layer B suite.
4. Run explicit Unicode/canonicalization and symlink probes.
5. Run non-root permission-denial and rollback checks.
6. Rebuild distribution artifacts and compare their manifests/checksums.
7. Archive logs and test output.

Pass criteria:

- No path escape or unintended aliasing.
- No partial commit after a failed transaction.
- Cleanup does not escape its authorized root.
- All required macOS-specific tests pass.
- Any unavoidable platform-specific differences are documented and approved.

### 4.4 Workstream 3E.3 — External SVG renderer verification

**Objective:** Verify actual rendered output, not merely XML structure or sanitizer acceptance.

Candidate renderers include:
- resvg;
- Inkscape or `rsvg-convert`;
- Chromium/Chrome where browser rendering is relevant.

Use only available, version-pinned, documented renderers. Do not claim renderer coverage when a renderer was absent or its run failed.

Required checks:

1. Render the clean fixture corpus.
2. Render representative fixtures from every benchmark category.
3. Render modified SVGs and compare them with expected output.
4. Verify `viewBox`, aspect ratio, dimensions, clipping, transforms, text, gradients, filters, masks, symbols, and sprite references.
5. Verify external-resource and active-content defenses.
6. Check for visual corruption caused by sanitization.
7. Run ClosedLoop visual comparisons where the approved benchmark design requires them.
8. Record renderer version, operating system, invocation, output dimensions, and artifact hashes.

Pass criteria:

- No unexplained rendering failures.
- No critical visual corruption in supported constructs.
- Sanitized output remains safe and renders as expected.
- Any renderer-specific limitations are explicitly documented.

Do not invent a pixel-SSIM threshold or other cutoff. Use only thresholds that have been formally ratified. If no threshold is approved, report measurements as informational and ask the owner to ratify a criterion before using it as a pass/fail gate.

### 4.5 Workstream 3E.4 — Live LLM behavioral evaluation

**Objective:** Verify that the Universal Core instructions cause an agent to follow the intended workflows in actual conversations.

This is distinct from static Markdown linting.

Test all five primary modes:

- Create from Reference.
- Modify Existing SVG.
- Create Variations.
- Batch Generation.
- Debug & Repair.

Test supporting capabilities:

- Optimize.
- Inspect & Audit.
- Compound Execution Routing.
- Brownfield Exemplar Extraction & Design-Token Alignment.

For each test:

1. Prepare a controlled prompt and clean-room input.
2. State the expected mode and expected workflow decisions.
3. Execute against the intended live LLM/agent environment.
4. Capture the model's plan, questions, output, and self-report.
5. Independently inspect the generated SVG and run the appropriate audit.
6. Check preservation requirements for modification tasks.
7. Check that the model does not claim a render, test, or platform action it did not perform.
8. Record failure modes and reproducibility.

Evaluate:

- Correct capability/mode selection.
- Appropriate clarification behavior.
- Correct reference analysis.
- Design fidelity and visual coherence.
- SVG structural correctness.
- Preservation of unrelated content.
- Accessibility and text handling where relevant.
- Security and external-resource handling.
- Honest reporting and evidence quality.
- Appropriate use of optional Layer B utilities without making them mandatory.

Do not treat a model's self-reported success as independent verification. Inspect outputs and preserve test evidence.

### 4.6 Workstream 3E.5 — Live platform installation and invocation

**Objective:** Verify real installation and execution on the platforms documented in `PLATFORMS.md`.

Platform matrix includes the previously documented targets, such as:

- Claude.ai.
- Claude Platform API.
- Claude Code.
- OpenAI Codex.
- ChatGPT Web and Mobile.
- Google Antigravity.
- Google Gemini Apps Skills.
- Google Gemini Apps Gems.
- Any other platform explicitly listed in the current platform matrix.

For each platform:

1. Confirm current official installation requirements.
2. Use the exact package/artifact intended for that platform.
3. Install using the platform's actual supported mechanism.
4. Invoke at least one representative task from each relevant mode where practical.
5. Verify that Layer A works without Python.
6. Verify optional Layer B behavior only where that platform supports the required execution.
7. Record exact platform/app version, date, package hash, installation method, and result.
8. Capture limitations and errors.
9. Update `PLATFORMS.md` accurately.

Use status labels consistently:

- `TESTED`: actual live installation and invocation passed.
- `TESTED_WITH_LIMITATIONS`: live test completed, limitations recorded.
- `DOCS_VERIFIED_NOT_LIVE_TESTED`: documentation checked, no live execution.
- `BLOCKED`: attempted or planned but blocked by missing access/capability.
- `NOT_TESTED`: no test performed.

Do not use `Supported`, `Verified`, or `Tested` as marketing claims without matching evidence.

### 4.7 Workstream 3E.6 — Benchmark completion and F-03 disposition

**Current F-03 status:** The benchmark harness validates fixtures and cases and can produce a dry-run plan. It does not provide live LLM or renderer execution drivers. F-03 was explicitly excluded from the F-01/F-02 remediation assignment.

Proceed as follows:

1. Keep the current harness behavior unchanged during external verification unless separately authorized.
2. Run all deterministic offline benchmark subcases that are executable in the approved environment.
3. Run renderer-dependent cases only when a qualified renderer is available.
4. Run LLM-dependent cases only through the approved live evaluation environment.
5. Distinguish `IMPLEMENTED`, `STATICALLY_CHECKED`, `NOT_RUN`, `BLOCKED`, and `PASSED`.
6. Do not report an entire benchmark case as passed when only selected subcases ran.
7. Produce a subcase-level execution matrix.
8. If a live execution driver is desired, create a separate proposal with scope, architecture, risks, and tests; wait for owner authorization before implementing it.

### 4.8 Workstream 3E.7 — Repository and artifact integrity

Required checks:

- Verify the intended branch and worktree state.
- Verify no unapproved tracked changes.
- Verify the frozen specification hash.
- Verify approved owner decisions and licensing.
- Verify all 13 Layer A files and their line limits.
- Verify no generated `dist/` artifacts are tracked.
- Verify `.gitignore` coverage for `.DS_Store`, `Thumbs.db`, caches, bytecode, environment files, temporary files, and generated distribution files.
- Verify package contents and sorted archive entries.
- Rebuild artifacts independently and compare checksums.
- Verify no secrets, temporary files, private assets, or unrelated files are included.
- Verify the ZIP and lite bundle can be extracted/read and contain the expected license and metadata.

If Git metadata is unavailable, record Git-specific checks as `NOT_RUN` or `BLOCKED`. Never fabricate a clean worktree result.

### 4.9 Phase 3E final report

Create or update:

`docs/architecture/validation/PHASE_3E_FINAL_EXTERNAL_VERIFICATION_REPORT.md`

Include:

- Scope and authorization.
- Environment inventory.
- Windows results.
- macOS results.
- Renderer results.
- Live LLM results.
- Platform installation matrix.
- Benchmark subcase matrix.
- Repository and package integrity.
- F-01/F-02 remediation references.
- Remaining findings and their severity.
- Deviations from the plan.
- Exact commands/actions and test totals.
- Evidence references and artifact hashes.
- Explicit release recommendation.

### 4.10 Phase 3E exit gate

Phase 3E can be recommended for owner acceptance only when:

- F-01 and F-02 have been independently reviewed and accepted.
- All required Linux regression checks pass.
- Required native Windows and macOS checks pass or have an explicit owner-approved disposition.
- Required renderer checks pass or have an explicit owner-approved limitation.
- Live LLM behavior has been evaluated or explicitly dispositioned.
- Platform support claims match actual evidence.
- Benchmark statuses are accurate at subcase level.
- Frozen specification and protected decisions remain intact.
- No unresolved Critical/High issue remains.
- Medium/Low findings are closed or explicitly accepted with rationale.
- Final report is complete and independently reviewable.

**Owner action required:** Explicitly accept Phase 3E. A report saying `PASS` or `CONDITIONAL_PASS` is not owner acceptance.

---

## 5. Phase 3F — Release-candidate preparation

**Status:** Proposed next stage; not yet authorized.  
**Purpose:** Turn the verified source tree into a reproducible, reviewable release candidate.

### 5.1 Entry conditions

- Phase 3E accepted by the owner.
- No unresolved release-blocking findings.
- Platform support matrix reviewed.
- Final implementation and test changes reconciled.
- Owner authorizes release-candidate preparation.

### 5.2 Workstream 3F.1 — Source-tree audit

Inspect:

- Root README and installation instructions.
- `iconography/SKILL.md`.
- All Layer A references and workflows.
- Layer B scripts and tests.
- Layer C platform documentation.
- `LICENSE` and `iconography/LICENSE.txt`.
- `CHANGELOG.md`.
- `PLATFORMS.md`.
- Build scripts and packaging metadata.
- Benchmark documentation and fixture provenance.
- Validation reports and owner decisions.

Check:

- No stale instructions or retired terminology.
- No unsupported platform claims.
- No broken internal or external documentation links.
- No contradictory CLI examples.
- No accidental runtime dependency in Layer A.
- No private or uncleared fixture assets.
- License and copyright details are consistent.

### 5.3 Workstream 3F.2 — Release version and change log

1. Propose a version number consistent with the actual maturity and compatibility state.
2. Identify user-visible changes since the previous baseline.
3. Separate features, fixes, security changes, compatibility notes, and known limitations.
4. Do not describe untested behavior as supported.
5. Include migration or installation notes if required.
6. Have the owner approve version and release notes.

Do not invent a versioning policy if one has not been ratified. Present a recommendation for approval.

### 5.4 Workstream 3F.3 — Reproducible package build

Build the approved artifacts:

- Full ZIP bundle.
- Lite Markdown bundle.
- `CHECKSUMS.sha256`.
- `BUILD_MANIFEST.json`.

Requirements:

- Use the approved standard-library-only build tool.
- Preserve the approved non-silent lite-bundle fallback behavior.
- Preserve fixed ZIP timestamps and sorted package entries.
- Include MIT license and required metadata.
- Exclude caches, `.env`, temporary files, and unapproved content.
- Keep `dist/` untracked in the source repository.
- Rebuild in a clean isolated directory.
- Compare all expected outputs byte-for-byte where the approved build contract requires it.
- Record SHA-256 values and exact build environment.

### 5.5 Workstream 3F.4 — Clean installation smoke test

Test each release artifact independently:

1. Extract/install into a clean location.
2. Confirm expected directory structure.
3. Confirm all required skill instructions and references are present.
4. Confirm license and metadata are present.
5. Confirm no source-repository path is required for normal use.
6. Run a basic task using Layer A alone.
7. Where supported, test optional Layer B utilities.
8. Confirm the lite bundle is complete according to its documented tier and fallback policy.
9. Confirm no silent truncation or missing mandatory sections.
10. Record installation and smoke-test results.

### 5.6 Workstream 3F.5 — Release-candidate review

Prepare a release-candidate review package containing:

- Version proposal.
- Full ZIP and lite bundle.
- Checksums and build manifest.
- Changelog.
- Platform matrix.
- Phase 3E final report.
- Known limitations.
- License review.
- Clean-install smoke-test results.
- Proposed GitHub Release notes.

### 5.7 Phase 3F exit gate

- Reproducible artifacts built and verified.
- Clean-install tests pass.
- Documentation and licensing are consistent.
- No unresolved release blocker remains.
- Release candidate has been reviewed.
- Owner explicitly approves the candidate.

Do not publish during Phase 3F unless the owner separately authorizes publication.

---

## 6. Phase 3G — Public release and post-publication verification

**Status:** Proposed; requires explicit owner authorization.  
**Purpose:** Publish an approved, verified release and confirm that users can install it.

### 6.1 Pre-publication checklist

- Owner approval recorded.
- Version and tag name approved.
- Release notes approved.
- ZIP and lite bundle hashes recorded.
- License confirmed.
- Platform claims reviewed.
- No Critical/High findings open.
- Release assets contain no secrets or temporary files.
- Repository state and intended commit are verified.

### 6.2 Publication procedure

1. Prepare the GitHub Release draft.
2. Attach the approved ZIP bundle.
3. Attach the approved lite Markdown bundle.
4. Attach checksums and build manifest.
5. Include concise release notes, installation instructions, compatibility status, and known limitations.
6. Verify each uploaded asset's name and size.
7. Verify uploaded hashes against locally approved hashes where possible.
8. Publish only after explicit owner confirmation.

Do not force-push, rewrite history, or alter the frozen specification as part of publication.

### 6.3 Post-publication verification

1. Open the public release page.
2. Download each published asset from the release.
3. Verify checksums.
4. Extract/install the downloaded ZIP in a clean environment.
5. Test the lite bundle independently.
6. Run basic skill smoke tests.
7. Confirm the release page and documentation agree.
8. Record the release URL, tag, commit, artifact hashes, and verification date.

### 6.4 Phase 3G exit gate

- Public release is available.
- Published artifacts match approved artifacts.
- Clean installation from the public release succeeds.
- Release notes and platform claims are accurate.
- Final release record is archived.

---

# PART II — PROPOSED POST-RELEASE EVOLUTION

## 7. Phase 4 — Real-world quality and capability evolution

**Status:** Not authorized.  
**Important:** The subphases below are a planning proposal. They must not begin until Phase 3 is closed and the owner explicitly authorizes Phase 4.

### 7.1 Phase 4A — Real-world workflow evaluation

**Objective:** Evaluate the released skill against representative, legitimate SVG engineering tasks.

Tasks:

- Collect user-approved, license-cleared examples.
- Create a task matrix covering all five primary modes.
- Include simple, intermediate, and complex SVG documents.
- Include brownfield documents with existing structure and design language.
- Evaluate preservation, fidelity, correctness, and usability.
- Record failure categories and reproducible examples.
- Avoid adding private or uncleared assets to the public benchmark corpus.

Deliverables:

- Real-world evaluation plan.
- Sanitized/licensed evaluation corpus.
- Results matrix.
- Prioritized defect list.

Exit criteria:

- All primary modes evaluated.
- Failure patterns classified.
- No benchmark contamination.
- Owner accepts the findings.

### 7.2 Phase 4B — Quality and correctness improvements

**Objective:** Improve SVG engineering quality based on evidence from Phase 4A.

Potential areas, only where evidence supports them:

- Better reference analysis.
- More reliable layout and geometry reasoning.
- Improved path and shape editing.
- Typography and font handling.
- Better gradients, filters, masks, and clipping.
- Improved symbol and sprite workflows.
- More precise preservation during modification.
- Better accessibility and semantic metadata.
- More useful repair explanations.
- Improved visual fidelity.

Procedure:

1. Convert each accepted issue into a reproducible test.
2. Identify the responsible layer.
3. Define expected behavior before implementation.
4. Keep security and compatibility requirements intact.
5. Implement the smallest change.
6. Add regression coverage.
7. Re-run relevant and full suites.
8. Update docs and change log.
9. Obtain owner acceptance before moving to the next authorized subphase.

Exit criteria:

- Accepted defects resolved.
- Regression suite passes.
- Documentation and behavior agree.
- No unapproved scope expansion.

### 7.3 Phase 4C — Efficiency and execution optimization

**Objective:** Improve practical execution efficiency without reducing output quality or security.

Potential areas:

- Reduce unnecessary analysis/re-analysis.
- Improve task routing.
- Reduce repeated context in workflows.
- Improve batch execution planning.
- Optimize optional Python utility performance.
- Improve error localization and actionable reports.
- Measure token and latency overhead.

Rules:

- Do not optimize based on unratified thresholds.
- Establish a baseline before changing behavior.
- Use repeatable measurements.
- Keep correctness and security ahead of speed.
- Ratify performance cutoffs before using them as release gates.

Deliverables:

- Performance baseline.
- Optimization proposal.
- Before/after measurements.
- Regression evidence.

### 7.4 Phase 4D — Advanced batch workflows

**Objective:** Improve reliable handling of larger multi-file jobs.

Potential work:

- Batch job planning and validation.
- Per-file status and failure isolation.
- Consistent design-token application.
- Variation generation with explicit constraints.
- Deterministic output naming and manifest reporting.
- Safer staged writes and rollback.
- Clear partial-failure reporting.

Do not weaken the existing fail-closed staging model. Define transaction semantics before implementing batch enhancements.

### 7.5 Phase 4E — Compatibility expansion

**Objective:** Expand platform compatibility based on actual user demand and maintainable test access.

Procedure:

1. Identify a platform requested by users.
2. Review its official skill/tool integration model.
3. Define an adapter without contaminating Layer A with vendor-specific behavior.
4. Add platform-specific installation instructions.
5. Test live installation and invocation.
6. Record supported capabilities and limitations.
7. Update the platform matrix only after evidence exists.

### 7.6 Phase 4F — Documentation and distribution improvement

**Objective:** Make installation, first use, troubleshooting, and contribution easier.

Potential deliverables:

- Quick-start guide.
- Mode-by-mode examples.
- Troubleshooting guide.
- Example task gallery using cleared assets.
- Platform-specific installation guides.
- Release notes and compatibility matrix.
- Contribution and issue-reporting guidance.

Documentation must describe actual behavior. Do not promise capabilities that have not been tested.

### 7.7 Phase 4 exit gate

- All authorized Phase 4 subphases completed.
- Regression and security suites pass.
- Documentation is updated.
- Compatibility claims are evidence-backed.
- Release artifacts are reproducible.
- Owner accepts the final Phase 4 report.

A new release after Phase 4 requires its own release-candidate and publication approval.

---

# PART III — HOW TO EXECUTE EVERY ASSIGNMENT

## 8. Standard execution workflow

Use this workflow for every future implementation, remediation, or verification assignment.

### Step 1 — Confirm authorization

Before writing an implementation prompt:

- Identify the exact phase and subphase.
- Identify what is authorized.
- Identify what is explicitly excluded.
- Confirm entry-gate acceptance.
- Confirm whether the task is implementation, testing, documentation, or release work.
- Do not bundle later-phase work into the current assignment.

### Step 2 — Inspect current state

The implementation agent must inspect:

- Relevant specification sections.
- Existing architecture and decision records.
- Current implementation.
- Tests and fixtures.
- Previous phase reports.
- Known issues and open findings.
- Repository state and protected files.

Do not rely only on summaries or previous AI-generated reports when source files are available.

### Step 3 — Establish a baseline

Before editing:

- Record current environment and tool versions.
- Record working-tree/repository state where available.
- Record hashes of protected files.
- Record relevant test totals.
- Record fixture hashes.
- Reproduce the reported issue.
- Capture exact error output and exit status.

### Step 4 — Plan the smallest change

The implementation plan must identify:

- Root cause.
- Exact files expected to change.
- Why each file needs changing.
- Expected behavior.
- Regression tests.
- Security implications.
- Compatibility implications.
- Rollback approach.

If approved sources do not define expected behavior, stop and request an owner decision. Do not invent product policy.

### Step 5 — Implement incrementally

- Make one logically bounded change at a time.
- Avoid broad refactoring.
- Preserve stable CLI and report contracts.
- Keep dependencies within approved architecture.
- Keep Layer A tool-neutral.
- Keep optional Layer B optional.
- Do not introduce external assets into clean-room fixtures.
- Do not modify protected files without explicit authorization.

### Step 6 — Test at the right level

Run in this order:

1. New focused regression tests.
2. Relevant existing test modules.
3. Complete relevant test suite.
4. Security/adversarial tests.
5. Benchmark cases affected by the change.
6. Packaging/build checks if relevant.
7. Platform-specific tests on native environments where required.
8. Independent verification where practical.

Do not call a test passed if it was skipped, blocked, dry-run only, or not executed.

### Step 7 — Review the complete diff

Inspect:

- Every changed file.
- Unintended formatting or generated-file changes.
- Frozen specification hash.
- Protected file hashes.
- Test fixtures and manifests.
- Package contents.
- Secrets and environment files.
- Documentation links.
- Scope creep.

### Step 8 — Produce an evidence report

Every assignment must return:

- Scope and authorization.
- Files inspected.
- Files changed.
- Root cause and design rationale.
- Tests executed and exact totals.
- Tests skipped/blocked/not run.
- Before/after hashes for protected and changed files.
- Known limitations.
- Remaining decisions.
- Recommended next step.

### Step 9 — Owner review and phase gate

The implementation agent must not self-approve a phase.

The owner reviews the evidence and explicitly chooses whether to:

- accept;
- request remediation;
- accept with documented limitations;
- defer;
- reject.

Only after owner acceptance and explicit authorization may the next gated phase begin.

---

## 9. Required status vocabulary

Use these labels consistently in reports:

| Status | Meaning |
|---|---|
| `NOT_STARTED` | Work has not begun |
| `IN_PROGRESS` | Work is actively underway |
| `IMPLEMENTED` | Code or documentation has been created |
| `STATICALLY_CHECKED` | Static checks completed; runtime behavior not established |
| `TESTED` | Test actually executed |
| `PASSED` | Defined test passed |
| `FAILED` | Defined test failed |
| `BLOCKED` | Work could not proceed because of a dependency or environment limitation |
| `NOT_RUN` | No execution occurred |
| `DEFERRED` | Deliberately postponed |
| `CONDITIONAL_PASS` | Required subset passed, but named conditions remain |
| `READY_FOR_OWNER_ACCEPTANCE` | Evidence is assembled; owner decision remains |
| `ACCEPTED` | Explicit owner acceptance recorded |
| `RELEASED` | Public release completed and verified |

Never convert `IMPLEMENTED`, `STATICALLY_CHECKED`, `DRY_RUN`, or `DOCS_VERIFIED_NOT_LIVE_TESTED` into `PASSED`.

For benchmark suites, report status at subcase level. A partially executed case must not be described as wholly passed.

---

## 10. Protected assets, decisions, and quality gates

### 10.1 Frozen specification

`SPECIFICATION.md` v2.0 is frozen.

Expected SHA-256:

`2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359`

Do not edit, rename, move, or reformat it. If a future requirement genuinely needs a specification change, prepare a separate change proposal and obtain explicit owner approval before touching it.

### 10.2 Architecture invariants

- Layer A remains tool-neutral and runtime-independent.
- Layer B remains optional and standard-library-only unless a new dependency is separately approved.
- Layer C owns platform-specific adapters and distribution.
- No web-app/SaaS architecture is introduced.
- No animation or automatic raster tracing is added.
- No vendor/platform capability is described as tested without live evidence.

### 10.3 Benchmark integrity

- B2 synthetic clean-room fixtures only.
- Do not copy Horizon assets, personal SVGs, or uncleared third-party assets.
- Verify fixture manifest hashes before and after runs.
- Document any intentional fixture changes and obtain authorization where required.
- Do not change benchmark thresholds that are marked `NOT_YET_RATIFIED`.
- Do not misrepresent dry-run or partial execution as a completed benchmark campaign.

### 10.4 Licensing and packaging

- MIT License.
- Copyright holder: Aman Modi, 2026.
- Keep required license files and SPDX metadata.
- Keep generated `dist/` out of normal Git tracking.
- Publish ZIP/lite bundles as GitHub Release assets.
- Exclude `.env`, secrets, caches, bytecode, temporary files, and unrelated files.

### 10.5 Repository safety

- No force-push.
- No history rewrite.
- No unapproved branch changes.
- No unapproved release tag.
- No public release without explicit approval.
- If Git metadata is absent in an execution environment, report the limitation accurately.

---

## 11. Current open items and decision register

| Item | Current status | Required action |
|---|---|---|
| F-01 trailing-space/reserved-name path bypass | Remediation reported complete | Review actual diff and evidence; owner accepts or requests changes |
| F-02 symbol sprite-sheet and baseline behavior | Remediation reported complete | Review policy references and tests; owner accepts or requests changes |
| F-03 live benchmark execution drivers | Out of scope and unchanged | Keep separate; propose a new assignment only if needed |
| Native Windows checks | Blocked/not run | Run on native Windows |
| Native macOS checks | Blocked/not run | Run on native macOS |
| External SVG renderer checks | Blocked/not run | Run with qualified renderer(s) |
| Live LLM behavioral checks | Blocked/not run | Execute controlled live evaluations |
| Live platform installation/invocation | Blocked/not run for several platforms | Validate platform matrix |
| Git worktree verification | Unavailable in prior AI Studio environment | Verify through the authorized repository workflow |
| Performance thresholds | Not yet ratified | Keep informational until owner ratifies |
| Release candidate | Not prepared/approved | Wait for Phase 3E acceptance |
| Public release | Not authorized | Requires explicit owner approval |
| Phase 4 | Not authorized | Requires Phase 3 closure and separate approval |

### F-02 fixture note

The reported remediation retains `bm11_sprite_user_valid.svg` as an SVG 2 bare-`href` fixture evaluated with `--baseline modern`, while Profile 1 strict11 behavior remains strict. A separate Profile 1 strict11 `xlink:href` fixture was raised as an optional coverage improvement. It is not part of the current accepted scope unless the owner explicitly authorizes it.

---

## 12. Immediate next actions

Proceed in this order:

1. Review the actual F-01/F-02 remediation report and source diff.
2. Confirm the reported 61-test result and inspect the four platform-gated skips.
3. Verify the frozen specification hash and protected file hashes.
4. Record owner acceptance or request targeted corrections for F-01/F-02.
5. Authorize the remaining Phase 3E external verification assignment.
6. Execute Windows and macOS checks on native environments.
7. Execute renderer-based visual validation.
8. Execute live LLM behavioral evaluation.
9. Execute live platform installation/invocation tests.
10. Reconcile benchmark subcase statuses and F-03 disposition.
11. Produce the final Phase 3E evidence report.
12. Obtain explicit owner acceptance of Phase 3E.
13. Only then prepare the release candidate under Phase 3F.
14. Publish under Phase 3G only after separate explicit owner approval.
15. Start Phase 4 only after release/Phase 3 closure and separate owner authorization.

## 13. Final project governance rule

**No phase advances automatically.**

Implementation completion is not the same as verification. Verification is not the same as owner acceptance. Owner acceptance is not the same as release authorization.

For every phase:

1. Define scope.
2. Confirm authorization.
3. Inspect and baseline.
4. Implement or verify.
5. Test and collect evidence.
6. Review the complete diff.
7. Report limitations honestly.
8. Obtain owner acceptance.
9. Obtain authorization for the next phase.

This separation protects the frozen specification, prevents scope creep, preserves the architecture, and ensures that public claims about ICONOGRAPHY are supported by actual evidence.
