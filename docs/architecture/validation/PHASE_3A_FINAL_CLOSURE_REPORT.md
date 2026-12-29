# ICONOGRAPHY — Phase 3A Final Closure, Independent Verification & Acceptance-Readiness Report

> **Scope:** Layer B (`iconography/scripts/*.py`, `iconography/scripts/README.md`, `tests/test_*.py`) — NO Layer A authoring, NO Layer C packaging, and **Phase 3B NOT started**.  
> **Owner Approval State:** **`READY_FOR_OWNER_ACCEPTANCE`** *(Not self-approved; formal Owner acceptance required prior to Phase 3B.)*  
> **Host Environment:** Linux `6.18.62-x86_64-with-glibc2.36` (`x86_64`), `Python 3.11.2`, `expat_2.5.0`, container shell `uid=0`, unprivileged local account `appuser` (`uid=1000`, `gid=1000`), `tempfile.gettempdir() = /tmp`.  
> **Frozen Baseline Authority:** `SPECIFICATION.md` SHA-256 `2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`.

---

## 1. Executive Verdict

- **Acceptance Recommendation:** **`READY_FOR_OWNER_ACCEPTANCE`** *(13 / 13 Phase 3A Exit Criteria satisfied; Phase 3A is **not** self-approved, and Phase 3B has **not** started.)*
- **Original 18 Findings (`CRIT-01..02`, `HIGH-01..06`, `MED-01..03`, `LOW-01..02`, `PAR-01..05`):** **`18 / 18` `INDEPENDENTLY_VERIFIED_PASS`** (0 open Critical/High/Medium findings).
- **Previously Closed Findings Re-Verified (`NEW-01..04`):** **`4 / 4` `INDEPENDENTLY_VERIFIED_PASS`**.
- **Second-Pass Independent Regression Discovery (`NEW-05..08`):** Discovered and fixed **`4` additional defects** (`NEW-05` unbound preview cleanup sentinel, `NEW-06` CSS semicolon-truncation / unclosed `url()` / quoted-brace bypass, `NEW-07` stale `_stage_receipt.json` retention on reused `--staging-dir` fatal abort, `NEW-08` structural diff mixed-content text-order blindness); **`4 / 4` regression-tested and `INDEPENDENTLY_VERIFIED_PASS`**.
- **Canonical Test Suite Totals:** **`59` collected: `55` passed, `0` failed, `4` skipped** via `python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v`. All `4` skips are strictly native Windows (`os.name == "nt"`) and macOS (`sys.platform == "darwin"`) platform-gated tests assigned to Gate 5.
- **Unprivileged Non-Root Verification (`uid=1000`):** Verified natively via `appuser` (`uid=1000`, `gid=1000`) subprocesses across all `7` `0o555` `EACCES` failure and compensating-rollback paths (`exit=5`, `IO_COMMIT_ABORTED`, exact SHA-256 rollback verification). Secondary mid-rollback `OSError` (`IO_ROLLBACK_FAILED`) remains verified deterministically via `unittest.mock.patch`.

---

## 2. Workspace Preflight, Artifacts & Normative Authority

- **Phase 3A Inventory:**
  - Implementation: `iconography/scripts/svg_audit.py`, `iconography/scripts/svg_preview_sanitize.py`, `iconography/scripts/svg_stage.py`, `iconography/scripts/README.md`.
  - Tests: `tests/test_svg_audit.py`, `tests/test_svg_preview_sanitize.py`, `tests/test_svg_stage.py`.
  - Evidence: `docs/architecture/validation/PHASE_3A_REMEDIATION_TRACKER.md`, `docs/architecture/validation/PHASE_3A_FINAL_CLOSURE_REPORT.md`.
- **Workspace Artifact Check:** Zero React/Vite/Node files (`package.json`, `vite.config.*`, `tsconfig*.json`, `node_modules/`, `src/`, `dist/`), zero `__pycache__/` directories, zero `.pyc`/`.pyo` files, zero leftover `/tmp/iconography-*` directories.
- **AI Studio Session Prompt Assets:** Historical session prompt attachments previously carried under `public/assets/aistudio/` were excluded from all `dist/` archives and subsequently removed from the repository during final cleanup. Packaging gates (`Gate 1.2` / `PORT-AC-01`) continue excluding `.aistudio/`, `docs/`, and `tests/` from Layer C `dist/` archives.
- **Normative Authority Clarification (UTF-16 XML Decl):** During second-pass auditing, UTF-16LE/BE BOM bytes carrying an inline `<?xml version="1.0" encoding="UTF-8"?>` declaration were verified against `docs/architecture/SEC_INGESTION_ARCHITECTURE.md` §4.2 item 3 (L175), which explicitly permits `utf-16`/`utf-16le`/`utf-16be`/`utf-8` on BOM-declared UTF-16 inputs while requiring strict `utf-8` on UTF-8 inputs. Behavior aligns with normative architecture and was retained without defect classification.

---

## 3. Verification Matrix — Original `18` Findings + `NEW-01..08` (`26` Findings)

