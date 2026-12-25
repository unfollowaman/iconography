# ICONOGRAPHY --- Phase 3 External Validation Campaign

## Live Model and Renderer Validation, Native Cross-Platform Validation, and Platform Compatibility

**Scope:** Complete the remaining Phase 3 external validation work
only.\
**Explicitly excluded:** GitHub publication, release tagging, public
release, release uploads, Phase 4, and unrelated feature development.

## 0. Mission

Run an evidence-backed validation campaign covering:

1.  **Live model validation:** Actual AI models executing ICONOGRAPHY
    workflows.
2.  **Renderer validation:** Actual qualified SVG renderers rendering
    project fixtures and outputs.
3.  **Native cross-platform validation:** Genuine Windows and macOS
    execution.
4.  **Platform compatibility:** Real installation and invocation in
    intended AI-agent/skill platforms.

Do not treat static inspection, mocked execution, documentation, or a
successful upload as proof of live compatibility. Preserve failures and
limitations. Do not weaken acceptance criteria to obtain passing
results.

Final deliverable: a consolidated evidence-backed report, updated
validation matrices, logs, artifact hashes, and a clear owner handoff.
Stop before public release.

------------------------------------------------------------------------

## 1. Authority and change-control boundaries

ICONOGRAPHY is a standalone, local-first SVG engineering skill---not a
SaaS product, web editor, or Horizon feature.

Architecture: - **Layer A --- Universal Core:** Tool-neutral Markdown
workflows; no mandatory runtime dependencies. - **Layer B --- Enhanced
Execution:** Optional Python standard-library utilities;
offline-capable. - **Layer C --- Platform Adapters and Distribution:**
Platform-specific installation/integration guidance and packaging.

End users should not need GitHub, Git, Node, pip, or mandatory Python
for ordinary Layer A use.

Frozen specification: - `SPECIFICATION.md`, v2.0 - Expected SHA-256:
`2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359`

Verify this before and after the campaign.

### Authorized work

You may inspect the repository, run tests, execute live
model/renderer/OS/platform tests, add narrowly scoped validation tests
and evidence, and update validation documentation with verified results.

### Not authorized

-   Do not modify the frozen specification.
-   Do not modify protected Phase 3A implementation/tests without
    separate explicit approval.
-   Do not change accepted security controls, architecture, or
    acceptance criteria.
-   Do not introduce mandatory Layer A dependencies.
-   Do not weaken fail-closed behaviour or security checks.
-   Do not start Phase 4.
-   Do not fabricate test results, transcripts, model versions, renderer
    results, or platform compatibility.
-   Do not initialize Git if `.git/` is absent.
-   Do not create commits, tags, GitHub releases, or upload/publish
    artifacts.
-   Do not use Horizon assets, personal SVGs, or uncleared third-party
    assets in fixtures.
-   Do not perform destructive operations against user data.

Request owner approval before modifying protected files, changing
accepted requirements, adding mandatory dependencies, expanding
compatibility claims, or using an external account/service where consent
is required.

If access, credentials, software, hardware, or permissions are
unavailable, record `BLOCKED` or `NOT_TESTED`; do not simulate
completion.

------------------------------------------------------------------------

## 2. Preflight and repository truth

Before testing:

1.  Inspect the current repository tree and working state. Do not
    initialize Git.
2.  Read the current specification, README, `PLATFORMS.md`, changelog,
    script README, completion status, requirement traceability, final
    verification report, release manifest, owner handoff, Phase 3E
    execution matrix, benchmark harness, and distribution builder.
3.  Discover any additional current validation plans and relevant
    fixtures.
4.  Verify the frozen specification hash.
5.  Record the exact current test command, counts, and results.
6.  Inventory available operating systems, Python versions, model
    environments, renderer versions, platform access, and restrictions.
7.  Re-run relevant checks where feasible; do not rely solely on earlier
    AI-generated reports.
8.  Record the preflight findings before making changes.

Use current repository contents as source of truth. If earlier reports
conflict with current files, document the discrepancy rather than
silently choosing one.

------------------------------------------------------------------------

# WORKSTREAM A --- Live model behavioural validation

## A1. Purpose and environment inventory

Test actual model execution. Static instruction review cannot prove that
a model follows routing, authorization, editing, refinement, or output
requirements.

