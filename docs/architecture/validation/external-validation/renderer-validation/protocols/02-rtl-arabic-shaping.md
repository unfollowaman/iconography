# Focused Protocol 02 — RTL Arabic Text Shaping & Bilingual Font Fallback (`ENG-13`, `BM-10b`, `BM-12f`)

## Objective
Verify connected Arabic ligature shaping (`xml:lang="ar"`, `direction="rtl"`), vertical centering (`dy="0.35em"` without unsupported `dominant-baseline`), clearances (`>= 20% H / >= 25% V`), and graceful font fallback disclosures on fontless environments (`BM-12f`).

## Target Fixtures
1. **Golden Bilingual Schematic (`Profile 3`):** `tests/fixtures/clean/bm10_profile3_schematic_rtl.svg` (`Gateway` + `الخادم`)
2. **Supplemental Multi-Word RTL Bilingual (`Profile 3`):** `renderer-validation/fixtures/rgap_05_rtl_arabic_bilingual.svg` (`Status: Verified Vector` + `بوابة الشبكة الآمنة`)
3. **Fontless Live `<text>` Probe (`Profile 2`):** `tests/fixtures/clean/bm12_profile2_fontless.svg`

## Pre-Run Host Font Check
On POSIX hosts, capture exact Arabic font availability cleanly before rendering:
```bash
fc-list :lang=ar family style | sort -u
```
*(Note: Offline Linux container verified `Noto Sans Arabic`, `Noto Naskh Arabic`, `Noto Kufi Arabic`, `Noto Nastaliq Urdu`, `DejaVu Sans`, `Unifont` installed.)*

## Verification Checks
1. **Connected Cursive Shaping:** Arabic words (`الخادم` and `بوابة الشبكة الآمنة`) render right-to-left with properly joined medial/final glyphs — **never** disconnected isolated glyphs or reversed left-to-right characters (`م د ا خ ل ا`).
2. **Box Clearances:** Both English and Arabic `<tspan>` labels sit cleanly inside their rounded `<rect>` boxes with zero border collision or overlap.
3. **Fontless Degradation Probe (`BM-12f`):** Strip/hide fonts or invoke a fontless environment probe; verify `bm12_profile2_fontless.svg` degrades visibly (missing-glyph boxes or system sans fallback) while confirming `SPECIFICATION.md` leaves the `<text>` markup intact with explicit font-substitution uncertainty disclosure.
