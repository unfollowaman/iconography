# ICONOGRAPHY — Phase 3E Integrated Verification & Cross-Platform Qualification

**Assignment:** Integrated testing, adversarial verification, cross-platform qualification, and release-readiness assessment  
**Authorized phase:** Phase 3E only  
**Repository:** https://github.com/unfollowaman/iconography  
**Branch policy:** Owner-approved `main`  
**Critical boundary:** Verification only. No release publication, release tag, scope expansion, or self-approval.

---

## 1. Authorization and mission

The owner has authorized a separate Phase 3E assignment after implementation of Phases 3B, 3C, and 3D.

Independently verify the integrated system:
- Layer A Universal Core instructions.
- Layer B Python standard-library utilities.
- Layer C platform adapters, documentation, and packaging.
- BM-01 through BM-12 benchmark suite.
- Cross-layer safety, preservation, determinism, and reporting contracts.
- Native platform behavior and supported host installation/invocation paths where practical.

Treat the prior implementation report as claims to verify, not facts to assume.

Reported implementation baseline:
- Layer A: 13 Markdown files, 784 total lines; `SKILL.md` 74 lines.
- Layer C: full ZIP and lite bundle, claimed reproducible.
- Benchmarks: 34 synthetic fixtures, 12 benchmark definitions, 45 subcases.
- Phase 3A: seven files reportedly unchanged by SHA-256.
- Frozen specification hash reportedly unchanged.
- Benchmark execution, external renderers, native Windows/macOS, and live platform tests deferred.

Choose one evidence-supported terminal status:
- `PHASE_3E_PASS_READY_FOR_OWNER_ACCEPTANCE`
- `PHASE_3E_CONDITIONAL_PASS`
- `PHASE_3E_FAIL`
- `PHASE_3E_BLOCKED`

A PASS requires executed evidence. It does not mean owner acceptance or release authorization.

## 2. Frozen architecture and scope

ICONOGRAPHY is a general-purpose, local-first, agentic SVG engineering skill—not a web app, SaaS product, browser editor, dashboard, or React/Vite workbench.

Architecture:
- **Layer A:** tool-neutral Markdown workflows; no runtime dependency.
- **Layer B:** optional Python standard-library utilities.
- **Layer C:** platform adapters, packaging, and distribution.

Primary modes:
1. Create from Reference.
2. Modify Existing SVG.
3. Create Variations.
4. Batch Generation.
5. Debug & Repair.

Supporting capabilities:
- SUP-01 Optimize.
- SUP-02 Inspect & Audit.
- SUP-03 Compound Execution Routing.
- SUP-04 Brownfield Exemplar Extraction & Design-Token Alignment.

Animation and automatic raster-to-vector tracing remain out of scope. Layer A must remain useful without Python, GitHub, terminal access, or a specific vendor/model. Layer B is optional.

## 3. Preflight and integrity

Before testing:
1. Inspect repository tree, branch, working-tree state, OS, architecture, Python version, and available tools.
2. Read `SPECIFICATION.md`, approved Phase 3 plan/architecture/decisions, Phase 3A closure report, unified Phase 3B–3D report, traceability, benchmark docs, README, PLATFORMS, CHANGELOG, Layer A, Layer B, packaging builder, manifests, fixtures, and harness.
3. Record initial commit SHA and environment.
4. Capture baseline hashes before executing tests.
5. Preserve user changes and source fixtures.

### 3.1 Frozen specification

Expected SHA-256:

`2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`

Verify before and after. Do not edit, reformat, rename, move, or regenerate `SPECIFICATION.md`. If initial hash differs, stop and report.

### 3.2 Phase 3A integrity

Verify hashes against the exact digests in `docs/architecture/validation/PHASE_3A_FINAL_CLOSURE_REPORT.md` for:
- `iconography/scripts/README.md`
- `iconography/scripts/svg_audit.py`
- `iconography/scripts/svg_preview_sanitize.py`
- `iconography/scripts/svg_stage.py`
- `tests/test_svg_audit.py`
- `tests/test_svg_preview_sanitize.py`
- `tests/test_svg_stage.py`

