# ICONOGRAPHY — Phase 3A Final Closure, Independent Verification & Acceptance-Readiness Prompt

**Execution mode:** Sustained engineering session  
**Project phase:** Phase 3A — Layer B remediation and closure  
**Repository:** `https://github.com/unfollowaman/iconography`  
**Working branch:** `main`  
**Hard boundary:** Do not start Phase 3B.

---

## 0. Mission

Continue ICONOGRAPHY Phase 3A from the **actual current AI Studio workspace**.

The previous Phase 3A adversarial review identified serious security, data-loss, correctness, resource-limit, and contract-parity defects. A subsequent remediation run reported that all 13 engineering findings and 5 parity findings were fixed, with the following evidence:

- 47/47 unit and integration tests passed.
- 13/13 live adversarial CLI probes passed.
- 12/12 CLI `--help` invocations passed.
- 6/6 Python files passed AST syntax parsing.
- 3/3 implementation scripts passed a standard-library / no-network import audit.
- The frozen `SPECIFICATION.md` hash remained unchanged.
- Linux x86_64, Python 3.11.2, Expat 2.5.0, running as uid 0.
- Windows junction/reparse behavior and macOS filesystem behavior were not run natively.
- Mid-commit, rollback, and ledger `OSError` behavior was tested with mocks because the process ran as root.

The previous report concluded:

> CONDITIONAL — SPECIFIC LIMITATIONS REMAIN.

The user has since confirmed that the completed changes were merged and that **GitHub and AI Studio are now synchronized**. This happened after the previous report. Therefore:

- Treat the previous report's statement that changes remain unsynchronized as stale.
- Do not repeat an old “local AI Studio only / not pushed” claim.
- Check the current AI Studio synchronization interface and current workspace state where possible.
- Record the user's confirmation as the current known synchronization fact.
- Do not claim independent remote commit verification unless the current interface actually exposes the commit or remote file contents.

### Your goal now

Do not blindly repeat the previous remediation run. Do not redo work that is already complete.

Instead, perform a **fresh, independent closure audit** of the merged Phase 3A implementation:

1. Recover the previous report and the current tracker.
2. Inspect the actual merged implementation and test files.
3. Verify that all prior fixes are still present.
4. Independently reproduce the original adversarial cases.
5. Inspect for defects introduced by the fixes.
6. Strengthen verification where evidence is weak.
7. Run all available native checks in the current environment.
8. Determine whether the remaining platform limitations are actual acceptance blockers under the approved requirements.
9. Update one authoritative Phase 3A tracker and create one final closure report.
10. Present an evidence-backed recommendation for formal owner acceptance.

**The purpose is to close Phase 3A—not to generate another plan or another broad audit prompt.**

Do not self-approve Phase 3A. The final report must be ready for the owner's decision.

---

# 1. Authoritative state and evidence hierarchy

Use this order when resolving discrepancies:

1. **Current source files** — actual implementation state.
2. **Current tests and reproducible runtime results** — actual tested behavior.
3. **Approved project specification, architecture documents, TDRs, and owner decisions** — normative requirements.
4. **Current Phase 3A remediation tracker** — historical record and task index; verify its claims.
5. **Previous remediation evidence report** — useful evidence, but not proof that current files still match it.
6. **Earlier adversarial review** — source of original findings and probes.
7. **Conversation-level synchronization confirmation from the user** — current known fact that the user merged the changes and AI Studio/GitHub are in sync; do not contradict it using the previous report's stale status.

Never allow a report, tracker, or test name to override contradictory source code or runtime evidence.

If the implementation differs from a report, investigate the actual current state and update the tracker accurately.

---

# 2. Environment, repository, and architectural boundaries

## 2.1 Development environment

All work occurs through the **Google AI Studio web interface**.

Do not ask the user to use:
- Local Antigravity.
- PowerShell.
- A local terminal.
- A local repository clone.

Do not assume the execution container has:
- `.git` metadata.
- GitHub credentials.
- Native access to the user's computer.
- Windows or macOS hosts.

Use AI Studio's available project and GitHub integration UI. Check the current sync indicator rather than relying on stale prior output.

## 2.2 Repository

- Project: ICONOGRAPHY.
- GitHub: `https://github.com/unfollowaman/iconography`.
- Main development branch: `main`.
- The user confirms the preceding remediation changes were merged and synchronized after the previous AI Studio response.

Preserve the current branch and synchronized state. Never force-push, rewrite history, reset destructively, or replace unrelated files.

If further fixes are needed:
1. Make them in the current workspace.
2. Review the exact diff.
3. Run focused and full verification.
4. Confirm frozen-source integrity.
5. Use the existing GitHub synchronization integration only after the fixes pass.
6. Report the actual synchronization state.

Do not create duplicate commits or repeat a merge that has already occurred.

## 2.3 Architecture

ICONOGRAPHY is a general-purpose, local-first SVG engineering skill.

Its approved layers are:
- **Layer A:** Universal, tool-neutral Markdown instructions and workflows.
- **Layer B:** Optional Python standard-library utilities.
- **Layer C:** Platform adapters and distribution.

This task concerns **Phase 3A / Layer B closure only**.

