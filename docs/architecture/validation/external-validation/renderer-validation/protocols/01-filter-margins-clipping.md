# Focused Protocol 01 — Filter Margins, Blur Bounds & Clipping (`ENG-10`, `ENG-11`, `BM-06a`, `BM-10a`)

## Objective
Verify that `<filter>` definitions satisfy `width`/`height`/`x`/`y >= 3 * stdDeviation + |dx|/|dy|` padding with `color-interpolation-filters="sRGB"` without bounding-box edge clipping, and contrast positive controls against intentionally clipped defective controls.

## Target Fixtures
1. **Clean Primary (`Profile 2` `feDropShadow` + `<mask>`):** `tests/fixtures/clean/bm10_profile2_filtered.svg`
2. **Clean Supplemental (explicit `<feGaussianBlur>` + `<feOffset>` + `<feMerge>`):** `renderer-validation/fixtures/rgap_02_blur_3sigma_filter.svg`
3. **Defective Negative Control (tight `-5%..110%` clip + `stdDeviation=6, dx=4`):** `tests/fixtures/clean/bm06_broken_multi_defect.svg`

## Execution Commands
Run across each candidate renderer (`resvg`, `rsvg-convert`, `inkscape`, headless `chromium`):
```bash
<renderer> tests/fixtures/clean/bm10_profile2_filtered.svg -> /tmp/p01_bm10.png
<renderer> docs/architecture/validation/external-validation/renderer-validation/fixtures/rgap_02_blur_3sigma_filter.svg -> /tmp/p01_rgap02.png
<renderer> tests/fixtures/clean/bm06_broken_multi_defect.svg -> /tmp/p01_bm06_broken.png
```

## Verification Checks
1. **`bm10_profile2_filtered.svg` & `rgap_02_blur_3sigma_filter.svg`:**
   - Outer pixels near canvas border decay smoothly to `alpha = 0` **before** reaching `x`/`y` filter region boundaries (no hard rectangular shadow cutoffs).
   - Masked blue circle inside `bm10_profile2_filtered.svg` preserves rounded corner mask cleanly.
   - `feGaussianBlur` + `feOffset` shadow tint matches `#0F172A` opacity curve (`sRGB` gamma intact, not washed out in `linearRGB`).
2. **`bm06_broken_multi_defect.svg`:** Visually confirms Defect #2 hard rectangular clipping on `#filtered-card` shadow (establishing contrast for `BM-06a` post-repair validation).
3. **`RENDER=Limited` Check (`BM-12f`):** If an engine ignores `feDropShadow` / `feGaussianBlur`, record `Limited` filter-drop behavior and confirm source SVG passes `svg_audit.py` cleanly unchanged.