Do not infer expected hashes from current files. For mismatch, preserve evidence, determine whether it is content drift or evidence/path discrepancy, and do not revert automatically.

### 3.3 Git environment and sync

Previous report said AI Studio execution container had no `.git` metadata. Verify current environment:
- If `.git` exists, record branch, HEAD, and status.
- If absent, continue non-Git checks and mark Git-dependent checks unavailable.
- Do not initialize a repository, fabricate commits, create branches, or rewrite history.
- Do not investigate remote synchronization or ask owner to push. Owner handles AI Studio/GitHub UI sync through established workflow.

### 3.4 Explicit `.gitignore` audit

The previous report listed `dist/`, `__pycache__/`, `*.py[cod]`, and `.env*`, but did not explicitly confirm the previously approved `.DS_Store` exclusion.

Verify `.DS_Store` remains ignored. Also verify `dist/`, Python bytecode/cache, `.env`, and intended environment-file patterns. Do not silently edit `.gitignore`. If `.DS_Store` is missing, record the exact defect and recommend a minimal correction. Only apply a correction if repository state is valid, auditable, and safe; otherwise leave it for a narrowly scoped follow-up.

## 4. Testing safety and evidence rules

- Test actual behavior, not only documentation.
- Use isolated temporary directories.
- Preserve original fixtures and source files.
- Never execute SVG scripts or embedded active content.
- Do not fetch external resources unless explicitly required and authorized.
- Use synthetic fixtures only.
- Keep outputs and temp files outside source tree unless intended evidence.
- Clean only test-owned directories after sentinel/ownership validation.
- Never overwrite original SVGs.
- Preserve raw failure output.
- Distinguish native tests from mocks, static checks, and smoke checks.

Use statuses accurately: `PASSED`, `FAILED`, `SKIPPED`, `BLOCKED`, `NOT_RUN`, `STATICALLY_CHECKED`, `SMOKE_CHECKED`, `DEFERRED`, `NOT_YET_RATIFIED`.

A command listed in a report is not proof it ran. A mocked test is not native OS validation. A smoke check is not an integrated test.

## 5. Workstream A — Layer A integrated verification

### Structural checks
Verify:
- Exactly 13 intended Layer A files.
- `SKILL.md` <=250 lines.
- Total <=2,890 lines.
- Recalculate every file count; verify or explain reported 784 lines.
- All `[[doc-id]]` references resolve.
- Relative Markdown links and anchors resolve.
- No duplicate document IDs, stale filenames, retired terms, or contradictory instructions.

### Neutrality and scope
Inspect every Layer A file for vendor/product lock-in, provider-specific syntax, required external CLI/binary/script, browser workbench/SaaS/React/editor assumptions, mandatory Python/filesystem access, false host capability claims, and unsupported animation/auto-tracing claims.

Verify capability discovery and fallback instructions are practical across hosts with different tool access.

### Behavioral instruction evaluation
Execute representative scenarios covering:
- All five primary modes.
- SUP-01 through SUP-04.
- Ambiguous requests and missing file access.
- No Python/runtime execution.
- Existing SVG preservation.
- Batch partial failure.
- Unsafe/external SVG references.
- Requests for excluded animation or auto-tracing.
- Brownfield token extraction with third-party asset caution.
- Honest completion reporting.

For each scenario record exact input, host/model/environment, expected routing/safety behavior, observed output/evidence, evaluation criteria, and limitations. Do not claim broad reliability from a small sample. If no live host/model is available, mark behavioral evaluation `BLOCKED` or `NOT_RUN`; static inspection is not a substitute.

### Preservation checks
Use synthetic before/after examples to verify preservation guidance for viewBox, dimensions, IDs/classes, gradients, filters, masks, clipping paths, symbols, accessibility metadata, unrelated geometry/content, originals, and reversible outputs.

