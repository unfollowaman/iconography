# ICONOGRAPHY — Phase 3 Entry Readiness & Execution Gate Checklist

| Field | Value |
| :--- | :--- |
| **Deliverable** | Actionable Phase 3 Entry Readiness & Exit Gate Checklist (Draft Prepared by `@qa-arch`) |
| **Governing Baseline** | [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) (v2.0, `OD-01`–`OD-07`), [`ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/ARCHITECTURE.md), [`PRODUCT_ARCHITECTURE_ALIGNMENT.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/product-alignment/PRODUCT_ARCHITECTURE_ALIGNMENT.md), [`PHASE_2_FINAL_RECONCILIATION_REPORT.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_FINAL_RECONCILIATION_REPORT.md), [`PHASE_2_OWNER_DECISION_REGISTER.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_OWNER_DECISION_REGISTER.md) |
| **Current Phase Status** | **GATE 5 RELEASE CANDIDATE PREPARED — `ENGINEERING COMPLETE — EXTERNAL VALIDATION / OWNER ACTION PENDING`** — Offline Linux verification (`74/74` runnable unittests across `88` tests + native `appuser` `uid=1000` `EACCES` rollback + standalone ZIP clean install + deep Layer 2 `ENG-04..16`/`VIS-03` & P2/P3 preview sanitize), Layer A (`13` files, `784` lines), `F-01`/`F-02` closure, Layer C reproducible `dist/` RC builds (`iconography.zip` `144,391` B / `e541e09ea2...`, `iconography-lite.md` `109,182` B / `0316696ad8...`), and `benchmark_harness.py --run-offline-checks` (`28 pass, 0 fail, 17 blocked` = `3` full + `25` partial offline + `17` static/`BLOCKED` = `45`) passed; live LLM/renderer execution, native Windows/macOS, `SpecCompliant` renderers, live platform uploads, and GitHub publication remain **`BLOCKED` / `OWNER ACTION REQUIRED`**. See [`ICONOGRAPHY_COMPLETION_STATUS.md`](./ICONOGRAPHY_COMPLETION_STATUS.md), [`ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md`](./ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md), [`ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md`](./ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md), [`ICONOGRAPHY_RELEASE_MANIFEST.md`](./ICONOGRAPHY_RELEASE_MANIFEST.md), and [`ICONOGRAPHY_OWNER_HANDOFF.md`](./ICONOGRAPHY_OWNER_HANDOFF.md). |

---

## 1. Non-Equivalence Mandate *(Stage C Prototypes != Phase 3 Production Readiness)*

