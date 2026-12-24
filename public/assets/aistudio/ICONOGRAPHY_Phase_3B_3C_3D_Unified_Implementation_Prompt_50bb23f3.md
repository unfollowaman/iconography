# ICONOGRAPHY — Phase 3B + 3C + 3D Unified Implementation Prompt

**Execution mode:** One coordinated implementation assignment  
**Authorized phases:** Phase 3B, Phase 3C, Phase 3D  
**Branch:** `main`  
**Repository:** `https://github.com/unfollowaman/iconography`  
**Next owner-gated task:** Separate integrated testing, platform validation, and release-readiness assessment  
**Critical boundary:** Do not begin Phase 3E or the integrated testing campaign in this assignment.

---

## 1. Authorization and mandate

The project owner has formally accepted Phase 3A and explicitly authorized the next three workstreams together:

1. **Phase 3B — Layer A Universal Core:** implement the 13 Markdown skill files and their instruction architecture.
2. **Phase 3C — Layer C Platform Adapters & Distribution:** implement platform documentation, repository-facing documentation, licensing, changelog, and reproducible release-bundle build infrastructure.
3. **Phase 3D — Benchmark Suite Construction:** create BM-01 through BM-12 benchmark definitions, clean-room fixtures, evaluation protocol, and reproducible harness.

This is one coordinated implementation assignment. Preserve each phase's identity, deliverables, traceability, and acceptance criteria. Do not collapse the phases into an undocumented milestone.

**Phase 3E is not authorized.** The owner will assign integrated testing, benchmark execution/analysis, platform validation, release qualification, and release-readiness assessment as a separate task after this implementation assignment.

Do substantial repository work. Do not return merely a plan, scaffold, recommendations, or a list of files to create.

## 2. Project identity — non-negotiable

ICONOGRAPHY is a **general-purpose, local-first, agentic SVG engineering skill**. It is not an application, SaaS product, website, React/Vite workbench, dashboard, or browser-based SVG editor.

Architecture:

- **Layer A — Universal Core:** tool-neutral Markdown instructions, workflows, decision logic, and references. Must work without runtime dependencies.
- **Layer B — Enhanced Execution:** optional Python standard-library utilities that improve deterministic inspection, sanitization, staging, and verification.
- **Layer C — Platform Adapters & Distribution:** platform-specific integration/installation guidance, packaging, repository documentation, and release artifacts.

Layer A must remain useful when Python or filesystem execution is unavailable. Layer B is optional, never a prerequisite.

### Primary modes

1. Create from Reference.
2. Modify Existing SVG.
3. Create Variations.
4. Batch Generation.
5. Debug & Repair.

### Supporting capabilities

- SUP-01 — Optimize.
- SUP-02 — Inspect & Audit.
- SUP-03 — Compound Execution Routing.
- SUP-04 — Brownfield Exemplar Extraction & Design-Token Alignment.

Do not silently rename, merge, omit, or downgrade these capabilities.

### End-user model

- Users download/install the skill and invoke it through a supported AI environment.
- End users must not need GitHub, Git, a repository checkout, a developer environment, or a terminal for normal operation.
- Files and work history remain local unless users choose otherwise.
- GitHub is a source-development and distribution channel, not an operational dependency.
- Do not require private SVGs to be uploaded to a hosted service.
- The skill must inspect available host capabilities and adapt safely. Never promise unavailable file, script, rendering, or image-inspection capabilities.

## 3. Repository safeguards and frozen baseline

Before editing:

1. Inspect the actual repository tree, branch, and working-tree state.
2. Read the approved `SPECIFICATION.md`, Phase 3 plan, architecture documents, owner decisions, Phase 3A implementation, and Phase 3A closure report.
3. Identify exact planned filenames, directory conventions, and existing work.
4. Record initial commit SHA and working-tree state.

### Frozen specification

`SPECIFICATION.md` is frozen. Expected SHA-256:

`2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`

Do not edit, reformat, rename, move, regenerate, or otherwise modify it. Verify its hash before and after. If the initial hash differs, stop and report before proceeding.

### Baseline and Phase 3A

Baseline commit:

`c812d9e549e7289913182c71905d470166ebc355`

Baseline message:

`chore: import approved ICONOGRAPHY project baseline`

Phase 3A has been accepted by the owner. Preserve its implementation, tests, and evidence unless a concrete integration defect requires a narrow change. Explain and record any such change.

Phase 3A files include:

- `iconography/scripts/svg_audit.py`
- `iconography/scripts/svg_preview_sanitize.py`
- `iconography/scripts/svg_stage.py`
- `iconography/scripts/README.md`
- `tests/test_svg_audit.py`
- `tests/test_svg_preview_sanitize.py`
- `tests/test_svg_stage.py`

Do not casually refactor these utilities while authoring Layer A or packaging documentation.

### Git and artifact constraints

- Work directly on `main`.
- Use incremental, auditable commits.
- No force-push, history rewrite, or shared-history amendment/rebase.
- Preserve `.gitignore` entries: `__pycache__/`, `*.pyc`, `.DS_Store`, `.env`.
- Generated `dist/` artifacts must not be committed.
- Full ZIP and lite-bundle outputs are intended as GitHub Release assets, not tracked files.
- Do not spend time diagnosing remote synchronization or asking the owner to push. The owner handles AI Studio's GitHub UI synchronization in the established workflow. Report only the repository state actually visible to you.

### License

Approved license: MIT. Copyright: Aman Modi, 2026.

Expected locations:
- Root `LICENSE`.
- `iconography/LICENSE.txt`.
- `license: MIT` in `SKILL.md` frontmatter.
- SPDX identifier in the lite bundle.

Keep all notices consistent. Do not invent rights, warranties, endorsements, or third-party permissions.

## 4. Ratified decisions and scope constraints

Do not reopen approved decisions unless repository evidence proves a direct contradiction. If one exists, document it and request owner direction.

### Benchmark fixtures — B2

Use **pure synthetic clean-room fixtures only**.

Never use Horizon assets, personal/private SVGs, uncleared third-party SVGs, copied website assets, commercial icon-library assets, or unlicensed fonts/images. Author fixtures from scratch. Record provenance and ensure they are deterministic and redistributable.

### Layer A hard line ceilings

The Layer A deliverable contains 13 Markdown skill files.

- Total: **no more than 2,890 lines**.
- `SKILL.md`: **no more than 250 lines**.
- These are hard ceilings.
- Count mechanically and report exact per-file and total counts.
- Do not evade the limit by hiding essential Layer A instructions in unrelated documents or undocumented dependencies.
- Count supporting references according to the approved architecture.

### Out-of-scope

Respect frozen-spec exclusions, including:
- Animation.
- Automatic raster-to-vector tracing.

Do not add these to v1 through examples, implied capabilities, or prompts. Offer an in-scope alternative where appropriate.

### Neutrality and UX isolation

Layer A must be platform-neutral, tool-neutral, vendor-neutral, and provider-independent. It must not assume a specific model UI, browser workbench, React/Vite environment, editor, or fixed tool names.

Teach capability discovery:
1. Identify what the current host can actually do.
2. Select the strongest available workflow.
3. Use Layer B only if executable and appropriate.
4. Fall back to a manual, tool-neutral procedure when execution tools are unavailable.
5. Disclose verification limitations.

## 5. Phase 3B — Layer A Universal Core

### Objective

Implement the complete 13-file Layer A instruction system for all five primary modes and four supporting capabilities.

Read the approved Phase 3 plan and architecture documents for exact filenames, directory layout, and each file's responsibility. Do not invent a competing taxonomy when one already exists. If filenames are not fixed, choose a minimal coherent structure and map every file to approved requirements.

### Entry point: `SKILL.md`

Keep it at or below 250 lines. It should quickly explain:
- What ICONOGRAPHY does and does not do.
- Activation/use cases.
- Five primary modes and supporting capabilities.
- Request classification and workflow routing.
- Host capability discovery.
- Optional Layer B use and fallback.
- Ambiguity handling and essential clarifications.
- Source-file and user-asset protection.
- Completion reporting and verification limitations.

Keep it concise; put detailed procedures in designated workflow/reference files.