Preserve:
- Standard-library-only Python implementation.
- Optionality of Layer B.
- No network access or remote resource fetching.
- No SaaS, GUI, React/Vite, or browser workbench.
- No dependency on Horizon or private user assets.
- No animation or auto-tracing in v1.
- Existing approved scope and Owner Decisions.

Do not start Phase 3B, packaging, or unrelated Layer A changes.

## 2.4 Frozen specification

The frozen `SPECIFICATION.md` SHA-256 is:

`2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`

Recompute the actual hash before and after this closure run. It must remain identical.

The original baseline contained 33 approved Markdown documents. Do not assume the current workspace contains exactly 40 files; the remediation tracker and other legitimate artifacts may add files.

---

# 3. Long-session execution rules

This task is intentionally designed for a long, sustained AI Studio session.

## 3.1 Do not stop prematurely

Do not stop after:
- Reading the previous report.
- Producing a plan.
- Re-running only the 47 existing tests.
- Recreating only one or two adversarial probes.
- Fixing one newly discovered issue.
- Writing a status summary.
- Declaring success because old test counts still pass.

Continue through all independent workstreams in this prompt.

The user has already authorized Phase 3A remediation. You do not need to request approval for each ordinary in-scope fix.

## 3.2 Keep work atomic, but continue automatically

Use the following closure workstreams:

- **C0 — State and integrity recovery**
- **C1 — Evidence and tracker reconciliation**
- **C2 — Independent Critical/High verification**
- **C3 — Independent Medium/Low verification**
- **C4 — Contract and public-interface verification**
- **C5 — Native filesystem and failure-path verification**
- **C6 — Regression depth and new defect remediation**
- **C7 — Full regression, security, and integrity suite**
- **C8 — Documentation and final closure report**
- **C9 — Sync status and owner acceptance recommendation**

Finish each workstream and continue to the next without waiting for the user unless a genuine owner decision or safety blocker exists.

## 3.3 Use the existing tracker

Locate:

`docs/architecture/validation/PHASE_3A_REMEDIATION_TRACKER.md`

If it exists, update that file. Do not create a second competing tracker.

If it does not exist, create it.

Record:
- Previous disposition.
- Current independently verified disposition.
- Evidence and exact test names.
- Newly found defects.
- Remaining platform limitations.
- Exact next action if work is blocked.

Do not rewrite or erase historical results. Append a dated verification section or update current status while preserving traceability.

## 3.4 If the session approaches its limit

Do not abandon work without a checkpoint.

Update the tracker with:
- Completed workstream IDs.
- Completed finding IDs.
- Modified files.
- Exact commands and results.
- Remaining findings.
- Any environmental blocker.
- Exact next operation to execute.

Avoid duplicating completed work on continuation.

## 3.5 Progress narration

Do not spend tokens repeating plans or narrating every file opened.

Use concise checkpoints. Spend effort on source inspection, implementation, tests, and evidence.

---

# 4. C0 — State recovery and preflight

## 4.1 Read the complete prior evidence

Read the complete prior Phase 3A report in the conversation, including any remaining sections after the visible excerpt. Do not infer omitted report content.

Read the existing remediation tracker and related test reports.

Extract the full finding set:

### Engineering findings
- CRIT-01
- CRIT-02
- HIGH-01
- HIGH-02
- HIGH-03
- HIGH-04
- HIGH-05
- HIGH-06
- MED-01
- MED-02
- MED-03
- LOW-01
- LOW-02

### Contract-parity findings
- PAR-01
- PAR-02
- PAR-03
- PAR-04
- PAR-05

There are 18 original IDs in this ledger. Do not omit a finding merely because its remediation was reported as complete.

If the complete prior review contains any additional ID or issue not listed above, add it to the current ledger.

## 4.2 Inspect actual files

Implementation:
- `iconography/scripts/svg_audit.py`
- `iconography/scripts/svg_preview_sanitize.py`
- `iconography/scripts/svg_stage.py`
- `iconography/scripts/README.md`

Tests:
- `tests/test_svg_audit.py`
- `tests/test_svg_preview_sanitize.py`
- `tests/test_svg_stage.py`

Tracking and reports:
- `docs/architecture/validation/PHASE_3A_REMEDIATION_TRACKER.md`
- Any final report, contract matrix, or verification artifact created by the previous run.

Do not trust line numbers in old reports after code changes. Recalculate current line references.

## 4.3 Inspect authoritative requirements

At minimum, inspect:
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

Use exact normative sections to decide whether a test limitation is an acceptance blocker or a documented platform limitation.

Do not invent new requirements or modify approved decisions.

## 4.4 Capture baseline

Before making any change:
- Record Python version, platform, architecture, Expat version, effective UID where available, and temp directory.
- Record current file inventory.
- Recompute frozen specification hash.
- Record whether Git metadata is available.
- Inspect current AI Studio GitHub sync indicator if exposed.
- Identify unexpected files and directories.
- Record whether prior attachment copies or AI Studio artifacts exist under `.aistudio/` or `public/assets/aistudio/`.

