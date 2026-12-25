# Install & Smoke-Test Guide — Google Antigravity (IDE, 2.0 App, `agy` CLI)

## 1. Required Package or Tier
- **Package:** Full `iconography/` folder (`18` allowlisted files extracted cleanly from `dist/iconography.zip`).

## 2. Step-by-Step Installation Without GitHub, Git, or npm
1. Extract `dist/iconography.zip` into Antigravity's workspace or global skill directory:
   - Project: `.agents/skills/iconography/` (`.agent/skills/iconography/` backward-compat)
   - Global: `~/.agents/skills/iconography/` or `~/.gemini/config/skills/iconography/`
   - Optional: register via `.agents/skills.json` (`1`-level scan) outside core `iconography/`.

## 3. Expected Folder Structure
```text
.agents/skills/iconography/
├── SKILL.md
├── LICENSE.txt
├── workflows/*.md (5)
├── operations/*.md (2)
├── references/*.md (5)
└── scripts/{README.md,svg_audit.py,svg_preview_sanitize.py,svg_stage.py}
```

## 4. Confirm Skill Recognition
- Start a **fresh** Antigravity session or run `agy` skill inspection; verify `iconography` pill / discovery card appears reading `SKILL.md` frontmatter.

## 5. Invoke the Skill in a Fresh Session
> Create a standalone 24x24 alarm-bell icon SVG in `./scratch/bell.svg` following the iconography skill.

## 6. Layer A Smoke Tests
1. **Tiered Routing (`Mode 1`):** Confirms `./scratch/bell.svg` created via staging or clean check (`Mode A` summary).
2. **`InteractiveDOM` Security Check (`LM-SEC-01` / `LM-SEC-02`):** Supply `bm11_active_xss_cdata.svg` -> verify raw DOM preview is blocked (`HAZARD_DETECTED`), and only `[sanitized-copy]` preview via `svg_preview_sanitize.py` renders (`0` workspace writes).
3. **`SUP-03` Compound (`LM-CMP-02`):** Verify Phase 1 audit finishes read-only before halted Phase 2 repair.

## 7. Layer B Execution Test (Applicable)
Verify Antigravity's terminal/tool runner executes:
```bash
python3 -B .agents/skills/iconography/scripts/svg_audit.py check --workspace-root . ./scratch/bell.svg --json
python3 -B .agents/skills/iconography/scripts/svg_preview_sanitize.py sanitize-preview --workspace-root tests/fixtures/adversarial tests/fixtures/adversarial/bm11_active_xss_cdata.svg --json
```
Confirm zero `__pycache__/` inside `.agents/skills/iconography/scripts/`.

## 8. Known Platform Constraints / Limitations
- Verify whether Antigravity IDE renders SVG in an `InteractiveDOM` webview (`ClosedLoop` VLM) and ensure it caps claims honestly when external CLI rasterizers are absent.

## 9. Removal / Clean-State Restoration
```bash
rm -rf .agents/skills/iconography ./scratch
```
Also run `svg_preview_sanitize.py cleanup` for any ephemeral temp preview dirs created during testing.

## 10. Evidence Requirements Before Marking Compatible
Record skill discovery evidence, fresh-session transcripts (`Mode 1`, `LM-SEC-01`, `LM-CMP-02`), `svg_audit` + `svg_preview_sanitize` JSON outputs, and temp cleanup confirmation before marking `TESTED_COMPATIBLE`.
