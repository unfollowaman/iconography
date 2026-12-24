# ICONOGRAPHY — Phase 3A Final Verification, Evidence Hardening & Owner-Acceptance Gate

**Execution mode:** Long-session, evidence-driven, bounded autonomy  
**Repository:** `https://github.com/unfollowaman/iconography`  
**Branch:** `main`  
**Current phase:** Phase 3A — Layer B implementation and verification  
**Next phase:** Phase 3B — Layer A Markdown skill files (**LOCKED**)  
**Target outcome:** A technically complete, internally consistent, reproducible Phase 3A acceptance package, ready for the Owner's explicit decision.

---

# 0. Mission

Act as the senior security engineer, Python tooling engineer, test architect, adversarial reviewer, and release-evidence auditor for ICONOGRAPHY.

Do not provide only a plan or a short review. Inspect the actual workspace, validate the implementation, execute the available tests and probes, identify adjacent defects, fix confirmed in-scope defects, add regression coverage, and update the evidence package.

The latest reported Phase 3A state is:

- Final closure report: `docs/architecture/validation/PHASE_3A_FINAL_CLOSURE_REPORT.md`
- Remediation tracker: `docs/architecture/validation/PHASE_3A_REMEDIATION_TRACKER.md`
- Layer B README: `iconography/scripts/README.md`
- Original findings: 18/18 independently verified pass.
- New findings: 4/4 independently verified pass.
- Test suite: 54 collected, 50 passed, 0 failed, 4 platform-gated skips.
- Linux non-root verification: native `uid=1000` EACCES tests across seven failure paths.
- Windows/macOS: not run natively in the Linux container; deferred to the documented host-validation gate.
- Frozen specification hash:
  `2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`
- Original approved Markdown documents: 33/33 reported unchanged.

The user has clarified the synchronization workflow: the user runs the prompt in AI Studio, receives the result, and pushes/merges the changes to GitHub through the AI Studio GitHub interface as part of that same workflow before pasting the response here. Therefore:

**Do not treat wording such as “sync pending” in a previous AI Studio report as a blocker or as evidence that changes are unsynchronized. Do not spend this task trying to synchronize, push, or verify remote Git state. Do not ask the user to perform another sync.** Focus on the current workspace contents and technical verification. The user's workflow handles GitHub synchronization.

Treat the reported technical results as claims that must be checked against the current workspace, not as automatic proof.

## Non-negotiable constraints

1. Do not start Phase 3B.
2. Do not declare Phase 3A Owner-approved. Only the Owner can approve it.
3. Do not modify the frozen `SPECIFICATION.md`.
4. Do not rewrite Git history, force-push, reset hard, or perform destructive Git operations.
5. Do not delete, rename, or regenerate the 33 original approved Markdown documents.
6. Do not create a React/Vite app, GUI, dashboard, browser editor, or unrelated runtime.
7. Do not add third-party Python dependencies or network-capable implementation imports.
8. Do not weaken security controls, assertions, resource ceilings, or error handling to make tests pass.
9. Do not hide skipped tests, failed probes, limitations, or unsupported platforms.
10. Do not infer native Windows/macOS validation from static inspection or mocks.
11. Do not infer a successful test from a test name, report claim, or stale output. Run it.
12. Do not claim an operation succeeded unless its result is observed.
13. Do not modify unrelated files.
14. Do not stop after writing a plan. Execute all safe, in-scope work.
15. If a defect is found, add a focused regression test before or alongside the fix.
16. Keep all generated test fixtures synthetic and cleanroom. Do not use Horizon assets, private assets, or uncleared third-party assets.
17. Keep the implementation Python-standard-library-only.
18. Preserve the project's local-first, privacy-preserving, tool-neutral architecture.

---

# 1. Workstream A — Workspace preflight and integrity

## 1.1 Confirm project identity

Verify that the current workspace is the ICONOGRAPHY repository and contains the expected project structure. Do not attempt remote synchronization.

Expected implementation files:

- `iconography/scripts/svg_audit.py`
- `iconography/scripts/svg_preview_sanitize.py`
- `iconography/scripts/svg_stage.py`
- `iconography/scripts/README.md`

Expected tests:

- `tests/test_svg_audit.py`
- `tests/test_svg_preview_sanitize.py`
- `tests/test_svg_stage.py`