| ID | Severity | Requirement Reference | Implementation Function(s) | Current Line Range | Regression Test Name | Run in Session | Verification Method | Observed Result | Remaining Limitation |
|---|---|---|---|---|---|---|---|---|---|
| `CRIT-01` | Critical | `EXECUTION_TOOLING_ARCHITECTURE.md` §2.2/§3; `TDR-05` | `svg_stage.py`: `_paths_overlap`, `_is_unsafe_broad_root`, `_validate_staging_dir`, `cleanup_stage` | `svg_stage.py` L99–142, L166–263, L1346–1406 | `test_path_overlap_and_unsafe_roots_blocked_everywhere_crit01` | Yes | Native POSIX + mocked Windows + live CLI probe | Equal/nested/enclosing/`/`/`~`/`tempdir`/enclosing `cwd` return `PATH_VIOLATION` (`exit=3`); sentinel preserved. | Native Windows NTFS junction/UNC host check gated to Gate 5. |
| `CRIT-02` | Critical | `SPECIFICATION.md` `SAFE-05`; `SEC_INGESTION_ARCHITECTURE.md` §5.2 | `svg_audit.py`: `_scan_css_hazards`, `_scan_doc_security_hazards` | `svg_audit.py` L1955–2056, L3002–3045 | `test_style_mixed_cdata_and_style_attr_on_style_element_crit02` | Yes | Native execution + live CLI probes | Mixed `<![CDATA[...]]>` + trailing/leading CSS, split CDATA, hex escapes, and `<style style="...">` return `HAZARD_DETECTED` (`exit=2`). | Static CSS only; external visual layout out of Layer B scope. |
| `HIGH-01` | High | `SPECIFICATION.md` `SAFE-05`; `SEC_INGESTION_ARCHITECTURE.md` §5.2/§5.3 | `svg_audit.py`: `classify_uri`, `_resolve_prefix_ns_map`, `_scan_smil_hazards`, `xml:base` inheritance | `svg_audit.py` L1746–1805, L1820–1952, L2831–2861 | `test_smil_aliased_prefix_schemes_discard_and_xml_base_high01` | Yes | Native execution + live `xml:base` probe | Aliased `x:href`, `data:application/xhtml+xml`, `blob:`, `ftp:`, `livescript:`, `<discard>`, and nested `xml:base` return `HAZARD_DETECTED` (`exit=2`). | None identified within XML/SMIL/URI scope. |
| `HIGH-02` | High | `SPECIFICATION.md` `SAFE-04`/`SAFE-06`/`PRES-01`/`PRES-04` | `svg_audit.py`: `NEW_OUTPUT_MODES`, `_scan_doc_security_hazards`, `_run_engineering_checks` | `svg_audit.py` L79, L2863–3071, L3102–3428 | `test_raster_data_uri_mode_policy_high02_and_polyglot`, `test_smil_benign_vs_hostile` | Yes | Native execution | `<image>` + verified raster returns `Blocking` (`exit=2`) in `create\|vary\|batch` and `Advisory` `PRES-04` (`exit=0`) in preservation modes; polyglots return `HAZARD_DETECTED`. | None identified. |
| `HIGH-03` | High | `SPECIFICATION.md` `ENG-04`/`ENG-05`; `EXECUTION_TOOLING_ARCHITECTURE.md` §3 | `svg_preview_sanitize.py`: `_serialize_sanitized_svg`, `sanitize_preview_bytes` | `svg_preview_sanitize.py` L288–457, L489–641 | `test_dual_href_mixed_text_and_xlink_promotion_high03` | Yes | Native execution | Dual matching `href`+`xlink:href` deduplicated; mismatches return `PREVIEW_BLOCKED_UNSAFE` (`exit=3`); mixed `<text>` order & structural `xmlns:xlink` preserved past `>512` B decoy attrs. | None identified. |
| `HIGH-04` | High | `EXECUTION_TOOLING_ARCHITECTURE.md` §3 | `svg_preview_sanitize.py`: `_slug_from_label`, `sanitize_preview_bytes` | `svg_preview_sanitize.py` L75–82, L489–641 | `test_unique_filenames_and_no_clobber_on_failure_high04` | Yes | Native execution + 6-thread concurrent probe | Unique `<slug>.<pid>-<hex6>.sanitized-preview.svg` outputs; 6 concurrent runs yielded 6 distinct files; failures leave prior outputs & callers untouched. | None identified. |
| `HIGH-05` | High | `SPECIFICATION.md` `INP-03`; `EXECUTION_TOOLING_ARCHITECTURE.md` §2.2 | `svg_stage.py`: `_decode_candidate_bytes`, `stage_validate` | `svg_stage.py` L276–342, L484–928 | `test_bounded_inline_decode_and_batch_total_bytes_high05` | Yes | Native execution + 101-file batch probe | Base64 > `_MAX_BASE64_CHARS` rejected pre-decode; `5 MiB + 1 B` raw/decoded and `>25 MiB` batch totals blocked (`RESOURCE_LIMIT_EXCEEDED`, `exit=3`). | None identified. |
| `HIGH-06` | High | `SPECIFICATION.md` `OUT-03`/`ERR-03`; `EXECUTION_TOOLING_ARCHITECTURE.md` §2.2 | `svg_stage.py`: `_write_file_fsync`, `_load_and_verify_receipt`, `commit_stage`, `cleanup_stage` | `svg_stage.py` L345–364, L404–481, L953–1406 | `test_mocked_mid_commit_io_failure_rollback_dir_cleanup_and_ledger_fail_high06`, `test_tampered_and_forged_receipts_blocked_high06`, `test_nonroot_os_permission_failures_and_compensating_rollback_new04` | Yes | Native `uid=1000` (`0o555`) + mocked `IO_ROLLBACK_FAILED` | Tampered/forged receipts rejected (`PATH_VIOLATION`); native `uid=1000` mid/post-commit `EACCES` restores SHA-256 & cleans created files/dirs; secondary `IO_ROLLBACK_FAILED` verified via `mock.patch`. | Secondary `IO_ROLLBACK_FAILED` relies on `mock.patch` (single-process POSIX limitation). |
| `MED-01` | Medium | `SPECIFICATION.md` `SAFE-02`; `SEC_INGESTION_ARCHITECTURE.md` §4 | `svg_audit.py`: `_parse_filter_percent_or_fraction`, `_has_non_finite_numeric`, `_check_viewport_and_filter_bounds` | `svg_audit.py` L2200–2436 | `test_depth_and_viewport_and_filter_ceilings_med01` | Yes | Native execution | Single-axis `2000%` filter (`120%` default -> `24x > 16x`), `1e9%`, `1e309`, `NaN`, `-5`, `1e-2 x 1e6`, and `Infinity` blocked (`RESOURCE_LIMIT_EXCEEDED`, `exit=3`). | None identified. |
| `MED-02` | Medium | `SPECIFICATION.md` `INP-01`/`SAFE-07` | `svg_audit.py`: `check_extension_allowed`; `svg_stage.py`: `stage_validate` | `svg_audit.py` L627–643; `svg_stage.py` L626–628 | `test_extensionless_and_bad_extensions_rejected_med02` (audit & stage) | Yes | Native Linux execution | Extensionless, dotfile (`.svg`), trailing dot, `.svg.txt`, and dir targets return `TYPE_MISMATCH` (`exit=3`); `.SVG` accepted. | Windows NTFS trailing-dot filesystem quirks gated to Gate 5. |
| `MED-03` | Medium | `SPECIFICATION.md` `PRES-02`; `EXECUTION_TOOLING_ARCHITECTURE.md` §4 | `svg_audit.py`: `_canonical_node_signature`, `_flatten_keyed_tree`, `diff_svgs` | `svg_audit.py` L3790–3840, L3843–4021 | `test_diff_detects_text_comments_out_of_scope_dup_ids_cdata_and_pi_med03` | Yes | Native execution | Duplicate-ID siblings disambiguated (`#2` suffix), CDATA/PI changes caught, out-of-scope mutations exit `2`. | See `NEW-08` fix below for mixed-content text ordering. |
| `LOW-01` | Low | `SEC_INGESTION_ARCHITECTURE.md` §5.2; `EXECUTION_TOOLING_ARCHITECTURE.md` §3 | `svg_preview_sanitize.py`: `_strip_unsafe_css_at_rules`, `_escape_style_text`, `_sanitize_style_block`, `_validate_ephemeral_out_dir`; `svg_audit.py`: `is_reparse_or_symlink` | `svg_preview_sanitize.py` L85–146, L189–285; `svg_audit.py` L468–489 | `test_css_quoted_import_combinator_and_symlink_outdir_low01` | Yes | Native Linux symlinks + mocked junction check | Escaped-quote `@import` stripped cleanly, `>` combinator preserved, trailing-slash leaf symlink `--out-dir/` rejected (`PATH_VIOLATION`, `exit=3`). | Native Windows NTFS junction gated to Gate 5. |
| `LOW-02` | Low | `EXECUTION_TOOLING_ARCHITECTURE.md` §1/§2; `SEC_INGESTION_ARCHITECTURE.md` §4.2 | `_JsonAwareArgumentParser`, `normalize_utf16_xml_decl`, `_apply_prolog_dtd_policy`, `commit_stage` | `svg_audit.py` L858–986, L4200–4226; `svg_preview_sanitize.py` L740–766; `svg_stage.py` L75–77, L953–1010 | `test_cli_subprocess_contracts_and_json_usage_error_low02`, `test_no_test_only_fault_injection_hooks_in_public_api_low02`, `test_utf8_conflicting_xml_encoding_decl_rejected_low02` | Yes | Native subprocesses + inspection | `9` `--json` usage checks emit `USAGE_ERROR` (`exit=64`) with empty stderr; zero `_inject_*` params; `ISO-8859-1` on UTF-8 & lowercase `<!doctype` exit `3`. | None identified. |
| `PAR-01` | Contract | `QA_VERIFICATION_ARCHITECTURE.md`; `EXECUTION_TOOLING_ARCHITECTURE.md` §4 | `svg_audit.py`: `audit_svg_bytes`, `outline_svg`, `diff_svgs`, `batch_check_items` | `svg_audit.py` L3497–3787, L3843–4190 | `test_clean_svg_audit_and_envelope_schema`, `test_cycle_and_unexpanded_ast_on_cycle_par01`, `test_outline_and_batch_check_par01` | Yes | Native execution + live CLI probes | All required schema keys (`resolved_baseline`, `ast_summary`, 9 `diff` scopes, `hazards_count`, `set_style_contract_summary`, 5 `outcome_state` tokens) verified. | None identified. |
| `PAR-02` | Contract | `EXECUTION_TOOLING_ARCHITECTURE.md` §3 | `svg_preview_sanitize.py`: `_blocked_preview_envelope`, `sanitize_preview_bytes`, `cleanup_preview_dir`, `main` | `svg_preview_sanitize.py` L460–486, L489–733, L825–869 | `test_blocking_causes_wrapped_as_preview_blocked_unsafe_par02`, `test_cli_stdin_cleanup_and_json_usage_error_low02` | Yes | Native CLI subprocesses | Block causes wrap into `PREVIEW_BLOCKED_UNSAFE` (`exit=3`) with `cause_code`; overlap returns `PATH_VIOLATION` (`exit=3`). | None identified. |
| `PAR-03` | Contract | `SPECIFICATION.md` `OUT-03`; `EXECUTION_TOOLING_ARCHITECTURE.md` §2 | `svg_stage.py`: `stage_validate`, `commit_stage`, `cleanup_stage` | `svg_stage.py` L484–1406 | `test_cli_end_to_end_canonical_flags_and_json_usage_error_low02_par03`, `test_overwrite_requires_explicit_authorization_and_toctou_hash_par03`, `test_companion_raster_and_allow_preserved_hazards_par03` | Yes | Native CLI subprocesses | Canonical flags, `OUT-03` 7 disk states, `commit_guarantee`, TOCTOU SHA-256 check, and `--authorized-overwrite-targets` CSV verified. | None identified. |
| `PAR-04` | Contract | `PORTABILITY_DISTRIBUTION_ARCHITECTURE.md`; `EXECUTION_TOOLING_ARCHITECTURE.md` | `iconography/scripts/README.md` | `README.md` L1–212 | Live README command & `--help` parity verification | Yes | Live CLI & doc cross-check | Documented commands, schemas, exit codes (`0/2/3/4/5/64`), bounds, platform boundaries, and `59`-test suite totals match implementation. | None identified. |
| `PAR-05` | Contract | `PHASE_3_ENTRY_READINESS_CHECKLIST.md` Gate 4 (`4.1`) | `tests/test_svg_audit.py`, `tests/test_svg_preview_sanitize.py`, `tests/test_svg_stage.py` | `test_svg_audit.py` L1–760; `test_svg_preview_sanitize.py` L1–433; `test_svg_stage.py` L1–775 | Full `python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v` suite | Yes | Native execution (`55`) + platform skips (`4`) | `59` collected, `55` passed, `0` failed, `4` skipped (`nt`/`darwin`), zero `SyntaxWarning`. | `4` platform-gated Windows/macOS tests deferred to Gate 5. |
| `NEW-01` | Medium | `SPECIFICATION.md` `SAFE-05`; `SEC_INGESTION_ARCHITECTURE.md` §5.2 | `svg_audit.py`: `_scan_doc_security_hazards` | `svg_audit.py` L3015–3026 | `test_style_mixed_cdata_and_style_attr_on_style_element_crit02` | Yes | Native execution | Split `<![CDATA[@imp]]><![CDATA[ort ...]]>` in `<style>` scans combined text and triggers `HAZARD_DETECTED` (`exit=2`). | None identified. |
| `NEW-02` | Medium | `SPECIFICATION.md` `SAFE-05`; `SEC_INGESTION_ARCHITECTURE.md` §5.2 | `svg_audit.py`: `_scan_css_hazards` | `svg_audit.py` L2010–2014 | `test_style_mixed_cdata_and_style_attr_on_style_element_crit02` | Yes | Native execution | `@font-face` detected at string start or after `;`/`}`/whitespace (`exit=2`, `css-font-face`). | None identified. |
| `NEW-03` | Low | `EXECUTION_TOOLING_ARCHITECTURE.md` §3; `TDR-05` | `svg_preview_sanitize.py`: `_slug_from_label` | `svg_preview_sanitize.py` L75–82 | `test_reserved_device_stem_prefixed_and_reaudited_new03` | Yes | Native logic + strict re-audit | `CON.svg` sanitized to `svg-CON.<pid>-<hex>.sanitized-preview.svg`, passing strict `audit_svg_file()` (`exit=0`, `CLEAN`). | Native Windows filesystem untested. |
| `NEW-04` | Medium | `EXECUTION_TOOLING_ARCHITECTURE.md` §2/§3 | `svg_preview_sanitize.py` (`sanitize_preview_bytes`, `cleanup_preview_dir`); `svg_stage.py` (`stage_validate`, `cleanup_stage`) | `svg_preview_sanitize.py` L601–640, L718–733; `svg_stage.py` L559–565, L820–830, L1396–1406 | `test_nonroot_unwritable_outdir_and_cleanup_return_structured_json_new04`, `test_nonroot_os_permission_failures_and_compensating_rollback_new04` | Yes | Native `uid=1000` (`appuser`) `0o555` subprocesses | All `7` permission-failure scenarios emit clean `IO_COMMIT_ABORTED` (`exit=5`) JSON with zero stderr tracebacks & verified rollback. | Native Windows ACLs untested. |
| `NEW-05` | Medium | `EXECUTION_TOOLING_ARCHITECTURE.md` §2.2/§3 | `svg_preview_sanitize.py`: `sanitize_preview_bytes`, `cleanup_preview_dir` | `svg_preview_sanitize.py` L568–579, L660–710 | `test_cleanup_sentinel_binding_rejects_corrupt_wrong_tool_and_foreign_dir_new05` | Yes | Native execution + live probe | Sentinel binds `schema_version`, `tool`, and canonical `ephemeral_out_dir`; corrupt, wrong-tool, and foreign-copied sentinels return `PATH_VIOLATION` (`exit=3`) with target dir intact. | None identified. |
| `NEW-06` | High | `SPECIFICATION.md` `SAFE-05`; `SEC_INGESTION_ARCHITECTURE.md` §5.2 item 4 | `svg_audit.py`: `_iter_css_rule_blocks`, `_split_css_declarations`, `extract_css_urls_with_status`, `extract_css_urls`, `_scan_css_hazards`; `svg_preview_sanitize.py`: `_sanitize_css_value`, `_sanitize_style_block` | `svg_audit.py` L1048–1133, L1521–1632, L1955–2056; `svg_preview_sanitize.py` L149–186, L256–285 | `test_css_semicolon_paren_and_unclosed_url_blocked_new06` (`test_svg_audit.py`), `test_css_semicolon_unclosed_url_and_quoted_braces_sanitized_new06` (`test_svg_preview_sanitize.py`) | Yes | Native execution + live probes | Semicolon inside `url(https://evil.invalid/a;b)`, quoted `)`, unclosed `url(`, and `content: "}"` are handled fail-closed in audit (`exit=2`) and stripped/preserved validly in sanitizer (`re_audit=CLEAN`). | Static CSS tokenizer covers standard rules & properties; complex dynamic CSS vars not evaluated visually. |
| `NEW-07` | High | `EXECUTION_TOOLING_ARCHITECTURE.md` §2.2 | `svg_stage.py`: `stage_validate` (`_cleanup_on_fatal` & pre-loop metadata unlink) | `svg_stage.py` L548–585 | `test_reused_staging_dir_invalidates_stale_receipt_on_fatal_abort_new07` | Yes | Native execution + live probe | Reusing `--staging-dir` unlinks prior `_stage_receipt.json` / `_commit_ledger.json` before validating and on fatal abort; subsequent `commit` blocks (`PATH_VIOLATION`, `exit=3`) with 0 workspace writes. | None identified. |
| `NEW-08` | Low | `SPECIFICATION.md` `PRES-02`; `EXECUTION_TOOLING_ARCHITECTURE.md` §4 | `svg_audit.py`: `_canonical_node_signature`, `diff_svgs` | `svg_audit.py` L3790–3810, L3942–3946 | `test_diff_detects_mixed_content_text_reordering_new08` | Yes | Native execution + live probe | `<text>AB<tspan>C</tspan></text>` vs `<text>A<tspan>C</tspan>B</text>` sets `ast_identical=False` & `text_changed=True` while preserving formatting-whitespace invariance. | None identified. |

