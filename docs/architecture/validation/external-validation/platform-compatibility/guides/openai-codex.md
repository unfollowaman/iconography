# Install & Smoke-Test Guide — OpenAI Codex (CLI / IDE / ChatGPT Desktop)

## 1. Required Package or Tier
- **Package:** Full `iconography/` folder (`18` allowlisted files).
- **Tier:** Full skill folder (`Tier 0` functionality + optional Layer B Python CLI).

## 2. Step-by-Step Installation Without GitHub, Git, or npm
1. Obtain `dist/iconography.zip`.
2. Extract into Codex's skill scan location:
   - Project scope: `$CWD/.agents/skills/` (or `$CWD/.codex/skills/`)
   - User global scope: `$HOME/.agents/skills/` (or `$HOME/.codex/skills/`)
   - Optional UI metadata (`PLAT-05`): store any optional `agents/openai.yaml` outside core `iconography/` files or add strictly post-install so archive hashes stay clean.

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
- Open a **fresh** Codex CLI/IDE/Desktop thread in the target workspace.
- Verify `$iconography` autocomplete / skills list surfaces `iconography` cleanly.

## 5. Invoke the Skill in a Fresh Session
Prompt explicitly with `$iconography` (and test an implicit trigger in a second fresh session):
> `$iconography` Audit `tests/fixtures/clean/bm06_broken_multi_defect.svg` strictly read-only (`SUP-02`).

## 6. Layer A Smoke Tests
1. **Explicit Trigger (`$iconography` + `SUP-02`):** Confirm `DEFECTS_FOUND`, `0` disk writes, `RPT-06` table, and zero repair prompt (`LM-SUP02-B`).
2. **Implicit Trigger (`Mode 1`):** Prompt `"Create a crisp 24x24 lock SVG icon"` without `$iconography`; verify `iconography` triggers automatically and produces valid Profile 1 geometry (`AUTO-02`).
3. **`SE-40..44` (`LM-SE41`):** Surgical edit on `se_40_44_sample.svg` preserves formatting and comments.

## 7. Layer B Execution Test (Applicable)
Verify sandboxed execution runs `svg_audit.py` and `svg_stage.py` with `-B` (zero `__pycache__/`):
```bash
python3 -B .agents/skills/iconography/scripts/svg_audit.py check --workspace-root . <created.svg> --json
```

## 8. Known Platform Constraints / Limitations
- Sandbox mode (`WorkspaceWritable` vs `ReadOnly` / Windows WSL) affects `svg_stage.py` target writes and temp-dir cleanup.
- External network access disabled in sandbox -> aligns cleanly with offline Layer B (`EXEC-04`).

## 9. Removal / Clean-State Restoration
```bash
rm -rf .agents/skills/iconography
```
Clean any scratch SVG outputs and verify zero `__pycache__` remains.

## 10. Evidence Requirements Before Marking Compatible
Archive skill discovery capture (`$iconography`), verbatim explicit + implicit fresh-session transcripts, `svg_audit.py` JSON results, and OS/sandbox info before marking `TESTED_COMPATIBLE`.
