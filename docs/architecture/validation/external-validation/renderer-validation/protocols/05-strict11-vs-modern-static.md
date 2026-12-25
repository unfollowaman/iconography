# Focused Protocol 05 — `Strict SVG 1.1` vs `Modern Static` & Degraded Engine Behavior (`ENG-08`, `ENG-16`, `OD-04`, `BM-12f`)

## Objective
Validate visual parity and graceful fallback degradation across `Strict SVG 1.1` (`xlink:href`, static hex `#RRGGBB`) vs `Modern Static` (bare `href`, CSS `var(--tok, #hex)` with static fallback) and document exact `RENDER=Limited` outcomes.

## Target Fixtures
1. **Pair A — Strict 1.1 Baseline:** `renderer-validation/fixtures/rgap_06_strict11_xlink.svg` (`xmlns:xlink`, `xlink:href`, static `#2563EB`)
2. **Pair B — Modern Static Baseline:** `renderer-validation/fixtures/rgap_06_modern_static.svg` (bare `href`, `var(--accent-bg, #2563EB)`)
3. **CSS Cascade + Var:** `tests/fixtures/clean/bm04_coupled_card.svg` (`var(--badge-bg, #1D4ED8)` via `#outer-frame.badge-surface`)
4. **Supplemental Pattern/ClipPath/Radial:** `renderer-validation/fixtures/rgap_01_radial_pattern_clip.svg`

## Verification Matrix Across Renderers
Run Pairs A and B plus `bm04_coupled_card.svg` and `rgap_01_radial_pattern_clip.svg` on each available renderer:

| Check Item | Expected Under `SpecCompliant` Renderer | Expected Under Legacy / `RENDER=Limited` Renderer | Contract Rule (`OD-04` / `ERR-02`) |
| :--- | :--- | :--- | :--- |
| **`rgap_06_strict11_xlink.svg`** | Renders `#2563EB` pill cleanly (`CLEAN` under `--baseline strict11`) | Renders `#2563EB` pill cleanly | `Strict 1.1` baseline guarantees broadest legacy portability |
| **`rgap_06_modern_static.svg`** | Identical visual output to Pair A (`#2563EB` via fallback `#2563EB`) | May drop shape if SVG 2 bare `href` unsupported, or drop fill if `var()` unsupported | Valid under `--baseline modern`; never silently strip `var()`/`.css` on user asset without disclosure (`ERR-02`) |
| **`bm04_coupled_card.svg`** | Renders `#1D4ED8` outer card + `#FFFFFF` circle | If CSS specificity/custom properties dropped -> falls back to `#93C5FD` or black fill | Visually flags legacy CSS cascade vs custom-property support |
| **`rgap_01_radial_pattern_clip.svg`** | Crisp negative-`viewBox` grid pattern + radial gradient inside rounded `<clipPath>` | Flags missing `<pattern>`/`<clipPath>` support if `RENDER=Limited` | Classifies engine accurately under `EXEC-03` |