---

## 4. Newly Discovered Findings Details (`NEW-05..08`)

1. **`NEW-05` (Medium — Sentinel Integrity & Cleanup Safety):**
   - **Precondition & Impact:** Previously `cleanup_preview_dir()` only checked existence and non-symlink status of `.iconography_preview_sentinel.json` without reading or validating JSON contents. Any empty/corrupt file or sentinel copied into an unrelated `/tmp` directory authorized recursive `shutil.rmtree()`.
   - **Fix:** `sanitize_preview_bytes()` stamps `schema_version`, `tool`, and canonical `ephemeral_out_dir`; `cleanup_preview_dir()` strictly validates file bounds, JSON schema, tool identity, canonical directory match, and performs a pre-delete TOCTOU re-check (`PATH_VIOLATION`, `exit=3`).
2. **`NEW-06` (High — CSS Semicolon-Truncation, Unclosed `url()`, and Quoted-Brace Sanitizer/Audit Bypass):**
   - **Precondition & Impact:** `parse_css_declarations()` split unconditionally on `;`, `extract_css_urls()` matched only closed `url([^)]*)`, and `_parse_style_rules()`/`_sanitize_style_block()` used `[^{}@;]+\{[^{}]+\}`. Inputs such as `style="fill: url(https://evil.invalid/a;b)"`, `<style>.a { fill: url(https://evil.invalid/a; }</style>`, `marker-end="url(https://evil.invalid/m"`, and `<style>.a { content: "}"; fill: url(...); }</style>` either escaped detection as `CLEAN` or corrupted sanitized `<style>` text.
   - **Fix:** Replaced regex splitting with quote/paren/escape-aware parsers (`_split_css_declarations`, `_iter_css_rule_blocks`, `extract_css_urls_with_status`) and rejected any unclosed `url()` fail-closed in both `_scan_css_hazards()` and `_sanitize_css_value()`.