## 6. Workstream B — Layer B regression and adversarial testing

Run the full existing test suite, including Phase 3A regression tests. Historical Phase 3A reference was 59 collected, 55 passed, 0 failed, 4 platform-gated skips; current totals may differ due to added tests.

Canonical command where applicable:

```bash
python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v
```

Determine whether benchmark harness tests are included in discovery; run them deliberately if not.

### `svg_audit.py`
Test valid/minimal SVG, namespace variants, malformed XML, DTD/entity rejection, CSS parsing, quoted strings/escapes/parentheses/braces/comments/unclosed `url()`, external URIs, `xml:base`, href/xlink variants, data URI/resource limits, filter/viewBox ceilings, duplicate IDs, mixed-content ordering, diff/canonicalization, batch limits/failure isolation, JSON schema, error tokens, exit codes, stdout/stderr contracts.

### `svg_preview_sanitize.py`
Test active content, scripts, event handlers, SMIL, external URI variants, arbitrary xlink prefixes, namespace handling, CSS parser evasions, benign raster data URI and size limits, mixed text ordering, sentinel schema/tool/path binding, corrupt/copied/foreign/wrong-tool/stale sentinels, cleanup ownership, output collisions, preservation of pre-existing output, concurrency, failure cleanup, TOCTOU, and re-audit before preview exposure.

### `svg_stage.py`
Test manifest validation, extension/file-type validation, PNG/WebP magic, overwrite authorization, staging path validation, symlink/path traversal defenses, TOCTOU hashes, Halt-Before-First-Overwrite, atomic replacement, ledger/receipt validity, stale receipt invalidation, commit failure/rollback, partial artifact cleanup, sentinel cleanup, permission failures, repeated/concurrent invocation, rollback counts/status, and error envelopes.

Use disposable directories only.

### Non-root tests
Where possible run genuine permission-denied scenarios as an unprivileged user. Record UID, filesystem, modes, scenario, exit code, output, stderr, rollback hashes, and residual artifacts. Do not count mocked exceptions as native filesystem verification. If root-only environment prevents this safely, mark native tests blocked and report mocks separately.

## 7. Workstream C — BM-01 through BM-12 execution

Read all `tests/cases/BM-01.json` through `BM-12.json`, cases README, fixture manifest/README, harness, approved benchmark plan, and Phase 2 decisions.

Before running, create a matrix of benchmark ID/title, subcases, fixture IDs, operation, approved expected result, threshold status, environment, and safety classification.

### Fixture integrity
Verify all 34 reported fixtures, their clean-room provenance, manifest hashes, case references, and unchanged source hashes. No Horizon/private assets or copied third-party assets. If provenance is not established, block affected cases.

### Execution
Run the harness validation/dry-run first. Confirm it cannot execute active SVG content or mutate source fixtures. Then execute all runnable approved BM-01–BM-12 cases and 45 reported subcases, unless blocked by missing dependency or unratified criteria.

Capture per subcase:
- Run ID, BM/subcase ID, fixture IDs/hashes.
- Operation/tool version and environment/profile.
- Timing where relevant.
- Raw and normalized result.
- Expected result and status.
- Failure/skip/block reason.
- Evidence path/hash.

Use isolated working copies. Verify fixture hashes before and after.

### Capability profiles
Verify the exact six axes and profile definitions from approved documents. Do not invent or rename axes. Execute the approved profile matrix where supported. Distinguish missing host capability from failure of the SVG utility.

### Unratified heuristics
Secondary metrics marked `NOT_YET_RATIFIED` must not become pass/fail gates. Do not invent thresholds. Keep raw observations separate from approved benchmark scores and list owner decisions needed.

### Result validation
Validate `iconography.report.v1`, required fields, status vocabulary, raw evidence, deterministic ordering where required, and correct handling of skipped/blocked/not-run. Conduct selected controlled reruns for determinism; do not extrapolate a selected rerun to the full suite.