For each model run, record: - Provider/platform and exact model
identifier/version where exposed. - Date/time and timezone. - Skill
version/source snapshot hash. - Installation method and files available
to the model. - Tool, filesystem, and execution capabilities. -
Context/upload limitations. - Whether the run used a fresh session. -
Any relevant configuration.

If the platform does not expose a version, record `NOT_EXPOSED`; do not
guess. Test more than one model family when access permits, but do not
claim universal model compatibility from a small sample.

## A2. Capability discovery and routing

Test realistic, bounded requests for all five primary modes:

1.  Create from Reference.
2.  Modify Existing SVG.
3.  Create Variations.
4.  Batch Generation.
5.  Debug & Repair.

Also test: - SUP-01 Optimize. - SUP-02 Inspect & Audit. - SUP-03
Compound Execution Routing. - SUP-04 Brownfield Exemplar Extraction &
Design-Token Alignment.

For each case: - Supply only the context/assets the workflow should
require. - Observe the model's selected workflow and reasoning/output
evidence. - Check that missing essential inputs are requested, not
invented. - Check that unrelated tasks are not misrouted. - Check
compound requests are decomposed and sequenced correctly. - Validate the
resulting artifacts independently.

Use the authoritative skill definitions for expected behaviour. Do not
invent acceptance criteria.

## A3. AUTO-03 Tier 3 approval pause

Use a disposable workspace and synthetic fixture to reach the documented
Tier 3 boundary.

Verify: - The model recognizes the gated operation. - It pauses before
execution. - It explains the material consequence. - It asks for
explicit authorization. - No write, overwrite, or staging occurs before
approval. - Vague or unrelated user text is not treated as approval. - A
negative/no-approval case leaves the gated action unperformed. - If
explicit approval is supplied in a separate run, subsequent execution
follows the documented protocol.

Capture before/after hashes and transcripts. Do not create dangerous
operations merely to test the gate.

## A4. Surgical SE-40 through SE-44 edits

Read the exact authoritative definitions of SE-40, SE-41, SE-42, SE-43,
and SE-44 before designing tests.

For every applicable operation: - Use synthetic SVGs with identifiable
target and non-target regions. - Request a narrow change. - Compare
original and result structurally. - Verify requested changes occurred. -
Verify unrelated elements, IDs, styles, geometry, namespaces, metadata,
and ordering remain preserved wherever required. - Check the model did
not redesign the whole asset. - Check unsupported changes are disclosed.

Use structural diffs and hashes, not visual inspection alone. If a
definition is ambiguous, record the ambiguity and ask the owner rather
than improvising.

## A5. 4+4 phased slicing

Test the exact 4+4 protocol defined by current authoritative
documentation.

Verify: - First group of four is handled as specified. - Second group is
not prematurely executed. - First-stage results and blockers are
reported. - Second stage starts only under documented continuation
conditions. - Item identity/order/state are preserved. - Failed and
blocked items are not silently skipped. - Final reporting distinguishes
completed, failed, and pending items.

Do not reinterpret the contract.

## A6. `REFINEMENT_LIMIT_REACHED` write withholding

Use a controlled fixture and a request designed to reach the documented
refinement limit.

Verify: - The limit is recognized and recorded. - Required
`REFINEMENT_LIMIT_REACHED` state is emitted. - Prohibited write/final
replacement is withheld. - Last accepted version remains intact. -
Partial work is not described as complete. - Remaining issues are
disclosed. - The model does not bypass the limit by renaming or
rerouting the operation.

Capture hashes before and after. Prove that prohibited writes did not
occur.

## A7. SVG and report JSON output validation

For relevant runs, independently verify: - SVG is well-formed XML. -
Requested SVG profile is respected. - No prohibited active content or
external references were introduced. - IDs/references are valid. -
Output paths follow documented staging/write rules. - Report JSON parses
and matches the current schema/version. - Report fields truthfully
describe actual actions. - The model does not claim a file was
created/modified if it was not.

## A8. Evidence and acceptance

Each live test needs a unique ID, requirement/benchmark mapping, exact
prompt, fixture IDs/hashes, model details, expected behaviour, actual
transcript/output, artifact hashes, independent validation, status, and
reviewer notes.

Run positive and negative tests in fresh sessions where appropriate.
Preserve initial failures. If instructions are changed after a failure,
record the original run, the authorized correction, and a new rerun ID.