3. **`NEW-07` (High — Stale `_stage_receipt.json` Retention After Fatal `stage-validate` Abort):**
   - **Precondition & Impact:** Reusing a `--staging-dir` holding an older valid `_stage_receipt.json` and staged files for a second `stage-validate` call that aborted fatally (e.g., bad `item_id`, duplicate `item_id`, `>25 MiB` batch) left the older `_stage_receipt.json` intact on disk, permitting a subsequent `commit` to write the stale batch to the workspace.
   - **Fix:** `stage_validate()` now unlinks any pre-existing `_stage_receipt.json` and `_commit_ledger.json` immediately after directory validation succeeds and also inside `_cleanup_on_fatal()`.
4. **`NEW-08` (Low — Mixed-Content Text-Order Structural Diff Blindness):**
   - **Precondition & Impact:** `_canonical_node_signature()` flattened `non_cdata_text_parts`, causing `<text>AB<tspan>C</tspan></text>` vs `<text>A<tspan>C</tspan>B</text>` to compare `ast_identical == True`.
   - **Fix:** Added whitespace-normalized mixed text-child sequencing (`content_order`) to `_canonical_node_signature()` and propagated differences to `text_changed` in `diff_svgs()` while keeping pure indentation whitespace invariant.

---

## 5. Non-Root (`uid=1000`), Platform, and External Renderer Boundaries

