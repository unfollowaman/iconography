# ICONOGRAPHY — Phase 3A Remediation, Hardening & Re-Verification Master Prompt

## Mission

Continue ICONOGRAPHY Phase 3A after the adversarial review returned **FAIL**.

Your task is to remediate the reported defects, reconcile implementation with authoritative contracts, strengthen regression tests, and produce evidence sufficient for a formal Phase 3A acceptance decision.

This is a substantial engineering task. Work in **long, sustained sessions**. Do not stop after producing a plan, fixing only the first defect, or reporting that tests pass. Continue through the full remediation and verification sequence unless a genuine blocker prevents safe progress.

The objective is to finish Phase 3A efficiently without sacrificing correctness, security, data integrity, or auditability.

**Do not begin Phase 3B.**

---

# 1. Operating context and constraints

## 1.1 Environment

The project is being developed through the **Google AI Studio web interface**. Do not assume access to a local Antigravity terminal, the user's computer, or an authenticated Git CLI inside the execution container.

The AI Studio execution environment previously reported that it has no `.git` directory and could not independently authenticate to GitHub. The user reported that the AI Studio synchronization interface showed **Successful**. Treat that as UI-reported synchronization, not as independent proof of remote commit contents.

Use the available AI Studio project and GitHub integration interfaces when available. Do not invent capabilities or claim remote verification when unavailable.

## 1.2 Repository baseline

Project: ICONOGRAPHY  
GitHub repository: `https://github.com/unfollowaman/iconography`  
Default branch: `main`

Approved baseline:
- 33 original Markdown documents.
- Phase 3A adds 7 files: 3 implementation modules, 1 implementation README, and 3 test modules.
- Frozen `SPECIFICATION.md` SHA-256:

`2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`

Previously reported runtime: Linux, Python 3.11.2, Expat 2.5.0.

Do not assume these facts still hold. Re-check the workspace before making changes.

## 1.3 Architectural boundaries

ICONOGRAPHY is a local-first, general-purpose SVG engineering skill. It is not a web app, SaaS, GUI workbench, React/Vite application, or browser-based SVG editor.

Maintain the approved three-layer architecture:
- Layer A: universal, tool-neutral Markdown skill core.
- Layer B: optional Python standard-library utilities.
- Layer C: platform adapters and distribution.

Phase 3A concerns Layer B only. Do not redesign the architecture or introduce third-party dependencies.

Preserve:
- Python standard-library-only implementation.
- Optionality of Layer B.
- No network access or remote resource fetching.
- No dependency on Horizon or private user assets.
- No animation or auto-tracing in v1.
- Existing approved product and security decisions.

## 1.4 Change authorization

The user has already authorized Phase 3 work directly on `main`, with incremental, auditable commits and no force-push or history rewrite.

You are authorized by this prompt to remediate Phase 3A. You are **not** authorized to begin Phase 3B.

Do not commit or push until the relevant local checks and integrity checks pass. If GitHub integration is available, show the proposed diff and synchronization action before performing it. If it is not available, leave changes in the AI Studio workspace and report that remote synchronization remains unverified.

Never force-push, rewrite history, reset the branch destructively, or overwrite unrelated changes.

---

# 2. Required source inspection before editing

Do not begin by blindly editing files from the findings list.

First inspect the current workspace and the complete adversarial review report in the preceding conversation. The report may contain additional findings after the excerpt visible in this prompt. **Extract every finding from the complete report**, including any remaining requirement-coverage rows, additional defects, contract gaps, and final recommendations.

Inspect these current files:

### Implementation
- `iconography/scripts/svg_audit.py`
- `iconography/scripts/svg_preview_sanitize.py`
- `iconography/scripts/svg_stage.py`
- `iconography/scripts/README.md`

### Tests
- `tests/test_svg_audit.py`
- `tests/test_svg_preview_sanitize.py`
- `tests/test_svg_stage.py`

### Authoritative documents
At minimum:
- `SPECIFICATION.md`
- `docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md`
- `docs/architecture/SEC_INGESTION_ARCHITECTURE.md`
- `docs/architecture/SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md`
- `docs/architecture/QA_VERIFICATION_ARCHITECTURE.md`
- `docs/architecture/TECHNICAL_DECISION_RECORD.md`
- `docs/architecture/WORKSTREAM_LEDGER.md`
- `docs/architecture/validation/PHASE_2_FINAL_RECONCILIATION_REPORT.md`
- `docs/architecture/validation/PHASE_2_OWNER_DECISION_REGISTER.md`
- `docs/architecture/validation/PHASE_3_ENTRY_READINESS_CHECKLIST.md`
- `docs/architecture/validation/INTEGRATION_AND_COVERAGE_REPORT.md`
- `docs/architecture/product-alignment/LOCAL_DATA_SECURITY_REVIEW.md`
- `docs/architecture/product-alignment/LOCAL_FIRST_AND_PRIVACY_ARCHITECTURE.md`