## 8. Workstream D — external renderers and visual verification

Check availability/version of approved renderers such as resvg, `rsvg-convert`, Inkscape, or Chromium/Chrome headless. Do not install/download binaries unless permitted.

Use only synthetic fixtures. Disable network access where possible; use isolated profiles, timeouts, resource limits, and no active scripts/external resources.

For rendering cases record renderer/version, dimensions, format, settings, hashes, and approved comparison metrics. Do not invent similarity thresholds. Keep structural correctness and visual similarity separate. If no renderer or threshold is available, mark visual checks blocked/not run or not ratified—not passed.

## 9. Workstream E — native Windows and macOS

Native platform behavior must be tested on genuine native OS environments. Linux mocks do not qualify.

### Windows
Where available, test NTFS junctions/reparse points, symlinks/privileges, reserved device stems, trailing dots/spaces, ACL permission failures, atomic replacement/rollback, temp/sentinel cleanup, case-insensitive collisions, ZIP reproducibility/path separators, packaging exclusions/manifests.

Record Windows version, filesystem, Python version, permissions, and evidence. If unavailable, mark native checks `BLOCKED`/`NOT_RUN`.

### macOS
Where available, test APFS canonicalization, `/var` to `/private/var`, symlink resolution, permission failures, temp cleanup, atomic replacement/rollback, case-sensitivity assumptions, and packaging/ZIP reproducibility.

Record macOS version, filesystem, Python version, permissions, and evidence. If unavailable, mark native checks `BLOCKED`/`NOT_RUN`.

### Cross-platform packaging
Build full/lite bundles on each available native platform. Compare file inventory, paths, manifests, checksums, archive metadata, entry-point discovery, license placement, and exclusions. Require byte identity only where approved design specifies it; otherwise compare normalized manifests and explain.

## 10. Workstream F — Layer C packaging and repository hygiene

Inspect `tools/build_dist.py`.

Verify:
- Full bundle contains required distribution files.
- Lite bundle follows approved five-tier/non-silent OD-P2-01 policy.
- `--tier 0..4` behavior is correct.
- No required content silently truncated.
- Tier manifests accurately report included/omitted files.
- License and SPDX notices present.
- No tests, private fixtures, `.env`, Git metadata, caches, or development-only evidence leak unless approved.
- Symlink/junction traversal and path traversal rejected.
- Missing required files fail clearly.
- Output handling is safe.
- Checksums/build manifest are accurate.
- Rebuilds reproducible under approved definition.

Verify actual artifacts:
- `dist/iconography-lite.md`
- `dist/iconography.zip`
- `dist/CHECKSUMS.sha256`
- `dist/BUILD_MANIFEST.json`

Prior reported comparison hashes:
- Lite: `0316696ad839bd3d497fcdde19b5d3542fb8343cbc17545aa4aaa2b133659275`
- ZIP: `f4138c3d2a9d73023c1d8c8bb8c197088411920b97120d448c8e2e1c4ec5ee29`

Treat them as comparison points; explain legitimate differences. Independently rebuild in separate clean temp directories at least twice where practical. Compare bytes, manifests, entry ordering, timestamps, metadata, and compression.

Verify `.gitignore` covers `.DS_Store`, `dist/`, Python caches/bytecode, `.env`, and intended env files. If Git exists, verify `dist/` ignored and no build artifacts/secrets staged. Do not stage or commit changes. If Git absent, mark index checks unavailable.

**No GitHub Release, release tag, artifact publication, or stable/production release claim.**

## 11. Workstream G — live platform installation/invocation

Use `PLATFORMS.md` and approved plans as the target list. Report platforms such as Claude.ai, Claude Platform API, Claude Code, Codex, Antigravity, Gemini Apps Skills, Gems, and Meta-Consumer CI only if they are in the approved list.

