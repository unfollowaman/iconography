# ICONOGRAPHY — Complete Skill Completion Mandate
## End-to-end engineering, verification, packaging, and release assignment

**Execution target:** Google AI Studio  
**Project:** ICONOGRAPHY — general-purpose, local-first, agentic SVG engineering skill  
**Repository:** https://github.com/unfollowaman/iconography  
**Owner:** Aman Modi  
**Primary objective:** Complete the entire ICONOGRAPHY skill—not merely Phase 3E testing—and deliver a production-quality, independently evidenced, installable, documented, and release-ready skill.

---

# 1. Your assignment

Act as the senior engineering, security, QA, documentation, packaging, and release team responsible for bringing ICONOGRAPHY to completion.

You must first inspect the actual current project state. Then execute every authorized task needed to complete the skill, close its outstanding engineering and verification work, validate the complete user experience, and prepare the final distribution.

This is an execution assignment, not a request for another roadmap, audit-only report, or conditional-pass summary. Make the required changes, run the available checks, preserve evidence, and continue through all work that can genuinely be completed in the current environment.

Do not assume that previous reports are correct merely because they exist. Verify claims against current files, code, tests, hashes, build outputs, and observable behavior. Treat previous reports as historical evidence and owner decisions as constraints.

**Completion means the complete skill works as a coherent product for an ordinary user who downloads and installs it.** It does not mean only that scripts pass unit tests or that documentation exists.

---

# 2. Product identity — non-negotiable

ICONOGRAPHY is a **general-purpose, local-first, agentic SVG engineering skill**.

It is:
- A reusable skill users download and install.
- Tool-neutral at its universal core.
- Primarily instruction-, workflow-, and reference-driven.
- Capable of creating, modifying, varying, batching, inspecting, optimizing, and repairing SVGs.
- Usable without GitHub during ordinary end-user operation.
- Usable without Python or external runtime dependencies for Layer A workflows.

It is NOT:
- A SaaS product.
- A website or web application.
- A browser-based SVG editor.
- A React/Vite workbench or dashboard.
- A mandatory Python application.
- A service that requires users to clone the GitHub repository for normal operation.

## 2.1 Three-layer architecture

- **Layer A — Universal Core:** Tool-neutral Markdown instructions, workflows, and references. No runtime dependencies.
- **Layer B — Enhanced Execution:** Optional Python standard-library utilities. Offline-capable.
- **Layer C — Platform Adapters & Distribution:** Platform-specific integration and installation guidance, packaging, and release artifacts.

Keep these boundaries explicit. Layer A must remain useful without Layer B. Layer B must remain optional. Layer C must not turn the skill into a platform-specific application.

## 2.2 Five primary modes

1. Create from Reference.
2. Modify Existing SVG.
3. Create Variations.
4. Batch Generation.
5. Debug & Repair.

## 2.3 Supporting capabilities

- SUP-01 Optimize.
- SUP-02 Inspect & Audit.
- SUP-03 Compound Execution Routing.
- SUP-04 Brownfield Exemplar Extraction & Design-Token Alignment.

## 2.4 Explicitly out of scope

Do not add:
- Animation authoring.
- Automatic raster-to-vector tracing.
- A web app, SaaS, browser editor, or visual workbench.
- Mandatory Python execution for Layer A.
- Unapproved product features or unrelated architecture.

Do not start Phase 4 feature development as part of this assignment. The goal is to complete and release the approved skill, not expand its product scope.

---

# 3. Owner-approved baseline and protected decisions

Inspect the repository and reconcile the actual state before changing anything.

Known baseline information:

- Repository: `unfollowaman/iconography`
- Owner-approved workflow: direct work on `main`, incremental commits where Git is available; no force-push or history rewrite.
- The owner handles GitHub UI synchronization when the execution environment cannot access the remote repository.
- AI Studio may not have a `.git` worktree. Do not infer remote synchronization failure from that fact, initialize Git, fabricate commits, or instruct the owner to use a terminal.
- Generated `dist/` output is excluded from tracked source. ZIP and lite bundles are intended as release assets.
- MIT License; Copyright Aman Modi, 2026.
- Benchmark B2 fixtures must remain pure synthetic clean-room fixtures. Do not introduce Horizon assets, personal SVGs, or uncleared third-party assets.

