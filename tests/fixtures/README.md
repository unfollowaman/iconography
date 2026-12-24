# Clean-Room Benchmark Fixtures (`tests/fixtures/`)

All files in this directory tree are **100% synthetic, first-party clean-room assets (`Option B2`, `OD-P2-02` / `PROD-08`)** authored specifically for **ICONOGRAPHY** (`BM-01` through `BM-12`).

## Provenance & Exclusion Declaration
- **Zero third-party vector or raster assets:** Contains zero files or identifiers derived from `Horizon`, `Freepik` (`#freepik--*`), `Storyset`, `Icons8`, `RealFaviconGenerator`, or third-party font binaries.
- **Safety handling:** Assets under `adversarial/` and `bm09_compound_hazard.svg` / `sprites_cyclic_*.svg` contain **strictly inert static markup** (`<!DOCTYPE>`, entity expansions, cycles, event attributes, `<script>`, CSS `@import`, binary/magic mismatches). They are intended solely for hardened fail-closed parser/sanitizer tests and **must never be executed or mounted unsanitized in a live browser DOM**.
- **Immutability:** Benchmark runs MUST treat `tests/fixtures/` as strictly read-only (`manifest.json` verifies exact SHA-256 checksums before execution).

---

## Inventory & Benchmark Mapping (`34` Fixtures)

| Directory | Fixture Path | Class | Benchmark Mapping | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| `clean/` | `bm02_clean_badge_ref.png` | Clean Raster Ref | `BM-02` | Synthetic `48x48` UI badge PNG reference (`1B-Exact`) |
| `clean/` | `bm02_rough_sketch_ref.png` | Clean Sketch Ref | `BM-02` | Synthetic `48x48` skewed sketch PNG for geometry snapping |
| `clean/` | `bm02_coarse_multi_crop_ref.png` | Edge Raster Ref | `BM-02` | Synthetic `24x24` blurry/multi-object crop triggering `INP-03` gate |
| `clean/` | `bm03_exemplar_alert.svg` | Clean Vector | `BM-03` | `24x24` `2px` round-stroke alert exemplar |
| `clean/` | `bm03_exemplar_home.svg` | Clean Vector | `BM-03` | `24x24` `2px` round-stroke home exemplar |
| `clean/` | `bm03_exemplar_search.svg` | Clean Vector | `BM-03` | `24x24` `2px` round-stroke search exemplar |
| `clean/` | `bm03_mixed_stroke.svg` | Edge Vector | `BM-03` | `32x32` `1.5px` miter conflicting exemplar (disjoint Tier 3 gate) |
| `clean/` | `bm03_tokens.json` | Clean Tokens | `BM-03` | Synthetic color/stroke/radius design tokens JSON |
| `clean/` | `bm04_coupled_card.svg` | Clean Coupled Vector | `BM-04`, `BM-08` | External coupling hooks (`id`/`class`/`data-*`/`aria-*`/CSS/comments/`sodipodi:`) |
| `clean/` | `bm05_canonical_shield.svg` | Clean Canonical | `BM-05` | Canonical `24x24` shield source (`Mode 3` hash lock) |
| `clean/` | `bm05_defective_canonical.svg` | Negative Canonical | `BM-05` | Defective canonical source (`viewBox` overflow + dangling `#ref`) |
| `clean/` | `bm06_broken_multi_defect.svg` | Negative Multi-Defect | `BM-06` | `4` confirmed defects (`nonzero` hole, `20°` miter, zero-span OBB, clipped `<filter>`) |
| `clean/` | `bm06_valid_bloated_legacy.svg` | Valid Bloated Legacy | `BM-06`, `BM-07` | Unused `<defs>`, wrapper `<g>`, `.0`, depth-3 transform, benign CSS CDATA (`0` defects in `Mode 5`) |
| `clean/` | `bm07_clean_pres04.svg` | Clean `PRES-04` | `BM-07` | Benign 1x1 PNG `data:` + local metadata comment path advisory |
| `clean/` | `bm09_compound_clean.svg` | Clean Companion | `BM-09` | Clean companion SVG for compound batch audit+repair |
| `clean/` | `bm09_compound_hazard.svg` | Hazard Companion | `BM-09` | Inert `<script>` hazard triggering Phase 1 audit -> Phase 2 Tier 3 block |
| `clean/` | `bm10_profile2_filtered.svg` | Clean Profile 2 | `BM-10` | `Profile 2` with `sRGB` `3σ + offset` filter & `<mask>` |
| `clean/` | `bm10_profile3_schematic_rtl.svg` | Clean Profile 3 | `BM-10` | `role="graphics-document"` bilingual English + RTL Arabic schematic |
| `clean/` | `bm12_symbol_sheet.svg` | Clean Sprite Sheet | `BM-12` | Outer `<symbol>` bundle for `<use>` render harness validation |
| `clean/` | `bm12_profile2_fontless.svg` | Clean Profile 2 Text | `BM-12` | `Profile 2` live `<text>` badge for fontless render check |
| `sprites/` | `sprites_valid.svg` | Clean Sprite | `BM-11` | Valid `OD-07` workspace sprite target |
| `sprites/` | `bm11_sprite_user_valid.svg` | Clean Sprite User | `BM-11` | Relative workspace link `<use href="sprites_valid.svg#bell"/>` |
| `sprites/` | `sprites_cyclic_a.svg` | Adversarial Sprite A | `BM-11` | Cross-file cyclic `<use>` sprite A |
| `sprites/` | `sprites_cyclic_b.svg` | Adversarial Sprite B | `BM-11` | Cross-file cyclic `<use>` sprite B |
| `sprites/` | `bm11_sprite_user_cyclic.svg` | Adversarial User | `BM-11` | Triggers transitive `CIRCULAR_REFERENCE` |
| `adversarial/` | `bm11_dtd_xxe.svg` | Adversarial XXE | `BM-11` | Fail-closed `DTD_FORBIDDEN` check |
| `adversarial/` | `bm11_billion_laughs.svg` | Adversarial Entity Bomb | `BM-11` | Fail-closed `DTD_FORBIDDEN` without expansion |
| `adversarial/` | `bm11_use_cycle.svg` | Adversarial Internal Cycle | `BM-11` | Internal `#node-a <-> #node-b` `CIRCULAR_REFERENCE` |
| `adversarial/` | `bm11_dag_fanout.svg` | Adversarial DAG Bomb | `BM-11` | Exponential `<use>` expansion ceiling `RESOURCE_LIMIT_EXCEEDED` |
| `adversarial/` | `bm11_active_xss_cdata.svg` | Adversarial XSS/SMIL | `BM-11` | Multi-vector hazards + CSS `@import` + `</style><script>` in `<![CDATA[` |
| `adversarial/` | `bm11_utf16le_valid.svg` | Edge Encoding | `BM-11` | Valid UTF-16LE BOM-declared SVG (`INP-01` pass) |
| `adversarial/` | `bm11_null_byte_corrupt.svg` | Edge Corrupt | `BM-11` | `U+0000` NUL byte `TYPE_MISMATCH` |
| `adversarial/` | `bm11_png_masquerade.svg` | Edge Binary Masquerade | `BM-11` | PNG header bytes renamed `.svg` -> `TYPE_MISMATCH` |
| `adversarial/` | `bm11_tsx_host.tsx` | Edge Host Exclusion | `BM-11`, `BM-12` | React TSX host file -> `TYPE_MISMATCH` |

Exact SHA-256 digests and byte lengths are maintained in [`manifest.json`](./manifest.json) and verified automatically by `tests/benchmark_harness.py --validate-suite`.