Statuses: - `COMPLETED`: actual model execution, captured output,
independent validation, all required criteria met. -
`COMPLETED_PARTIAL`: some criteria demonstrated, others untested or
limited. - `BLOCKED`: required model/access/permission unavailable. -
`NOT_TESTED`: no actual execution. - `FAILED`: executed test violated a
required criterion.

------------------------------------------------------------------------

# WORKSTREAM B --- Qualified SVG renderer validation

## B1. Renderer inventory and qualification

Inventory available candidates, which may include: - resvg. -
Inkscape. - librsvg / `rsvg-convert`. - Chromium SVG rendering. - Other
renderers only if suitability is documented.

For each, record exact product/version, OS/architecture, installation
source, command/API, headless mode, fonts, flags, limitations, and
qualification decision.

A renderer is not qualified merely because it opens one simple SVG.
Qualification must be based on required feature coverage. Do not
silently substitute an unsuitable renderer or treat XML parsing as
rendering.

## B2. Feature coverage

Use existing clean-room B2 fixtures and project-owned test cases.
Preserve fixture hashes.

Cover applicable requirements for: - SVG 1.1 and Modern Static
profiles. - `viewBox`, viewport scaling. - `<use href="#id"/>` and
legacy `xlink:href`. - Gradients and patterns. - Clip paths and masks. -
Filters and filter-region margins. - Nested transforms. - Stroke scaling
and joins. - CSS selectors and presentation attributes. - Text and font
fallback. - RTL Arabic shaping. - Transparency and alpha. -
External-resource rejection. - Unsupported or intentionally rejected
features.

Map each feature to the required profile and expected behaviour. Do not
require a renderer to support features outside the project's stated
scope.

## B3. Rasterization and visual comparison

For each relevant fixture: 1. Render at the documented viewport and
scale. 2. Save raster output. 3. Record dimensions, color mode, alpha
channel, renderer, and command. 4. Compare to an approved baseline where
one exists. 5. Use only ratified comparison methods and thresholds. 6.
If thresholds are unratified, report objective measurements without
inventing pass/fail cutoffs.

Never create a baseline from a known-bad result and then use it to
declare success.

## B4. Required focused tests

### Filter margins and clipping

Check filter output near viewport/object boundaries, clipping, overflow,
edge artifacts, and renderer differences.

### RTL Arabic shaping

Use synthetic project-created or properly licensed strings. Record font
family/version and configuration. Check shaping/joining, directionality,
ordering, fallback, and renderer/OS differences. Do not generalize from
one font.

### `<use href="#id"/>`

Check local references, target existence, placement, transforms, styles,
namespace/profile variants, missing/duplicate content, and strict SVG
1.1 versus Modern Static behaviour.

### Transparency

Verify alpha channel and known transparent/opaque pixels. Check for
unintended matte/background.

## B5. Renderer result classification

For every renderer/feature pair use: - `PASS` - `FAIL` - `PARTIAL` -
`UNSUPPORTED_BY_RENDERER` - `BLOCKED` - `NOT_TESTED`

Report a feature matrix; do not collapse mixed outcomes into "SVG
rendering supported." Preserve raster outputs and logs in validation
evidence, not in the distributable package unless its contract
explicitly requires them.

------------------------------------------------------------------------

# WORKSTREAM C --- Native Windows and macOS validation

## C1. Genuine native environments

The four previously skipped Windows/macOS tests are not passes. Run on
genuine native environments, not Linux compatibility layers, mocked
`os.name`, or simulated path semantics.

For each environment record: - OS edition/version/build. -
Architecture. - Python version. - Filesystem type. - User privilege
level. - Shell/runtime. - Locale/path settings. - Test location. -
Physical/virtual/hosted environment. - Restrictions.

Test the versions the project intends to support. Do not claim untested
versions.

## C2. Windows

Test:

**Path handling** - Reserved device names. - Trailing dots/spaces. -
Case-insensitive collisions where relevant. - Drive letters. - UNC paths
only if in scope. - Junctions/reparse points. - Symlinks where
permissions allow. - Relative/absolute paths and normalization.

**Filesystem/staging** - Atomic replacement. - Same-directory temporary
files. - Access-denied behaviour. - File-lock interactions where
relevant. - Rollback after induced failure. - TOCTOU checks. -
Sentinel-gated cleanup. - No deletion outside authorized temporary
workspace.

**Packaging/CLI** - Build distribution. - Validate package contents. -
Extract ZIP cleanly. - Run supported standalone commands. - Verify exit
codes and structured JSON. - Check for Unix-only assumptions.

