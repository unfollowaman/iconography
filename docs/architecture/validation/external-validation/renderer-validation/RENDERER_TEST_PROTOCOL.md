# ICONOGRAPHY — Qualified SVG Renderer Execution Protocol (`EXEC-03`, `VER-03`, `VER-04`)

**Objective:** Qualify real external SVG renderers, record visual fidelity and capability downgrades (`SpecCompliant` vs `Limited` vs `UNSUPPORTED_BY_RENDERER`), and close visual verification dependencies across `BM-02`, `BM-03`, `BM-04c`, `BM-05`, `BM-06`, `BM-10`, `BM-11f`, and `BM-12b,c,f`.

---

## 1. Candidate Renderers & Exact Invocation Commands

Ensure output PNGs preserve true alpha transparency (RGBA, transparent canvas) unless testing explicit `#FFFFFF` (light) and `#0F172A` (dark) backdrop contrast passes.

### A. `resvg` (Recommended Primary CLI Engine)
```bash
resvg --version
# Basic transparent RGBA render at native viewBox size:
resvg <input.svg> /tmp/render_resvg_native.png
# Min-render-size legibility pass (e.g., 16px) & high-res pass (256px):
resvg --width 16 --height 16 <input.svg> /tmp/render_resvg_16.png
resvg --width 256 --height 256 <input.svg> /tmp/render_resvg_256.png
```
*(Offline advantage: `resvg` does not fetch external HTTP/HTTPS resources by default.)*

### B. `rsvg-convert` (`librsvg`)
```bash
rsvg-convert --version
rsvg-convert --format=png --output=/tmp/render_rsvg_native.png <input.svg>
rsvg-convert --width=256 --height=256 --format=png --output=/tmp/render_rsvg_256.png <input.svg>
# With explicit light/dark backdrop test:
rsvg-convert --background-color="#0F172A" --format=png --output=/tmp/render_rsvg_dark.png <input.svg>
```

### C. `inkscape` (Batch / GUI-Free CLI)
```bash
inkscape --version
inkscape <input.svg> --export-type=png --export-filename=/tmp/render_inkscape_native.png --export-background-opacity=0
inkscape <input.svg> --export-type=png --export-width=256 --export-filename=/tmp/render_inkscape_256.png
```

### D. Headless `chromium` / `google-chrome` (Strict Offline Flags)
Wrap the SVG inside a local temporary HTML harness (`data:` avoided — use local `file://` or explicit isolated temp page with `--proxy-server="direct://"` / `--host-resolver-rules="MAP * ~NOTFOUND, EXCLUDE localhost"` so **zero** outbound DNS/network requests can occur):
```bash
chromium --version
chromium --headless --disable-gpu --no-sandbox \
  --host-resolver-rules="MAP * ~NOTFOUND" \
  --screenshot=/tmp/render_chromium.png \
  --window-size=256,256 \
  file:///tmp/render_wrapper.html
```

### E. Optional Python `cairosvg` Check (`NOT_QUALIFIED` Until Proven)
```bash
python3 -B -c "import cairosvg; print(cairosvg.__version__); cairosvg.svg2png(url='tests/fixtures/clean/bm05_canonical_shield.svg', write_to='/tmp/render_cairo.png')"
```
*(Verify known gaps: SVG 2 bare `href`, CSS `var()`, filters, and RTL shaping often fail or degrade in CairoSVG — classify `RENDER = Limited` if partial.)*

---

## 2.Mandatory Pre-Render Security Rule (`SAFE-01..05`)

1. **Never pass an unaudited/untrusted SVG directly to a browser/DOM renderer or `inkscape`.**
2. Run `python3 -B iconography/scripts/svg_audit.py check --workspace-root . <file.svg> --json` first:
   - If `HAZARD_DETECTED` or `DEFECTS_AND_HAZARDS`: generate an isolated `[sanitized-copy]` via `svg_preview_sanitize.py sanitize-preview` and render **only** that sanitized temp output (`BM-07c`, `BM-11c`).
   - If `BLOCKED_PRECONDITION` (`DTD_FORBIDDEN`, `CIRCULAR_REFERENCE`, `TYPE_MISMATCH`): abort rendering (`BM-11a,b,e`).

---

## 3. Qualification Verdict Criteria (`EXEC-03`)

| Test Result Across Protocols `01`–`05` + Clean Corpus | Qualification Classification | Permitted Outcome States (`VER-03`/`VER-04`) |
| :--- | :---: | :--- |
| Exits `0` on clean SVGs, passes filter margins, clip/mask, radial/pattern, alpha, `currentColor`, CSS `var()`/`<style>`, RTL shaping, and `<use href>` cleanly with non-empty RGBA PNGs | **`SpecCompliant`** | Full `rendered` + `visually-inspected` claims when `VISION=ClosedLoop` inspects outputs |
| Renders base geometry cleanly (`rc=0`) but drops/degrades `<filter>`, `<mask>`, `<text>` fonts, `var()`, or bare `href` | **`Limited`** | Must declare `[RENDER=Limited]` + unaffected source preservation (`BM-12f`) |
| Exits non-zero (`rc!=0`), lacks SVG decode delegate (like container `ImageMagick 6.9.11-60`), or produces corrupt/empty output on valid `bm05_canonical_shield.svg` | **`UNSUPPORTED_BY_RENDERER` (`None` equivalent)** | Disqualified; emit `[RENDER=None]` and never treat as rendered |

---

## 4. Visual Comparison & Unratified Threshold Notice (`BM-02`)

- Render outputs at native viewBox size, minimum target size (`16px` for UI icons), and `256px` supersampled resolution over light (`#FFFFFF`), dark (`#0F172A`), and alpha-checkerboard views.
- Confirm bounding pixels are non-empty (`min/max RGB/A` variance > 0), strokes are non-clipped, and cutouts show true alpha holes.
- **`NOT_YET_RATIFIED` Gate (`BM-02`):** Do not invent or enforce an unratified numerical SSIM cutoff (`BM-02.pixel_ssim_cutoff = NOT_YET_RATIFIED`). Record any measured SSIM score purely as observational evidence alongside human visual sign-off.