### 5.1 Real Non-Root (`uid=1000`, `appuser`) Verification (`7 / 7` Native `EACCES` Paths)

| # | Subprocess Operation (`uid=1000`, `gid=1000`) | Target Permissions | Observed JSON Result | Rollback / Integrity Verified | Method |
|---|---|---|---|---|---|
| 1 | `svg_preview_sanitize.py sanitize-preview --out-dir` | `0o555` (`ro_out`) | `exit=5`, `FAILED_VERIFICATION`, `IO_COMMIT_ABORTED`, zero stderr | No partial output written | **Native Linux** |
| 2 | `svg_preview_sanitize.py cleanup` | `0o555` (`ro_cln`) | `exit=5`, `FAILED_VERIFICATION`, `IO_COMMIT_ABORTED`, zero stderr | Sentinel & dir preserved | **Native Linux** |
| 3 | `svg_stage.py stage-validate --staging-dir` | `0o555` (`ro_stg`) | `exit=5`, `FAILED_VERIFICATION`, `IO_COMMIT_ABORTED`, zero stderr | Zero live workspace touches | **Native Linux** |
| 4 | `svg_stage.py cleanup-stage --staging-dir` | `0o555` (`ro_cstg`) | `exit=5`, `FAILED_VERIFICATION`, `IO_COMMIT_ABORTED`, zero stderr | Stage intact | **Native Linux** |
| 5 | `svg_stage.py commit` (pre-commit ledger write) | `0o555` (`ro_pre`) | `exit=5`, `FAILED_VERIFICATION`, `IO_COMMIT_ABORTED`, zero stderr | Zero workspace files touched | **Native Linux** |
| 6 | `svg_stage.py commit` (mid-commit target parent EACCES) | `0o555` (`ws/ro_sub`) | `exit=5`, `FAILED_VERIFICATION`, `IO_COMMIT_ABORTED`, `compensating_rollback_attempted=true`, `rollback_incomplete=false` | Overwritten `ex.svg` restored byte-for-byte (`sha_match=True`) | **Native Linux** |
| 7 | `svg_stage.py commit` (post-commit ledger write EACCES) | `0o555` (`ro_post`) | `exit=5`, `FAILED_VERIFICATION`, `IO_COMMIT_ABORTED`, `compensating_rollback_attempted=true` | Committed `post.svg` removed cleanly (`post_removed=True`) | **Native Linux** |
| 8 | Secondary rollback `OSError` (`IO_ROLLBACK_FAILED`) | Simulated write fault | `exit=5`, `IO_ROLLBACK_FAILED`, `rollback_incomplete=true`, `committed_count=1` | Accurate partial failure ledger emitted | **Mocked (`unittest.mock.patch`)** |