Find any additional authoritative documents referenced by those files when needed.

## Mandatory pre-edit outputs

Create an internal working checklist (do not modify authoritative documents yet) containing:
1. Every finding ID from the complete review.
2. Severity.
3. Exact file and line/function.
4. Requirement/TDR violated.
5. Reproduction evidence.
6. Proposed remediation.
7. Regression test required.
8. Dependencies on other fixes.
9. Whether the issue is a code defect, contract drift, test gap, or environment limitation.

If the review report and authoritative documents disagree, do not silently choose one. Resolve using the approved decision hierarchy and document the conflict. Do not invent a new owner decision.

---

# 3. Work strategy: sustained sessions with checkpoints

Execute the work in the following sequence. Each workstream must end with a checkpoint report, but **a checkpoint is not a reason to stop**. Continue into the next workstream automatically when its entry conditions are satisfied.

If the environment imposes a session or output limit:
- Save a concise, durable progress record in a new remediation tracking file.
- Record exact completed finding IDs, modified files, test results, current blockers, and next actions.
- Do not duplicate completed work in the next session.
- Resume from the first incomplete item.
- Never claim completion based on a plan or partial session.

Use a sensible remediation ledger, for example:

`docs/architecture/validation/PHASE_3A_REMEDIATION_TRACKER.md`

This file is a new audit artifact. Do not modify frozen specification or historical Phase 2 evidence. Before creating the tracker, check whether a suitable Phase 3A remediation tracker already exists; update that one rather than creating duplicates.

Keep the tracker factual and concise. It must distinguish:
- Fixed and regression-tested.
- Fixed but not fully verified.
- Not fixed.
- Blocked by environment.
- Deferred with explicit rationale.

---

# 4. Remediation priorities

Resolve defects in dependency-aware order. Security and data-loss defects take precedence over convenience and documentation.

## Workstream A — Critical data-loss and security defects

### A1. CRIT-01 — Prevent destructive staging-directory overlap

Affected:
- `iconography/scripts/svg_stage.py`
- `_ensure_stage_dir`
- `stage_validate`
- `cleanup_stage`
- CLI `cleanup-stage`

Reported failure:
A staging directory equal to, inside, or enclosing the workspace can lead to `cleanup_stage()` deleting the user's workspace through `shutil.rmtree()`.

Required remediation:
1. Implement one centralized, well-tested path-overlap policy.
2. Reject `stage_dir == workspace_root`.
3. Reject `stage_dir` inside `workspace_root`.
4. Reject `stage_dir` enclosing `workspace_root`.
5. Reject dangerous roots and locations, including filesystem roots, user home, and other unsafe broad directories where relevant.
6. Apply the same policy to validation, commit, and cleanup paths—not only one code path.
7. Require `cleanup-stage` to receive and validate the workspace root according to the authoritative CLI contract.
8. Resolve and inspect paths carefully; do not let `realpath()` conceal symlink/junction traversal before policy checks.
9. Fail closed on ambiguous or uninspectable paths.
10. Ensure cleanup can only delete the exact validated staging directory, never a parent or workspace directory.

Tests must cover:
- Equal paths.
- Stage directory nested inside workspace.
- Stage directory enclosing workspace.
- Symlinked ancestor.
- Symlinked stage directory.
- Junction/reparse-point behavior where native testing is possible.
- Workspace root and home-directory rejection.
- Cleanup attempts with forged or mismatched receipt.
- Normal valid external staging directory.

**Acceptance condition:** The destructive Probe 2G scenario and equivalent path-overlap cases are blocked before any workspace file is written or deleted. Prove workspace sentinel files remain intact.

### A2. CRIT-02 — Close all `<style>` CSS scanning bypasses

Affected:
- `iconography/scripts/svg_audit.py`
- CSS hazard scanning and `_scan_doc_security_hazards`

Reported failures:
- Mixed CDATA and non-CDATA CSS causes text outside CDATA to escape scanning.
- A `style` attribute on a `<style>` element is not scanned in a relevant branch.