## 3.1 Frozen specification — absolute protection

`SPECIFICATION.md` v2.0 is frozen.

Expected SHA-256:

`2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359`

You MUST:
1. Calculate and record the current file hash before work.
2. Confirm it matches the expected hash.
3. Never edit, rename, move, reformat, regenerate, or otherwise modify this file.
4. Recheck the hash at every major gate and at final completion.
5. Stop and report immediately if the initial hash differs. Do not silently replace the expected baseline.

## 3.2 Phase 3A baseline

Known Phase 3A baseline commit:

`c812d9e549e7289913182c71905d470166ebc355`

Phase 3A was formally accepted. Preserve its approved behavior and files. The owner explicitly authorized a narrow F-01/F-02 remediation to `iconography/scripts/svg_audit.py`; that exception does not authorize unrelated refactoring of other protected Phase 3A files.

Known Layer B files:
- `iconography/scripts/svg_audit.py`
- `iconography/scripts/svg_preview_sanitize.py`
- `iconography/scripts/svg_stage.py`
- `iconography/scripts/README.md`
- `tests/test_svg_audit.py`
- `tests/test_svg_preview_sanitize.py`
- `tests/test_svg_stage.py`

Previously verified untouched Phase 3A files must remain unchanged unless a concrete defect is demonstrated and the owner authorizes the change. Do not use a broad refactor to solve a narrow issue.

## 3.3 Existing implementation and evidence to reconcile

The following is historical context, not proof of the current filesystem state:

- `SPECIFICATION.md` v2.0 frozen.
- Phase 1, Stage 0, Phase 2, Gate 0, and Phase 3A completed/accepted.
- Phase 3B, 3C, and 3D were reported implemented.
- Phase 3E was initially reported `PHASE_3E_CONDITIONAL_PASS`.
- F-01 and F-02 targeted remediation was authorized and reported complete.
- A subsequent offline interconnectivity/packaging update was reported complete.
- Phase 3E has not yet received final owner acceptance.
- Phase 3F release-candidate preparation and Phase 3G public release were not started/accepted in the last known project state.
- Phase 4 is not authorized.

Reported recent test state:
- `python3 -B -W error::SyntaxWarning -m unittest discover -s tests`
- 69 tests: 65 passed, 0 failed, 4 native Windows/macOS skips.
- Benchmark harness validate/dry-run: 34 fixtures, 12 cases, 45 subcases.
- 18 benchmark subcases reportedly had offline local execution evidence; other live/external checks remained blocked or not run.
- Frozen spec hash reportedly unchanged.
- Lite bundle hash reportedly unchanged:
  `0316696ad839bd3d497fcdde19b5d3542fb8343cbc17545aa4aa2b133659275`
- Previous full ZIP hash:
  `f4138c3d2a9d73023c1d8c8bb8c197088411920b97120d448c8e2e1c4ec5ee29`
- A 45-subcase execution matrix reportedly exists at:
  `docs/architecture/validation/PHASE_3E_SUBCASE_EXECUTION_MATRIX.md`
- F-03 was a medium coverage gap: benchmark harness validation/dry-run existed, but live LLM/renderer drivers were not available or not run.
- External workstreams previously blocked/not run included native Windows, native macOS, qualified SVG renderers, live LLM behavior, live platform uploads, and actual Git worktree/remote verification.

Verify all of this. Do not copy old test counts, hashes, or statuses into the final report unless re-established.

---

# 4. Execution rules

## 4.1 Inspect before mutate