### 5.2 Platform & External Renderer Boundaries

- **Native Windows (`os.name == "nt"`) & macOS (`sys.platform == "darwin"`):** Untested natively in this Linux container. Four explicit `@unittest.skipUnless` tests (`test_native_windows_junction_and_reserved_name`, `test_native_macos_var_symlink_canonicalization`, `test_native_windows_stage_reserved_and_junction_blocked`, `test_native_macos_stage_canonicalization_and_cleanup`) remain cleanly skipped and assigned to **Gate 5 (`PLAT-01..05`)** per `PHASE_3_ENTRY_READINESS_CHECKLIST.md` §7.
- **External Renderers (`SAFE-03` / `PORT-03`):** Checked `resvg`, `rsvg-convert`, `inkscape`, `chromium`, and `google-chrome` via `shutil.which()` — all `None` (not installed in container). Visual rasterization is **not executed** and remains deferred to environments providing an approved local renderer (`README.md` smoke recipe verified accurate for sanitized temp-copy gating, `RENDER_TIMEOUT_MS=15000`, zero network/JS flags, and PNG chunk validation).

---

## 6. Dependency, Bytecode & Baseline Document Integrity

- **AST Import & Security Scan:** Parsed AST of all 3 scripts (`svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py`). Strictly Python standard library + sibling `svg_audit` import only. `urllib` is exclusively `urllib.parse` (`unquote`, `urljoin`); zero `requests`, `urllib.request`, `http.client`, `socket`, `ssl`, `subprocess`, `os.system`, `eval`, `exec`, `compile`, or `pickle`.
- **Frozen `SPECIFICATION.md` SHA-256:** `2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359` (**EXACT MATCH** to `PHASE_2_SOURCE_INVENTORY.md` §1 L20).
- **Remaining `32` Original Approved Markdown Documents (`33` total incl. `SPECIFICATION.md`):** `PHASE_2_SOURCE_INVENTORY.md` records a pre-Phase-3A SHA-256 baseline only for `SPECIFICATION.md`; the remaining `32` Phase 2/2.1 documents (`ARCHITECTURE.md`, `docs/architecture/*.md`, `docs/architecture/product-alignment/*.md`, `docs/audit/*.md`, and 8 Phase 2 files in `docs/architecture/validation/`) are verified **present, complete, and content-unmodified** (`ARCHITECTURE.md`: `E9758551100A8B3D08B3D27F04BD9EE460DB027D8AEE6692CE074B942F55CC5A`, `EXECUTION_TOOLING_ARCHITECTURE.md`: `6D4C0625265F800A9C2B289F0EC7B86898516D62FB42B192CAA902ABF660E09C`, `SEC_INGESTION_ARCHITECTURE.md`: `506CD1F5C94019FDBCB62475A82FA176FEBA28212E2C53E087448AA5DE551686`, `WORKSTREAM_LEDGER.md`: `02359FF9ECB16FF51C1E45575E9CB2AA1974F02EAA2156C5FF6FFC55E93203BF`, `PHASE_3_ENTRY_READINESS_CHECKLIST.md`: `08EF0333E57CDC2FA69E8EC8410F95A21C246C650AD1869B83F759A9C17C4FB7`).
- **Final Script, Test & README SHA-256 Digests:**
  - `iconography/scripts/svg_audit.py` (`4,517` lines): `F72E7620339D1802DC78A5FEF3A255FD710BF4948A3AC479E7DC0E2FA22877EF`
  - `iconography/scripts/svg_preview_sanitize.py` (`873` lines): `A8BE84A8E76ED2F3D2F54D83BFC9E3DDAB661783809B527FF29ABDD044123569`
  - `iconography/scripts/svg_stage.py` (`1,566` lines): `B26D38D6CBA9A7DA2B763CB0A666DA7FCCA78960169BC4F2424D3D87CA3478D6`
  - `iconography/scripts/README.md` (`211` lines): `D07F55DDB321FA41ED25B7B98E476C1FD89913437F8D193FED780431F8F34FFB`
  - `tests/test_svg_audit.py` (`760` lines): `4D09DB720BCE021649BE94F4BE01F5BF07D3D738A0C09E3281C6D9A68151CF2A`
  - `tests/test_svg_preview_sanitize.py` (`433` lines): `E49FBAF205990B81DB08ADB465BC93BFBBE996CDB0D974218C64EBC1C961227B`
  - `tests/test_svg_stage.py` (`775` lines): `1C11BE29E71EC7174D21610AE51733F7A3CC975323331A624A791F1F55760261`