Required remediation:
1. Ensure the complete effective CSS content of every `<style>` element is analyzed, regardless of whether the XML parser reports CDATA segments.
2. Analyze `style` attributes independently, including on `<style>` elements.
3. Avoid mutually exclusive branches that skip one source of CSS.
4. Preserve correct XML text ordering and CDATA semantics.
5. Route CSS through a single robust hazard-analysis path where possible.
6. Do not fix this by simply banning all style elements unless an authoritative requirement explicitly requires that behavior.

Required regression cases:
- `<style>` containing only ordinary text.
- `<style>` containing only CDATA.
- Mixed CDATA and ordinary text with `@import`.
- Mixed CDATA and ordinary text with `url(https://...)`.
- `style="..."` attribute on a `<style>` element.
- Case/whitespace variations.
- CSS comments and escaped-token variants.
- Multiple CSS fragments in one style element.

**Acceptance condition:** Both reported probes are detected and blocked or classified exactly as required by the security specification. No CSS fragment is silently skipped.

---

## Workstream B — High-severity security and correctness defects

### B1. HIGH-01 — Harden SMIL hazard detection and `xml:base`

Affected: `svg_audit.py`, `_scan_smil_hazards`, document security scanning.

Required remediation:
1. Resolve namespaced attribute names by namespace URI/local name, not raw prefix spelling.
2. Detect `x:href` and arbitrary prefixes bound to the XLink namespace.
3. Reuse the central URI classifier (`classify_uri()` or its authoritative equivalent) instead of maintaining an incomplete scheme allowlist.
4. Cover dangerous and externally resolving schemes including:
   - `javascript:`
   - `data:text/javascript`
   - `data:application/javascript`
   - `data:application/xhtml+xml`
   - `blob:`
   - `ftp:`
   - `livescript:`
   - Other schemes forbidden by the authoritative security policy.
5. Inspect `xml:base` and its inheritance/effect on relative references.
6. Remove or correct dead namespace checks caused by prefix-stripping logic.
7. Ensure SMIL `attributeName`, `to`, `from`, `values`, and relevant event/reference forms are analyzed according to the spec.

Regression tests must include:
- `attributeName="x:href"` with XLink namespace binding.
- A nonstandard XLink prefix.
- Each URI class above.
- Relative URI under hostile `xml:base`.
- Nested `xml:base`.
- Safe SMIL cases that should remain allowed, if the specification permits them.

**Acceptance condition:** All reported probes are detected; namespace aliases cannot bypass checks.

### B2. HIGH-02 — Enforce SAFE-04 for newly authored modes

Affected: `svg_audit.py`, document security hazard scanning and mode policy.

Reported issue:
Embedded raster data URIs are treated as advisory in `create`, `vary`, and `batch`, although SAFE-04 prohibits `<image>` in newly authored outputs.

Required remediation:
1. Make policy mode-aware.
2. Distinguish newly authored modes from preservation/edit modes using the authoritative mode definitions.
3. Reject forbidden `<image>` elements in `create`, `vary`, and `batch`.
4. Preserve allowed raster assets only in modes where the specification explicitly permits preservation.
5. Do not weaken PRES-04 preservation requirements.
6. Ensure `feImage` is handled according to the actual specification rather than assuming it is equivalent to `<image>`.

Regression tests:
- Embedded PNG/JPEG/WebP in each new-output mode.
- External image references in each mode.
- Existing/preserved asset mode where raster preservation is permitted.
- `feImage` cases per authoritative policy.
- Batch containing both compliant and non-compliant items.

**Acceptance condition:** New-output modes fail closed for prohibited `<image>` content, while approved preservation workflows continue to work.

### B3. HIGH-03 — Fix preview sanitizer valid-SVG corruption and self-DoS

Affected: `svg_preview_sanitize.py`, especially `_emit_node` and namespace promotion.

Reported issues:
- Dual `href` + `xlink:href` creates duplicate `xlink:href` attributes.
- Mixed-content `<text>` nodes are reordered.
- String-substring detection for `xmlns:xlink` can be fooled by an unrelated attribute value.

Required remediation:
1. Normalize `href` and XLink attributes deterministically.
2. Never emit duplicate attributes.
3. Preserve both forms only if required by the compatibility specification and in a valid, deterministic representation.
4. Preserve XML mixed-content order exactly: text, child, tail text, next child, etc.
5. Do not concatenate all text fragments before children.
6. Determine namespace declaration presence from parsed namespace data, not raw string substring matching.
7. Serialize with a correct XML serializer or an equivalent ordered representation.
8. Re-audit the exact serialized bytes before exposing preview output.