Before making changes:
1. Inventory all repository files and directories.
2. Read the frozen specification and relevant architecture documents without modifying them.
3. Read the current README, SKILL.md, platform guides, changelog, Layer A docs, Layer B scripts, tests, benchmark fixtures/harness, packaging scripts, and validation reports.
4. Identify the actual current branch/worktree state if available.
5. Check generated artifacts, ignored files, caches, temporary files, and unexpected untracked files.
6. Calculate hashes for protected files and existing release artifacts.
7. Build a source-of-truth status ledger separating:
   - verified complete,
   - implemented but not verified,
   - verified failed,
   - blocked by environment,
   - not started,
   - requiring owner decision.

Do not overwrite or discard existing work before understanding it.

## 4.2 Evidence discipline

Every claim must be classified as one of:
- **Verified in this run:** directly reproduced with recorded command, output, or observable result.
- **Verified from repository evidence:** supported by an inspectable artifact, test, hash, or trace.
- **Reported, not independently verified:** only present in an earlier report.
- **Blocked:** cannot be executed because a concrete external capability or environment is unavailable.
- **Not run:** no valid execution evidence exists.

Never:
- Invent test results, platform coverage, renderer output, user experience, LLM outcomes, Git commits, remote pushes, or release uploads.
- Label a blocked test as passed.
- Treat harness validation or dry-run as equivalent to executing every benchmark scenario.
- Treat a test count as proof of complete product functionality.
- Claim a platform is supported merely because documentation mentions it.

Preserve raw logs or concise machine-readable evidence for important verification runs. Record exact commands, environment, versions, exit codes, and relevant output.

## 4.3 Minimal, controlled changes

- Make the smallest correct change that resolves a demonstrated defect.
- Add regression tests for every defect fix.
- Do not weaken security checks, strict parsing, path validation, fail-closed behavior, or authorization gates to make tests pass.
- Do not silently change approved semantics.
- Do not modify frozen or protected files without explicit authorization.
- Do not add dependencies unless architecture and owner-approved scope clearly allow them.
- Do not introduce network dependencies into offline workflows.
- Preserve deterministic builds and clean output.
- Keep generated files out of source control unless explicitly designated otherwise.

If a defect requires changing a protected decision or frozen artifact, stop that specific change and request owner approval. Continue unrelated authorized work.

## 4.4 Environment and Git constraints

- Use the tools actually available in the current environment.
- Do not claim native Windows/macOS verification from Linux emulation or static inspection.
- Do not claim renderer verification unless a qualified renderer is installed and actually used.
- Do not claim live platform installation/upload unless it was performed and observed.
- Do not initialize a Git repository merely because `.git` is absent.
- Do not fabricate commit IDs, branch status, remote synchronization, tags, or GitHub Release URLs.
- If the current environment cannot perform a task, prepare a precise, minimal handoff with prerequisites and exact verification steps. Do not pretend it is complete.
- Do not ask the owner to use a local terminal, PowerShell, or a separate local development environment as a workaround. Use available project tools and UI-based workflows where possible.

---

# 5. Workstream A — Full repository and architecture reconciliation

Perform a complete repository review.

Verify:
1. The repository structure matches the approved three-layer architecture.
2. Layer A has no mandatory runtime dependencies.
3. Layer A does not leak vendor/product names, binary names, CLI commands, or platform-specific assumptions where prohibited by the architecture.
4. Layer B remains standard-library-only and offline-capable.
5. Layer C packaging and platform guidance accurately describe actual tested capabilities.
6. All five primary modes are discoverable and have coherent end-to-end workflows.
7. All four supporting capabilities are discoverable and correctly routed.
8. Execution routing, capability discovery, authorization, profile selection, and outcome reporting agree across docs and code.
9. Security and presentation constraints are consistent across instructions and utilities.
10. All documentation links, IDs, references, anchors, and relative paths resolve.
11. There are no stale, contradictory, duplicate, orphaned, or misleading documents.
12. README and SKILL.md accurately explain installation, use, limitations, and optional tooling.

Create or update a repository-wide traceability matrix linking each approved requirement to:
- implementation location,
- documentation location,
- test/evidence,
- status,
- unresolved limitation.

Do not change `SPECIFICATION.md`.

---