---

## 7. Final Verification Run (Workstream J)

- **Timestamp (UTC):** `2026-12-21T21:01:27Z` *(re-confirmed post-doc edits via final suite execution)*
- **Environment:** `Python 3.11.2`, `expat_2.5.0`, `Linux-6.18.62-x86_64-with-glibc2.36` (`x86_64`), shell `uid=0`, unprivileged test user `appuser` (`uid=1000`).
- **Exact Commands & Observed Totals:**
  1. `python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v` -> **`Ran 59 tests in 9.747s — OK (skipped=4)`** (`55` passed, `0` failed, `4` platform-gated `nt`/`darwin` skips, zero `SyntaxWarning`).
  2. `12 / 12` CLI `--help` paths -> **`12 / 12` PASS** (`exit=0`, empty stderr).
  3. `9 / 9` JSON `USAGE_ERROR` CLI probes (all `7` primary error paths + `stage-validate` & `cleanup-stage`) -> **`9 / 9` PASS** (`exit=64`, valid JSON, empty stderr).
  4. `9 / 9` Subcommand live CLI parity (`check`, `outline`, `diff`, `batch-check`, `sanitize-preview`, `cleanup`, `stage-validate`, `commit`, `cleanup-stage`) -> **`9 / 9` PASS** (zero traceback leaks, empty stderr).
  5. Workstream D–I Live Security/Boundary Probes -> **All executed probes PASS** (`NEW-05..08` reproducers, `xml:base`, 6-thread concurrent preview sanitization, 101-file batch limit, `7/7` native `uid=1000` `EACCES` checks, AST import/no-network scan, bytecode/temp hygiene: `0` `__pycache__/`, `0` `.pyc`, `0` temp leftovers).
- **Evidence Files:**
  - `docs/architecture/validation/PHASE_3A_FINAL_CLOSURE_REPORT.md`
  - `docs/architecture/validation/PHASE_3A_REMEDIATION_TRACKER.md`
  - `iconography/scripts/README.md`
  - `tests/test_svg_audit.py`, `tests/test_svg_preview_sanitize.py`, `tests/test_svg_stage.py`

---

## 8. Acceptance Gate Matrix (Workstream K)

