# Focused Protocol 03 — `<symbol>` & `<use href="#id"/>` Sprite Referencing (`ENG-02`, `OD-07`, `BM-11f`, `BM-12c`)

## Objective
Verify isolated `<symbol>` sprite rendering (`[<symbol>-harness]` scope waiver) vs standalone sprite-sheet blank output, plus workspace-relative cross-file sprite `<use href="sprites_valid.svg#..."/>` resolution under compliant engines.

## Target Fixtures
1. **Golden Outer Symbol Sheet (Expected Blank Standalone Render):** `tests/fixtures/clean/bm12_symbol_sheet.svg` (`[<symbol>-harness]` required for visual verify!)
2. **Supplemental Consumer Harness:** `renderer-validation/fixtures/rgap_03_use_symbol_harness.svg` (tests `<symbol id="badge-mark">` instantiated twice via `<use href="#badge-mark"/>`)
3. **Cross-File Workspace Sprite Pair (`OD-07`):**
   - `tests/fixtures/sprites/bm11_sprite_user_valid.svg` -> references `sprites_valid.svg#bell`
   - Control negative: `tests/fixtures/sprites/bm11_sprite_user_cyclic.svg` -> blocked pre-render by `svg_audit.py` (`CIRCULAR_REFERENCE`, `rc=3`)

## Execution Harness (`bm12_symbol_sheet.svg`)
Construct a temporary read-only consumer harness in `/tmp/sym_harness.svg` wrapping each symbol ID from `bm12_symbol_sheet.svg` (never mutating `tests/fixtures/clean/bm12_symbol_sheet.svg`):
```xml
<svg xmlns="http://www.w3.org/2000/svg" width="96" height="48" viewBox="0 0 96 48">
  <use href="<ABS_OR_REL_PATH_TO>/bm12_symbol_sheet.svg#icon-check" x="0" y="0" width="48" height="48"/>
</svg>
```
*(Test also inline copied `<defs><symbol .../></defs><use href="#..."/></svg>` inside the temp harness for renderers that disallow external file `<use>` under security policies!)*

## Verification Checks
1. Rendering `bm12_symbol_sheet.svg` directly produces an empty/transparent canvas (expected per `VER-03` `<symbol>` waiver; never flag as bug without `<use>` harness).
2. Rendering `rgap_03_use_symbol_harness.svg` and `/tmp/sym_harness.svg` produces crisp visible vector marks (`[rendered]` qualified with `[<symbol>-harness]`).
3. Rendering `bm11_sprite_user_valid.svg` with cwd inside `tests/fixtures/sprites/` resolves `sprites_valid.svg#bell` cleanly in engines supporting local relative SVG 2 `<use href>` — or records exact `[external-sprite-waived-rendered]` gap if engine sandbox forbids cross-file `<use>`.
4. `bm11_sprite_user_cyclic.svg` MUST already fail `svg_audit.py` (`rc=3`) before any renderer runs.