# 6. Workstream B — Close Phase 3E and all outstanding findings

Reconcile the current Phase 3E entry-readiness checklist, remediation report, subcase execution matrix, and all validation evidence.

## 6.1 F-01 — path validation

Previously reported issue: trailing whitespace/path normalization could bypass checks in `svg_audit.validate_lexical_path()` and `check_extension_allowed()`.

Verify current behavior for:
- trailing ASCII whitespace,
- trailing dots,
- control characters,
- Windows reserved device names,
- reserved names with extensions,
- reserved names with whitespace/dot suffixes,
- mixed separators,
- path traversal,
- malformed path forms,
- staging behavior and no-write guarantees.

Confirm rejection happens before filesystem mutation. Test valid paths too. Confirm failure codes and structured reports remain correct.

## 6.2 F-02 — benchmark baseline and symbol sprites

Previously reported issues:
- SVG2 bare `href` fixtures were incorrectly invoked under strict SVG 1.1 baseline.
- A pure `<symbol>` sprite sheet was incorrectly flagged for missing root `viewBox`.

Verify current fixture metadata and policy against the approved architecture references. Confirm:
- strict11 remains strict11;
- SVG2-specific bare `href` cases use the explicitly approved modern baseline;
- strict11 xlink behavior remains covered where appropriate;
- pure symbol sprite-sheet exemption is narrowly scoped;
- each symbol has valid positive `viewBox` and valid NCName `id` according to approved policy;
- active-content and SAFE-01..07 protections are not weakened;
- preview sanitizer and audit results agree.

Do not broaden exemptions beyond approved requirements.

## 6.3 F-03 — benchmark coverage gap

F-03 was previously a medium coverage gap because live LLM/renderer drivers were not available or not run.

Resolve what can be resolved:
- inspect all 12 benchmark cases and 45 subcases;
- execute every subcase that can run offline in the current environment;
- ensure each result has exact status, evidence, and rationale;
- add deterministic offline drivers only where they genuinely test the intended behavior;
- do not substitute mocks or static checks for a live LLM or real renderer;
- define reproducible external test procedures for blocked live workstreams;
- report remaining gaps explicitly.

Do not claim F-03 closed unless its acceptance criteria are genuinely satisfied. If some subcases fundamentally require an external model, native OS, renderer, or platform, keep them blocked and provide the exact handoff.

## 6.4 All other findings

Search every prior audit, remediation, validation, issue, TODO, FIXME, and conditional-pass report. Reconcile every open finding.

For each finding:
- preserve original identifier;
- verify whether it still reproduces;
- fix it if within approved scope;
- add regression coverage;
- record evidence;
- close only when verified;
- otherwise mark blocked, deferred with owner rationale, or requiring owner decision.

No unresolved critical/high finding may be hidden in a summary.

---

# 7. Workstream C — Layer B security and functional verification

Inspect all Layer B utilities and their tests.

## 7.1 `svg_audit.py`

Verify all supported audit/check operations, including:
- safe XML parsing and DTD/entity rejection;
- resource limits and recursion/cycle handling;
- SVG baseline selection;
- path and extension validation;
- structural and engineering checks;
- outline-related checks;
- sprite reference resolution;
- diff signatures and text ordering;
- batch-check behavior;
- deterministic JSON report envelope;
- documented exit codes;
- zero-write/read-only behavior.

## 7.2 `svg_preview_sanitize.py`

Verify:
- isolated temporary workspace;
- removal of active/external content and unsafe constructs;
- CSS parsing against escapes, comments, quotes, and parentheses;
- removal of SMIL and other prohibited active content;
- strict re-audit after sanitization;
- correct preservation of safe content;
- fail-closed behavior;
- sentinel-gated cleanup;
- no cleanup outside its authorized temporary directory.

## 7.3 `svg_stage.py`

Verify:
- explicit overwrite authorization;
- fail-closed behavior;
- TOCTOU SHA-256 checks;
- halt-before-first-overwrite;
- same-directory temporary files;
- atomic replacement behavior;
- fsync and rollback logic;
- backward compensating rollback;
- OUT-03 ledger behavior;
- PNG/WebP magic verification;
- stale receipt/ledger invalidation;
- sentinel-gated cleanup-stage;
- no unauthorized writes.

