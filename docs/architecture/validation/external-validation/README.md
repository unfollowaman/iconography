# ICONOGRAPHY — Phase 3 External Validation Campaign Evidence

**Campaign Date:** `2026-12-25T00:10:35-08:00` (`America/Los_Angeles`)  
**Campaign Scope:** Live Model Behavioural Validation (`Workstream A`), Qualified SVG Renderer Validation (`Workstream B`), Native Windows/macOS Validation (`Workstream C`), and Live Platform Compatibility (`Workstream D`).  
**Exclusions:** Zero Git initialization/commits/tags, zero GitHub Release creation or artifact publication, zero Phase 4 work, zero modifications to frozen `SPECIFICATION.md` or protected Phase 3A code/tests.

## Canonical Status Summary

| Workstream | Status | Outcome Summary | Controlling Evidence |
| :--- | :---: | :--- | :--- |
| **Preflight & Local Regression** | `COMPLETED` | Frozen spec (`2d619ac6...`), protected files, `69` tests (`65` passed, `4` OS-skipped, `0` failed), `dist/` parity, standalone ZIP CLI, `appuser` `0o555` `EACCES` rollback (`rc=5`), and `F-01` probe (`rc=3`) re-verified live. | [`environment-inventory.md`](./environment-inventory.md) |
| **Workstream A — Live Model Validation** | `BLOCKED` | Zero LLM API keys, CLI runners (`claude`, `codex`, `gemini`, `agy`), or model SDKs installed; no live model turns executed or simulated. | [`final-campaign-report.md`](./final-campaign-report.md) |
| **Workstream B — Qualified SVG Renderer Validation** | `BLOCKED` | `resvg`, `rsvg-convert`, `inkscape`, `chromium`, `firefox`, `cairosvg` absent. Installed `/usr/bin/convert` (`ImageMagick 6.9.11-60 Q16`) failed live SVG decode (`rc=1`, missing `rsvg-convert` delegate) and is disqualified. Arabic fonts (`Noto Sans Arabic`, etc.) inventoried for future runs. | [`environment-inventory.md`](./environment-inventory.md) |
| **Workstream C — Native Windows & macOS** | `NOT_TESTED` | Container runs `Linux 4.19.0-gvisor x86_64` (`Python 3.11.2`); zero native `nt` or `darwin` hosts available (`4` OS-gated tests remain skipped). | [`final-campaign-report.md`](./final-campaign-report.md) |
| **Workstream D — Live Platform Compatibility** | `BLOCKED` | Intended platform scope classified in `PLATFORMS.md`; zero live vendor accounts, CLIs, or host UIs accessible (`0` platforms `Tested`). | [`../../../../PLATFORMS.md`](../../../../PLATFORMS.md) |

## Files in This Folder

- [`campaign-manifest.json`](./campaign-manifest.json) — Structured snapshot hashes, counts, environment inventory, and workstream outcomes.
- [`environment-inventory.md`](./environment-inventory.md) — Exact OS, Python, binary, SDK, env-var-key, Arabic font, and live command logs (`convert rc=1`, `appuser`, `unittest`, `build_dist`, `benchmark_harness`).
- [`final-campaign-report.md`](./final-campaign-report.md) — Consolidated Sections `A`–`J` evidence-backed external validation report.
