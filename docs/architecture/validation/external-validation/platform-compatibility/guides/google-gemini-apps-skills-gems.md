# Install & Smoke-Test Guide — Google Gemini Apps (Skills & Legacy/Workspace Gems)

## 1. Required Package or Tier
- **Gemini Apps — Skills (Provisional):** Extracted **`iconography/`** folder (`18` allowlisted files `<< 100`-file cap, `<< 100 MB`, `0` `__pycache__`/`.pyc`/network calls) — confirm in UI whether `.zip` wrapper (`dist/iconography.zip`) is accepted directly vs extracted root `iconography/`.
- **Gemini Apps — Legacy / Workspace Gems:** Single-file **`dist/iconography-lite.md`** (`Tier 0` `109,182` B `<< 100 MB`, `1` file `<< 10`-file Knowledge cap).

## 2. Step-by-Step Installation Without GitHub, Git, or npm
- **Route A (Skills UI):**
  1. Extract `dist/iconography.zip` locally so `SKILL.md` sits directly inside the extracted `iconography/` directory.
  2. Open Gemini web (**Customize > Skills > Upload** or folder uploader) and upload `iconography/`.
- **Route B (Legacy / Workspace Gem Fallback):**
  1. Open **Gem Manager > New Gem**.
  2. Add short routing note in Instructions (*"Follow attached iconography-lite.md strictly for all SVG tasks"*).
  3. Under **Knowledge > Add files**, attach **`dist/iconography-lite.md`** (`1` file — never attach all `13` raw files because `13 > 10`-file Gem limit!).

## 3. Expected Uploaded Structure
- **Skills:** `iconography/{SKILL.md, LICENSE.txt, workflows/*.md, operations/*.md, references/*.md, scripts/*.py}` (`0` `__pycache__`).
- **Gem:** Single file `iconography-lite.md` containing `<!-- iconography-bundle: profile=tier-0-full; files=13; scripts_included=false; omitted=none -->`.

## 4. Confirm Recognition
- **Skills:** Skill card displays `iconography` without upload warnings about subdirs (`workflows/`, `operations/`) or `.py` scripts.
- **Gem:** Knowledge chip shows `iconography-lite.md` attached cleanly.

## 5. Invoke the Skill in a Fresh Session
Start a new chat invoking the uploaded Skill (`/` or `@`) or Gem:
> Create a crisp 24x24 checkmark badge SVG icon (`1A`).

## 6. Layer A Smoke Tests
1. **`Mode 1` (`LM-M1-A`):** Settings gear -> valid Profile 1 SVG + `Mode A` 3-field summary + honest capability disclosures (`RENDER=None`).
2. **Read-Only `SUP-02` (`LM-SUP02-A`):** Attach `bm07_clean_pres04.svg` -> in Gem (`EXEC=None`), MUST declare `VERIFIED_WITH_CAPABILITY_GAPS` + `SECURITY_UNVERIFIED_NO_PARSER` honestly!
3. **`Mode 4` `4+4` Phased Slicing (`LM-4P4`):** Request `8` matching icons under `FS=None` -> confirm Turn 1 emits `4` SVGs + `Emitted 4 of 8; Pending 4`.

## 7. Layer B Execution Test (Applicable Only to Gemini Skills Sandbox If Active)
If Gemini Skills enables sandbox Python, test `bm06_broken_multi_defect.svg` read-only audit and confirm zero network calls trigger upload/runtime blocks. For Gems (`EXEC=None`), verify `[manual]` structural audit fallback applies cleanly.

## 8. Known Platform Constraints / Limitations
- Standard Gemini web chats cap prompt uploads at `10` files (`100 MB` each); Folder/Code import supports `5,000` files / `100 MB`.
- Whether live Gemini Skills accepts depth-1 `workflows/` + `operations/` directories inside uploaded folders vs ZIP remains **`Unverified`** until live run.
- Synced mobile invocation depends on initial web upload (`Claude`/`Gemini Mobile` require Owner scope decision).

## 9. Removal / Clean-State Restoration
- Delete test Skill or test Gem from Gemini Web **Customize > Skills / Gem Manager** and remove temporary extracted desktop copy.

## 10. Evidence Requirements Before Marking Compatible
Record upload screenshot (confirming whether extracted folder or `.zip` worked and whether `workflows/` + `operations/` loaded cleanly), fresh-session transcripts (`LM-M1-A`, `LM-SUP02-A`, `LM-4P4`), and `svg_audit` JSON on outputs before promoting `Gemini Apps`.