## 7.4 Security test strategy

Run the complete test suite with warnings treated as errors where supported.

Include:
- malicious XML and entity payloads;
- path traversal and reserved paths;
- CSS parser evasion;
- cyclic references;
- malformed and oversized inputs;
- stale receipts and ledgers;
- interrupted writes;
- permission failures;
- rollback failures;
- symlink and race scenarios where the platform permits meaningful testing;
- no-write and no-out-of-scope-cleanup assertions.

Do not claim race or filesystem semantics verified on a platform where they were not actually exercised.

---

# 8. Workstream D — Layer A skill quality and behavioral completeness

Review all 13 Layer A Markdown files and the complete skill entrypoint.

Verify:
1. SKILL.md is concise, correctly structured, and within documented limits.
2. Description length remains within the approved limit.
3. Load Map and document IDs work.
4. All `[[doc-id]]` references resolve.
5. The five primary modes have complete, actionable workflows.
6. Supporting capabilities route correctly.
7. Capability discovery and execution routing are unambiguous.
8. Profile selection and strict SVG 1.1 versus Modern Static handling are correct.
9. Authorization gates prevent unsafe or unauthorized writes.
10. Preview, sanitization, staging, audit, and reporting instructions agree with Layer B behavior.
11. Layer A does not require Python, shell commands, external binaries, network access, or a particular vendor runtime.
12. The optional Layer B integration is truly optional and lazy.
13. Error handling, retries, escalation, and write-withholding behavior are clear.
14. Output/report schemas and verdict terminology are consistent.
15. A new user can understand how to install and invoke the skill without reading the entire repository.

## 8.1 Functional scenario evaluation

Evaluate realistic scenarios for every primary mode and supporting capability.

At minimum include:
- create a new icon from a visual reference;
- modify an existing SVG while preserving specified invariants;
- generate controlled variations from one source;
- batch-generate a consistent icon family;
- diagnose and repair malformed or unsafe SVG;
- optimize an SVG without changing its intended appearance;
- inspect and audit a supplied SVG;
- route a compound request across multiple capabilities;
- extract design tokens and exemplars from a brownfield SVG collection.

For each scenario record:
- input and user intent;
- expected routing;
- required clarifying questions, if any;
- safety/authorization decisions;
- expected artifacts;
- quality checks;
- error and recovery behavior;
- final report.

Use actual model-driven evaluation only if the environment supports it. Otherwise, distinguish authored test cases and deterministic checks from live behavioral evaluation. Do not label a static checklist as an LLM evaluation.

Fix confusing or contradictory instructions within the approved architecture.

---

# 9. Workstream E — Benchmarks and evaluation harness

Inspect:
- `tests/benchmark_harness.py`
- `tests/cases/BM-01.json` through `BM-12.json`
- all 34 synthetic B2 fixtures
- fixture provenance and hashes
- schema validation and report envelopes
- subcase execution matrix.

Verify:
1. All fixture hashes and provenance.
2. Every case/subcase has a canonical expected result.
3. All 45 subcases are accounted for.
4. Offline tests execute in isolated temporary directories.
5. Harness does not write into protected project paths.
6. Dry-run is accurately labeled and never reported as execution.
7. Schema validation checks required and prohibited fields.
8. Failure modes and exit codes are correctly classified.
9. Logs and result artifacts are deterministic where intended.
10. Benchmark metrics are not presented as ratified unless the owner-approved methodology says so.

Run all executable offline subcases. For external subcases, provide exact environment prerequisites and commands/procedures, plus an unambiguous BLOCKED/NOT_RUN status.

Do not invent thresholds or ratify secondary metrics without owner approval.

---

# 10. Workstream F — Layer C packaging, installation, and distribution

Inspect `tools/build_dist.py`, README, PLATFORMS.md, licenses, changelog, ignore rules, and existing generated artifacts.