### End-to-end mode workflows

Each primary mode needs operational steps for intake, source/reference inspection, requirements extraction, SVG structure and coordinate-system inspection, design-token analysis, planning, execution, validation, output delivery, and limitations where applicable.

**Create from Reference**
- Separate observable visual characteristics from copied content.
- Extract reusable design tokens and layout/geometry principles.
- Respect ownership and licensing.
- Define output constraints before generation.
- Validate structure and visual intent where tools permit.

**Modify Existing SVG**
- Inspect before editing.
- Identify requested changes and unrelated structures to preserve.
- Preserve viewBox, dimensions, IDs, classes, gradients, masks, filters, clipping paths, symbols, accessibility metadata, and other structures unless change is required.
- Prefer targeted edits over wholesale regeneration.
- Track intended versus incidental changes.
- Never overwrite the only source copy without explicit authorization.
- Prefer a new output or reversible staging.
- Report unsupported or uncertain constructs.

**Create Variations**
- Define shared design-token and geometry constraints.
- State what varies and what remains invariant.
- Use deterministic naming and ordering.
- Prevent duplicate IDs and collisions.
- Validate every variant.
- Preserve visual-family coherence without making variants identical.

**Batch Generation**
- Define per-item and batch-level validation.
- Isolate failures.
- Report partial success honestly.
- Prevent one failed item from corrupting others.
- Use deterministic names and collision checks.
- Never claim batch success merely because some outputs exist.

**Debug & Repair**
Distinguish XML well-formedness, SVG structure, risky constructs, CSS/cascade, coordinate geometry, resource references, rendering differences, accessibility, and optimization. Prefer minimal repairs, preserve intended appearance, and explain uncertain changes. Do not silently remove content merely to make an audit pass.

### Supporting capabilities

Implement SUP-01 through SUP-04 according to approved design documents. Make their invocation and routing relationship to primary modes explicit.

SUP-04 must distinguish observable design characteristics, abstract reusable tokens, user-owned content, and third-party content requiring permission/clearance.

### Safety and truthful verification

Layer A must accurately communicate:
- SVG is active structured content, not harmless decoration.
- Do not execute scripts or embedded active content.
- Do not fetch external resources unless explicitly requested and permitted by host policy.
- Treat data URIs, CSS, namespaces, external references, filters, masks, and animation elements as areas requiring inspection.
- Text inspection is not equivalent to renderer validation.
- Do not claim sanitization unless the sanitizer ran and output was verified.
- Do not claim a file was saved, staged, or modified unless the host confirms it.
- Preserve originals and use reversible workflows.
- Do not upload private assets without authorization.

Align claims with actual Phase 3A behavior. Do not promise security guarantees beyond implementation.

### Layer B interoperability

Inspect actual CLI help, README, schemas, exit codes, output fields, and code for:
- `svg_audit.py`
- `svg_preview_sanitize.py`
- `svg_stage.py`

Explain use cases, inputs/outputs, safe invocation, interpretation, limitations, and fallback when Python is unavailable. Avoid duplicating full CLI manuals across every workflow.

### Phase 3B quality gates

Before marking implementation complete, check:
- Exactly 13 intended Layer A Markdown files.
- `SKILL.md` <=250 lines.
- Layer A total <=2,890 lines.
- Internal links and anchors resolve.
- No stale filenames, retired terms, or contradictions.
- No platform/vendor lock-in or workbench assumptions.
- No Python dependency for Layer A.
- All five modes complete.
- SUP-01 through SUP-04 present.
- Animation and auto-tracing not presented as supported v1 features.
- Preservation, safety, and verification honesty explicit.
- Layer B claims match implementation.

Create/update a traceability matrix mapping approved requirements to file/heading, status, evidence, and limitations. Do not claim owner acceptance.

## 6. Phase 3C — Layer C adapters and distribution

### Objective

Implement the approved platform adapters, repository documentation, licensing, changelog, and reproducible packaging foundations. Read the approved platform plan first. Do not add speculative integrations.

### Documentation