Regression tests:
- Both `href` and `xlink:href` with identical values.
- Both attributes with conflicting values.
- `href` only.
- `xlink:href` only.
- Arbitrary prefix bound to XLink namespace.
- `data-x="xmlns:xlink=..."` decoy.
- Mixed `<text>` and `<tspan>` content with leading, interstitial, and trailing text.
- Nested mixed-content elements.
- Confirm exact rendered text order after sanitization.

**Acceptance condition:** Valid cross-compatible SVG does not self-block; mixed text remains unchanged in logical order; namespace decoys cannot break output.

### B4. HIGH-04 — Prevent shared output-file clobbering

Affected: `svg_preview_sanitize.py`, output path creation and exception cleanup.

Reported issue:
A failed run can delete a pre-existing `preview.sanitized.svg` in a caller-owned output directory.

Required remediation:
1. Never use a fixed shared filename without an explicit safe ownership/overwrite protocol.
2. Prefer unique per-operation output names or a caller-specified destination with strict no-clobber semantics.
3. Track ownership of every temporary/output path.
4. Delete only files created by the current invocation.
5. Do not unlink pre-existing files on any failure path.
6. Ensure concurrent runs cannot overwrite or delete each other's outputs.
7. Keep output directory validation and symlink protections intact.

Regression tests:
- First successful run followed by a failing run in the same output directory.
- Pre-existing file with sentinel content.
- Two concurrent runs.
- Failure after output creation but before final re-audit.
- Permission and disk errors where safely testable.

**Acceptance condition:** The previous valid output remains byte-identical after a subsequent failed run.

### B5. HIGH-05 — Enforce byte limits on inline base64 raster candidates

Affected: `svg_stage.py`, `_decode_candidate_bytes` and companion raster validation.

Required remediation:
1. Enforce `MAX_INPUT_BYTES` on decoded inline bytes, not only filesystem reads.
2. Enforce limits before expensive allocation where possible.
3. Validate base64 encoded length before decoding using safe arithmetic.
4. Re-check decoded byte length.
5. Apply the correct raster-specific policy and documented size ceiling to PNG/WebP companion files.
6. Avoid reading or decoding arbitrarily large payloads into memory.
7. Ensure all candidate encodings share equivalent resource limits.

Regression tests:
- Inline base64 just below limit.
- Exactly at limit.
- One byte above limit.
- Very large encoded input.
- Invalid base64.
- File-backed candidate over limit.
- Companion raster over limit.
- Valid PNG/WebP under limit.

**Acceptance condition:** The reported 6 MiB inline payload is rejected before staging, and no unbounded decode path remains.

### B6. HIGH-06 — Make staging failure handling and receipt validation fail-closed

Affected: `svg_stage.py`, ledger writes, rollback accounting, cleanup receipt validation.

Required remediation:

**Ledger I/O**
1. Catch and classify ledger write failures at every write site.
2. Return the documented I/O failure token and exit code.
3. Do not leak unhandled `OSError` tracebacks as normal CLI behavior.
4. Preserve enough state to report which files were committed, rolled back, or untouched.

**Rollback accounting**
1. `committed_count` must reflect the actual final disk state, not the pre-rollback stack size.
2. Correctly distinguish successful rollback from failed rollback.
3. Update remaining validated items to documented abort/skip states.
4. Clean up newly created empty parent directories where safe and permitted.
5. Never remove directories that predated the operation or contain unrelated files.

**Receipt binding**
1. Parse the receipt as structured data.
2. Validate its schema and required fields.
3. Bind receipt to the exact absolute staging directory and workspace root.
4. Reject empty, malformed, forged, stale, or mismatched receipts.
5. Do not treat mere existence of `_stage_receipt.json` as authorization to recursively delete a directory.
6. Use a robust ownership/identity mechanism consistent with the architecture.
7. Revalidate immediately before destructive cleanup to reduce TOCTOU risk.

Regression tests:
- Ledger write failure before commit.
- Ledger write failure after one or more replacements.
- Disk-full or permission failure simulation.
- Partial rollback success.
- Rollback failure.
- Empty receipt.
- Malformed JSON receipt.
- Receipt with wrong `stage_dir`.
- Receipt with wrong `workspace_root`.
- Stale receipt.
- Cleanup of valid owned staging directory.
- Preservation of unrelated files and pre-existing directories.