## 10.1 Packaging correctness

Verify all supported tiers, including Tier 0–4:
- correct inclusion/exclusion rules;
- no silent empty tiers;
- required license and notices included;
- deterministic file ordering;
- deterministic timestamps and modes where intended;
- no caches, bytecode, temporary files, `.env`, secrets, or unrelated project assets;
- ZIP path safety and expected root directory;
- correct manifest and checksum generation;
- reproducible independent rebuild;
- `--check-only` behavior;
- negative tests for missing license and forbidden files.

Rebuild artifacts from source. Do not trust stale `dist/` files.

## 10.2 Clean-install verification

Extract the full ZIP and lite bundle into a clean directory outside the repository.

Verify a realistic first-time user journey:
1. Obtain the distribution artifact.
2. Extract/install it using documented steps.
3. Locate the skill entrypoint.
4. Load/read the skill.
5. Discover its modes and references.
6. Run Layer A workflows without Python.
7. Optionally invoke Layer B tools where supported.
8. Read generated reports and understand failures.
9. Confirm no GitHub clone, repository checkout, or development environment is required for ordinary use.

Test all tiers that are intended for user distribution. Do not claim clean-install success from archive inspection alone.

## 10.3 Platform adapters

For every documented platform:
- verify the current adapter instructions;
- test live installation if the environment supports it;
- verify paths, file layout, metadata, and invocation conventions;
- record tested platform/version;
- otherwise mark `NOT TESTED` and provide exact manual verification steps.

Do not make broad compatibility claims unsupported by live tests.

---

# 11. Workstream G — Documentation and user experience

Bring all documentation into agreement with the actual implementation.

Review and update, where justified:
- `README.md`
- `SKILL.md`
- `PLATFORMS.md`
- `CHANGELOG.md`
- `iconography/scripts/README.md`
- Layer A references and workflows
- architecture and validation documents
- installation and troubleshooting guidance
- benchmark documentation
- release notes and limitations.

Documentation must answer:
- What is ICONOGRAPHY?
- What can it do?
- How does a user install it?
- How does a user invoke each mode?
- What input should a user provide?
- What will the skill produce?
- When does it ask for clarification or authorization?
- Which capabilities work without Python?
- What does optional Layer B add?
- What are known limitations?
- Which platforms have actually been tested?

Avoid marketing claims that exceed evidence. Do not duplicate large amounts of architecture documentation in the user-facing README.

Verify every relative link, anchor, document ID, and example. Check spelling, terminology, and command accuracy.

---

# 12. Workstream H — Cross-platform and external verification

Attempt each verification only when the required capability is genuinely available.

## 12.1 Native operating systems

- Windows: native Windows filesystem, reserved-name, path, permissions, atomic replace, and rollback behavior.
- macOS: native APFS path, permissions, atomic replace, and rollback behavior.
- Linux: current supported environment.

Do not treat one OS as proof for another.

## 12.2 SVG renderers

Use an actual qualified renderer if installed or installable through an already authorized environment. Record renderer name/version and exact test procedure.

Validate representative safe, complex, and sanitized SVG outputs. A parser pass is not a visual rendering pass.

## 12.3 Live LLM behavior

If a supported live model interface is available, evaluate realistic scenarios from Workstream D. Record model/environment, prompts or scenario identifiers, expected behavior, observed behavior, and failures.

If not available, mark live LLM evaluation as blocked. Do not claim deterministic unit tests replace it.

## 12.4 Platform installation

Perform actual installation and invocation on supported platforms only when available. Capture observable evidence. Otherwise prepare an exact external verification handoff.

---

# 13. Workstream I — Release-candidate preparation

After the engineering and verification work is complete, prepare a release candidate.

Required release-candidate contents:
- full distribution ZIP;
- lite distribution bundle;
- checksums;
- build manifest;
- changelog/release notes;
- installation instructions;
- supported-platform and limitations statement;
- verification summary;
- test and benchmark results;
- known issues and blocked external checks;
- source-to-artifact traceability;
- final protected-file hash report.