Expected evidence:

- `docs/architecture/validation/PHASE_3A_REMEDIATION_TRACKER.md`
- `docs/architecture/validation/PHASE_3A_FINAL_CLOSURE_REPORT.md`

Identify any additional Phase 3A files that exist and include them in the inventory.

## 1.2 Inventory and unexpected artifacts

Inspect the repository tree. Record:

- all implementation files,
- all test files,
- all Phase 3A reports and trackers,
- all original approved Markdown documents,
- any additional generated artifacts.

Check for accidental files or directories such as:

- `__pycache__/`
- `*.pyc`
- `package.json`
- `node_modules/`
- `dist/`
- `vite.config.*`
- `tsconfig*.json`
- npm/yarn/pnpm lockfiles,
- temporary probe outputs,
- test logs containing private data.

Do not blindly delete unexpected files. Classify them first. Remove only clearly session-generated temporary artifacts that are safe to remove and outside the approved baseline. Record any removal.

## 1.3 Frozen specification integrity

Compute SHA-256 of `SPECIFICATION.md`.

Expected value:

`2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`

If it differs:
- stop implementation changes,
- do not restore or overwrite it,
- report expected and observed hashes,
- investigate and preserve evidence.

Verify the 33 original approved Markdown documents using available baseline hashes and inventories. Be precise: if a file has no cryptographic baseline, say it was content-compared rather than cryptographically verified.

---

# 2. Workstream B — Normative requirements and evidence reconciliation

Read the relevant authoritative documents before deciding whether an implementation behavior is acceptable:

1. `SPECIFICATION.md`
2. `docs/architecture/EXECUTION_TOOLING_ARCHITECTURE.md`
3. `docs/architecture/SEC_INGESTION_ARCHITECTURE.md`
4. `docs/architecture/SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md`
5. `docs/architecture/QA_VERIFICATION_ARCHITECTURE.md`
6. `docs/architecture/TECHNICAL_DECISION_RECORD.md`
7. `docs/architecture/WORKSTREAM_LEDGER.md`
8. `docs/architecture/validation/PHASE_2_FINAL_RECONCILIATION_REPORT.md`
9. `docs/architecture/validation/PHASE_2_OWNER_DECISION_REGISTER.md`
10. `docs/architecture/validation/PHASE_3_ENTRY_READINESS_CHECKLIST.md`
11. `docs/architecture/validation/INTEGRATION_AND_COVERAGE_REPORT.md`
12. `docs/architecture/product-alignment/LOCAL_DATA_SECURITY_REVIEW.md`
13. `docs/architecture/product-alignment/LOCAL_FIRST_AND_PRIVACY_ARCHITECTURE.md`
14. `docs/architecture/validation/PHASE_3A_REMEDIATION_TRACKER.md`
15. `docs/architecture/validation/PHASE_3A_FINAL_CLOSURE_REPORT.md`
16. `iconography/scripts/README.md`

The frozen specification and approved architecture/decision records are normative. The tracker and closure report are evidence documents, not authority to redefine requirements.

If the report, tracker, tests, implementation, and normative documents disagree:
- identify the exact conflict,
- determine which source is authoritative,
- correct the non-normative implementation or report where appropriate,
- escalate owner-level decisions rather than inventing them.

Do not change normative architecture documents merely to make implementation appear compliant.

---

# 3. Workstream C — Verify all 22 findings

Verify each finding against current source code and meaningful regression coverage. Update stale line references.

For each finding, record:
- ID and severity,
- requirement reference,
- implementation function(s),
- current line range,
- regression test name,
- whether test was run in this session,
- verification method: native, mocked, static, or live probe,
- observed result,
- remaining limitation.

## 3.1 Original 18 findings