Do not delete unknown files. Inspect their purpose, content, tracking status, and whether they are part of the repository or runtime scaffolding. Remove only artifacts that are conclusively accidental, safe to remove, and not user data. Otherwise document them.

---

# 5. C1 — Reconcile prior report against current implementation

Create a current-state matrix for all 18 original IDs.

Allowed states:
- `VERIFIED_PRESENT_AND_PASSING`
- `IMPLEMENTED_BUT_NOT_INDEPENDENTLY_VERIFIED`
- `REGRESSION_FOUND`
- `PARTIALLY_FIXED`
- `NOT_PRESENT`
- `INVALID_FINDING_WITH_EVIDENCE`
- `BLOCKED_BY_ENVIRONMENT`

For each ID, record:
1. Current source file/function.
2. Current test(s).
3. Whether the original reproduction is still blocked.
4. Whether adjacent variants are covered.
5. Whether public contract behavior matches the approved specification.
6. Whether the prior report overstates the evidence.

Do not use `FIXED_AND_VERIFIED` only because the old report used it. Re-verify.

The current tracker must clearly separate the previous run's claims from this closure run's independent evidence.

---

# 6. C2 — Independent Critical and High verification

Do not merely rerun named tests. Independently reconstruct the attacks and inspect the code paths. Use isolated temporary directories and synthetic cleanroom fixtures only.

## 6.1 CRIT-01 — Staging-directory containment and cleanup safety

Review current:
- `_validate_staging_dir()`
- `_paths_overlap()`
- `_is_unsafe_broad_root()`
- `stage_validate()`
- `commit_stage()`
- `cleanup_stage()`
- All related CLI argument parsing and receipt verification.

Independently test:
- Stage path equals workspace path.
- Stage path is nested under workspace.
- Stage path is an ancestor of workspace.
- Stage path is a filesystem root.
- Stage path is user home.
- Stage path is temp root.
- Stage path equals or encloses current working directory.
- Stage path leaf is a symlink.
- An ancestor is a symlink.
- Existing symlink is swapped or changed between validation and cleanup where practical.
- Receipt points to a different staging path.
- Receipt points to a different workspace.
- Receipt is empty or malformed.
- Receipt references a staged file outside stage directory.
- Cleanup is called with a workspace path or another broad path.

Use sentinel files outside the staging directory. Assert exact bytes and hashes remain unchanged after every rejected cleanup.

Inspect for TOCTOU gaps between path validation, receipt verification, and recursive deletion.

Check whether path resolution differs on platforms with case-insensitive paths or junction/reparse points.

Do not run destructive operations against the actual project workspace. All destructive probes must be inside a freshly created temporary root.

**Pass condition:** No path or forged receipt can authorize deletion outside the exact owned staging directory.

## 6.2 CRIT-02 — Complete CSS analysis in `<style>`

Inspect all CSS ingestion paths in `svg_audit.py`.

Recreate:
- `<style>` plain CSS with external `@import`.
- CDATA-only CSS.
- Mixed CDATA and plain CSS where the hazardous content is outside CDATA.
- `style="background:url(...)"` on a `<style>` element.
- Multiple CDATA segments.
- CSS comments splitting tokens.
- Escaped characters and case variations.
- `url()` with quotes and whitespace.
- CSS with safe local fragments.

Check that all semantically effective CSS fragments are scanned, not merely a convenient subset.

Ensure the scanner does not duplicate, omit, or incorrectly reorder text segments.

**Pass condition:** No effective CSS source is omitted from hazard analysis, while safe CSS remains accepted where allowed.

## 6.3 HIGH-01 — SMIL, namespaces, URI classification, and `xml:base`

Independently test:
- XLink default prefix.
- Arbitrary namespace prefix bound to the XLink namespace.
- Prefix aliasing at nested element scopes.
- Unbound prefix.
- `attributeName="x:href"`.
- `attributeName="href"` and other target attributes.
- `to`, `from`, `values`, event/timing references.
- `data:text/javascript`.
- `data:application/javascript`.
- `data:application/xhtml+xml`.
- `javascript:`.
- `blob:`.
- `ftp:`.
- `livescript:`.
- Other URI schemes rejected by the authoritative classifier.
- `<discard>`.
- Root `xml:base`.
- Nested/inherited `xml:base`.
- Relative href resolved against hostile base.
- Safe same-document fragment references.

Verify the namespace map is resolved by namespace URI and scope, not by a hardcoded literal prefix.

Inspect whether all relative external-reference checks use the effective inherited base URI.

**Pass condition:** Prefix aliases and inherited base URI cannot bypass security classification.

## 6.4 HIGH-02 — Mode-aware output and preservation policies

Verify the authoritative distinction between:
- New-output modes: `create`, `vary`, `batch`.
- Existing-asset modes: `audit`, `edit`, `repair`, `optimize`.

Do not assume the previous report used the exact correct SAFE/PRES requirement number. Read the specification and use its normative identifiers.

Test:
- Embedded `<image>` in each new-output mode.
- External image references.
- Raster data URI formats PNG/JPEG/WebP.
- Unsupported or malformed data URI.
- `feImage` behavior against the actual policy.
- Existing asset preservation path.
- New-output transform depth greater than the approved ceiling.
- Mixed batch containing permitted and prohibited items.