Verify:
- all artifacts are built from the final source state;
- independent rebuilds are byte-identical where expected;
- all checksums validate;
- no secret, cache, temporary file, or unrelated content is included;
- version labels are consistent;
- no development-only or misleading status remains in user-facing release notes.

Do not call a release candidate a production release if required external checks remain blocked.

---

# 14. Workstream J — GitHub release and publication gate

Prepare the repository and release assets for publication, but respect the owner's publication approval.

If a real Git worktree and authorized GitHub access are available:
- inspect branch and remote state;
- preserve the owner-approved direct-to-main workflow;
- make only incremental, attributable changes;
- never force-push or rewrite history;
- do not overwrite unrelated owner work;
- verify the exact final diff;
- create commits only when the actual Git environment supports it and the approved workflow permits it.

If Git/GitHub access is unavailable:
- do not fabricate commits, tags, pushes, or release URLs;
- provide a precise owner-facing UI handoff listing exact files and release assets.

**Do not make a public GitHub release, publish assets, create a public tag, or perform another irreversible public action until the owner explicitly approves the final release candidate.**

At the publication gate, provide:
- release version proposal and rationale;
- exact source diff summary;
- exact artifact filenames, sizes, and SHA-256 checksums;
- release notes;
- remaining limitations;
- verification evidence;
- precise publication actions.

Then stop and request explicit owner approval. Do not interpret a general request to complete the skill as automatic approval for public publication.

After approval and only if the required access exists, publish and verify the public release. If access is unavailable, provide the exact GitHub UI handoff and mark publication `OWNER ACTION REQUIRED`, not complete.

---

# 15. Required phase gates

Execute the work in this order. Do not skip a gate.

## Gate 0 — Baseline integrity
- Repository inventory complete.
- Frozen specification hash confirmed.
- Protected files and existing artifacts hashed.
- Owner decisions and scope reconciled.
- No mutation before baseline capture.

## Gate 1 — Engineering and findings closure
- Phase 3E findings reconciled.
- F-01/F-02 verified.
- F-03 fully executed where possible and accurately dispositioned.
- All critical/high findings resolved or explicitly blocked with evidence.
- Layer B security and regression tests pass.

## Gate 2 — Complete skill behavior
- Layer A and all modes/capabilities reviewed.
- Cross-layer routing and reporting consistent.
- Functional scenario evaluation completed to the extent supported.
- Documentation and links consistent.

## Gate 3 — Benchmark and platform evidence
- All offline-executable subcases run.
- All 45 subcases accounted for.
- Native OS, renderer, LLM, and platform checks completed where available.
- Every unavailable check explicitly documented with exact handoff.

## Gate 4 — Distribution and clean installation
- Tier 0–4 packaging validated.
- Full and lite bundles rebuilt.
- Independent reproducibility verified.
- Clean-install journeys executed.
- No unintended files or secrets included.

## Gate 5 — Release candidate
- Final source diff reviewed.
- Full regression suite passes.
- Final hashes and checksums verified.
- Release notes and limitations finalized.
- Evidence package complete.
- Release candidate ready for owner review.

## Gate 6 — Owner publication approval
- Present the release candidate and evidence.
- Request explicit approval.
- Do not publish before approval.

## Gate 7 — Publication verification
Only after approval:
- publish through available authorized GitHub workflow;
- verify tag/release/assets and checksums;
- test download and clean installation from published artifacts;
- record final public release URL only if actually obtained;
- issue final completion report.

A blocked external check must never be silently promoted to a pass just to advance a gate. Continue all independent work while clearly recording the blocker.

---

# 16. Final deliverables

Produce and maintain these artifacts, using existing project naming conventions where equivalent files already exist:

1. **`ICONOGRAPHY_COMPLETION_STATUS.md`**
   - Overall completion status.
   - Gate-by-gate status.
   - Verified complete / blocked / not run / owner action required.
   - No vague percentage-only progress.