For each:
1. Verify adapter instructions against current authoritative vendor docs.
2. Record URL/title/access date/version.
3. Confirm expected skill/package form.
4. Perform genuine install/invocation only if environment and authorization exist.
5. Test basic Layer A behavior.
6. Test optional Layer B only where supported.
7. Verify fallback without runtime/file tools.
8. Record local-file/privacy implications and limitations.

Statuses:
- `NATIVE_TESTED_PASS`
- `NATIVE_TESTED_FAIL`
- `DOCS_VERIFIED_NOT_LIVE_TESTED`
- `NOT_TESTED`
- `BLOCKED`

Documentation is not proof of live support. Do not ask for credentials or secrets. Mark unavailable account/permission requirements blocked.

## 12. Workstream H — integrated adversarial review

Run a bounded campaign using synthetic fixtures only. Cover:
- Prompt injection in SVG metadata/text/comments.
- Malicious filenames.
- XML entity/DOCTYPE and namespace evasions.
- CSS and URI parser evasions.
- `xml:base`, external references, data URI/resource ceilings.
- Path traversal, symlink/junction escape.
- Sentinel forgery/copying and stale receipts/ledgers.
- Concurrent staging/sanitization.
- Partial writes and rollback.
- Corrupt manifests/cases and fixture hash tampering.
- Private/secret file inclusion in bundles.
- Misleading benchmark statuses.
- False claims of render/write success.
- Unsafe platform permission/data disclosure instructions.

For each finding record ID, approved severity, affected layer/files, minimal reproduction, impact, confirmation status, remediation/regression test, and owner decision if needed.

Do not conduct destructive, denial-of-service, credential theft, or external network attack tests.

## 13. Performance and reliability

Where approved benchmark definitions require performance, record repeat count, warm/cold conditions, environment, input size, variance, and raw timings. Do not invent targets.

Measure where practical:
- Audit runtime vs SVG size/complexity.
- Sanitization runtime/memory.
- Staging/commit runtime and file count.
- Batch scaling.
- Harness overhead separately.
- Packaging duration and artifact size.

Unspecified thresholds remain `NOT_YET_RATIFIED`. Do not compare unlike machines without qualification.

## 14. Defect handling

This is testing, not broad feature development.

For each defect:
1. Record reproducible evidence.
2. Assign severity using approved taxonomy.
3. Identify affected requirements.
4. Determine whether a minimal correction is clearly within existing approved behavior.
5. Add focused regression coverage for confirmed defects where safe.
6. Preserve original evidence.
7. Record changed files and hashes.
8. Rerun affected tests.
9. Report remaining unexecuted tests.

Critical/high security defects stop affected qualification and prevent PASS. Do not alter `SPECIFICATION.md`, owner decisions, line ceilings, benchmark criteria, or license. Escalate changes requiring owner approval.

Do not commit/publish changes unless owner explicitly authorizes it. Do not stage files as part of testing.

## 15. Required evidence

Create/update evidence under `docs/architecture/validation/`, following repository conventions.

Primary report:

`PHASE_3E_INTEGRATED_VERIFICATION_REPORT.md`

Add focused benchmark/platform/adversarial evidence only where useful; avoid redundant sources of truth.

The integrated report must include:
1. Executive verdict.
2. Authorization/scope.
3. Initial repository/environment state.
4. Frozen hash before/after.
5. Phase 3A integrity.
6. Layer A structural/static/behavioral results.
7. Layer B regression/adversarial results.
8. BM-01–BM-12 execution.
9. Renderer/visual verification.
10. Windows results.
11. macOS results.
12. Packaging/reproducibility.
13. `.gitignore`/repository hygiene.
14. Live platform matrix.
15. Adversarial findings/remediation.
16. Performance/reliability.
17. Files changed and reasons.
18. Exact commands/outcomes.
19. Limitations/blocked checks.
20. Owner decisions required.
21. Release-readiness assessment.
22. Explicit statement that no release was published.
23. Recommendation for owner acceptance or remediation.