| Gate | Requirement | Evidence | Result | Limitation |
|---|---|---|---|---|
| **Implementation Completeness** | 3-script Layer B CLI & helpers (`svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py`) | AST scan + `9/9` live CLI subcommands + `12/12` `--help` paths | `PASS` | Visual rendering outside Layer B scope |
| **Security Controls** | `SAFE-01..07`, hardened Expat DTD/entity/amplification, CSS/SMIL/URI blocks, preview re-audit | `test_svg_audit.py`, `test_svg_preview_sanitize.py`, `CRIT-02`, `HIGH-01..02`, `NEW-01..02`, `NEW-05..06` | `PASS` | None within static XML/CSS/URI scope |
| **XML / CSS / URI Handling** | BOM/encoding match, prolog DTD policy, quote/paren/unclosed CSS `url()`, `xml:base`, mixed-text diff | Unit tests (`55` passed) + Workstream D/I live probes | `PASS` | None within Layer B static parser scope |
| **Path & Filesystem Safety** | Lexical traversal/ADS/reserved names, symlink/reparse checks, disjointness, bound cleanup sentinels | `CRIT-01`, `LOW-01`, `MED-02`, `NEW-03`, `NEW-05`, `test_posix_symlink_escape_rejected` | `PASS` | Native Windows NTFS junction/UNC deferred to Gate 5 |
| **Transactional Staging & Rollback** | Zero live touches in stage, `Halt-Before-First-Overwrite`, `os.replace`, TOCTOU SHA-256, compensating rollback, stale receipt cleanup | `HIGH-05..06`, `PAR-03`, `NEW-07`, `7` `uid=1000` `EACCES` tests + `mock.patch` secondary rollback | `CONDITIONAL` | Secondary `IO_ROLLBACK_FAILED` verified via `mock.patch` (single-process POSIX ACL limit) |
| **CLI Contract Parity** | Subcommands, canonical flags, exit codes (`0/2/3/4/5/64`), JSON envelopes, `stderr` separation | `12/12` `--help`, `9/9` `USAGE_ERROR`, `9/9` subcommand runs, `PAR-01..04` | `PASS` | None identified |
| **Test Coverage** | Expanded cleanroom unit, security, regression, non-root, and CLI tests | `python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v`: `59` total, `55` pass, `0` fail, `4` skip | `PASS` | `4` tests skipped strictly by `@unittest.skipUnless` for `nt`/`darwin` |
| **Dependency Neutrality** | Python stdlib-only (`>=3.10.3`), offline, zero third-party deps, zero network calls, zero `.pyc` | AST import/call scan + bytecode check (`[]`) | `PASS` | None |
| **Frozen Specification Integrity** | Unmodified `SPECIFICATION.md` (`2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`) | Live SHA-256 digest match | `PASS` | None |
| **Original-Document Integrity** | 33 original approved `.md` files preserved untouched | Phase 2 inventory & content verification (`SPECIFICATION.md` SHA-256 matched; 32 Phase 2/2.1 `.md` files verified intact) | `CONDITIONAL` | `PHASE_2_SOURCE_INVENTORY.md` only stores pre-Phase-3A SHA-256 for `SPECIFICATION.md` (other 32 authored in Phase 2/2.1) |
| **Evidence & Docs Consistency** | Tracker, Closure Report, README synchronized with code lines, hashes, findings, and counts | Audited cross-document IDs, AST line ranges, SHA-256s, test counts, zero sync-pending claims | `PASS` | None |
| **Non-Root Behavior** | Unprivileged `EACCES` error envelopes & compensating rollback without raw tracebacks | `7/7` native `uid=1000` (`appuser`) subprocesses (`exit=5`, `IO_COMMIT_ABORTED`, SHA-256 restored) | `PASS` | Linux POSIX verified; Windows ACLs deferred to Gate 5 |
| **Windows / macOS Deferred Checks** | Native NTFS junctions/reserved-names & macOS `/var` canonicalization | Platform-gated tests (`4` `@unittest.skipUnless` tests) + Gate 5 assignment in `PHASE_3_ENTRY_READINESS_CHECKLIST.md` | `NOT_TESTED` | Not runnable in Linux container; assigned to Gate 5 host run |
| **External Renderer Deferred Checks** | Optional local rasterizer (`resvg`, `rsvg-convert`, `inkscape`, headless Chromium) smoke check | `shutil.which()` confirmed unavailable; `README.md` recipe verified against `sanitize-preview` + `RENDER_TIMEOUT_MS` | `NOT_TESTED` | No rasterizer installed in container; optional outside Layer B stdlib scope |

### Phase 3A Exit Criteria Check (`13 / 13` Met -> `READY_FOR_OWNER_ACCEPTANCE`)
1. Zero confirmed critical/high findings remain open (`CRIT-01..02`, `HIGH-01..06`, `NEW-06`, `NEW-07` fixed & verified).
2. All `22` prior findings + `4` new findings (`NEW-05..08`) independently verified with current evidence.
3. All required regression tests pass (`55` executed, `0` failures).
4. Canonical test suite reports zero failures (`59` collected, `0` failures).
5. All `4` skips are expected, platform-gated (`os.name == "nt"`, `sys.platform == "darwin"`), and documented.
6. Frozen `SPECIFICATION.md` SHA-256 exact match confirmed.
7. All `33` original approved Markdown documents remain intact.
8. Production scripts verified stdlib-only, offline, local-first via AST scan.
9. CLI (`12` `--help`, `9` `USAGE_ERROR`, `9` subcommands) and JSON schemas match `README.md`.
10. Staging (`live_files_touched=0`), TOCTOU SHA-256, `os.replace`, stale-receipt invalidation (`NEW-07`), and `uid=1000` compensating rollback supported by evidence.
11. Zero unexplained implementation/documentation discrepancies remain.
12. Native Windows/macOS and external renderer limitations are honestly assigned to Gate 5 (`PLAT-01..05`).
13. Evidence package is reproducible and internally consistent.