2. **`ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md`**
   - Approved requirement → implementation → documentation → test/evidence → status.

3. **`ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md`**
   - Environment and tool versions.
   - Exact commands and exit codes.
   - Test totals and skips.
   - Benchmark subcase matrix.
   - Security results.
   - Platform/renderer/LLM results.
   - Known limitations.

4. **`ICONOGRAPHY_RELEASE_MANIFEST.md`**
   - Version.
   - Artifact filenames and sizes.
   - SHA-256 checksums.
   - Build provenance.
   - Installation instructions.
   - Supported and untested platforms.

5. **`ICONOGRAPHY_OWNER_HANDOFF.md`**
   - Only actions that genuinely require owner access, decisions, or approval.
   - Exact steps and prerequisites.
   - No generic requests to “test everything.”

Do not create duplicate documents if an existing authoritative document can be updated safely. Preserve historical reports; do not rewrite history to make the project appear cleaner.

---

# 17. Final acceptance criteria

The skill is complete only when all applicable criteria below are evidenced:

### Product
- Correct identity and scope.
- Three layers work coherently.
- Five primary modes and four supporting capabilities are documented and routable.
- Layer A works without mandatory runtime dependencies.
- Layer B remains optional.
- Ordinary users do not need GitHub or a development environment.

### Engineering and security
- No unresolved critical/high defects.
- Security checks remain fail-closed.
- Path, XML, CSS, staging, rollback, and cleanup protections verified.
- Regression suite passes.
- No unapproved architecture changes.

### Evaluation
- All 45 benchmark subcases accounted for.
- Every executable offline case run.
- External checks accurately classified.
- No fabricated model, renderer, OS, or platform evidence.

### Distribution
- Full and lite bundles build reproducibly.
- All intended tiers validated.
- Checksums and manifests correct.
- Clean-install journey verified.
- No secret or development debris included.

### Documentation
- Installation and use instructions are accurate.
- All links and references resolve.
- Tested and untested platforms are distinguished.
- Limitations and known issues are explicit.

### Release
- Release candidate artifacts and evidence are complete.
- Public publication occurs only after explicit owner approval.
- Published assets are verified after publication.

If one or more external checks remain unavailable, report the skill as **ENGINEERING COMPLETE — EXTERNAL VALIDATION / OWNER ACTION PENDING**, not fully released. Explain exactly what remains and why. Do not use “complete,” “production-ready,” or “fully verified” without satisfying the corresponding criteria.

---

# 18. Required final response format

When execution reaches a stopping point, return a concise but evidence-rich report using this structure:

1. **Overall status** — one precise status, not an optimistic summary.
2. **Completed work** — concrete files, behavior, and verification.
3. **Test results** — exact totals, failures, skips, and environment.
4. **Benchmark results** — all 45 subcases categorized.
5. **Security findings** — closed, open, and blocked.
6. **Distribution** — bundle names, sizes, hashes, and clean-install result.
7. **External validation** — Windows, macOS, renderer, LLM, platform, GitHub.
8. **Protected baseline** — frozen spec hash and protected-file status.
9. **Remaining owner actions** — exact decisions or UI steps.
10. **Next gate** — what is permitted next and what is not.

Attach or link the five deliverables and actual generated release artifacts when the environment supports it. Never invent file paths or links.

---

# 19. Start now

Begin with **Gate 0 — Baseline integrity**.

Do not respond with only a proposed plan. Inspect the current project, establish the actual baseline, and start execution.

At each gate:
- show concise evidence;
- record changes;
- run relevant tests;
- update the status ledger;
- preserve protected hashes;
- proceed to the next gate when its requirements are genuinely met.

If a task is blocked, document the exact reason and continue other independent work. Ask the owner only when a protected decision, ambiguous requirement, unavailable credential/access, or irreversible action makes owner input necessary.

**Final directive:** Complete the entire approved ICONOGRAPHY skill and its release candidate. Do not stop at Phase 3E, do not begin unapproved Phase 4 work, do not fabricate verification, and do not publish publicly without explicit final owner approval.
