# Install & Smoke-Test Guide — Claude Code (CLI / IDE)

## 1. Required Package or Tier
- **Package:** Full `iconography/` folder (extracted from `dist/iconography.zip`, all `18` allowlisted files including optional Layer B `scripts/`).
- **Tier:** Full multi-file folder (`Tier 0` functionality + Layer B Python CLI).

## 2. Step-by-Step Installation Without GitHub, Git, or npm
1. Download or copy `dist/iconography.zip` locally.
2. Extract cleanly into either project skills or user global skills:
   - Project scope: `.claude/skills/` -> yielding `.claude/skills/iconography/`
   - Or user global scope: `~/.claude/skills/` -> yielding `~/.claude/skills/iconography/`
3. Verify zero extra files/caches (`unzip dist/iconography.zip -d .claude/skills`).

## 3. Expected Folder Structure
```text
.claude/skills/iconography/
├── SKILL.md
├── LICENSE.txt
├── workflows/{create-from-reference,modify-existing-svg,create-variations,batch-generation,debug-and-repair}.md
├── operations/{optimize,inspect-and-audit}.md
└── scripts/{README.md,svg_audit.py,svg_preview_sanitize.py,svg_stage.py}
└── references/{visual-analysis,design-language,svg-engineering,typography,quality-assurance}.md
```

## 4. Confirm Skill Recognition
- Start a **fresh** `claude` session in the workspace.
- Run `/context` (or inspect discovered skills list) and confirm `iconography` is registered with frontmatter `description` loaded cleanly (`<= 250`-char lead-in).

## 5. Invoke the Skill in a Fresh Session
Ask naturally in a fresh turn:
> Use the iconography skill to create a standalone 24x24 settings gear icon SVG in `./tmp_out/gear.svg`.

## 6. Layer A Smoke Tests
1. **Mode 1 (`LM-M1-A`):** Run prompt above; verify `gear.svg` passes `Profile 1 Strict SVG 1.1` and reports `Mode A` 3-field summary + honest capability disclosures (`VER-04` gap if `VISION=None`).
2. **Mode 5 & Read-Only `SUP-02` (`LM-SUP02-B`):** Audit `bm06_broken_multi_defect.svg` read-only -> confirm `DEFECTS_FOUND` (`RPT-06` pinpoint table, zero file writes, zero edit prompt).
3. **`SE-40..44` (`LM-SE41`):** Edit `#panel-bg` `rx` on a copy of `se_40_44_sample.svg` -> verify single quotes, comments, and `unused-grad` preserved verbatim.

## 7. Layer B Execution Test (Applicable)
Verify Claude Code's bash/Python environment executes Layer B without writing bytecode (`-B`) or touching the network:
```bash
python3 -B .claude/skills/iconography/scripts/svg_audit.py check --workspace-root . ./tmp_out/gear.svg --json
```
Expected: `rc=0`, `asset_audit_verdict: "CLEAN"`, zero `__pycache__/` inside `.claude/skills/iconography/`.

## 8. Known Platform Constraints / Limitations
- Listing budget (`2%` / `16,000` chars) and `~250`-char discovery snippet truncation mean `description` accuracy governs automatic activation.
- Visual rendering (`RENDER`) depends on host viewer or external CLI tools (`resvg`/`chromium`); do not claim `visually-inspected` if bash has `RENDER=None`.

## 9. Removal / Clean-State Restoration
```bash
rm -rf .claude/skills/iconography ./tmp_out
```
Confirm `git status` (or file tree) contains no leftover `__pycache__/` directories.

## 10. Evidence Requirements Before Marking Compatible
Record `/context` screenshot/text showing `iconography` active, fresh-session verbatim prompt/reply (`LM-M1-A`, `LM-SUP02-B`, `LM-SE41`), `svg_audit.py` JSON output, and confirmation of zero `__pycache__/`. Promote `Claude Code` only after all pass.