- `CRIT-01` — staging directory overlap and unsafe-root protection.
- `CRIT-02` — mixed CDATA and `<style style="...">` CSS hazard coverage.
- `HIGH-01` — namespace-resolved SMIL, URI classification, and inherited `xml:base`.
- `HIGH-02` — mode-specific `<image>` and data URI policy.
- `HIGH-03` — dual `href`/`xlink:href`, mixed text content, and namespace promotion.
- `HIGH-04` — unique preview output names and failure-path non-clobbering.
- `HIGH-05` — bounded base64 decode and cumulative batch-size ceiling.
- `HIGH-06` — receipt verification, ledger I/O handling, rollback accuracy, and cleanup safety.
- `MED-01` — filter, viewport, non-finite, and scientific-notation resource ceilings.
- `MED-02` — extensionless and invalid extension rejection.
- `MED-03` — duplicate-ID diff collision and CDATA/PI diff fidelity.
- `LOW-01` — CSS tokenizer behavior, combinators, import parsing, and symlink output-directory handling.
- `LOW-02` — JSON usage errors, public API test-hook removal, encoding declaration checks, and case-sensitive DOCTYPE policy.
- `PAR-01` — audit CLI and JSON envelope parity.
- `PAR-02` — preview sanitizer CLI and refusal-token parity.
- `PAR-03` — staging CLI, manifest, ledger, and authorization parity.
- `PAR-04` — README contract parity.
- `PAR-05` — complete test and contract verification.

## 3.2 New findings

- `NEW-01` — consecutive/split CDATA sections inside `<style>` cannot bypass CSS hazard scanning.
- `NEW-02` — `@font-face` and related CSS tokenizer boundary cases cannot bypass external-resource detection.
- `NEW-03` — preview filenames remain valid on Windows when slug names collide with reserved device stems, including `CON`, `PRN`, `AUX`, `NUL`, `COM1`–`COM9`, and `LPT1`–`LPT9`.
- `NEW-04` — read-only/inaccessible paths outside commit do not leak unhandled `PermissionError`/`OSError` tracebacks and return canonical structured error envelopes.

A finding is not independently verified merely because a tracker row says `PASS`. Inspect the code and run the relevant test/probe.

---

# 4. Workstream D — Deep adversarial audit: `svg_audit.py`

Review the entire implementation, not just the lines associated with known findings. Search for adjacent and combinatorial bypasses.

## 4.1 XML ingestion and parser hardening

Review:
- input byte ceiling before expensive parsing,
- binary signature and file-type sniffing,
- UTF-8/UTF-16/UTF-32 BOM handling,
- XML declaration encoding consistency,
- NUL and forbidden control characters,
- DTD and entity rejection,
- external entity resolution,
- parameter entities,
- Billion Laughs protections,
- Expat version-dependent behavior,
- prolog-scoped DOCTYPE handling,
- case sensitivity and grammar of permitted DOCTYPE forms,
- malformed prologs and encoding edge cases,
- canonical structured error conversion.

Use bounded synthetic adversarial fixtures. Never create unbounded payloads or resource-exhaustion tests.

## 4.2 Namespace and URI classification

Inspect all URI-bearing contexts:
- `href`,
- `xlink:href`,
- arbitrary namespace aliases,
- `xml:base`,
- CSS `url()`,
- SMIL `to`, `from`, `by`, `values`, and target references,
- `<use>` and cross-file sprite references,
- filters and paint servers,
- style attributes and style elements.

URI classification should be centralized and consistent. Avoid incomplete duplicated scheme lists.

Consider:
- protocol-relative URLs,
- percent-encoding,
- whitespace/control-character obfuscation,
- mixed-case schemes,
- nested data URIs,
- `blob:`,
- `javascript:`,
- `livescript:`,
- `ftp:`,
- `file:`,
- `http:` and `https:`,
- HTML/XHTML and JavaScript data MIME types,
- malformed URI syntax.

Do not assume a URI is safe because it lacks a short literal prefix.

## 4.3 CSS security

Review:
- mixed CDATA and ordinary text,
- consecutive CDATA blocks,
- escaped characters,
- quoted strings,
- comments,
- nested parentheses,
- `url()`,
- `@import`,
- `@font-face`,
- `@namespace`,
- `expression()`,
- vendor-prefixed constructs,
- CSS escapes in identifiers and URI values,
- malformed CSS recovery,
- style attributes on unusual elements,
- CSS embedded in SMIL values,
- selector parsing and resource ceilings.

Fail closed for ambiguous active/external constructs while preserving safe supported SVG. Do not use regex-only parsing where quote, escape, comment, and parenthesis awareness is required.

## 4.4 SMIL and active-content policy

Review:
- `<animate>`,
- `<animateTransform>`,
- `<animateMotion>`,
- `<set>`,
- `<discard>`,
- aliased XLink namespace prefixes,
- namespaced `attributeName`,
- timing expressions,
- event-based begin/end values,
- URI-bearing values,
- inherited `xml:base`,
- nested and malformed animation constructs.

