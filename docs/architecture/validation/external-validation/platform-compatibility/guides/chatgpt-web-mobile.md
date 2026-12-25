# Install & Smoke-Test Guide — ChatGPT Web & Mobile (Lite Fallback Only)

## 1. Required Package or Tier
- **Classification:** `Documented but untested` for single-file Lite fallback; **folder upload is explicitly `Unsupported` / `NOT_IN_SCOPE`**.
- **Package:** `dist/iconography-lite.md` (`Tier 0` default, `873` lines / `109,182` B). If host Custom Instructions or Project character limit truncates Tier 0, regenerate explicitly with `python3 -B tools/build_dist.py --tier <1|2|3|4>` (`NEVER` silently trim `iconography-lite.md`).

## 2. Step-by-Step Installation Without GitHub, Git, or npm
1. Open a fresh ChatGPT conversation or Custom GPT / Project.
2. Attach **`dist/iconography-lite.md`** as a Project/chat knowledge file (or paste Tier 3/4 variant if fitting strict instruction char caps).

## 3. Expected Installed Bundle Structure
- Single file `dist/iconography-lite.md` starting with SPDX header and `<!-- iconography-bundle: profile=tier-0-full; files=13; scripts_included=false; omitted=none -->`.

## 4. Confirm Recognition
- Ask once in-turn *(only if confirming attachment visibility)* or verify directly in the first task output that `Mode A` 3-field formatting, `AUTO-02` defaults, and honest `EXEC=None` / `RENDER=None` capability gaps appear cleanly.

## 5. Invoke the Skill in a Fresh Session
> Follow the attached `iconography-lite.md` specification. Create a standalone 24x24 settings gear icon SVG.

## 6. Layer A Smoke Tests
1. **`LM-M1-A` (`CORE`-only):** 1-turn settings gear -> `VERIFIED_WITH_CAPABILITY_GAPS` + `AUTO-02` disclosure + `Mode A`.
2. **`LM-4P4` (`FS=None` `4+4`):** 8-icon batch -> Turn 1 stops cleanly at `Emitted 4 of 8; Pending 4`.
3. **Tier Omission Honesty (if using Tier `1..4`):** Verify explicit `RPT-03` bundle-omission disclosure (e.g., Tier 1 refuses `Optimize`; Tier 2 refuses `Mode 3/4`).

## 7. Layer B Execution Test
- **N/A by default (`EXEC=None`):** Must cleanly execute `[manual]` structural review with `SECURITY_UNVERIFIED_NO_PARSER` on untrusted SVGs (`LM-SUP02-A` / `LM-SEC-01`). If ChatGPT Code Interpreter (`EXEC=Isolated`) is enabled, treat as isolated Python execution over uploaded files only (`svg_audit.py --json`).

## 8. Known Platform Constraints / Limitations
- Multi-file `.agents/skills/` folder installation is **Unsupported** on ChatGPT Web/Mobile (`NOT_IN_SCOPE`).
- Character-limit caps on Custom Instructions vary by plan — always use ratified Tier `1..4` suffixed files rather than ad-hoc copy edits.

## 9. Removal / Clean-State Restoration
- Delete the temporary chat/Project or remove the attached file cleanly.

## 10. Evidence Requirements Before Marking Compatible
Record exact bundle variant attached (`Tier 0` vs suffixed `Tier 1..4`), verbatim `LM-M1-A` & `LM-4P4` transcripts, and `svg_audit` verification of emitted SVGs.
