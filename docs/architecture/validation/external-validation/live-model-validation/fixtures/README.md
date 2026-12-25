# Live-Model Validation Supplemental Fixtures

All existing golden B2 inputs live immutably in [`../../../../../../tests/fixtures/`](../../../../../../tests/fixtures/README.md) (`34/34` locked in `tests/fixtures/manifest.json`).

Files in this directory are **100% synthetic first-party supplemental fixtures** created specifically for external live-model tests that require isolated verification without altering the `34`-file golden baseline:

| Fixture | Purpose | Associated Scenarios | Provenance |
| :--- | :--- | :--- | :--- |
| [`se_40_44_sample.svg`](./se_40_44_sample.svg) | Isolated `SE-40..44` verification (single quotes `'...'`, unused `<defs>`, XML comments, `xmlns:customns`, `data-*`, `aria-*`, visible vs `display='none'` duplicate `.dot-mark` targets, `<title>`/`<desc>` mentions) | `LM-SE40` .. `LM-SE44` | 100% synthetic cleanroom first-party |