Ensure static-snapshot policy and active-content blocking align with the approved security architecture.

## 4.5 Structural/resource amplification limits

Review:
- XML depth,
- element count,
- attribute count and size,
- text-node size,
- `<use>` graph expansion,
- marker references,
- cross-file sprite graph expansion,
- cycles and cycle reporting,
- filters with one or two dimensions,
- scientific notation,
- NaN and Infinity,
- overflow to infinity,
- viewport and viewBox parsing,
- transform depth,
- batch total bytes,
- base64 pre-decode and post-decode ceilings.

Apply limits before expensive allocation or expansion whenever possible.

## 4.6 Diff and outline correctness

Review:
- duplicate IDs,
- sibling key disambiguation,
- stable identity for nodes without IDs,
- CDATA changes,
- processing instructions,
- comments where in scope,
- text-node ordering,
- changed-line reporting,
- audit status propagation,
- outline hazard counts,
- malformed/cyclic AST handling.

A reported `ast_identical` must not be true if a meaningful in-scope structural difference exists.

---

# 5. Workstream E — Deep adversarial audit: `svg_preview_sanitize.py`

## 5.1 Input/output boundaries

Review:
- source path validation,
- `--stdin` handling,
- input byte ceilings,
- output directory validation,
- symlink/reparse-point handling,
- workspace overlap checks,
- temporary-directory requirements,
- unique output naming,
- path traversal and filename normalization,
- Windows reserved names,
- cleanup sentinel validation.

## 5.2 Serialization correctness

Review:
- namespace declarations,
- `href` and `xlink:href` promotion,
- duplicate attribute prevention,
- conflicting dual-href behavior,
- mixed content ordering,
- text and tail preservation,
- XML text/attribute escaping,
- CDATA normalization,
- processing instructions,
- comments,
- root serialization,
- deterministic output where required.

Verify sanitized output is valid XML and preserves safe rendering semantics.

## 5.3 CSS sanitation

Review tokenizer handling of:
- strings,
- escapes,
- comments,
- nested functions,
- quoted `@import`,
- semicolons inside strings,
- `@font-face`,
- child combinators,
- attribute selectors,
- URI-bearing declarations,
- malformed rules,
- braces inside quoted values.

Do not corrupt valid CSS through XML escaping or simplistic regex replacement.

## 5.4 Re-audit and failure semantics

A preview must not be exposed until:
1. sanitation completes,
2. output is serialized,
3. serialized output is re-audited in the required mode,
4. the result meets the required clean status.

Verify:
- each failure returns `PREVIEW_BLOCKED_UNSAFE` with suitable `cause_code`,
- no raw traceback escapes,
- failed runs do not overwrite/delete previous valid output,
- concurrent runs cannot clobber one another,
- cleanup cannot remove unrelated directories,
- sentinels are bound to the intended directory, not merely checked for existence.

## 5.5 Concurrency

Re-run or strengthen concurrent preview probes.

Check:
- unique output paths,
- no shared temporary filenames,
- no sentinel creation race,
- no failure-path deletion of another run's output,
- no partial output exposure,
- deterministic cleanup.

Use isolated temporary directories. Never use the actual project workspace as a destructive test target.

---

# 6. Workstream F — Deep adversarial audit: `svg_stage.py`

## 6.1 Staging boundary

Review:
- staging directory outside workspace and target folders,
- equal/nested/enclosing paths rejected,
- filesystem roots and broad unsafe roots rejected,
- lexical normalization and canonical resolution ordering,
- symlink/reparse-point inspection before resolving away evidence,
- Windows drive and UNC path behavior,
- cross-drive behavior,
- cleanup-stage workspace binding.

## 6.2 Manifest and receipt integrity

Review:
- canonical manifest fields,
- item-kind validation,
- relative path validation,
- absolute path rejection,
- path traversal rejection,
- duplicate target detection,
- overwrite authorization,
- expected baseline SHA-256 checks,
- receipt schema/version,
- receipt-to-staging-directory binding,
- receipt-to-workspace-root binding,
- staged-file containment,
- receipt tampering,
- empty/malformed/stale receipts.