Benchmark results must use approved `iconography.report.v1` where applicable. Preserve raw evidence and distinct statuses. Never convert skipped/blocked/not-run into success. Keep unratified heuristics separate.

Record commands, working directory, OS, tool versions, fixture hashes, output hashes, and environment limits. Never include secrets or private assets.

## 16. Acceptance criteria

### Integrity
- [ ] Frozen specification hash unchanged.
- [ ] Phase 3A hashes match closure evidence.
- [ ] No unexplained source/fixture changes.
- [ ] Repository state accurately recorded.

### Layer A
- [ ] 13-file inventory and line ceilings verified.
- [ ] Links/IDs valid.
- [ ] Neutrality/scope audit complete.
- [ ] Behavioral scenarios executed or explicitly blocked.
- [ ] Preservation and verification claims accurate.

### Layer B
- [ ] Full regression suite executed.
- [ ] Security/adversarial cases executed.
- [ ] Native non-root permission tests where required.
- [ ] Failure/rollback behavior verified.
- [ ] No unresolved blocking Critical/High findings.

### Benchmarks
- [ ] BM-01–BM-12 accounted for.
- [ ] Fixture hashes/provenance verified.
- [ ] Runnable approved subcases executed.
- [ ] Blocked/skipped/not-run explained.
- [ ] Results schema validated.
- [ ] No unratified thresholds invented.
- [ ] Fixture source hashes unchanged.

### Renderers/platforms
- [ ] Approved renderer checks completed where required.
- [ ] Native Windows/macOS checks completed where required.
- [ ] Platform matrix distinguishes live tests from docs review.

### Layer C
- [ ] Full/lite packaging policy verified.
- [ ] License/required files included.
- [ ] Exclusions/security verified.
- [ ] Reproducibility checked.
- [ ] `dist/` ignored and not tracked.
- [ ] `.DS_Store` exclusion verified.
- [ ] No release published.

### Security/release
- [ ] Integrated adversarial review complete.
- [ ] No unresolved blocking Critical/High findings.
- [ ] Medium/Low findings dispositioned.
- [ ] Performance claims supported by measurements.
- [ ] Owner acceptance remains pending.

If a mandatory check is unavailable, do not silently lower the bar. Use conditional pass/block/fail according to approved architecture and explain.

## 17. Unavailable environments

For every unavailable check state:
- Why it could not run.
- Whether it is mandatory for acceptance.
- Exact environment required.
- Reproducible maintainer command/procedure.
- Status `BLOCKED` or `NOT_RUN`.

Examples: native Windows/macOS, live platform account, real LLM host, external renderer, or Git index. A command list is not execution evidence.

## 18. Final response format

Return:
1. Overall Phase 3E verdict.
2. Authorization respected; no release/tag.
3. Preflight/integrity and `.gitignore`.
4. Layer A results.
5. Layer B results.
6. BM-01–BM-12 results by benchmark/subcase.
7. Renderer/visual results.
8. Windows results.
9. macOS results.
10. Layer C packaging/reproducibility.
11. Live platform matrix.
12. Adversarial findings.
13. Performance/reliability.
14. Files changed and reasons.
15. Deferred/blocked checks.
16. Release-readiness assessment.
17. Owner decisions, including unratified heuristics.
18. Recommended next action.

Do not self-approve Phase 3E or ask to publish a release.

## 19. Final directive

Execute Phase 3E as a rigorous, evidence-led qualification campaign. Verify prior claims independently. Run real tests where possible. Distinguish static, smoke, mocked, native, and live platform tests. Execute BM-01–BM-12 without inventing thresholds. Verify renderer and native platform behavior only in genuine environments.

Preserve the frozen specification, approved decisions, Phase 3A integrity, user data, and clean-room fixture policy.

**No GitHub Release. No release tag. No Phase 4 work. No self-approval.**

The handoff must be an auditable Phase 3E verification report with clear evidence, unresolved limitations, and an explicit recommendation for owner acceptance or further remediation.
