# ICONOGRAPHY — Qualified SVG Renderer Validation Package (`Workstream B`)

**Purpose:** Self-contained external validation package for testing `SpecCompliant` vs `Limited` SVG renderers (`resvg`, `rsvg-convert`, `inkscape`, headless `chromium`, and optional `cairosvg`) across all `18` ICONOGRAPHY SVG feature axes without touching immutable baseline fixtures or ratifying unapproved cutoffs.

---

## 1. Current Container Renderer Inventory (`2026-12-25`)

| Renderer Candidate | Container Status | Qualification Result | Evidence |
| :--- | :--- | :---: | :--- |
| **`resvg`** | Absent | **`BLOCKED`** *(not installed)* | `shutil.which("resvg") == None` |
| **`inkscape`** | Absent | **`BLOCKED`** *(not installed)* | `shutil.which("inkscape") == None` |
| **`rsvg-convert` (`librsvg`)** | Absent | **`BLOCKED`** *(not installed)* | `shutil.which("rsvg-convert") == None` |
| **Headless `chromium` / `google-chrome`** | Absent | **`BLOCKED`** *(not installed)* | `shutil.which("chromium") == None` |
| **`cairosvg`** | Absent | **`BLOCKED`** *(not installed)* | Not installed in Python environment |
| **`/usr/bin/convert` (`ImageMagick 6.9.11-60 Q16 x86_64`)** | Present | **`UNSUPPORTED_BY_RENDERER` / Disqualified** | Live run `convert -background none tests/fixtures/clean/bm05_canonical_shield.svg /tmp/im_probe.png` exited `rc=1` (`delegate failed 'rsvg-convert'`, `no decode delegate for SVG`) |

> **Important Distinction (`VER-02` vs `VER-03` / `VER-04`):** Python Expat structural parsing (`iconography/scripts/svg_audit.py`) validates XML, security hazards, geometry ceilings, and schema compliance **without** rendering pixels. Passing `svg_audit.py` NEVER qualifies a renderer or substitutes for pixel rasterization (`RENDER = SpecCompliant`).
> **Threshold Boundary (`NOT_YET_RATIFIED`):** `tests/cases/BM-02.json` retains `pixel_ssim_cutoff = NOT_YET_RATIFIED`. Record exact SSIM/visual comparisons during external runs without claiming a ratified pass cutoff unless explicitly approved by the Owner.

---

## 2. Contents

- [`FIXTURE_COVERAGE_MATRIX.md`](./FIXTURE_COVERAGE_MATRIX.md) — Maps all `34` golden B2 fixtures (`tests/fixtures/`) + `7` supplemental synthetic cleanroom gap fixtures (`./fixtures/`) across all `18` SVG feature dimensions.
- [`RENDERER_TEST_PROTOCOL.md`](./RENDERER_TEST_PROTOCOL.md) — End-to-end execution commands (`resvg`, `rsvg-convert`, `inkscape`, headless `chromium`), `--no-network` containment rules, multi-backdrop/multi-size checks, and `EXEC-03` qualification verdict rules.
- [`fixtures/`](./fixtures/) — `7` minimal `svg_audit.py`-clean supplemental SVGs closing renderer feature gaps (`radialGradient`, `<pattern>`, `<clipPath>`, non-zero `viewBox`, explicit `<feGaussianBlur>` + `<feOffset>`, `<use href="#id"/>` symbol harness, `currentColor`/alpha overlap, bilingual RTL Arabic, and `Strict 1.1` vs `Modern Static` pair) without disturbing the locked `34/34` baseline.
- **Focused Protocols (`protocols/`):**
  1. [`protocols/01-filter-margins-clipping.md`](./protocols/01-filter-margins-clipping.md)
  2. [`protocols/02-rtl-arabic-shaping.md`](./protocols/02-rtl-arabic-shaping.md)
  3. [`protocols/03-use-href-referencing.md`](./protocols/03-use-href-referencing.md)
  4. [`protocols/04-alpha-transparency-integrity.md`](./protocols/04-alpha-transparency-integrity.md)
  5. [`protocols/05-strict11-vs-modern-static.md`](./protocols/05-strict11-vs-modern-static.md)