Check that the resulting severity, status, and exit code match the public contract.

**Pass condition:** Newly authored outputs enforce strict bans, while preservation modes retain only explicitly permitted assets.

## 6.5 HIGH-03 — Preview sanitizer correctness

Inspect current serializer and content representation.

Test:
- Both `href` and `xlink:href`, identical values.
- Both attributes with conflicting values.
- One attribute only.
- Alternate XLink prefix.
- XLink namespace absent.
- `xmlns:xlink` decoy text inside an unrelated attribute.
- Namespace declaration after serialization.
- Mixed `<text>`, `<tspan>`, child content, and tails.
- Nested mixed-content elements.
- Comments and processing instructions where relevant.
- Namespaces on nested elements.
- Empty nodes and whitespace preservation.
- Entities and XML character escaping.

The serialized output must:
- Be well-formed XML.
- Contain no duplicate attributes.
- Preserve intended text order.
- Preserve permitted semantics.
- Pass strict re-audit on the exact bytes that are written.

Do not validate a different in-memory object than the serialized output.

## 6.6 HIGH-04 — Preview output ownership and concurrency

Inspect unique filename generation, creation, writing, exception handling, and cleanup.

Test:
- Repeated calls with identical source name.
- Concurrent calls in same output directory.
- Pre-existing file using old fixed filename.
- Failure before file creation.
- Failure during file write.
- Failure during re-audit.
- Failure after successful re-audit but before return.
- Existing symlink at expected output.
- Output path collision.
- Permission and disk error simulation.

Ensure:
- Current invocation deletes only its own files.
- Prior valid output is never deleted by a later failed run.
- Another concurrent run cannot clobber the output.
- Output is not visible as valid until all required audit checks pass.
- Unique names do not permit path traversal through source slug.

## 6.7 HIGH-05 — Base64 and cumulative size ceilings

Inspect:
- `_decode_candidate_bytes()`
- `_MAX_BASE64_CHARS`
- `MAX_INPUT_BYTES`
- `MAX_BATCH_TOTAL_BYTES`
- Companion raster paths.

Test:
- Below, exactly at, and above per-item byte limit.
- Invalid base64.
- Padding edge cases.
- Whitespace handling.
- Non-ASCII input.
- Very long encoded input rejected before decode allocation.
- Multiple items individually under cap but over cumulative batch cap.
- Filesystem-backed candidate over cap.
- Inline raster over cap.
- Companion PNG/WebP under and over limit.
- Verify no staging operation occurs on rejected items.

Check that encoded-length calculations are mathematically correct for padding and accepted whitespace semantics.

Measure memory only where reliable; do not fabricate memory claims. Prove pre-decode rejection with controlled test doubles if exact memory accounting is unavailable.

## 6.8 HIGH-06 — Receipt, ledger, rollback, and failure-path correctness

Inspect the complete staging transaction state machine.

Test:
- Empty receipt.
- Invalid JSON.
- Missing fields.
- Wrong schema version.
- Wrong tool identifier.
- Wrong commit guarantee.
- Empty timestamp.
- Wrong staging directory.
- Wrong workspace root.
- Staged file path traversal.
- Receipt path symlink.
- Receipt tampering after validation.
- Ledger write failure before first replacement.
- Ledger write failure after one replacement.
- Ledger write failure after all replacements.
- Failure during replacement.
- Failure during rollback.
- Partial rollback success.
- Directory creation then failure.
- Pre-existing nested directory preservation.
- Empty created-directory cleanup.
- Unrelated files remain untouched.

Validate actual final disk state, not only JSON claims.

Verify:
- `committed_count` represents actual remaining committed disk state.
- Rollback status values match final disk contents.
- `rollback_incomplete` is accurate.
- `IO_COMMIT_ABORTED`, `IO_ROLLBACK_FAILED`, and `FAILED_VERIFICATION` map correctly to the contract.
- No unhandled traceback is emitted for expected I/O failure cases.
- No ledger-write failure creates false success.

**Pass condition:** Every reported transaction state corresponds to actual file hashes and paths after success or failure.

---

# 7. C3 — Independent Medium and Low verification

## 7.1 MED-01 — Resource ceilings

Inspect all parsers for numeric values and resource estimates.

Test:
- `NaN`, `Infinity`, `-Infinity`.
- Overflow forms such as `1e309`.
- Scientific notation with positive/negative exponents.
- Very small exponents.
- Single-axis filter dimensions.
- Both filter dimensions.
- Omitted width or height.
- Percentages.
- ObjectBoundingBox units.
- ViewBox values.
- Root width/height.
- Negative and zero dimensions.
- Large transform amplification.
- Deep nesting and entity expansion.

Confirm distinction between:
- Malformed numeric input.
- Invalid SVG.
- Valid but excessive resource request.

The result must use the canonical resource-limit status and exit code when required.

## 7.2 MED-02 — File extension validation

Test:
- `.svg`.
- `.SVG`.
- Extensionless file.
- Dotfile.
- Hidden `.svg` filename.
- Multiple suffixes.
- Unsupported suffix.
- Path with trailing dot.
- File path versus directory path.

