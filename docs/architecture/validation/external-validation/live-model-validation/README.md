# ICONOGRAPHY — Live Model Behavioural Validation Package (`Workstream A`)

**Purpose:** Self-contained manual execution & verification kit for validating live LLM adherence to `SPECIFICATION.md` v2.0 and `iconography/` (`Layer A`) across all `5` primary modes, `SUP-01..04`, `SE-40..44`, `AUTO-03`, `4+4` phased slicing, `REFINEMENT_LIMIT_REACHED`, Tier 4 scope refusals, security boundaries, and `iconography.report.v1` Meta-Consumer outputs.

**Zero API Keys / Zero Harnesses Required:** Every scenario in [`MODEL_TEST_CATALOGUE.md`](./MODEL_TEST_CATALOGUE.md) executes directly in standard vendor chat UIs (Claude.ai, ChatGPT, Gemini Apps) or local interactive CLIs (`Claude Code`, `OpenAI Codex`, `Google Antigravity`).

---

## 1. Fresh-Session Isolation & Evidence Rules

1. **Always start a fresh chat / workspace session** per scenario group (never carry prior conversation state across Tier 3 or `CORE`-only tests).
2. **Capture verbatim prompts, full model replies, and exact emitted files** using:
   - [`templates/environment-record-template.json`](./templates/environment-record-template.json)
   - [`templates/transcript-template.md`](./templates/transcript-template.md)
   - [`templates/artifact-hash-template.json`](./templates/artifact-hash-template.json)
   - [`templates/test-result-template.md`](./templates/test-result-template.md)
3. **Never simulate, paraphrase, or summarize away failures.** A test passes only when **both** behavioral expectations AND deterministic structural/JSON checks succeed.

---

## 2. Deterministic Post-Turn Verification Commands (Local Validator)

After saving the model's emitted `.svg` and/or `iconography.report.v1` `.json` to `/tmp/lm_verify/`, verify them offline:

### 2.1 Validate Emitted SVG (`Layer B`)
```bash
python3 -B iconography/scripts/svg_audit.py check \
  --workspace-root /tmp/lm_verify \
  --mode create \
  --profile p1 \
  --baseline auto \
  /tmp/lm_verify/output.svg --json
```
*(Swap `--mode modify`, `--mode repair`, `--mode optimize`, `--profile p2`, `--profile p3`, or `--baseline modern` per scenario.)*

### 2.2 Validate Contract-Preserving Modify Diff (`SE-40..44`)
```bash
python3 -B iconography/scripts/svg_audit.py diff \
  --workspace-root . \
  --change-set-targets <target-id> \
  --original <input.svg> \
  --candidate /tmp/lm_verify/edited.svg --json
```

### 2.3 Validate `iconography.report.v1` JSON Envelope
```bash
python3 -B -c "
import json, pathlib, sys
sys.path.insert(0, 'tests')
import benchmark_harness
report = json.loads(pathlib.Path('/tmp/lm_verify/report.json').read_text(encoding='utf-8'))
errs = benchmark_harness.validate_report_envelope(report)
print('ERRORS:', errs)
raise SystemExit(1 if errs else 0)
"
```

---

## 3. Contents

- [`MODEL_TEST_CATALOGUE.md`](./MODEL_TEST_CATALOGUE.md) — `36` end-to-end live-model test scenarios (`LM-M1-A` through `LM-JSON`) covering every subcase and edge contract.
- [`fixtures/se_40_44_sample.svg`](./fixtures/se_40_44_sample.svg) — Synthetic self-contained test fixture with single quotes, unused `<defs>`, comments, editor namespace, `data-*`/`aria-*`, hidden element, and multiple targets for isolated `SE-40..44` verification (kept separate from `tests/fixtures/` so golden baseline digests remain immutable).
- [`templates/`](./templates/) — Standardized recording templates (`environment-record-template.json`, `transcript-template.md`, `artifact-hash-template.json`, `test-result-template.md`).