> [!CAUTION]
> **Prohibition on Prototype-to-Production Inflation:** Passing Stage C prototype tests (`test_sec_prototype.py` `23/23`, `run_tooling_prototypes.py` `116/116`, and `@reviewer`'s scratch bypass probes in `4fffff75-...\scratch\`) validates isolated scratch modules **only**. It **must never** be reported as Phase 3 production readiness, live platform compatibility, end-to-end Layer A compliance, or benchmark execution (`BM-01`–`BM-12`). Production `iconography/` remains `NOT_BUILT` / `NOT_RUN`, and all target platforms remain strictly **`Not Tested`** (`PLAT-02`).

Every Phase 3 build artifact MUST satisfy all mandatory runtime, security, and parity requirements below before Phase 3 can claim `READY` or `Tested`.

---

## 2. Gate 0 — Owner Governance & Pre-Entry Blockers *(Mandatory Before Any Phase 3 File Creation)*

- [ ] **0.1 Accept Reconciled Phase 2 Record:** Owner reviews [`PHASE_2_FINAL_RECONCILIATION_REPORT.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_FINAL_RECONCILIATION_REPORT.md), acknowledging:
  - Corrected canonical Decision IDs (`OD-P2-01..04` reconciled across both `PHASE_2_OWNER_DECISION_REGISTER.md` and `PHASE_2_COMPLETION_REPORT.md`);
  - Actual file sizes/counts (`WORKSTREAM_LEDGER.md` = `7,891` B; `Horizon` = `40` SVGs across `Avatars` / `favicon` / `SVG Illustrations`);
  - Explicitly segregated `REPORTED_NOT_INDEPENDENTLY_VERIFIED` items (unrecoverable Stage E/F historical baselines without `.git`, unarchived `2026-12-15` raw `search_web` payloads, Coordinator/Stage E standalone regex/link logs, and non-cryptographic timestamp checks on `docs/audit/*` & `E:\New\svgs\*`).
- [ ] **0.2 Decide [`OD-P2-03`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_OWNER_DECISION_REGISTER.md#L49) (Developer Repo Git Initialization & Branch Policy):** Applies **strictly to the developer's repository** (never end-user installs per `PROD-03`/`PROD-06`); Owner chooses Option A1/A2/A3, executing `git init`, `.gitignore` (`__pycache__/`, `*.pyc`, `.DS_Store`, `.env`), and clean baseline commit **before** writing Phase 3 files (`iconography/`, `tests/`, `PLATFORMS.md`, `dist/`).
- [ ] **0.3 Decide [`OD-P2-02`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_OWNER_DECISION_REGISTER.md#L79) (Benchmark Fixture Sourcing — Synthetic Default `PROD-08`):** Confirm **Option B2 (Pure Synthetic Cleanroom Fixtures, Phase 2.1 default)** or explicitly authorize & clear Option B1/B3 consistent with `OD-P2-04`; **never** bundle or copy raw `Horizon\` / `E:\New\svgs\` assets into `iconography/` or `tests/fixtures/` without explicit clearance + `PRES-04` scrub.
- [ ] **0.4 Decide [`OD-P2-04`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_OWNER_DECISION_REGISTER.md#L129) (Open-Source Licensing & `LICENSE.txt`):** Owner selects Copyright Holder/Year, SPDX license (`MIT` vs `Apache-2.0` vs Dual-Scope — zero pre-selection), whether `iconography/LICENSE.txt` ships inside the package (`17 -> 18` files if included, updating `PORT-AC-01` & Matrix 2), `SKILL.md` `license:` frontmatter, and `dist/iconography-lite.md` SPDX header notice.
- [ ] **0.5 Acknowledge Conditional [`OD-P2-01`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_OWNER_DECISION_REGISTER.md#L41) (Lite-Bundle Fallback):** No pre-Phase-3 action needed while projected Layer A (`~2,460` lines) stays `<= 2,890` lines; escalate immediately if Phase 3 authoring breaches `2,890` lines.

---

## 3. Gate 1 — Immutable Source & Topology Boundaries

- [x] **1.1 Baseline Integrity Lock:** Verified `SPECIFICATION.md` SHA-256 (`2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`) and `docs/audit/*` unchanged through Phase 3A–3D.
- [x] **1.2 Repository Separation (`TREE-01`–`05`):** Root docs (`SPECIFICATION.md`, `ARCHITECTURE.md`, `PLATFORMS.md`, `README.md`, `CHANGELOG.md`, `LICENSE`), `docs/`, `tests/`, `tools/`, and `dist/` sit strictly outside `iconography/`; `iconography/` contains exact `18` depth-1 files (`OD-P2-04` MIT + `LICENSE.txt`), `0` `assets/`, `0` `__pycache__/`, `0` `.pyc`.
- [x] **1.3 Layer A Neutrality (`DEP-01`–`07`, `AC-LA-02`):** Statically verified `0` platform vendor names, `0` external CLI/binary/script names or CLI flags outside `SKILL.md`'s single conditional hook to `scripts/README.md`, and `0` runtime dependencies.

---

## 4. Gate 2 — Layer B Production Consolidation & Security Preservation *(Author First in Phase 3)*

- [ ] **2.1 Unify `svg_audit.py` Without Drift (`ADV-01`, `RSK-01`, `OD-S0-03`):**
  - Port & merge [`sec_prototype.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/security/sec_prototype.py) and [`proto_svg_audit.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/proto_svg_audit.py) into `iconography/scripts/svg_audit.py` using Python 3 stdlib only (`xml.parsers.expat.ParserCreate("UTF-8", " ")` + all 8 fail-closed handlers + `SetBillionLaughs* (2.0, 10_000)` + all 22 `TQ-02` bounds + `O(V+E)` marker-weighted DAG DP + Windows `os.lstat()` `isjunction` / `FILE_ATTRIBUTE_REPARSE_POINT`).
  - **Mandatory `ADV-01` JSON Schema Superset:** Emit `schema_version: "1.0.0"`, `resolved_baseline` (`context.baseline`), `asset_audit_verdict` (`CLEAN | DEFECTS_FOUND | HAZARD_DETECTED | DEFECTS_AND_HAZARDS | null`), `outcome_state`, `preview_quarantine_required`, 12-key `findings[]`, **10-key `hazards[]` including `"severity"`**, top-level `file` and `cycle_chain` (reconciling `sec_prototype.py` omission), canonical `LEGACY_BENIGN_CDATA` `code` string (`sec_prototype.py` vs `proto_svg_audit.py`), canonical `status` tokens (`OK | DEFECTS_FOUND | HAZARD_DETECTED | DEFECTS_AND_HAZARDS | BLOCKED_PRECONDITION`), `error_code`, and unified `exit_code` (`0, 2, 3, 4, 5, 64`; active SMIL XSS in `check`/`audit` = `exit 2, error_code: null`).
- [ ] **2.2 Preserve Phase A Pre-Render Security Gate (`CF-06`):** Ensure every workflow, operation, and script invocation parses and checks `SAFE-07` -> `INP-01` -> `SAFE-01` -> `SAFE-02/05/OD-07` -> `SAFE-03` **strictly before** any renderer, `InteractiveDOM`, or `PassiveArtifact` mount; enforce `PREVIEW_BLOCKED_UNSAFE` under `EXEC=None`.
- [ ] **2.3 Port `svg_preview_sanitize.py` & `svg_stage.py` (`OD-S0-03`, `OD-05`):**
  - Strictly `3` scripts in `iconography/scripts/` (zero 4th shared helper module; internal imports wrapped in `sys.dont_write_bytecode = True`, producing `0` `__pycache__/`).
  - `svg_preview_sanitize.py`: writes strictly in OS temp disjoint from `--workspace-root`, runs strict post-emit `CLEAN` re-audit (**harmonize `sec_prototype.py:L2081` `mode="create"` vs `proto_svg_preview_sanitize.py:L320` `mode="audit"` per `P21-REV-05` so preserved verified rasters align with `PRES-01`**), deleting & failing if dirty, and supports `cleanup` (`removed_dir`).
  - `svg_stage.py`: validates `item_id` (`^[A-Za-z0-9_-]{1,64}$`), enforces `Halt-Before-First-Overwrite`, requires non-empty `--authorized-overwrite-targets`, checks `HASH_MISMATCH`, commits via same-dir temp + `fsync` + `os.replace()` (`EXDEV`-safe), stamps `"commit_guarantee": "per-file-os-replace-only (no multi-file OS transaction)"`, executes backward compensating rollback on `OSError`, and guards `cleanup-stage` with `_stage_receipt.json`.
- [ ] **2.4 CDATA Legacy CSS-Comment Calibration Check:** Reconcile `sec_prototype.py` (`CLEAN exit=0`, `BENIGN_CDATA_LEGACY`) vs `proto_svg_audit.py` (`HAZARD_DETECTED exit=2 cdata-breakout`, `LEGACY_BENIGN_CDATA`) behavior against a **synthetic cleanroom CSS-comment `<![CDATA[ /* ... <use> ... */ ]]>` fixture** (`PROD-08`, reflecting the pattern observed historically on `Horizon` `class8/9/10-svg.svg:L18`) so production `svg_audit.py` handles benign CSS comments deterministically without weakening HTML5 breakout blocking. Also verify zero outbound network sockets, accounts, or `.git` writes (`LOCAL_DATA_SECURITY_REVIEW.md`, `PROD-02/04/06`).

---

## 5. Gate 3 — Layer A Authoring, `typography.md` & Budget Enforcement *(Author Second)*

- [x] **3.1 Author All 13 Layer A Markdown Files (`OD-S0-02`):** `SKILL.md` (`74 <= 250` lines, `328 <= 450`-char `description` front-loaded), 5 `references/*`, 5 `workflows/*`, 2 `operations/{optimize,inspect-and-audit}.md`.
- [x] **3.2 Enforce `typography.md` Reconstruction Boundary:** Grounded strictly in `SPECIFICATION.md` (`ENG-13`, `ENG-14`, `QUAL-02`, §16) (`62` lines, no ARIA matrix duplication).
- [x] **3.3 Quality, Autonomy & Reporting Rules:** Embedded `QCHK-1..4`, 5 Outcome States, 4-value `Asset Audit Verdict`, 7 Claim Categories, `RPT-06`, `TQ-03` retry caps + write-withholding, `TOL-01..09`, `TQ-04` `Mode A`/`Mode B`/`iconography.report.v1` + 12-key `pre_authorizations`, and `TQ-07` internal `Depth 0–2`.
- [x] **3.4 Pass Automated Layer A CI Gates (`AC-LA-01`..`AC-LA-12`):** Total Layer A = `784 / 2,890` lines; `0` retired leaks; `100%` `[[doc-id]]` resolution; `0` Layer B script names outside `SKILL.md`.
- [x] **3.5 Enforce Product Neutrality, UX Isolation & Local-First Gates (`PROD-01`–`08`):** Automated scan verified `0` third-party brand leaks, `0` `git init`/GitHub-auth end-user steps, local-first zero-backend posture.

---

## 6. Gate 4 — Production Verification Suites, Benchmarks (`BM-01`–`BM-12`) & Scrubbed Fixtures

- [ ] **4.1 Upgraded Asserting Script Tests (`python -B`, Tested on `Python 3.14.10` / `expat_2.9.0`):**
  - Port `test_sec_prototype.py` (`23+`) and `run_tooling_prototypes.py` (`116+`) to execute directly against production `iconography/scripts/*.py` (`CLI` subprocess & `-B` import), **adding JSON assertions for all `ADV-01` superset keys**, `file`/`cycle_chain`, and `LEGACY_BENIGN_CDATA`; explicitly declare the minimum supported Python/Expat floor for Phase 3 (`proto_svg_audit.py:L713–715` invokes `SetParamEntityParsing` and `SetBillionLaughsAttackProtection*`, requiring Expat `>= 2.4.0` / Python `3.10.3+` or explicit `hasattr` fail-closed guards if older Python 3 runtimes are targeted).
  - Convert `@reviewer`'s 3 non-asserting PoC probe scripts (`verify_sec_bypass.py`, `verify_tooling_bypass.py` [fixing `:L3` `\A` `SyntaxWarning`], `verify_stage_g_bypasses.py`) into permanent **asserting** `unittest` cases in `tests/` so regressions fail non-zero automatically.
- [x] **4.2 Assemble Cleanroom Default Fixtures (`tests/fixtures/`, `OD-P2-02` / `PROD-08`):** Authored `34` pure synthetic cleanroom B2 fixtures covering `BM-01`..`BM-12` with verified SHA-256 digests in `tests/fixtures/manifest.json` & `tests/fixtures/README.md`, plus `tests/cases/BM-01..12.json` & `tests/benchmark_harness.py` (`--validate-suite` OK; integrated execution `DEFERRED`).
- [ ] **4.3 Execute All `12` Golden Benchmarks (`BM-01`..`BM-12`, §17.2 + Local-First `AC-PROD-01..08`):**
  - Test across all 6-axis Capability Contexts (`CORE`-Only, `Browser-Only`, `Headless-CLI`, `Full`, `Degraded/Fontless`, `Meta-Consumer`);
  - Explicitly verify `BM-02`/`BM-12d` (`PORT-04` non-mutation on `REFINEMENT_LIMIT_REACHED`), `BM-08` (`Halt-Before-First-Overwrite`, `OUT-03` ledger, `EXDEV`-safe `os.replace()` + rollback injection), `BM-10` (`TQ-07` `Depth 0` `Profile 3` `VIS-01`/`AUTO-03` firing + `TOL-01..09`), `BM-11` (`Phase A` pre-render gate zero-render-on-XXE/cycle), and `BM-12` (Meta-Consumer JSON, `EXEC=None` `SECURITY_UNVERIFIED_NO_PARSER` `RSK-03`, and GitHub-free/zero-upload/local-first verification).

---

## 7. Gate 5 — Packaging Reproducibility & Live Vendor Platform Validation (`PLAT-01`..`PLAT-05`)

- [x] **5.1 Build & Verify Reproducible `dist/` Outputs (`PORT-AC-04`, `Linux Smoke Checked`):** Generated `dist/iconography-lite.md` (`873` lines, LF UTF-8, `<!-- iconography-bundle: ... -->`, `0316696...`) and fixed-timestamp `dist/iconography.zip` (`18` entries, `f4138c3d...`) with identical independent rebuild SHA-256s; native Windows/macOS cross-OS parity check remains `DEFERRED` to Phase 3E.
- [ ] **5.2 Live Platform Testing (`ADV-03`, `RSK-02`, `PLAT-01`..`PLAT-05`):**
  - Author `PLATFORMS.md` citing verified `2026-12-15`+ URLs and run live upload/execution checks on **every** target (`Claude.ai` Web ZIP, `Claude API`, `Claude Code CLI`, `OpenAI Codex`, `Google Antigravity`, `Google Gemini Apps Skills`, legacy Gems, `Meta-Consumer` CI);
  - Verify specifically whether `Claude.ai` and `Gemini Apps Skills` accept depth-1 `workflows/` and `operations/` directories inside `.zip` (`RSK-02` / `PORT-DEC-01`);
  - Promote a platform row from `Not Tested` -> `Tested` in `PLATFORMS.md` **strictly and only** when live execution artifacts pass and are logged.

---

## 8. Phase 2 Exit Snapshot *(As Verified `2026-12-16`)*

| Dimension | Verified Status | Controlling Reference |
| :--- | :---: | :--- |
| **Phase 2 Architecture & Spec Package (10 Docs)** | **PASS *(with `OD-P2-01/03` reconciled)*** | [`PHASE_2_FINAL_RECONCILIATION_REPORT.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_FINAL_RECONCILIATION_REPORT.md) §2–§3 |
| **Stage C Prototypes & Bypass Probes (`python -B`)** | **`23/23` + `116/116` + 3 Probes OK** *(Scratch Only != Production)* | §1 Non-Equivalence Mandate & Gate 2 (`ADV-01`, `RSK-01`) |
| **Historical / Live Web Evidence Not Saved on Disk** | **`REPORTED_NOT_INDEPENDENTLY_VERIFIED`** *(Explicitly Disclosed)* | [`PHASE_2_FINAL_RECONCILIATION_REPORT.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/validation/PHASE_2_FINAL_RECONCILIATION_REPORT.md) §3.2 |
| **Phase 3 Production Implementation (`iconography/`, `tests/`, `dist/`, `.git`)** | **NOT STARTED / HALTED AT GATE 0** | Pending Owner decisions **`OD-P2-03`**, **`OD-P2-02`**, **`OD-P2-04`** |