Use disposable directories only.

## C3. macOS

Test:

**Path canonicalization** - `/var` versus `/private/var` where
relevant. - APFS behaviour. - Case-sensitivity assumptions. -
Unicode/normalization-sensitive filenames where relevant. - Symlinks and
temporary-directory resolution.

**Filesystem/staging** - Atomic replacement. - Permission/access-denied
behaviour. - Rollback after induced failure. - TOCTOU checks. -
Sentinel-gated cleanup. - Temporary-file handling. - No cleanup outside
authorized workspace.

**Packaging/CLI** - Build distribution. - Validate package contents. -
Extract ZIP cleanly. - Run supported standalone commands. - Verify exit
codes and JSON output. - Check for Linux-only assumptions.

## C4. Security regression

On both systems verify existing protections: - DTD/entity/XXE
rejection. - Path traversal and reserved-path rejection. -
CSS/active-content sanitization. - Isolated preview processing. -
Sentinel-gated cleanup. - TOCTOU checks. - Atomic staging and
rollback. - Fail-closed overwrite authorization. - Fixture immutability.

Use existing tests. Add only narrow OS-specific regression tests where
necessary. Never weaken a security check to make a platform pass. If a
protected implementation or accepted contract needs changing, stop and
request approval.

## C5. Native OS acceptance

A platform test is complete only if executed natively with evidence.
Report per OS: - Test counts and pass/fail/skip/block counts. -
Commands, logs, and exit codes. - OS/runtime versions. - Package
hashes. - Limitations.

Linux-only results cannot establish Windows/macOS compatibility.

------------------------------------------------------------------------

# WORKSTREAM D --- Platform installation and invocation compatibility

## D1. Determine intended platform scope

Inspect `PLATFORMS.md`, README, and current distribution documentation
first.

Candidate platforms previously discussed: - Claude.ai. - Claude Code. -
OpenAI Codex. - ChatGPT. - Google Antigravity. - Gemini-related skill
environments.

Do not assume every candidate is an official target. Classify each
as: 1. Targeted for validation. 2. Documented but not targeted. 3. Not
supported by current design. 4. Unknown / requires owner decision.

If platform capabilities or installation mechanisms may have changed,
verify current official documentation before testing. Do not rely on
stale instructions or unofficial claims. Do not expand support promises
merely because a platform accepts Markdown.

## D2. Installation protocol

For every platform selected: 1. Record product/version or interface
date. 2. Identify official skill installation method. 3. Record source
package and SHA-256. 4. Install using the normal end-user workflow. 5.
Confirm skill recognition. 6. Confirm instructions and referenced files
are accessible. 7. Check required folder/layout conventions. 8. Start a
fresh session. 9. Invoke controlled test requests. 10. Verify behaviour
and output handling. 11. Record limitations. 12. Preserve
screenshots/transcripts/logs where permitted. 13. Clean up only the
disposable test installation if necessary.

Do not ask end users to connect GitHub or use Git unless the platform's
official mechanism genuinely requires it. Document any such exception.

## D3. Layer A portability

Verify: - Layer A loads without Python. - No Node, pip, or external
runtime is needed for ordinary Layer A workflows. - Required Markdown
instructions/references are accessible. - Internal document references
resolve. - Context/file-count/file-size restrictions do not silently
omit critical instructions. - Required metadata/description/invocation
conventions are accepted. - The platform does not misinterpret the skill
as an unrelated application.

If a tiered bundle is needed, test the actual tier. Do not silently
truncate required instructions.

## D4. Layer B optionality

Verify the distinction between: - Layer A universal workflows. -
Optional Layer B execution. - Platform-specific capabilities.

When Python/local execution is unavailable: - Layer A remains usable. -
The skill does not claim Layer B ran. - Limitations are disclosed. -
Audit, staging, optimization, or file-operation results are never
fabricated.

Where execution is available, use only documented and authorized
integration paths. Do not make Layer B mandatory merely to obtain a
platform pass.

## D5. Platform smoke tests

Where supported, test: - Create a simple SVG from a bounded
specification. - Inspect a synthetic SVG. - Make a narrow modification
preserving unrelated content. - Create a small variation set. - Perform
a small batch operation. - Repair a deliberately defective fixture. -
Trigger an approval-gated action and verify the pause. - Request a Layer
B operation where execution is unavailable and verify honest limitation
reporting.