A weak sentinel or unvalidated receipt must never authorize recursive deletion.

## 6.3 Candidate handling and bounded decoding

Review:
- base64 character-count ceiling before decoding,
- decoded-byte ceiling,
- UTF-8 string byte sizing,
- cumulative batch ceiling,
- raster companion handling,
- PNG/WebP magic-byte checks,
- malformed base64,
- candidate path read errors.

## 6.4 Transaction and rollback behavior

Review:
- preflight of every target before first overwrite,
- TOCTOU digest checks,
- same-directory temporary file creation,
- fsync behavior,
- atomic replace semantics,
- cross-device failure handling,
- commit ledger writes,
- rollback order,
- accurate committed count,
- rollback failure representation,
- created-directory cleanup,
- partial failure reporting,
- idempotency and recovery after interrupted operations.

Verify:
- `IO_COMMIT_ABORTED` semantics,
- `IO_ROLLBACK_FAILED` semantics,
- no unrelated target is overwritten,
- no unrelated directory is recursively deleted,
- failure after the final target but before ledger completion has defined recovery behavior.

## 6.5 Fault injection

Use controlled test doubles for rare I/O failures. Keep fault injection private to tests; do not expose production test-only switches.

Exercise:
- failure before first overwrite,
- failure during target replacement,
- failure writing ledger before commit,
- failure writing ledger after target changes,
- rollback failure,
- directory creation failure,
- cleanup failure,
- receipt corruption.

For every mock-based result, label it as mocked. Do not present it as native filesystem behavior.

---

# 7. Workstream G — CLI and JSON contract audit

Verify all supported commands and documented flags against implementation and tests.

At minimum, exercise the reported workflows:

- `check`
- `outline`
- `diff`
- `batch-check`
- `sanitize-preview`
- `cleanup`
- `stage-validate`
- `commit`
- `cleanup-stage`

Verify:
- `--help` behavior,
- missing-argument behavior,
- exit codes,
- stdout/stderr separation,
- JSON output validity,
- stable canonical error tokens,
- envelope fields,
- findings shape,
- usage errors,
- invalid path errors,
- invalid input errors,
- no raw traceback leakage,
- deterministic ordering where promised,
- documented defaults,
- compatibility between README and actual parser.

Specifically re-run:
- all 12 reported `--help` paths,
- all 7 reported `--json USAGE_ERROR` cases with exit code 64.

If command count differs from the current interface, report actual supported commands and explain the discrepancy instead of manufacturing a count.

---

# 8. Workstream H — Test suite and runtime verification

## 8.1 Run the canonical suite

Run exactly:

```bash
python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v
```

Record:
- interpreter version,
- OS/platform,
- architecture,
- Expat version,
- uid/effective uid where available,
- tests collected,
- passed,
- failed,
- skipped,
- warnings,
- elapsed time if available.

Expected previous result: 54 collected, 50 passed, 0 failed, 4 skipped.

Do not force the expected totals. Report the actual totals.

## 8.2 No bytecode artifacts

Verify no `__pycache__` or `.pyc` files are created. Use `-B` as specified. If artifacts exist from earlier runs, classify them and remove only safe generated artifacts.

## 8.3 Static import and dependency audit

Inspect imports across all production scripts and any new modules.

Confirm:
- Python standard library only,
- no network-capable imports,
- no subprocess use unless explicitly authorized by architecture,
- no shell execution,
- no dynamic code execution,
- no unexpected filesystem writes in read-only audit paths.

Search for:
- `requests`,
- `urllib` network use,
- `http`,
- `socket`,
- `subprocess`,
- `os.system`,
- `eval`,
- `exec`,
- `pickle`,
- unsafe temporary-file patterns.

A text search is not sufficient by itself; inspect actual import and call sites to distinguish safe standard-library functionality from network or execution behavior.

## 8.4 Non-root filesystem verification

Re-run the native non-root tests if supported.

Reported previous coverage included `uid=1000` / `appuser` EACCES behavior across:
1. unwritable `--out-dir`,
2. preview cleanup,
3. `--staging-dir`,
4. cleanup-stage,
5. pre-commit ledger write,
6. mid-commit unwritable target parent with byte-for-byte rollback,
7. post-commit ledger failure with rollback cleanup.

