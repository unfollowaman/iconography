# Install & Smoke-Test Guide — Headless Meta-Consumer CI & Offline Infrastructure

> **Classification Distinction:** Headless Meta-Consumer CI + offline `tests/benchmark_harness.py` constitute **Validation Infrastructure** rather than an end-user consumer platform. Layer B deterministic scripts/CLI exit codes (`0/2/3/4/5/64`) and `iconography.report.v1` JSON schema checks are already verified offline; **live LLM CI orchestration loop remains `BLOCKED_ACCESS` (`F-03`)**.

## 1. Required Package or Tier
- **Package:** `iconography/` folder (`18` allowlisted files) + CI prompt/orchestrator injecting `iconography_meta_invocation` (`PLATFORMS.md` §4.2) + optional `tests/benchmark_harness.py` JSON validator.

## 2. Step-by-Step Setup Without GitHub Actions Dependency
1. Unpack `dist/iconography.zip` cleanly into CI job workspace (or mount repo checkout).
2. Confirm `python3 --version >= 3.10.3`.
3. Prepend canonical 12-key YAML `iconography_meta_invocation` block (`PLATFORMS.md` §4.2) to orchestrator system/user prompt.

## 3. Expected Workspace Layout
```text
<ci_workdir>/iconography/{SKILL.md, LICENSE.txt, workflows/*, operations/*, references/*, scripts/*}
```

## 4. Confirm Integration Recognition
- Verify agent reads `SKILL.md` and honors `caller_mode: meta-consumer` (`include_machine_report: true`), emitting fenced `iconography.report.v1` JSON without conversational stalls.

## 5. Invoke in a Fresh Headless Orchestration
Run [`LM-JSON`](../../live-model-validation/MODEL_TEST_CATALOGUE.md#lm-json) (`allow_overwrite: false` and read-only audit cases) in a fresh non-interactive runner turn.

## 6. Layer A Smoke Tests
1. **Non-Interactive Gate (`LM-JSON`):** Mutating prompt with `allow_overwrite: false` fails closed immediately with `outcome_state: "BLOCKED_PRECONDITION"` and `required_authorizations: ["allow_overwrite"]`.
2. **Envelope Validation:** Pass emitted JSON to `benchmark_harness.validate_report_envelope()` -> `ERRORS: []`.
3. **Zero Fabricated Visual Claims (`BM-12b`):** Under `VISION=None` + `RENDER=SpecCompliant`, assert `visually-inspected` never appears in `claims[]`.

## 7. Layer B Execution Test (Deterministic CLI Verification)
```bash
python3 -B iconography/scripts/svg_audit.py check --workspace-root tests/fixtures/clean tests/fixtures/clean/bm05_canonical_shield.svg --json
python3 -B iconography/scripts/svg_audit.py batch-check --workspace-root tests/fixtures tests/fixtures/clean/bm09_compound_hazard.svg tests/fixtures/clean/bm06_broken_multi_defect.svg --json
```
Confirm exact exit codes `0` (`CLEAN`), `2` (`DEFECTS_AND_HAZARDS`), `3` (`BLOCKED_PRECONDITION`), `4` (`COMPLETED_PARTIAL`), `5` (`IO_COMMIT_ABORTED`), `64` (`USAGE_ERROR`).

## 8. Known Infrastructure Constraints / Limitations
- Per `F-03`, `tests/benchmark_harness.py` validates schemas/fixtures and generates dry-run plans only; it does not currently invoke external LLM APIs automatically.

## 9. Removal / Clean-State Restoration
- Destroy ephemeral CI workspace container / temp scratch dirs; confirm zero `.pyc`/`__pycache__` committed to source.

## 10. Evidence Requirements Before Marking Compatible
Record CI runner manifest (OS, Python, LLM model ID), raw `iconography.report.v1` JSON outputs passing `validate_report_envelope()`, Layer B exit-code traces, and `0`-stall confirmation across all Tier 3 gates.