Reconcile and implement the approved versions of:
- Root `README.md`.
- `CHANGELOG.md`.
- Root `LICENSE`.
- `iconography/LICENSE.txt`.
- Installation/update instructions.
- Platform adapter documentation.
- Compatibility/capability notes.
- Packaging/release instructions.
- Troubleshooting and known limitations.
- Contribution/development guidance, if included in the plan.

Assess existing content before replacing it.

### README

Explain what ICONOGRAPHY is, its audience, modes/capabilities, three-layer architecture, local-first model, installation, host capabilities, optional Layer B, out-of-scope items, contribution paths where applicable, and license.

Do not describe it as a web app/SaaS/browser editor. Do not imply GitHub/Git is required for end users.

### Platform adapters

For each platform explicitly approved in the project plan:
- State adapter purpose and installation form.
- Verify platform loading/installation behavior from authoritative documentation or existing decisions.
- Keep platform-specific instructions outside Layer A.
- Identify required and optional capabilities.
- Provide safe fallbacks.
- Distinguish verified behavior from assumptions and untested instructions.
- Do not fabricate commands or UI paths.

If current platform behavior cannot be verified, write a clearly marked provisional note and list what the later testing assignment must verify.

### Reproducible packaging

Implement approved build mechanisms for:
1. Full distribution ZIP.
2. Lite bundle.

Inspect Phase 2 packaging decisions/prototype behavior first. Preserve canonical paths, names, manifest conventions, exclusions, and size ceilings.

Build process should:
- Use a clean staging directory.
- Include only approved distribution files.
- Exclude tests, development-only evidence, caches, temporary files, `.env`, and repository metadata unless explicitly required.
- Include license/attribution.
- Preserve correct directory layout and entry-point discovery.
- Validate required files and reject missing/empty content.
- Avoid symlink/junction traversal and unsafe path inclusion.
- Exclude secrets and private fixtures.
- Produce manifest/integrity metadata if required.
- Support reproducible rebuild and comparison.
- Write outputs under `dist/`; do not track them in Git.

Do not publish a GitHub Release or claim release readiness. This assignment creates packaging infrastructure and local build outputs only.

### Lite-bundle policy

Follow the ratified Phase 2 lite-bundle decision exactly. Never silently truncate files or omit required operational instructions. If the approved fallback condition occurs, stop the affected packaging operation, preserve the full bundle, record reason/measurements/content affected, and apply only the previously approved fallback. Do not invent a new omission policy.

### Changelog/versioning

Record actual work. Do not claim unexecuted tests passed or declare a production/stable release without authorization. Follow established versioning; if none exists, document a conservative proposal instead of silently introducing incompatible versioning.

## 7. Phase 3D — BM-01 through BM-12 suite construction

### Objective and boundary

Construct the benchmark suite defined in the approved plan: BM-01 through BM-12, including fixtures, metadata, harness, result schema, and documentation.

This assignment is **suite construction**, not the separate integrated test campaign. The later task will execute benchmarks, analyze results, validate platforms, and assess release readiness.

### Authoritative benchmark definitions

Read approved benchmark definitions and Phase 2 decisions first. Do not invent categories, thresholds, scoring weights, or success criteria that conflict with the approved plan.

If a definition is missing/ambiguous:
- Record the gap.
- Implement only unambiguous infrastructure.
- Mark the unresolved point for owner clarification.
- Do not silently guess.

### Fixtures

Use B2 pure synthetic clean-room fixtures only. Every fixture must:
- Be authored from scratch.
- Have purpose and BM mapping.
- Be deterministic with stable identifiers.
- Avoid Horizon, personal/private, copied, or uncleared third-party assets.
- Avoid third-party fonts/images unless explicitly permitted and licensed.
- Be small and inspectable.
- Include expected properties/evaluation notes where appropriate.
- Be safe to process as untrusted SVG input.

Create positive, negative, edge-case, and adversarial fixtures as benchmark definitions require.

### Harness and results

Implement the harness/metadata required by the approved plan. Where applicable it should:
- Discover cases deterministically.
- Validate fixture integrity before use.
- Run only intended operations.
- Capture tool/version/environment information.
- Record raw outputs and normalized measurements.
- Distinguish pass, fail, skipped, blocked, and not-run.
- Preserve failure details.
- Produce machine-readable results and readable summaries.
- Avoid network access.
- Never mutate source fixtures.
- Use isolated temporary directories and safe cleanup.
- Support repeatable execution/comparison.