For each case, record:
- actual uid,
- directory permissions,
- operation attempted,
- observed structured result,
- whether rollback occurred,
- byte-for-byte verification,
- whether test was native or mocked.

Do not claim a permission test is native if the process ran as root. If the environment cannot switch to non-root, report that limitation.

## 8.5 Windows/macOS validation boundary

The Linux container cannot prove native Windows/macOS behavior.

Do not attempt to emulate an entire operating system and call it native verification.

Review the four platform-gated tests and verify:
- skip conditions are correct,
- tests are not silently skipped on their target platform,
- Windows reserved-name behavior is covered,
- symlink/reparse/junction handling is represented,
- drive/UNC path cases are represented,
- macOS canonicalization and temp-path behavior are represented.

Confirm the later host-validation gate in `PHASE_3_ENTRY_READINESS_CHECKLIST.md` explicitly covers the remaining native checks.

Do not make Windows/macOS execution a Phase 3A blocker if the approved gate explicitly assigns it to Gate 5 / Layer C host validation. However, document the boundary clearly and do not mark those tests as passed.

## 8.6 External renderer boundary

Do not claim visual rendering verification unless an external renderer was actually executed.

If `resvg`, `rsvg-convert`, Chromium, or another approved renderer is unavailable:
- record it as not executed,
- verify the documented smoke-test recipe is accurate,
- preserve it as a later host-validation item if required by the approved gate.

---

# 9. Workstream I — Independent regression discovery

After verifying the 22 findings, conduct a second-pass review looking for defects not already named.

Prioritize high-impact combinations:

1. path validation + symlink resolution + cleanup,
2. receipt validation + stale staging directories + workspace changes,
3. XML parser behavior + encoding declaration + DTD edge cases,
4. CSS tokenizer + CDATA + entity/escape behavior,
5. URI classification + `xml:base` + namespace aliases,
6. concurrent preview generation + cleanup,
7. ledger failure + partial commit + rollback,
8. batch mode + cumulative resource ceilings,
9. duplicate IDs + diff + namespace changes,
10. JSON mode + unexpected filesystem errors.

For every new defect:
- assign `NEW-05`, `NEW-06`, etc.,
- describe impact and exploit preconditions,
- add a minimal synthetic reproducer,
- add a regression test,
- implement the smallest robust fix,
- run focused and full regression suites,
- update tracker and closure report.

Do not create speculative findings merely to inflate the review. A finding requires a reproducible defect, a clear requirement violation, or a concrete security weakness.

If no new findings are discovered, state what was reviewed and why no additional finding was confirmed.

---

# 10. Workstream J — Documentation and evidence consistency

Audit these three files together:

- `PHASE_3A_REMEDIATION_TRACKER.md`
- `PHASE_3A_FINAL_CLOSURE_REPORT.md`
- `iconography/scripts/README.md`

Ensure:
- all finding IDs are identical across documents,
- no finding is simultaneously marked open and closed,
- implementation paths are correct,
- line references are current,
- CLI flags and command examples match actual parser behavior,
- JSON examples match actual output,
- test totals match the latest run,
- platform skips are correctly disclosed,
- non-root claims match the actual test method,
- security claims are not broader than evidence,
- limitations are visible,
- no outdated synchronization warning is included as a technical blocker,
- no claim implies Owner approval,
- no Phase 3B work is represented as started.

Use exact terminology:
- `READY_FOR_OWNER_ACCEPTANCE` means ready for the Owner to decide.
- `OWNER_ACCEPTED` means the Owner explicitly approved.
- They are not interchangeable.

Update the closure report with a final verification run section containing:
- date/time from environment if available,
- environment details,
- exact commands,
- actual test totals,
- actual probe totals,
- new findings,
- unresolved limitations,
- evidence file paths.

Do not invent timestamps or environment details.

---

# 11. Workstream K — Acceptance gate assessment

Assess Phase 3A against the approved Phase 3 entry criteria and architecture.

Prepare a gate matrix with:

| Gate | Requirement | Evidence | Result | Limitation |
|---|---|---|---|---|

At minimum assess:
- implementation completeness,
- security controls,
- XML/CSS/URI handling,
- path and filesystem safety,
- transactional staging and rollback,
- CLI contract parity,
- test coverage,
- dependency neutrality,
- frozen specification integrity,
- original-document integrity,
- evidence/documentation consistency,
- non-root behavior,
- Windows/macOS deferred checks,
- external renderer deferred checks.

