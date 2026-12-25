# Focused Protocol 04 — Alpha Channel, Opacity Composition & True Cutouts (`VIS-04`, `ENG-12`, `BM-06a`)

## Objective
Verify genuine RGBA alpha preservation (zero accidental opaque white canvas flattening), `fill-opacity`/`stroke-opacity`/`opacity` compositing, `currentColor` inheritance, and true cutout holes (`nonzero` opposite-winding / `evenodd`).

## Target Fixtures
1. **Supplemental Alpha & `currentColor`:** `renderer-validation/fixtures/rgap_04_alpha_currentcolor.svg`
2. **Golden `PRES-04` Raster Share + Transparency:** `tests/fixtures/clean/bm07_clean_pres04.svg`
3. **Golden Defective Hole Negative Control:** `tests/fixtures/clean/bm06_broken_multi_defect.svg` (`#hole-defect` solid fill bug)

## Execution Checks
Render each file both:
1. **Transparent RGBA PNG** (`--background-opacity=0` / transparent default).
2. **Composited onto Light (`#FFFFFF`) and Dark (`#0F172A`) / Checkerboard Backdrops.**

Inspect PNG pixel alpha channel using a one-line stdlib `struct`/`zlib` PNG check or Pillow/ImageMagick on the *already-rendered PNG*:
```python
# Quick stdlib RGBA PNG verification note: confirm background corner pixel RGBA == (0, 0, 0, 0)
```

## Verification Checks
1. **Transparent Background:** Corner pixels outside geometry in transparent RGBA PNG have `alpha == 0` (never flattened onto opaque white `#FFFFFFFF`).
2. **`rgap_04_alpha_currentcolor.svg`:** Center disc (`fill-opacity: 0.35`), overlapping `#2563EB` `opacity: 0.5` square, and `#0F766E` inherited `currentColor` stroke blend visibly in alpha-blended overlap zones without clipping or black premultiplication halos.
3. **`bm06_broken_multi_defect.svg`:** Confirms `#hole-defect` inner square renders solid dark instead of transparent cutout — confirming defect visibility before `Mode 5` repair (`BM-06a`).