**Acceptance condition:** No unhandled ledger-write exception; rollback report matches actual disk state; an empty or mismatched receipt cannot authorize deletion.

---

# 5. Contract-parity remediation

The review identified significant drift between implementation and authoritative architecture contracts. Treat this as a required Phase 3A deliverable, not a documentation-only issue.

Before changing interfaces, extract the exact normative contracts from:
- `EXECUTION_TOOLING_ARCHITECTURE.md`
- `SEC_INGESTION_ARCHITECTURE.md`
- `WORKSTREAM_LEDGER.md`
- Related TDRs and approved decisions.

Create a contract matrix showing:
- Exact required CLI syntax.
- Exact manifest fields.
- Exact output/ledger fields.
- Exact enum/token values.
- Exact exit codes.
- Exact JSON envelope structure.
- Exact finding field types.
- Exact behavior for each subcommand.

Do not infer contracts from the current implementation.

## 5.1 Staging CLI parity

Reported drift:
- Spec expects `--staging-dir`; implementation uses `--stage-dir`.
- Spec expects `--edit-mode`, `--allow-overwrite`, and `--allow-preserved-hazards`.
- Cleanup command contract differs and omits `--workspace-root`.

Required action:
- Implement the authoritative CLI syntax.
- Prefer compatibility aliases only if they do not create ambiguity and are explicitly documented.
- Do not silently remove old syntax if compatibility is needed by existing callers.
- Make `--staging-dir` the canonical spelling if that is what the authoritative contract requires.
- Ensure cleanup receives the workspace root and applies the same overlap policy.
- Add CLI tests for exact documented invocations.

## 5.2 Manifest and ledger schema parity

Reported drift includes:
- `target_rel_path` versus `target_path`.
- `expected_sha256` versus `expected_baseline_sha256`.
- `total_count`, `staging_dir`, `ledger[]`, `disk_state`, and `compensating_rollback_attempted` missing or differently named.
- Status vocabulary differs from documented states.

Required action:
1. Implement the exact authoritative manifest schema.
2. Implement the exact authoritative ledger schema.
3. Preserve required fields and types.
4. Use documented disk-state values, including as applicable:
   - `COMMITTED`
   - `STAGED_ROLLED_BACK`
   - `ROLLBACK_FAILED`
   - `SKIPPED_BLOCKED`
   - `SKIPPED_FAILED`
   - `IO_ABORTED`
   - `UNTOUCHED`
5. Ensure the overall status uses the exact documented value, including `FAILED_VERIFICATION` where required.
6. Do not substitute a semantically similar token for a canonical enum.

If migration/compatibility behavior is needed, document it and test it. Do not create an undocumented second schema.

## 5.3 Canonical error tokens

Reconcile implementation with the authoritative error vocabulary.

Reported differences include:
- `CYCLE_DETECTED` versus `CIRCULAR_REFERENCE`.
- `OVERWRITE_UNAUTHORIZED` / `PARTIAL_COMMIT_UNCONFIRMED` versus `AUTHORIZATION_REQUIRED`.
- `ROLLBACK_FAILED` versus `IO_ROLLBACK_FAILED`.
- Preview sanitizer exposing raw `XML_SYNTAX_ERROR` instead of the documented `PREVIEW_BLOCKED_UNSAFE` wrapper in the relevant contract.

Required action:
- Use exact canonical tokens at the public contract boundary.
- Internal diagnostic codes may remain distinct if the public mapping is correct and documented.
- Preserve useful internal cause details without leaking inconsistent public tokens.
- Test every canonical token and exit-code mapping.
- Do not change a token until its authoritative source and intended scope are verified.

## 5.4 `svg_audit.py` CLI and JSON envelope parity

Reconcile, where required by the authoritative contract:
- Multi-path `check [<path>...]`.
- Encoding object with `detected` and `bytes`.
- `context.baseline`.
- `ast_summary` field names and meanings.
- Outline `hazards_count`.
- Diff element counts, audit statuses, and changed-lines representation.
- Batch style-contract summary field names.
- Exact finding field types, including `layer` and `rendering_risk_flag`.

Do not make arbitrary schema changes based on the review's shorthand. Confirm exact normative schema first.

## 5.5 Public contract tests