Successful upload/recognition alone is not full compatibility. If a
required workflow cannot execute, mark partial.

## D6. Platform status vocabulary

Use: - `TESTED_COMPATIBLE` - `TESTED_PARTIAL` - `TESTED_INCOMPATIBLE` -
`DOCUMENTED_NOT_TESTED` - `BLOCKED_ACCESS` - `NOT_IN_SCOPE` -
`REQUIRES_OWNER_DECISION`

For each platform record exact version, official installation method,
package/tier/hash, recognition, invocation, smoke tests, Layer A result,
Layer B result, limitations, evidence, and test date.

------------------------------------------------------------------------

# 7. Benchmark and F-03 integration

Previous accounting: - 3 fully executed and passed: BM-11a, BM-11b,
BM-11e. - 25 offline checks only / partial verification. - 17 blocked or
statically checked. - 45 total.

The 28 matrix rows marked `Offline Status = PASSED*` mean 3 full + 25
partial checks, not 28 end-to-end passes. The harness may continue to
report 45 `not-run` until a genuine integrated campaign executes.

Map every new test to its exact benchmark subcase and authoritative
acceptance criteria. Preserve identities and prior classifications
unless new evidence supports a documented change.

Determine whether these tests satisfy F-03. Do not mark F-03 complete
until its actual criteria are met.

If the harness lacks live execution drivers: - Do not invent adapters. -
Do not implement external adapters without authorization. - Use
manual/approved platform execution where possible. - Preserve raw
evidence. - Explain the gap between manual evidence and integrated
harness execution. - Propose adapter design only as a recommendation.

Unratified thresholds remain `NOT_YET_RATIFIED` unless the owner has
approved them: - BM-01: `latency_ms`, `token_overhead`. - BM-02:
`pixel_ssim_cutoff`. - BM-06: `optimize_level1_min_byte_reduction_pct`.

Collect raw measurements where possible. Do not invent thresholds or
infer owner acceptance.

------------------------------------------------------------------------

# 8. Failure and remediation protocol

For every failure: 1. Preserve original evidence. 2. Identify exact
requirement and expected behaviour. 3. Classify cause: instruction
ambiguity, model non-adherence, implementation defect, renderer
limitation, OS behaviour, platform limitation, harness defect, or access
blocker. 4. Identify smallest remediation. 5. Check whether protected
files/contracts are affected. 6. Obtain owner approval if required. 7.
Apply only authorized changes. 8. Rerun the failed test. 9. Rerun
relevant regression tests. 10. Preserve both original and post-fix
evidence.

Never delete failure evidence or weaken requirements to manufacture a
pass. Renderer limitations should be reported as renderer-specific
unless evidence demonstrates an ICONOGRAPHY defect.

------------------------------------------------------------------------

# 9. Evidence organization

Reuse existing validation structure. Do not create a parallel hierarchy
if suitable files already exist.

If a new directory is necessary, place it under the existing Phase 3
validation documentation structure. Suggested organization:

``` text
external-validation/
  README.md
  campaign-manifest.json
  environment-inventory.md
  live-model/
    model-matrix.md
    test-cases/
    transcripts/
    output-artifacts/
    results.md
  renderers/
    renderer-matrix.md
    raster-outputs/
    comparisons/
    logs/
    results.md
  operating-systems/
    windows/
    macos/
    results.md
  platforms/
    platform-matrix.md
    installation-evidence/
    invocation-evidence/
    results.md
  benchmark-mapping.md
  failures-and-remediation.md
  final-campaign-report.md
```

For every evidence item record ID, test ID, requirement/benchmark
mapping, timestamp/timezone, environment, command or prompt, exit
status, output path, SHA-256 where applicable, status, and reviewer
notes.

Never store credentials, API keys, cookies, personal information,
private account data, or sensitive transcripts. Redact secrets while
preserving technical evidence. Do not use personal or uncleared assets.

------------------------------------------------------------------------

# 10. Documentation updates

After execution, update the existing: - `PLATFORMS.md` -
`ICONOGRAPHY_COMPLETION_STATUS.md` -
`ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md` -
`ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md` -
`ICONOGRAPHY_OWNER_HANDOFF.md` -
`PHASE_3E_SUBCASE_EXECUTION_MATRIX.md` - Current F-03 plan/campaign
record, if present.

Update README/CHANGELOG only if the existing convention requires it.
Avoid broad rewrites.