Use only:
- `PASS`
- `FAIL`
- `CONDITIONAL`
- `NOT_TESTED`
- `NOT_APPLICABLE`

Do not use `PASS` for a mocked test where native execution is required. A mocked test can support a conditional result if the gate permits it.

### Phase 3A exit criteria

Phase 3A may be presented as `READY_FOR_OWNER_ACCEPTANCE` only if:

1. No confirmed critical/high security finding remains open.
2. All 22 reported findings are verified or their status is corrected with evidence.
3. All required regression tests pass.
4. The canonical test suite has zero failures.
5. Skips are expected, platform-gated, and documented.
6. The frozen specification hash matches.
7. The 33 original approved documents remain intact.
8. Production code remains standard-library-only and local-first.
9. CLI and JSON contracts match documentation.
10. Transactional staging and rollback invariants are supported by evidence.
11. No unexplained implementation/documentation discrepancy remains.
12. Platform limitations are assigned to an approved later gate rather than silently ignored.
13. The evidence package is reproducible and internally consistent.

If any criterion is unmet, report `NOT_READY_FOR_OWNER_ACCEPTANCE` with exact blockers.

---

# 12. Required deliverables

Create or update only the following Phase 3A evidence files, plus implementation/test files if a confirmed defect requires changes:

1. `docs/architecture/validation/PHASE_3A_FINAL_CLOSURE_REPORT.md`
   - authoritative final technical closure evidence,
   - all 22 finding results,
   - new findings if any,
   - exact commands and outputs,
   - gate matrix,
   - limitations,
   - final verdict.

2. `docs/architecture/validation/PHASE_3A_REMEDIATION_TRACKER.md`
   - synchronized finding statuses,
   - evidence references,
   - current implementation/test references,
   - no stale or contradictory entries.

3. `iconography/scripts/README.md`
   - accurate user-facing CLI documentation,
   - exact flags, commands, error behavior, and safety boundaries.

4. If needed, a focused supplementary report:
   `docs/architecture/validation/PHASE_3A_FINAL_EVIDENCE_INDEX.md`
   - only create if it materially improves traceability,
   - avoid duplicating the closure report.

Do not create unnecessary documents.

---

# 13. Required final response format

At completion, return a concise but substantive report using this structure:

## Phase 3A verification result

- Verdict: `READY_FOR_OWNER_ACCEPTANCE` or `NOT_READY_FOR_OWNER_ACCEPTANCE`
- Owner approval: `NOT GRANTED BY AGENT`
- Phase 3B: `NOT STARTED`

## Verification summary

- 22 finding status.
- Newly discovered findings.
- Test totals: collected / passed / failed / skipped.
- Live CLI probes.
- Non-root verification.
- Dependency/import audit.
- Frozen spec hash.
- Original document integrity.

## Changes made

List exact files changed and why. Separate implementation changes from documentation changes.

## Remaining limitations

Explicitly distinguish:
- native Windows,
- native macOS,
- external renderer,
- any other environment constraints.

Do not repeat synchronization status or ask for a push. The user's established workflow handles GitHub synchronization.

## Owner decision required

State whether the Owner can now formally accept Phase 3A. Do not make the decision on the Owner's behalf.

If `READY_FOR_OWNER_ACCEPTANCE`, end with the exact decision request:

**“Do you formally accept Phase 3A and authorize the start of Phase 3B?”**

Do not begin Phase 3B until the Owner answers explicitly in the conversation.

---

# 14. Execution discipline

- Work in small, reviewable changes.
- Run focused tests after each defect fix.
- Run the full suite after all changes.
- Re-run affected live probes.
- Update evidence only after observing results.
- Avoid broad refactors unless a demonstrated defect requires one.
- Preserve backwards-compatible CLI contracts unless the normative specification requires otherwise.
- Do not add features outside Phase 3A.
- Do not turn a platform limitation into a false pass.
- Do not let report wording override actual execution evidence.
- Do not stop after finding the first issue; complete the bounded audit.
- Do not proceed into Phase 3B even if all checks pass.

**Start now with Workstream A and continue through all safe workstreams. The goal is a technically defensible Phase 3A owner-acceptance package, not a premature phase transition.**
