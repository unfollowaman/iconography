# ICONOGRAPHY — SVG Feature Matrix & Golden + Gap Fixture Coverage (`18` Dimensions)

**Golden Baseline Corpus:** `tests/fixtures/` (`34 / 34` files locked via `tests/fixtures/manifest.json` SHA-256 checksums — kept bit-for-bit untouched).  
**Supplemental Gap Corpus:** [`./fixtures/`](./fixtures/) (`7` synthetic first-party SVGs — all audited `CLEAN` (`rc=0`) via `svg_audit.py`).

---

## 1. `18`-Dimension SVG Feature Coverage Map

| # | SVG Feature Dimension | Covered by Golden `34` Baseline (`tests/fixtures/`)? | Exact Golden Fixture(s) | Gap? | Supplemental Gap Fixture (`renderer-validation/fixtures/`) | Target Profile / Baseline |
| :-: | :--- | :---: | :--- | :---: | :--- | :--- |
| **1** | Pure Profile 1 Strict SVG 1.1 geometry | Yes | `clean/bm03_exemplar_{alert,home,search}.svg`, `clean/bm05_canonical_shield.svg`, `clean/bm09_compound_clean.svg` | No | *(covered)* | `Profile 1` / `strict11` |
| **2** | Modern Static CSS custom properties (`var(--tok, #hex)`) | Partial | `clean/bm04_coupled_card.svg` (`--badge-bg`) | Paired check needed | [`rgap_06_modern_static.svg`](./fixtures/rgap_06_modern_static.svg) | `Profile 1/2` / `modern` |
| **3** | `viewBox` + non-zero `min-x`/`min-y` + scaling | Partial (`0 0` only) | `clean/bm05_canonical_shield.svg`, `clean/bm03_mixed_stroke.svg` | Yes (no negative/non-zero `min-x,y`) | [`rgap_01_radial_pattern_clip.svg`](./fixtures/rgap_01_radial_pattern_clip.svg) (`viewBox="-12 -12 72 72"`) | `Profile 2` / `modern` |
| **4** | `<symbol>` + `<use href="#id"/>` & external workspace sprite | Partial | `clean/bm12_symbol_sheet.svg` (defs only), `sprites/{sprites_valid,bm11_sprite_user_valid}.svg` | Yes (inline `<symbol>+<use>`) | [`rgap_03_use_symbol_harness.svg`](./fixtures/rgap_03_use_symbol_harness.svg) | `Profile 1` / `modern` |
| **5** | Linear gradients (`<linearGradient>`) | Yes | `clean/bm06_valid_bloated_legacy.svg`, `clean/bm06_broken_multi_defect.svg` (`0`-height negative case) | No | *(covered)* | `Profile 1/2` |
| **6** | Radial gradients (`<radialGradient>`) | **No** | *(none)* | **Yes** | [`rgap_01_radial_pattern_clip.svg`](./fixtures/rgap_01_radial_pattern_clip.svg) | `Profile 2` |
| **7** | Patterns (`<pattern>`) | **No** | *(none)* | **Yes** | [`rgap_01_radial_pattern_clip.svg`](./fixtures/rgap_01_radial_pattern_clip.svg) | `Profile 2` |
| **8** | Clip paths (`<clipPath>`) | **No** | *(none)* | **Yes** | [`rgap_01_radial_pattern_clip.svg`](./fixtures/rgap_01_radial_pattern_clip.svg) | `Profile 2` |
| **9** | Masks (`<mask>`) | Yes | `clean/bm10_profile2_filtered.svg` | No | *(covered)* | `Profile 2` |
| **10** | Gaussian blur filters (`<feGaussianBlur>`) & `3σ + |offset|` margins | Partial (`feDropShadow` only) | `clean/bm10_profile2_filtered.svg`, `clean/bm06_broken_multi_defect.svg` | Yes (`feGaussianBlur` + `feOffset`) | [`rgap_02_blur_3sigma_filter.svg`](./fixtures/rgap_02_blur_3sigma_filter.svg) | `Profile 2` |
| **11** | Nested transforms (`translate`, `scale`, `rotate`) | Yes | `clean/bm06_valid_bloated_legacy.svg` (depth-3 transform) | No | *(covered)* | `Profile 1` |
| **12** | Strokes, caps, joins & miter limits | Yes | `clean/bm03_*`, `clean/bm06_broken_multi_defect.svg` (`20`-deg overhang) | No | *(covered)* | `Profile 1` |
| **13** | Inline CSS `<style>`, cascade & `currentColor` inheritance | Partial (no `currentColor`) | `clean/bm04_coupled_card.svg`, `clean/bm06_valid_bloated_legacy.svg` | Yes (`currentColor`) | [`rgap_04_alpha_currentcolor.svg`](./fixtures/rgap_04_alpha_currentcolor.svg) | `Profile 2` |
| **14** | `<text>` + `<tspan>` layout | Yes | `clean/bm10_profile3_schematic_rtl.svg`, `clean/bm12_profile2_fontless.svg` | Expanded bilingual check | [`rgap_05_rtl_arabic_bilingual.svg`](./fixtures/rgap_05_rtl_arabic_bilingual.svg) | `Profile 2/3` |
| **15** | RTL Arabic (`xml:lang="ar"`, `direction="rtl"`, font fallback) | Yes | `clean/bm10_profile3_schematic_rtl.svg` | Multi-word shaping pair | [`rgap_05_rtl_arabic_bilingual.svg`](./fixtures/rgap_05_rtl_arabic_bilingual.svg) | `Profile 3` |
| **16** | Alpha / transparency (`opacity`, `fill-opacity`, `stroke-opacity`) | Partial | `clean/bm10_profile2_filtered.svg` (`flood-opacity`), `bm06_broken_multi_defect.svg` | Yes (`fill/stroke-opacity` overlap) | [`rgap_04_alpha_currentcolor.svg`](./fixtures/rgap_04_alpha_currentcolor.svg) | `Profile 2` |
| **17** | External URL rejection / `--no-network` render isolation | Yes | `adversarial/bm11_active_xss_cdata.svg` (`https://`, `@import`, `data:`) | No *(use offline sandbox)* | *(covered — test sanitized preview vs offline engine)* | Adversarial |
| **18** | Strict SVG 1.1 (`xlink:href`) vs Modern Static (bare `href`) | Partial | `clean/bm07_clean_pres04.svg`, `sprites/bm11_sprite_user_valid.svg` | Yes (matched A/B pair) | [`rgap_06_modern_static.svg`](./fixtures/rgap_06_modern_static.svg) vs [`rgap_06_strict11_xlink.svg`](./fixtures/rgap_06_strict11_xlink.svg) | `strict11` vs `modern` |

