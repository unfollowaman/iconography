# Phase 3 External Validation — Environment Inventory & Live Execution Logs

**Recorded:** `2026-12-25T00:10:35-08:00` (`America/Los_Angeles`)  
**Workspace:** `/app/applet` (`.git` absent; `dist/` gitignored and present on disk)

---

## 1. Host OS, Runtime & Credentials Inventory

| Category | Observed Value | Status / Impact |
| :--- | :--- | :--- |
| **Operating System** | `Linux 4.19.0-gvisor` (`#1 SMP Sun Jan 10 15:06:54 PST 2016`), `x86_64` | Native Linux only; **no native Windows (`nt`) or macOS (`darwin`) host available** |
| **Locale** | `LANG=en_US.UTF-8`, `LC_ALL=en_US.UTF-8` | Standard UTF-8 POSIX locale |
| **Python Runtime** | `Python 3.11.2 (Oct 7 2026, GCC 12.2.0)`, Expat `2.5.0` | Meets Layer B `>= 3.10.3` floor |
| **Accounts in Container** | `uid=0` (`root`), `uid=1000 gid=1000` (`appuser`) | Allows genuine Linux non-root `EACCES` permission tests |
| **LLM SDK Packages** | `google.genai`: `NOT_INSTALLED`, `google.generativeai`: `NOT_INSTALLED`, `anthropic`: `NOT_INSTALLED`, `openai`: `NOT_INSTALLED` | Blocks programmatic live model harness execution |
| **Model / Agent CLIs** | `claude`: `None`, `codex`: `None`, `gemini`: `None`, `agy`: `None` | Blocks interactive CLI platform/model testing |
| **API / Auth Env Keys** | Only `GOOGLE_RUNTIME` matches credential/provider key scan (secret values omitted) | Zero API keys (`GEMINI_API_KEY`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`) present |
| **SVG Renderers** | `resvg`: `None`, `rsvg-convert`: `None`, `inkscape`: `None`, `chromium`: `None`, `chromium-browser`: `None`, `google-chrome`: `None`, `firefox`: `None`, `playwright`: `None`, `cairosvg`: `None`, `batik-rasterizer`: `None`, `java`: `None`, `gm`: `None`; `/usr/bin/convert` (`ImageMagick 6.9.11-60 Q16 x86_64`) present | Only `ImageMagick 6.9.11-60` present; tested live and **disqualified** (`rc=1`, no SVG delegate) |
| **Installed Arabic Fonts (`fc-list :lang=ar`)** | `Noto Sans Arabic` (Regular, Bold), `Noto Naskh Arabic` (Regular, Bold), `Noto Kufi Arabic` (Regular, Bold), `Noto Nastaliq Urdu` (Regular, Bold), `DejaVu Sans` (Book, Bold), `DejaVu Sans Mono`, `Unifont` | Font families available on Linux host for future RTL testing once `resvg`/`rsvg-convert`/Chromium is added |

---

## 2. Live Command Execution Records (`2026-12-25`)

| Probe ID | Command | Exit | Observed Output / Measured Evidence | Verdict |
| :--- | :--- | :---: | :--- | :---: |
| **`ENV-SPEC`** | SHA-256 verification across `SPECIFICATION.md` & Layer B files | `0` | `SPECIFICATION.md` = `2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359` (`158,636` B); `svg_stage.py` (`b26d38d6...`) & Phase 3A tests intact; `svg_audit.py` = `98f96ebe...`, `svg_preview_sanitize.py` = `d1c5238c...`, `iconography/scripts/README.md` = `fdcd6cdb...` (`19,724` B) | `COMPLETED` |
| **`ENV-UNIT`** | `python3 -B -W error::SyntaxWarning -m unittest discover -s tests -v` | `0` | `Ran 88 tests — OK (skipped=14)` (`74` pass, `0` fail, `14` skips = `12` native `nt`/`darwin` skips + `2` legacy root-only-su skips whose `appuser` `0o555` checks pass in `tests/test_engineering_depth_and_eacces.py`) | `COMPLETED_PARTIAL` *(12 OS skips)* |
| **`ENV-DIST`** | `python3 -B tools/build_dist.py --check-only` & `sha256sum dist/*` | `0` | `STATICALLY_CHECKED`; `iconography.zip` (`144,391` B, `e541e09ea2...`), `iconography-lite.md` (`109,182` B, `0316696ad8...`), `CHECKSUMS.sha256` (`168` B, `e568470226...`), `BUILD_MANIFEST.json` (`2,597` B, `fe358cf11c...`) | `COMPLETED` |
| **`ENV-ZIP-CLI`** | Extract `dist/iconography.zip` to `/tmp/ico_zip_probe_*` & run `svg_audit.py --help` | `0` | Extracted `22` entries (`18` files + `4` dirs); `cli_help_rc=0` outside workspace | `COMPLETED` |
| **`ENV-HARNESS`** | `python3 -B tests/benchmark_harness.py --validate-suite --run-offline-checks` | `0` | `34` cleanroom B2 fixtures (`0` drift), `12` cases, `45` subcases, `--run-offline-checks`: `28 pass, 0 fail, 17 blocked` (`--dry-run-plan`: `45/45` `"not-run"`) | `COMPLETED_PARTIAL` |
| **`ENV-SEC-UID1000`** | Non-root `appuser` (`uid=1000`) `svg_audit` `"trailing_space.svg "` & `svg_stage` `0o555` multi-file `EACCES` rollback | `3` / `5` | `F-01` returned `rc=3` (`PATH_VIOLATION`); `0o555` rollback returned `rc=5` (`IO_COMMIT_ABORTED`, `rolled_back_count=1`, `one.svg` exact SHA restored) | `COMPLETED` *(Linux only)* |
| **`ENV-RENDER-IM`** | `convert -background none tests/fixtures/clean/bm05_canonical_shield.svg /tmp/im_probe.png` | `1` | `convert-im6.q16: delegate failed 'rsvg-convert' -o '%o' '%i'` / `no decode delegate for this image format 'SVG'` | `FAILED` / Disqualified (`BLOCKED`) |