Do not execute untrusted SVG active content. If rendering is required, document renderer requirements and defer execution.

### Scoring

Use only approved scoring rules/thresholds. If thresholds are absent, report raw measurements and `NOT_YET_RATIFIED`; do not fabricate pass/fail thresholds.

Keep functional correctness, security, preservation fidelity, visual similarity, determinism, performance, and usability/instruction quality distinct unless the approved plan explicitly defines an aggregate.

### Per-benchmark documentation

For each BM-01 through BM-12, record:
- ID/title.
- Requirement/capability.
- Inputs/fixtures.
- Procedure.
- Expected outputs/invariants.
- Measurement method.
- Approved pass/fail criteria, if any.
- Dependencies/environment.
- Limitations.
- Status: implemented, statically inspected, executed, or deferred.

Create a matrix mapping all 12 benchmarks to fixtures, harness components, requirements, and later execution steps. Never label an unexecuted benchmark passed.

## 8. Cross-phase integration

The three workstreams must form one coherent system.

### Shared contracts
Reconcile terminology across the frozen specification (read-only), Phase 3 plan, Layer A, Layer B scripts/README, Layer C docs, benchmark definitions/harness, changelog, and release metadata.

Do not introduce conflicting names for modes, capabilities, layers, security concepts, or output states.

### Documentation truthfulness
Classify claims correctly:
- Implemented and verified.
- Implemented but not yet executed in relevant environment.
- Documented design only.
- Deferred.
- Unsupported/out of scope.

Never present a proposal as implemented, a static check as runtime validation, or Linux results as native Windows/macOS validation.

### Security consistency
Review cross-layer consistency for XML/SVG parsing, external-resource fetching, active content, CSS/URI parsing, data URI/resource ceilings, path traversal, symlink/junction risks, temporary cleanup, overwrite authorization, TOCTOU, rollback, private data, and fixture provenance.

Fix a discrepancy at the narrowest correct layer and record its impact.

### No scope expansion
Do not add a graphical workbench, web application, server/hosted API, accounts/cloud storage, telemetry, mandatory model/provider dependency, raster-to-vector tracing, SVG animation, or features absent from the approved specification.

## 9. Work sequence and commit discipline

Use controlled internal workstreams:

**A — Reconcile:** inspect repository, approved documents, decisions, Phase 3A evidence; build checklist; record initial state and frozen hash.

**B — Layer A:** confirm 13-file architecture; implement entry point, five modes, four supporting capabilities, safety/preservation/reporting guidance, Layer B optional integration; run line/link/neutrality/completeness checks.

**C — Layer C:** reconcile docs/license/changelog; implement approved adapters; implement full/lite packaging; inspect manifests and exclusions; keep `dist/` untracked.

**D — Benchmarks:** read BM definitions; author clean-room fixtures; implement metadata/harness/result schema; document approved thresholds; defer integrated execution.

**E — Integrate/evidence:** check links, naming, scope, safety, packaging, fixture provenance; update trackers; verify frozen hash; record commits and final state.

Use incremental commits with meaningful messages, for example:
- `feat(layer-a): implement universal SVG workflows`
- `docs(layer-c): add platform and distribution guidance`
- `build(release): add reproducible skill bundles`
- `test(benchmarks): add BM-01 through BM-12 suite definitions`
- `docs: record unified Phase 3B-3D implementation evidence`

Adapt to actual changes. Do not create empty or misleading commits.

## 10. Testing boundary

This distinction is mandatory.

### Allowed now

Perform implementation-safety checks:
- Markdown parsing/linting and link checks.
- Layer A line counts.
- Static architecture, neutrality, and scope checks.
- Syntax/format checks for scripts or metadata created.
- Packaging build smoke checks sufficient to confirm expected files are produced.
- Manifest and bundle-content inspection.
- Fixture integrity checks.
- Harness configuration/result-serialization self-checks that do not claim benchmark results.
- Focused regression checks only if a concrete Phase 3A integration change is unavoidable.