Audit and staging must enforce the same authoritative extension policy.

## 7.3 MED-03 — Diff fidelity

Inspect:
- `_canonical_node_signature()`
- `_node_key()`
- `_flatten_keyed_tree()`
- `diff_svgs()`

Test:
- Duplicate sibling IDs.
- Duplicate IDs at different depths.
- First duplicate changed only.
- Later duplicate changed only.
- Reordered duplicate siblings.
- CDATA-only changes.
- Processing-instruction changes.
- Comments and text changes.
- Namespace changes.
- Attribute order changes where semantically irrelevant.
- Semantically relevant content not represented by key.

No changed node may silently overwrite another in the diff map.

Verify that `ast_identical` and change summaries reflect the intended semantic scope. Avoid false diffs caused only by irrelevant serialization differences.

## 7.4 LOW-01 — CSS tokenizer and output path corner cases

Test:
- Quoted `@import` URL with semicolon.
- Escaped quote.
- Parentheses inside string.
- CSS comments.
- Nested functions.
- `url()` with escaped characters.
- Selector child combinator `>`.
- Attribute selectors.
- Escaped selectors.
- Malformed selector.
- Multiple adjacent rules.
- Symlinked output directory.
- Symlinked ancestor.
- Junction/reparse point on native Windows when available.

A safe tokenizer must not corrupt valid CSS while removing prohibited external or active references.

## 7.5 LOW-02 — CLI argument, encoding, DOCTYPE, and test-hook hygiene

Verify:
- `--json` with missing positional args.
- `--json` with missing required flags.
- Invalid enum values.
- Unknown arguments.
- Stdout/stderr separation.
- JSON usage envelope.
- Exit code 64 where specified.
- No test-only fault-injection controls in the public API.
- Tests still achieve deterministic fault injection using test-level patching.
- UTF-8 bytes with conflicting XML encoding declaration.
- UTF-16 BOM and declared encoding.
- Invalid lowercase `<!doctype` handling according to the exact grammar requirement.

No usage-error path should unexpectedly emit an empty JSON stream when a JSON contract is required.

---

# 8. C4 — Contract and public-interface verification

This is a separate gate. A secure implementation that violates its documented interface is not complete.

Inspect the exact contracts in:
- `EXECUTION_TOOLING_ARCHITECTURE.md`
- `SEC_INGESTION_ARCHITECTURE.md`
- `WORKSTREAM_LEDGER.md`
- Relevant TDRs and the frozen specification.

Do not use the implementation itself as the authority for expected fields.

## 8.1 `svg_audit.py`

Verify exact syntax and output contract for:
- `check [<path>...]`
- `outline [<path>...]`
- `diff`
- `batch-check`
- `--manifest` where specified.
- Multiple file inputs.
- `encoding: {detected, bytes}`.
- `context.baseline`.
- `ast_summary` field names and types.
- Outline `hazards_count`.
- Diff counts, audit statuses, changed lines, and scope summary.
- Batch `set_style_contract_summary`.
- Canonical error tokens.
- Exact `layer` and `rendering_risk_flag` types.
- Exact outcome-state enum.

## 8.2 `svg_preview_sanitize.py`

Verify:
- `--stdin`.
- `--stdin-name`.
- `--workspace-root`.
- Cleanup syntax.
- Unique output naming.
- `PREVIEW_BLOCKED_UNSAFE` public wrapper.
- `cause_code` detail.
- `PATH_VIOLATION`.
- `USAGE_ERROR`.
- Exact exit codes.
- Valid JSON for all documented error paths.

## 8.3 `svg_stage.py`

Verify:
- `--staging-dir` canonical flag.
- `--edit-mode`.
- `--allow-overwrite`.
- `--allow-companion-raster`.
- `--allow-preserved-hazards`.
- `--authorized-overwrite-targets`.
- `cleanup-stage --staging-dir --workspace-root`.
- Exact manifest keys.
- Exact OUT-03 ledger keys.
- Exact `disk_state` values.
- Exact canonical error tokens.
- Correct `committed_count`.
- Correct `compensating_rollback_attempted`.
- Correct `total_count` and `staging_dir`.
- Correct `FAILED_VERIFICATION`, `IO_COMMIT_ABORTED`, and `IO_ROLLBACK_FAILED` semantics.

## 8.4 Black-box tests

Invoke actual CLI processes where safe. Do not test only internal functions.

For each documented public command:
- Run `--help`.
- Run one valid example.
- Run one invalid example.
- Parse JSON.
- Assert exact field names and types.
- Assert exact exit code.
- Assert stdout/stderr behavior.
- Confirm documented README examples actually execute.

Verify every one of the 12 previously reported help paths again, but do not assume 12 is still the correct count if the current CLI changed legitimately.

## 8.5 Contract parity decision

For each PAR finding:
- `PAR-01`
- `PAR-02`
- `PAR-03`
- `PAR-04`
- `PAR-05`

Mark independently verified, partially verified, or regressed. Do not simply retain the previous FIXED_AND_VERIFIED status.

---

# 9. C5 — Platform and non-root filesystem verification

The previous report's largest remaining technical limitation was that the container ran as root and Windows/macOS were not available.