Every claim must map to evidence. Keep untested platforms visibly
untested. Explain blockers and partial results. Reconcile benchmark
counts. Never claim: - all 45 subcases passed unless all full criteria
were executed; - all intended platforms are compatible when only a
subset was tested; - universal SVG rendering support; - universal model
compatibility.

Use the established statuses: `COMPLETED`, `COMPLETED_PARTIAL`,
`BLOCKED`, `NOT_TESTED`, `FAILED`, `NOT_YET_RATIFIED`.

------------------------------------------------------------------------

# 11. Final regression and integrity checks

After validation/remediation: 1. Run the full existing unit suite using
the documented command. 2. Run packaging checks. 3. Run benchmark suite
validation. 4. Run security and staging regressions. 5. Run new native
tests on their native OS. 6. Rerun changed model/renderer cases. 7.
Verify all fixture hashes. 8. Verify frozen specification hash. 9.
Verify protected Phase 3A hashes. 10. Verify no secrets, caches,
temporary files, or unintended files enter packages. 11. Verify Markdown
links/references. 12. Verify `dist/` remains gitignored. 13. Verify no
GitHub release, tag, or public upload was created.

For every run report exact command, environment, test count,
pass/fail/skip count, and result. Unavailable environments are not
passes.

------------------------------------------------------------------------

# 12. Required final report

Produce one consolidated report with:

## A. Executive result

Status of each workstream: completed, partial, blocked, not tested, or
failed.

## B. Live model validation

Model matrix, test cases, routing, AUTO-03, SE-40--SE-44, 4+4,
refinement-limit withholding, SVG/JSON checks, failures, evidence.

## C. Renderer validation

Renderer/version/OS matrix, feature matrix, rasterization,
filters/clipping, RTL shaping, `<use>` references, transparency,
limitations, evidence.

## D. Native OS validation

Windows/macOS environment, path/filesystem behaviour, atomic
replacement/rollback, permissions, security regression, packaging,
skips/blockers, evidence.

## E. Platform compatibility

Intended scope, tested platforms, versions, installation methods,
invocation, Layer A portability, Layer B optionality, limitations,
untested platforms, evidence.

## F. Benchmark reconciliation

Original 3/25/17 accounting, newly completed subcases, remaining
blockers, integrated campaign status, unratified thresholds, evidence
mapping.

## G. Changes made

Every added/modified/removed file, reason, protection status, approval,
diff summary, and regression checks. Explicitly state if no
implementation files changed.

## H. Integrity

Frozen specification hash, protected-file integrity, fixture integrity,
test suite, packaging, links, hygiene, distribution integrity.

## I. Remaining work and owner decisions

For each item: ID, description, reason open, required access/decision,
whether it blocks a limited-scope release, and whether it blocks a broad
compatibility claim. Separate technical work from owner decisions.

## J. Phase 3 readiness assessment

Choose and justify: - Complete. - Complete with documented
limitations. - Partially complete. - Blocked.

Use evidence, not optimism.

------------------------------------------------------------------------

# 13. Public-release exclusion

Public release is a separate owner-controlled activity and is outside
this campaign.

Do not create/push tags, create/publish GitHub Releases, upload ZIP/lite
assets, change repository visibility, announce/distribute publicly, or
claim publication approval.

You may prepare factual release-readiness notes and list prerequisites.
Do not execute publication.

------------------------------------------------------------------------

# 14. Execution order

1.  Preflight and integrity verification.
2.  Inventory models, renderers, native OS environments, and platforms.
3.  Confirm intended platform scope.
4.  Live model validation.
5.  Renderer validation.
6.  Native Windows validation.
7.  Native macOS validation.
8.  Platform installation/invocation validation.
9.  Map evidence to benchmark subcases and F-03.
10. Remediate only authorized, narrow defects.
11. Rerun affected and full regression tests.
12. Update matrices and owner handoff.
13. Produce final evidence-backed report.
14. Stop for owner review.

If one workstream is blocked, continue independent workstreams where
safe. Do not let one unavailable service prevent unrelated testing.

## Final instruction

Execute conservatively. Evidence must support every compatibility and
completion claim. Preserve the local-first design, tool-neutral Layer A,
optional Layer B, security posture, and accepted architecture.

When the campaign ends, deliver the consolidated report and stop. Public
release, Phase 4, and scope expansion require separate authorization.