Report exact commands, environment, counts, and results.

### Deferred to separate testing assignment

Do not start Phase 3E or the integrated test campaign. Defer:
- Full integrated regression across Layers A/B/C and benchmark harness.
- Full execution of BM-01 through BM-12 and performance/scoring analysis.
- Complete-system adversarial testing.
- Native Windows validation.
- Native macOS validation.
- NTFS junction/reparse-point and Windows ACL behavior.
- macOS APFS `/var` to `/private/var` canonicalization.
- External renderer validation using resvg, rsvg-convert, Inkscape, Chromium, or other approved renderers.
- Visual comparison/rendering-fidelity evaluation.
- Cross-platform installation and invocation validation.
- Full release-candidate build qualification.
- Final release-readiness assessment.
- Phase 3E closure and owner acceptance.

Do not turn incidental environment availability into an unplanned full test campaign. Record opportunities for the later task.

### Status vocabulary

Use these accurately:
`IMPLEMENTED`, `STATICALLY_CHECKED`, `SMOKE_CHECKED`, `EXECUTED`, `PASSED`, `FAILED`, `SKIPPED`, `BLOCKED`, `DEFERRED`, `NOT_RUN`, `NOT_YET_RATIFIED`.

Never use `PASSED` for an unexecuted benchmark/platform test. A smoke check is not an integrated test.

## 11. Required evidence and reports

Update existing project trackers rather than creating redundant sources of truth. Keep statuses, paths, line ranges, and evidence synchronized.

### Phase 3B evidence
- Implementation report.
- 13-file inventory.
- Exact per-file and total line counts.
- Requirement-to-file traceability matrix.
- Markdown/link/lint results.
- Neutrality and UX-isolation review.
- Gaps/deferred checks.

### Phase 3C evidence
- Implementation report.
- Platform adapter inventory and evidence status.
- Packaging/build instructions.
- Full and lite bundle manifests.
- Exclusion and license verification.
- Reproducibility method/nondeterminism.
- Build commands and artifact hashes where available.
- Confirmation `dist/` is not tracked.

### Phase 3D evidence
- Benchmark construction report.
- BM-01–BM-12 coverage matrix.
- Fixture inventory and provenance declaration.
- Harness architecture and result schema.
- Approved versus unratified thresholds.
- Exact execution state; integrated execution should remain deferred/not run.

### Unified report

Create or update:

`docs/architecture/validation/PHASE_3B_3C_3D_UNIFIED_IMPLEMENTATION_REPORT.md`

Include:
1. Executive summary.
2. Authorization and scope.
3. Initial repository state.
4. Frozen specification hash before/after.
5. Phase 3B deliverables/results.
6. Phase 3C deliverables/results.
7. Phase 3D deliverables/results.
8. Cross-phase integration decisions.
9. Files created/modified/deleted.
10. Commit list and SHAs.
11. Commands and exact outcomes.
12. Checks performed versus deferred.
13. Limitations and risks.
14. Requirement traceability summary.
15. Owner decisions still required.
16. Explicit statement that Phase 3E/integrated testing was not started.
17. Recommendation for the separate testing assignment.

Do not claim owner acceptance. The appropriate terminal status, if evidence supports it, is `IMPLEMENTATION_COMPLETE_READY_FOR_SEPARATE_TESTING`.

## 12. Implementation acceptance checklist

### Phase 3B
- [ ] Exactly 13 intended Layer A Markdown files.
- [ ] `SKILL.md` <=250 lines.
- [ ] Layer A total <=2,890 lines.
- [ ] Five primary modes complete and routed.
- [ ] SUP-01 through SUP-04 covered.
- [ ] Layer A works without Python/runtime dependencies.
- [ ] Platform/vendor neutrality preserved.
- [ ] No browser workbench/SaaS assumptions.
- [ ] Layer B optionality/fallback documented.
- [ ] Preservation, safety, truthful verification explicit.
- [ ] Links and traceability checked.