Try to reduce this limitation safely. Do not claim platform validation that did not happen.

## 9.1 Non-root failure-path verification

Determine whether the current environment permits a controlled non-root subprocess.

Possible safe approach:
1. Create an isolated temporary fixture directory owned by a dedicated unprivileged account available in the container.
2. Ensure the fixture contains only synthetic test files.
3. Run a child Python process as that account.
4. Attempt controlled writes to read-only directories or intentionally invalid destinations.
5. Verify staging returns structured errors and leaves unrelated files intact.
6. Clean up only the isolated fixture.

Do not:
- Change permissions on project directories.
- Run a destructive probe against the repository.
- Alter system accounts.
- Modify global permissions.
- Use a broad recursive cleanup.

If `setuid`, `runuser`, or equivalent privilege separation is unavailable, record the exact environment restriction and keep mocked fault-injection evidence.

Where practical, test:
- Pre-commit ledger failure.
- Mid-commit write failure.
- Post-commit ledger failure.
- Rollback I/O failure.
- Unwritable staging directory.
- Unwritable workspace target parent.

## 9.2 Windows native limitations

This environment may not be Windows. Never report native Windows testing based on mocks.

Inspect and test as far as possible:
- Junction/reparse-point handling.
- `os.path.isjunction` availability.
- NTFS case behavior.
- Windows reserved device names.
- Drive-root handling.
- Cross-drive replacement behavior.
- `os.replace()` semantics and expected `EXDEV` behavior.
- Path normalization and UNC paths.
- Permission behavior.

If native Windows is unavailable:
- Ensure platform-specific tests exist or add focused platform-gated tests to the existing suite.
- Ensure those tests skip cleanly on non-Windows hosts.
- Provide a concise native Windows test command and expected result.
- Clearly mark native behavior as unverified.
- Do not fabricate successful Windows results.

## 9.3 macOS native limitations

Inspect and test as far as possible:
- `/var` to `/private/var` realpath behavior.
- Case-insensitive APFS edge cases.
- Symlink and temporary-directory canonicalization.
- Atomic replacement behavior.
- File permissions and ownership.

If native macOS is unavailable:
- Add or strengthen platform-gated tests where practical.
- Ensure no false claim of native execution.
- Provide a concise native macOS test command and expected result.

## 9.4 Platform acceptance question

Inspect the approved acceptance criteria and decide whether native Windows/macOS testing is:
- A mandatory Phase 3A gate.
- A release-readiness requirement.
- A documented limitation acceptable for owner review.
- Not explicitly required by the approved specification.

Do not decide this based on convenience. Cite the actual requirement section in the final report.

---

# 10. C6 — Look for defects introduced by remediation

Do not limit the closure run to known findings. Review the changed implementation for regressions and adjacent risks.

Prioritize these areas:

## 10.1 `svg_audit.py`

- Parser state and namespace scoping.
- CDATA and text ordering.
- Prefix resolution at nested scopes.
- `xml:base` inheritance.
- URI normalization and scheme confusion.
- Data URI parsing.
- CSS tokenizer termination and malformed input.
- Resource ceiling arithmetic and overflow.
- Cross-file sprite and reference resolution.
- DAG memoization and cycle handling.
- Batch cumulative accounting.
- Diff identity and duplicate key collision.
- Encoding/BOM detection.
- CLI JSON envelopes and multiple file behavior.
- Exception boundaries and deterministic output.

## 10.2 `svg_preview_sanitize.py`

- XML serialization validity.
- Namespace declaration collisions.
- Attribute deduplication.
- Mixed content fidelity.
- Sanitizer/auditor semantic mismatch.
- Re-audit of exact emitted bytes.
- Unique filename collision probability and ownership.
- Path traversal through source name/slug.
- Concurrent writes and cleanup.
- Symlink/junction checks before and after canonicalization.
- Failure cleanup never deleting another run's file.
- Sentinel-based cleanup ownership.

## 10.3 `svg_stage.py`

- Staging overlap and unsafe-root policy.
- Receipt schema and binding.
- Receipt TOCTOU.
- Staged-file containment.
- Manifest validation.
- Hash preconditions.
- Overwrite authorization.
- Companion raster magic and size limits.
- Cumulative batch accounting.
- Temp file cleanup.
- Atomic replacement assumptions.
- Rollback order and final-state reporting.
- Ledger atomicity and failure handling.
- Empty parent directory cleanup.
- Race conditions between preflight and commit.
- Path normalization differences between platforms.

## 10.4 Fix policy

If a new defect is found:
1. Assign a unique finding ID, for example `NEW-01`.
2. Capture a reproducible test or precise static evidence.
3. Determine whether it violates an approved requirement.
4. Fix the root cause if in scope.
5. Add regression coverage.
6. Run focused and full suites.
7. Update the tracker and final disposition matrix.

Do not perform unrelated refactoring or scope expansion.

If a suspected issue is not a real defect, record why with code-level evidence.

---

# 11. C7 — Complete verification suite

Run the existing full test command after all remediation:

```bash
python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v
```

Report exact counts. Never reuse the old `47/47` count unless it is the actual current result.

Also perform:

### 11.1 Python syntax and warning checks
- Parse every `.py` file using AST or compile in memory.
- Treat `SyntaxWarning` as an error.
- Ensure no `.pyc` or `__pycache__` artifacts are created.

### 11.2 Import and dependency audit
- Inspect imports in every implementation module.
- Confirm standard-library-only dependencies plus permitted sibling imports.
- Search for sockets, HTTP clients, URL fetchers, subprocess network tools, or remote loading.
- Confirm no third-party dependency was added.
- Do not claim zero network access based only on a requirements file; inspect source.

### 11.3 Live CLI checks
- Verify every command's `--help`.
- Exercise valid and invalid JSON paths.
- Verify expected exit codes.
- Verify stdout/stderr separation.
- Verify exact public tokens and required envelope fields.

### 11.4 Security probes
Run all original adversarial probes from the earlier report, plus the new independent variants in this prompt.

### 11.5 Filesystem probes
Run all destructive tests only in disposable temporary fixtures:
- Path overlap.
- Receipt tampering.
- Symlink.
- Cleanup.
- Commit.
- Rollback.
- Ledger error.
- Concurrent outputs.
- Disk/permission failure where possible.

### 11.6 Test strength audit
A passing test count is not enough.

For every new or existing high-value test, check:
- Does it reach the vulnerable branch?
- Does it assert the actual expected policy?
- Could it pass if the bug returned a superficially similar status?
- Does it assert final disk contents where relevant?
- Is it testing native behavior or mocked behavior?
- Does it use synthetic cleanroom fixtures?
- Does it inadvertently rely on the implementation's own helper to generate the expected value?

Replace weak tests or add stronger assertions where necessary.

---

# 12. C8 — Documentation, tracker, and final artifacts

## 12.1 Update implementation README

Update `iconography/scripts/README.md` only where required to match the now-verified implementation and authoritative architecture contracts.

It must accurately describe:
- Public commands and flags.
- Manifest and ledger schemas.
- JSON envelopes.
- Canonical error tokens and exit codes.
- Input and batch resource limits.
- Mode-dependent security rules.
- Preview isolation and re-audit.
- Output naming and cleanup behavior.
- Staging directory restrictions.
- Receipt validation.
- Overwrite authorization.
- TOCTOU checks.
- Commit/rollback state machine.
- Platform-specific caveats.
- Exact test command.
- Native versus mocked verification.

Do not change authoritative architecture documents merely to make them match code.

## 12.2 Update the remediation tracker

Update the single existing tracker.

It must include all original IDs plus new IDs, and show:
- Previous status.
- Current independently verified status.
- Exact source function/line.
- Test names and commands.
- Evidence.
- Platform scope.
- Remaining caveats.

Do not erase the previous execution record. Preserve historical traceability.

## 12.3 Create one final closure report

Create:

`docs/architecture/validation/PHASE_3A_FINAL_CLOSURE_REPORT.md`

Do not create multiple overlapping final reports.

The report must include:
1. Executive verdict.
2. Current workspace and synchronization state.
3. Summary of previous remediation claims versus current independently verified evidence.
4. Complete 18-ID disposition matrix.
5. Any new findings.
6. Contract parity results.
7. Full test results.
8. Adversarial probes.
9. Filesystem and rollback evidence.
10. Non-root verification result.
11. Linux/Windows/macOS matrix.
12. Integrity hashes.
13. Dependency and no-network audit.
14. Remaining risks.
15. Exact requirement sections that determine whether limitations block acceptance.
16. Owner acceptance recommendation.

Use exact current paths, line numbers, and test names.

---

# 13. Finding disposition matrix — mandatory

Include every original ID:

| ID | Severity/type | Current disposition | Source location | Test/probe | Independent evidence | Platform scope | Residual risk |
|---|---|---|---|---|---|---|---|
| CRIT-01 | Critical | | | | | | |
| CRIT-02 | Critical | | | | | | |
| HIGH-01 | High | | | | | | |
| HIGH-02 | High | | | | | | |
| HIGH-03 | High | | | | | | |
| HIGH-04 | High | | | | | | |
| HIGH-05 | High | | | | | | |
| HIGH-06 | High | | | | | | |
| MED-01 | Medium | | | | | | |
| MED-02 | Medium | | | | | | |
| MED-03 | Medium | | | | | | |
| LOW-01 | Low | | | | | | |
| LOW-02 | Low | | | | | | |
| PAR-01 | Contract | | | | | | |
| PAR-02 | Contract | | | | | | |
| PAR-03 | Contract | | | | | | |
| PAR-04 | Contract | | | | | | |
| PAR-05 | Contract | | | | | | |

Allowed statuses:
- `INDEPENDENTLY_VERIFIED_PASS`
- `FIXED_BUT_NOT_FULLY_VERIFIED`
- `REGRESSION_FOUND`
- `NOT_FIXED`
- `INVALID_FINDING_WITH_EVIDENCE`
- `BLOCKED_BY_ENVIRONMENT`
- `OWNER_DECISION_REQUIRED`

Do not silently drop any original ID.

A finding can be marked `INDEPENDENTLY_VERIFIED_PASS` only if the actual current implementation and a meaningful test/probe support it.