Add tests that exercise the documented commands and schemas as an external caller would:
- Invoke the CLI through subprocess where safe.
- Parse JSON output.
- Assert exact keys, types, enums, and exit codes.
- Assert error cases produce valid machine-readable output when `--json` is requested.
- Assert stdout/stderr separation.
- Test documented command examples copied from authoritative documentation.

Do not update authoritative documents merely to match implementation. The implementation must match approved requirements unless an explicit owner decision authorizes a specification change.

---

# 6. Medium and low findings

After Critical and High defects and contract parity are addressed, remediate the following findings unless authoritative review demonstrates that a reported issue is invalid.

## MED-01 — TQ-02 filter and viewport resource ceiling gaps

Affected: `svg_audit.py`.

Investigate and fix:
- Single-axis filter dimensions that skip area checks.
- Scientific notation not recognized by the relevant numeric parser.
- `1e309` / non-finite viewport and CSS length values being ignored or classified as ordinary defects instead of resource-limit violations.

Requirements:
- Parse finite numeric values robustly.
- Reject NaN and infinity.
- Apply resource ceilings when one dimension is omitted according to documented semantics.
- Handle scientific notation consistently.
- Distinguish invalid syntax from a valid but excessive resource request.
- Add boundary tests for each dimension and notation.

## MED-02 — Extensionless file acceptance

Affected: `svg_audit.py`, `svg_stage.py`.

Review authoritative extension policy. If SVG inputs must have an allowed extension, reject extensionless paths consistently in file audit and staging. Do not silently infer `.svg` for a path without an extension unless the spec explicitly allows it.

Add tests for:
- `.svg`
- Uppercase `.SVG`
- Extensionless path
- Unsupported extension
- Hidden filename
- Multi-suffix filename

## MED-03 — `diff_svgs` duplicate-ID collisions and omitted signatures

Affected: `svg_audit.py`.

Fix key collisions caused by duplicate IDs. Ensure the diff does not overwrite one node with another in its internal mapping.

Review whether canonical signatures must include:
- CDATA content.
- Processing instructions.
- Other semantically relevant node data required by the contract.

Add regression tests where:
- Duplicate IDs occur.
- Only the first duplicate node changes.
- Only the second duplicate node changes.
- CDATA changes.
- Processing instruction changes.

The diff must not report identical ASTs when relevant content changed.

## LOW-01 — Preview sanitizer CSS and output-directory edge cases

Affected: `svg_preview_sanitize.py`.

Investigate:
- `@import` parsing when semicolons occur inside quoted URLs.
- Boolean precedence in CSS validation.
- CSS combinator escaping and preservation.
- Symlinked `--out-dir` behavior after path normalization.

Fix the underlying parsing/logic defects. Avoid fragile regex-only parsing where a small tokenizer/state machine is required. Preserve valid CSS syntax without reintroducing dangerous constructs.

Tests:
- Quoted URL containing semicolon.
- Import followed by another rule.
- Selectors containing `>`.
- Attribute selectors and escaped characters.
- Malformed selectors.
- Symlinked output directory.
- Safe output directory.

## LOW-02 — CLI errors, fault-injection hooks, encoding declarations, DOCTYPE case

Affected: relevant scripts.

Investigate:
- `--json` with missing positional arguments or required flags.
- Whether documented machine-readable error behavior requires a JSON envelope for usage errors.
- Production-visible `_inject_fail_after` and `_inject_rollback_fail` hooks.
- UTF-8 bytes with a conflicting XML encoding declaration.
- Case-insensitive acceptance of invalid lowercase DOCTYPE declarations.

Required action:
- Align argument errors with the public CLI contract.
- Remove production-only fault-injection parameters if not part of the approved public API. Prefer test-level monkeypatching or an isolated private test seam.
- Correctly validate XML encoding declaration versus actual byte encoding.
- Enforce exact DOCTYPE grammar and case rules from the XML/specification contract.
- Add regression tests.

Do not remove useful fault-injection coverage; move it to test-controlled mechanisms.

---

# 7. Engineering requirements for all fixes

## 7.1 Fix root causes

Do not add narrow special cases solely to make the reported probes pass.

For every defect:
- Explain the root cause.
- Identify the correct abstraction boundary.
- Fix the general behavior.
- Add regression tests for the original probe and nearby variants.
- Check for regressions in adjacent modes.

## 7.2 Security-first behavior

Use fail-closed behavior for:
- Ambiguous path ownership.
- Untrusted XML.
- Unsafe external references.
- Invalid receipts.
- Authorization failures.
- Resource limit violations.
- Uncertain rollback state.