### Phase 3C
- [ ] README accurately explains product and operating model.
- [ ] Changelog reflects actual work.
- [ ] MIT license/copyright consistent.
- [ ] Approved platform adapter docs exist.
- [ ] Full bundle builder implemented.
- [ ] Lite bundle builder follows approved policy.
- [ ] Bundle inclusion/exclusion enforced.
- [ ] License and entry-point included.
- [ ] Reproducibility demonstrated or nondeterminism documented.
- [ ] `dist/` remains untracked.
- [ ] No GitHub Release published or falsely claimed.

### Phase 3D
- [ ] All BM-01 through BM-12 definitions accounted for.
- [ ] Fixtures are synthetic clean-room assets.
- [ ] Fixture provenance/mapping documented.
- [ ] Harness/result schema implemented as specified.
- [ ] No unapproved thresholds invented.
- [ ] No unexecuted benchmark marked passed.
- [ ] Integrated benchmark execution deferred.

### Cross-phase
- [ ] Frozen spec hash unchanged.
- [ ] Phase 3A preserved except documented justified changes.
- [ ] No secrets/private/uncleared assets included.
- [ ] No excluded scope added.
- [ ] Docs and implementation agree.
- [ ] Evidence/trackers synchronized.
- [ ] Commits incremental and auditable.
- [ ] Phase 3E not started.
- [ ] Separate integrated testing remains next.

Report failed items honestly. Do not weaken acceptance criteria to make the assignment appear complete.

## 13. Stop conditions

Stop affected work and report if:
- Frozen specification hash is wrong or changes unexpectedly.
- Approved Phase 3 plan materially conflicts with this prompt.
- Required owner decision is missing.
- Benchmark definition cannot be reconciled.
- Platform behavior would require fabrication.
- Packaging conflicts with approved lite-bundle policy.
- Required functionality cannot fit within Layer A ceilings.
- A security defect materially undermines Phase 3A.
- Unexpected destructive or uncommitted owner changes appear.

Do not rewrite the frozen spec, change ratified decisions, increase line ceilings, use non-synthetic fixtures, change the license, add mandatory dependencies, publish a release, start Phase 3E, or self-approve a phase.

If one workstream is blocked, continue independent work only when safe and non-disruptive. Record downstream impact.

## 14. Required final response from AI Studio

Return a detailed report with:

1. **Overall status:** `IMPLEMENTATION_COMPLETE_READY_FOR_SEPARATE_TESTING`, `PARTIALLY_COMPLETE`, or `BLOCKED`.
2. **Authorization respected:** confirm Phase 3A acceptance, scope limited to 3B/3C/3D, and Phase 3E not started.
3. **Phase 3B:** file inventory, exact line counts, modes/capabilities, traceability, checks, gaps.
4. **Phase 3C:** docs/adapters, packaging outputs/manifests/hashes/build checks, license, gaps.
5. **Phase 3D:** BM-01–BM-12 matrix, fixture provenance, harness/result schema, implemented versus executed status.
6. **Cross-phase integration:** terminology, safety, architecture, docs, and any Phase 3A changes.
7. **Verification performed:** exact commands, environment, counts, outcomes, limitations.
8. **Deferred testing:** every item reserved for the separate testing assignment.
9. **Repository state:** branch, initial/final SHAs, commits, working-tree status, frozen hash before/after, `dist/` tracking status.
10. **Owner review:** unresolved decisions and readiness for separate testing.
11. **Next task:** recommend a separate integrated testing/Phase 3E assignment and wait for owner authorization.

## 15. Final directive

Execute Phase 3B, Phase 3C, and Phase 3D as one coordinated implementation assignment, retaining separate deliverables and evidence for each.

Build the actual deliverables. Do not stop after planning. Do not compromise the frozen architecture, security model, owner decisions, or line ceilings.

Keep Layer A universal and dependency-free. Keep Layer B optional. Keep Layer C truthful and reproducible. Build BM-01 through BM-12 using clean-room synthetic fixtures only.

**Do not start Phase 3E or the integrated testing campaign.** The owner will assign that as a separate task after reviewing this implementation report.

The handoff must be an auditable implementation package ready for a dedicated testing assignment—not an unverified claim of release readiness.