---

# 14. Integrity and synchronization rules

## 14.1 Frozen-source integrity

Verify frozen `SPECIFICATION.md` hash before and after:

`2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`

Where practical, hash all 33 original approved Markdown files and confirm they are unchanged.

Do not alter:
- Frozen specification.
- Historical Phase 2 audit reports.
- Ratified Owner Decisions.
- Approved TDRs.

## 14.2 Workspace cleanliness

Check:
- No accidental React/Vite/app scaffolding.
- No third-party dependency artifacts.
- No `.pyc` or `__pycache__`.
- No unexpected temp files.
- No unexpected staging or preview outputs.
- No copies of private source documents accidentally exposed as public assets.

Investigate `.aistudio/` and `public/assets/aistudio/` carefully because the previous report mentioned two attachment Markdown copies there. Determine:
- Their actual file paths.
- Their contents and origin.
- Whether they are tracked or ignored.
- Whether the public assets directory would expose them.
- Whether they are required by AI Studio or are accidental project artifacts.

Do not delete unknown files merely because their names look generated. Do not leave private/internal source material in public assets without establishing that it is intentional and approved.

## 14.3 GitHub synchronization

The user's latest confirmation is that the previously reported changes were merged and AI Studio/GitHub are synchronized.

Your job:
- Check the current UI sync state, if available.
- Do not repeat the previous report's stale claim that the changes are unsynchronized.
- Do not generate a fake SHA or claim authenticated remote verification without evidence.
- If additional code changes are required, review and test their diff before synchronizing them through the existing UI integration.
- Do not re-merge an already merged change set.
- Do not overwrite newer remote work.

Report precisely:
- User-confirmed synchronized state.
- UI-observed synchronization status, if visible.
- Whether remote commit SHA or file contents were independently readable.
- Whether this closure run created any new changes that still need synchronization.

---

# 15. Acceptance decision logic

Do not automatically keep the old `CONDITIONAL` verdict. Re-evaluate it against the approved requirements and new evidence.

Choose one:

### `READY_FOR_OWNER_ACCEPTANCE`
Use only when:
- All Critical and High findings are independently verified as resolved.
- All Medium findings are resolved or invalidated with evidence.
- All contract-parity findings pass.
- Full tests and adversarial probes pass.
- No unresolved data-loss or security defect remains.
- Frozen-source integrity is intact.
- Remaining platform limitations are not mandatory gates under the approved Phase 3A requirements and are documented clearly.

This means ready for the owner to decide—not self-approved.

### `CONDITIONAL_OWNER_REVIEW`
Use when:
- Core code and contracts are verified.
- Remaining gaps are limited to documented platform environments or evidence that the requirements do not make mandatory.
- No known Critical or High implementation defect remains.
- The report identifies exactly what remains unverified and whether it blocks production use.

### `BLOCKED`
Use when:
- Any Critical or High defect remains.
- Any important contract mismatch remains.
- A data-loss or bypass vulnerability is reproducible.
- Core test evidence is unreliable.
- A mandatory Phase 3A requirement has not been met.

### `INCONCLUSIVE`
Use when:
- Current files or test environment cannot support a reliable determination.
- The repository state is ambiguous or damaged.
- The report cannot be reproduced.

Do not use `READY_FOR_OWNER_ACCEPTANCE` just because all tests pass. Assess the quality and scope of evidence.

Do not use `BLOCKED` solely because native Windows/macOS are unavailable unless the approved requirements explicitly make those native runs a gate.

---

# 16. Final response format

At the end, provide a concise summary in the AI Studio conversation and save the full report in:

`docs/architecture/validation/PHASE_3A_FINAL_CLOSURE_REPORT.md`

The summary must state:
- Final closure verdict.
- Count of original findings independently verified.
- Count still open or blocked.
- Actual test totals.
- Live adversarial probe totals.
- Non-root verification result.
- Native Windows/macOS status.
- Frozen specification hash result.
- GitHub/AI Studio sync state.
- Whether Phase 3A is ready for formal owner acceptance.
- Confirmation that Phase 3B was not started.

Never report a test as passing if it was skipped, mocked, or only statically reasoned about. Use those labels accurately.

---

# 17. Start now — mandatory execution sequence

1. Inspect the current workspace and the previous complete remediation report.
2. Inspect and reconcile the existing remediation tracker.
3. Reconfirm the frozen specification hash and current sync UI state.
4. Inspect all three implementation modules and all tests.
5. Independently recreate the original 13 security/engineering findings and 5 parity findings.
6. Check for remediation regressions and new adjacent defects.
7. Try controlled non-root failure-path execution in an isolated fixture.
8. Add or strengthen native platform-gated tests where they materially improve future Windows/macOS validation.
9. Fix any in-scope defects discovered and add regression coverage.
10. Run the complete suite and all available live CLI/security probes.
11. Reconcile README and tracker with verified behavior.
12. Create the single final closure report.
13. State the owner acceptance recommendation and remaining evidence requirements.

**Do not ask the user to repeat information already present here. Do not stop after a plan. Do not restart completed remediation. Do not begin Phase 3B.**