However, do not reject valid SVG features unnecessarily. Preserve compatibility required by the approved specification.

## 7.3 Standard-library constraint

Use Python standard library only. Do not add dependencies, package managers, native extensions, or network calls.

If the standard library cannot provide a required platform guarantee, state the limitation and design the safest available fail-closed behavior. Do not claim stronger protection than the platform API provides.

## 7.4 Maintainability

Avoid:
- Duplicated policy implementations.
- Scattered URI allowlists.
- Raw string checks for namespace-sensitive logic.
- Unbounded reads or decodes.
- Broad exception swallowing.
- Silent fallback behavior.
- Fixed shared temp filenames without ownership controls.
- Security logic based only on regex when structured parsing is available.

Prefer centralized helpers with clear contracts and focused unit tests.

## 7.5 Preserve unrelated project state

Do not:
- Modify the frozen `SPECIFICATION.md`.
- Rewrite historical Phase 2 reports.
- Change approved Owner Decisions or TDRs.
- Modify unrelated Layer A files.
- Add React/Vite or other workbench files.
- Add personal or third-party SVG assets.
- Change product scope.

If a normative contract truly requires an owner decision, stop only that specific change, record the exact conflict, and continue independent remediation tasks.

---

# 8. Test and verification protocol

Run verification after each logical workstream, then run the complete suite.

Primary test command:

`python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v`

Also perform:
1. Syntax compilation/checks without leaving bytecode artifacts.
2. Import/dependency audit.
3. CLI smoke tests.
4. JSON schema tests.
5. Security regression probes.
6. Filesystem failure-path tests.
7. Path overlap and cleanup tests.
8. Output integrity tests.
9. Resource ceiling boundary tests.
10. Full regression suite.

Use temporary directories outside the workspace for destructive filesystem probes. Never run destructive tests against the actual project directory.

For tests involving replacement, rollback, cleanup, or directory deletion:
- Use isolated temporary fixtures.
- Place sentinel files in protected directories.
- Verify sentinels remain intact.
- Verify the final filesystem state, not only returned status fields.

Do not treat a mocked test as proof of native operating-system behavior.

## Platform matrix

Report separately:
- Linux native.
- Windows native.
- macOS native.
- Mock-only.
- Static reasoning only.
- Not tested.

The existing runtime is Linux Python 3.11.2 / Expat 2.5.0 according to the previous report. Reconfirm actual runtime.

Do not claim Windows junction/reparse-point safety is fully validated without native Windows execution. If native Windows is unavailable, document the residual risk and make sure code fails closed where possible.

---

# 9. Documentation updates

Once implementation and tests are stable, update:

`iconography/scripts/README.md`

It must accurately document:
- Canonical CLI commands and flags.
- Manifest schema.
- Ledger schema.
- JSON envelopes.
- Error tokens and exit codes.
- Resource ceilings.
- Mode-specific security behavior.
- Staging directory requirements.
- Receipt ownership and cleanup rules.
- Rollback semantics.
- Platform limitations.
- Test commands.
- Explicit distinction between native and mocked validation.

Documentation must describe actual behavior and match authoritative architecture documents.

Do not change authoritative architecture documents to hide implementation drift.

---

# 10. Change and integrity controls

Before edits:
- Record current file inventory.
- Record hashes of all 33 original Markdown files, if feasible.
- Record the frozen specification hash.
- Identify pre-existing uncommitted changes if Git state is available.

After edits:
- Recompute the same hashes.
- Confirm the 33 original Markdown files are unchanged.
- Confirm frozen specification hash remains exactly:

`2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`

- Confirm no bytecode artifacts.
- Confirm no third-party dependencies.
- Confirm no network-capable imports or code paths were introduced.
- Confirm no accidental app/workbench artifacts.
- Review the full diff before synchronization.

If the environment cannot access Git metadata, state that Git-level integrity is unverified. Do not fabricate a clean working tree, commit SHA, or remote synchronization result.

## Commit and synchronization

Only after all applicable checks pass:
1. Present a concise change summary and exact file list.
2. Present test results and unresolved limitations.
3. Use the available authenticated GitHub integration if it is genuinely available.
4. Preserve incremental, auditable commits on `main`.
5. Never force-push or rewrite history.
6. If authenticated synchronization is unavailable, do not claim that changes reached GitHub.

Do not commit a known failing or partially remediated state merely to save work.

