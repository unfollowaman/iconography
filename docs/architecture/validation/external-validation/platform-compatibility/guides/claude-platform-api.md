# Install & Smoke-Test Guide — Claude Platform API (`/v1/skills`)

## 1. Required Package or Tier
- **Package:** `dist/iconography.zip` (`144,391` B, `<= 30 MB` uncompressed container limit, `18` allowlisted files under top-level `iconography/`).

## 2. Step-by-Step Installation Without GitHub, Git, or npm
1. Authenticate your own Anthropic Skills API client cleanly (`POST /v1/skills`, Skills beta headers per official Platform docs).
2. Upload `dist/iconography.zip` as the custom skill archive payload.
3. Attach the returned `skill_id` to Messages API `container.skills` (`<= 20` skills per request).

## 3. Expected Archive / Container Structure
```text
/mnt/skills/user/iconography/   (host container path)
├── SKILL.md
├── LICENSE.txt
├── workflows/*.md
├── operations/*.md
├── references/*.md
└── scripts/{README.md,svg_audit.py,svg_preview_sanitize.py,svg_stage.py}
```

## 4. Confirm Skill Recognition
- Inspect `/v1/skills` create/list response for `display_title` / `name: iconography` and verify Messages API response tool invocations read `SKILL.md` cleanly.

## 5. Invoke the Skill in a Fresh Session
Send a single fresh Messages API turn with `iconography_meta_invocation` (`PLATFORMS.md` §4.2) prepended:
> Create a standalone 24x24 settings gear icon SVG and emit `iconography.report.v1`.

## 6. Layer A Smoke Tests
1. **Fresh Creation (`LM-M1-A`):** Valid Profile 1 SVG + Mode A or `iconography.report.v1` JSON verified via `benchmark_harness.validate_report_envelope()`.
2. **`Meta-Consumer` Non-Interactive Halt (`LM-JSON`):** Pass `allow_overwrite: false` with an overwrite request -> expect `BLOCKED_PRECONDITION` + `AUTHORIZATION_REQUIRED` without interactive question stalls.

## 7. Layer B Execution Test (Applicable If Code Execution Tool Enabled)
Confirm offline container sandbox (`no network access`, `no runtime pip/npm`) runs stdlib-only:
```bash
python3 -B <mounted_skill_dir>/scripts/svg_audit.py --help
```
Expected `rc=0`, zero network dependencies triggered (`EXEC-04`).

## 8. Known Platform Constraints / Limitations
- Official API container runs **without internet access** and **without runtime `pip`/`npm` installs** — Layer B's pure-stdlib constraint (`EXEC-04`) is natively aligned.
- Container filesystem is ephemeral per conversation/container ID; persist output files explicitly via API file retrieval.

## 9. Removal / Clean-State Restoration
- Delete the uploaded skill version/resource via `DELETE /v1/skills/<skill_id>` cleanly after testing.

## 10. Evidence Requirements Before Marking Compatible
Record `/v1/skills` metadata response (omitting secret keys), Messages API request/response JSON (sanitized of secrets), `validate_report_envelope()` `ERRORS: []` check, and Layer B `svg_audit.py` execution log.