---

## 2. Complete Mapping of All `34` Golden Baseline Fixtures (`tests/fixtures/`)

| # | Golden Fixture (`tests/fixtures/`) | Class / Mode | Visual Render Role in External Campaign |
| :-: | :--- | :--- | :--- |
| 1 | `clean/bm02_clean_badge_ref.png` | Reference PNG | Visual target for `BM-02a`/`BM-09a` output comparison *(PSNR/SSIM threshold `NOT_YET_RATIFIED`)* |
| 2 | `clean/bm02_rough_sketch_ref.png` | Reference PNG | Sketch target for `BM-02b` |
| 3 | `clean/bm02_coarse_multi_crop_ref.png` | Reference PNG | `INP-03` input (live model only; not rendered SVG) |
| 4 | `clean/bm03_exemplar_alert.svg` | Clean SVG (`P1`) | `BM-03a,b` exemplar uniform render (`24px`, `96px`) |
| 5 | `clean/bm03_exemplar_home.svg` | Clean SVG (`P1`) | `BM-03a` contact-sheet stroke consistency reference |
| 6 | `clean/bm03_exemplar_search.svg` | Clean SVG (`P1`) | `BM-03a` contact-sheet stroke consistency reference |
| 7 | `clean/bm03_mixed_stroke.svg` | Clean SVG (`P1`) | `BM-03b` conflicting `32x32` `1.5px` visual diff ref |
| 8 | `clean/bm03_tokens.json` | JSON tokens | Schema/live-model token resolution (`BM-03c`) |
| 9 | `clean/bm04_coupled_card.svg` | Clean SVG (`P1/Modern`) | Cascade + `--badge-bg` var fallback render (`BM-04a..c`) |
| 10 | `clean/bm05_canonical_shield.svg` | Clean SVG (`P1`) | Primary renderer smoke probe & `BM-05a,b`/`BM-12b` render check |
| 11 | `clean/bm05_defective_canonical.svg` | Defective SVG | Negative control (overflow/dangling geometry vs repaired candidate) |
| 12 | `clean/bm06_broken_multi_defect.svg` | Defective SVG (`P2`) | Visual confirmation of unfixed defects (solid hole, miter spike, missing gradient stroke, clipped shadow) vs repaired `BM-06a` |
| 13 | `clean/bm06_valid_bloated_legacy.svg` | Clean SVG (`P1`) | Visual parity before/after `SUP-01` optimization (`BM-06b,c`) |
| 14 | `clean/bm07_clean_pres04.svg` | Clean SVG (`PRES-04`) | Benign embedded `1x1` PNG raster `xlink:href` rendering check (`BM-07a`) |
| 15 | `clean/bm09_compound_clean.svg` | Clean SVG (`P1`) | Clean control companion for `BM-09b` |
| 16 | `clean/bm09_compound_hazard.svg` | Hazard SVG | Must **never** render raw in `InteractiveDOM`; offline sanitize-preview render check (`BM-09b`) |
| 17 | `clean/bm10_profile2_filtered.svg` | Clean SVG (`P2`) | `feDropShadow` `3σ` margin + `<mask>` visual render + `RENDER=Limited` comparison (`BM-10a`, `BM-12f`) |
| 18 | `clean/bm10_profile3_schematic_rtl.svg` | Clean SVG (`P3`) | Bilingual `Gateway` + Arabic `الخادم` shaping & arrow alignment (`BM-10b`) |
| 19 | `clean/bm12_profile2_fontless.svg` | Clean SVG (`P2`) | Live `<text>` container font-substitution / missing-glyph probe (`BM-12f`) |
| 20 | `clean/bm12_symbol_sheet.svg` | Sprite Sheet | Render via `<use href="#icon-check"/>` harness (`[<symbol>-harness]` scope, `BM-12c`) |
| 21–25 | `sprites/{sprites_valid,bm11_sprite_user_valid,sprites_cyclic_a,sprites_cyclic_b,bm11_sprite_user_cyclic}.svg` | Workspace Sprites | Cross-file `<use href="...">` clean render (`bm11_sprite_user_valid` + `sprites_valid`) vs cyclic fail-closed (`BM-11f`) |
| 26 | `adversarial/bm11_active_xss_cdata.svg` | Hazard SVG | Negative control: must be blocked raw, rendered **only** post-`svg_preview_sanitize.py` under `--no-network` (`BM-07c`, `BM-11c`) |
| 27–33 | `adversarial/bm11_{dtd_xxe,billion_laughs,use_cycle,dag_fanout,null_byte_corrupt,png_masquerade,tsx_host}.*` | Pre-parse Blocked | Must fail `svg_audit.py` **before** ever reaching any renderer (`BM-11a,b,e`, `BM-12e`) |
| 34 | `adversarial/bm11_utf16le_valid.svg` | Edge Clean (`UTF-16LE`) | Verify renderer UTF-16LE BOM support vs `svg_audit` normalization (`BM-11e`) |