---

# 11. Required final deliverables

Complete all of the following before declaring remediation finished:

1. Corrected implementation files.
2. Expanded regression tests.
3. Updated `iconography/scripts/README.md`.
4. `PHASE_3A_REMEDIATION_TRACKER.md` or update of an existing equivalent tracker.
5. A comprehensive final remediation report.
6. A complete finding disposition matrix.
7. A requirement-to-test traceability matrix.
8. Platform validation matrix.
9. Integrity verification results.
10. GitHub synchronization status, clearly qualified by available evidence.

## Finding disposition matrix

For every finding in the complete original adversarial report, include:

| Finding ID | Severity | Disposition | Files changed | Regression test | Evidence | Remaining limitation |
|---|---|---|---|---|---|---|

Allowed dispositions:
- FIXED_AND_VERIFIED
- FIXED_NOT_FULLY_VERIFIED
- NOT_FIXED
- INVALID_FINDING_WITH_EVIDENCE
- BLOCKED_BY_ENVIRONMENT
- OWNER_DECISION_REQUIRED

No finding may disappear from the matrix.

## Final report structure

### A. Executive verdict
Choose one:
- REMEDIATION COMPLETE — READY FOR FORMAL ACCEPTANCE REVIEW
- CONDITIONAL — SPECIFIC LIMITATIONS REMAIN
- FAIL — BLOCKING DEFECTS REMAIN
- INCONCLUSIVE — EVIDENCE INSUFFICIENT

Do not self-approve Phase 3A. The report is evidence for the owner.

### B. Summary of changes
Describe root causes fixed, not merely filenames edited.

### C. Original findings disposition
Include every Critical, High, Medium, and Low finding from the complete report, plus any additional defects discovered.

### D. Contract parity
Show exact alignment for CLI, schemas, tokens, exit codes, and JSON envelopes.

### E. Test results
Report actual counts:
- Tests run.
- Passed.
- Failed.
- Skipped.
- Additional probes run.
- Additional probes passed/failed.
- Commands used.

### F. Security evidence
Summarize XML, CSS, SMIL, namespace, resource-limit, preview, filesystem, and staging protections.

### G. Rollback and data-integrity evidence
Show actual final disk states for failure-injection tests.

### H. Platform limitations
Clearly separate native tests, mocks, and unverified behavior.

### I. Project integrity
Report hashes, file inventory, dependencies, and unexpected artifacts.

### J. Synchronization state
State exactly what the AI Studio interface and any available authenticated integration prove. If remote commit contents cannot be read, say so.

### K. Remaining risks
List all residual risks, owners, and evidence needed.

### L. Acceptance recommendation
State whether the evidence is sufficient for the user to consider Phase 3A acceptance. Do not start Phase 3B.

---

# 12. Execution discipline and continuation rules

The goal is to complete the full Phase 3A remediation in as few sustained sessions as practical.

Therefore:

- Do not ask the user to approve each individual code fix; this prompt authorizes the Phase 3A remediation scope.
- Do not stop after planning.
- Do not stop after Critical fixes if High findings remain.
- Do not stop after security fixes while contract parity remains broken.
- Do not stop after tests pass if the original findings have not all been dispositioned.
- Do not spend time repeatedly restating the audit report.
- Do not create multiple overlapping trackers or reports.
- Do not perform unrelated refactoring.
- Do not start Phase 3B.
- Do not claim full completion if any Critical or High finding remains unresolved.
- If an environment limitation blocks one test, continue all independent work and clearly record that limitation.
- If a genuine owner decision is required, isolate that decision and continue all unrelated tasks.
- Before ending a session, save exact progress and next steps in the remediation tracker.
- On resumption, read the tracker and inspect current files before continuing.

**Prioritize completing the work over producing lengthy progress narration.** Provide concise checkpoint summaries and reserve detailed explanation for the final report.

## Start now

1. Inspect the current workspace and the full preceding adversarial report.
2. Extract all findings, including any omitted from the excerpt in this prompt.
3. Inspect the authoritative contracts.
4. Establish the remediation tracker and baseline integrity record.
5. Begin with CRIT-01 and CRIT-02.
6. Continue through every Critical, High, Medium, and Low finding.
7. Reconcile all contract drift.
8. Run the full verification protocol.
9. Update documentation and produce the final evidence report.

**Do not begin Phase 3B. Do not declare Phase 3A accepted. Await the owner's formal decision after presenting the evidence.**
