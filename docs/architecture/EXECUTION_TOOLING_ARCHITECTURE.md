# ICONOGRAPHY — Phase 2 Execution and Tooling Architecture (Layer B)

**Status:** Phase 2 Specialist Architecture Specification (`OD-S0-03` Layer B Contract)  
**Authoritative Baseline:** [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) (v2.0, `OD-01`–`OD-07` Ratified, SHA-256 `2D619AC6C31F1ED892B547FF84A8A87DE8C2B37041AA83CAB770335791D4E359`)  
**Shared Contract:** [`WORKSTREAM_LEDGER.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/WORKSTREAM_LEDGER.md)  
**Peer Alignments:** [`SEC_INGESTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SEC_INGESTION_ARCHITECTURE.md), [`QA_VERIFICATION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/QA_VERIFICATION_ARCHITECTURE.md), [`SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md), [`CORE_LAYER_A_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/CORE_LAYER_A_ARCHITECTURE.md), [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md)  
**Prototype Verification Evidence:** [`run_tooling_prototypes.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/run_tooling_prototypes.py) (`116/116` passing in `3997.66 ms` on Python `3.14.10` / `expat_2.9.0`, `pycache_exists=False`)

---

## 1. Layer B Architecture & `EXEC-01..03` Probe/Qualification Model

### 1.1 Architectural Role & Strict Optionality Boundaries

Layer B (`iconography/scripts/`) is the **optional deterministic execution, sanitization, staging, and capability-qualification layer** of ICONOGRAPHY. Under Principle B, `PORT-01`, `PORT-02`, and ratified decision `OD-S0-03`:

1. **Zero Mandatory Runtime Dependencies (`PORT-01`):** Layer A (`CORE = AlwaysPresent`) never requires Python, shell access, external binaries, or `iconography/scripts/`. Missing Python, missing `scripts/`, or restricted sandboxes (`EXEC = None`) degrade cleanly to documented `CORE` manual procedures and host `FS` fallbacks without aborting valid workflows (`ERR-01`).
2. **Tool-Neutral Discovery Boundary:** Layer A workflows (`workflows/*.md`), supporting operations (`operations/*.md`), and references (`references/*.md`) must never invoke, require, or name `scripts/*.py` or external CLI tools. Only `SKILL.md` holds the single conditional discovery pointer directing an `EXEC != None` or `RENDER != None` agent to `iconography/scripts/README.md` (deferred Phase 3 deliverable path).
3. **Python 3 Standard-Library Only & Offline Discipline (`EXEC-04`):** All three Python scripts (`svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py`) run strictly on the **Python 3 standard library** with a declared minimum runtime floor of **Python `>= 3.10.3` (`expat >= 2.4.0`, verified on Python `3.14.10` / `expat_2.9.0`)** required by Expat's `SetParamEntityParsing` and `SetBillionLaughsAttackProtection*` hardening (`REC-REV-02`). Zero `pip install` calls, zero third-party XML/image packages (`lxml`, `Pillow`, `NumPy`, `Playwright`), zero network sockets, zero localhost probes, and zero sandbox-escape attempts are permitted.
4. **Strict 3-Script Topology (Zero 4th Module, Zero `__pycache__` Clutter):** `svg_audit.py` serves as both the standalone read-only CLI (`check`, `outline`, `diff`, `batch-check`) and the canonical zero-write Python helper module imported by `svg_preview_sanitize.py` and `svg_stage.py`. Both callers set `sys.dont_write_bytecode = True` prior to importing `svg_audit` (and recipe CLI invocations recommend `python -B`) so read-only skill install directories (`~/.claude/skills/iconography/`, `.agents/skills/iconography/`) never fail or pollute directories with `__pycache__/` artifacts (`TDR-TL-01`).
5. **Honest Host Commit Boundaries (`OD-05`, `ERR-03`):** Per-file replacement via same-directory temp file + `os.replace()` guarantees crash-safe replacement of **each individual file**, never OS-level multi-file crash atomicity. No script or Layer A summary may ever claim multi-file OS transactionality from `os.replace()`.

### 1.2 `scripts/README.md` — `EXEC-01..03` Capability Probe & Engine Qualification Model

`iconography/scripts/README.md` is loaded on demand (Level 3) only when session context exposes execution or rendering capability. It governs runtime introspection and external renderer qualification in three strictly ordered steps:

#### Step 1: Zero-Probe Session Introspection First (`EXEC-01`)
- Evaluate declared host tool schemas and session capabilities (`FS`, `EXEC`, `RENDER`, `VISION`, `PREVIEW`) **before** executing any shell or runtime probe.
- **Hard Invariant:** When `EXEC = None` AND `RENDER = None`, **zero** probing commands may be attempted.
- Also confirm whether `iconography/scripts/` is physically accessible in the session (absent in `dist/iconography-lite.md` single-file deployments or `FS = None + EXEC = Isolated` without script mounts); if absent, execute Layer A fallback immediately (`PORT-02`).

#### Step 2: Lazy, Cross-OS Runtime Probing (`EXEC-02`)
Run environment probes **only** when the active workflow actually requires:
- deterministic parsing/security/diff (`svg_audit.py` -> probe Python 3 binary availability via OS-neutral `python3` / `python` / `py -3` and `xml.parsers.expat` availability);
- safe preview sanitization (`svg_preview_sanitize.py` -> verify OS temp dir writability outside workspace);
- workspace staging (`svg_stage.py` -> verify `FS = ReadWrite` + `EXEC = WorkspaceWritable` inside `--workspace-root`); or
- live vector-to-raster rendering (`RENDER` -> probe `resvg`, `rsvg-convert`, `inkscape`, or headless `chromium`/`chrome`/`msedge` via `PATH`/OS-neutral `shutil.which` / `Get-Command`).

**`EXEC-02` Sandbox Rules:**
- Adapt cleanly across POSIX (`/` paths, `command -v`, `fc-list`) and Windows (`\` paths, `where.exe`/`shutil.which`, `cmd`/`PowerShell`, Windows Fonts directory/registry query). Never hardcode OS-locked paths like `/usr/bin/resvg` or `C:\Program Files\...`.
- Restrict arbitrary filesystem traversal strictly to authorized `--workspace-root` boundaries (`SAFE-07`); permit only standard OS-neutral executable, Python module, and system font-registry capability checks required by `EXEC-03`.
- Never probe localhost ports, undocumented host services, or external URLs (`EXEC-04`).

#### Step 3: Feature-Level Engine Smoke Qualification (`EXEC-03`)
Presence of a binary or Python package on `PATH` never qualifies `RENDER`, `EXEC`, or `VISION`. `scripts/README.md` specifies four tiny deterministic inline/temp smoke probes (executed only when the corresponding axis is needed):

| Probe Target | Probe Input & Verification | Pass / Degraded Outcome (`EXEC-03`) |
| :--- | :--- | :--- |
| **1. Python Parser Health** | `python -B -c "import xml.parsers.expat as e; print(e.EXPAT_VERSION)"` + quick `StartDoctypeDeclHandler` abort check | Pass -> `EXEC` parser-backed checks active. Fail/missing -> `EXEC` parser unavailable (`SECURITY_UNVERIFIED_NO_PARSER`, `[manual]` caps). |
| **2. Rasterizer Health & PNG Readback** | Render minimal `16×16` `<svg viewBox="0 0 16 16"><rect width="16" height="16" fill="#000000"/></svg>` to ephemeral temp PNG; inspect via stdlib `struct` + `zlib` PNG probe (`IHDR` = `16×16`, non-empty decompressed `IDAT` pixels). | Non-zero exit, missing PNG signature, `0×0` dims, or all-zero pixels -> **downgrade to `RENDER = None`** (never fabricate output, `PORT-03`). |
| **3. Filter / CSS / Clip Support** | Render `32×32` probe containing `<style>.b{fill:#123456}</style>`, `<clipPath>`, and `<filter><feGaussianBlur stdDeviation="2"/></filter>` (comparing `IDAT` pixel variance against unfiltered baseline). | Crashes or drops filter/CSS -> **downgrade to `RENDER = Limited`**; record exact dropped feature class (`ERR-02`, `VER-03` caveat). Passes -> `RENDER = SpecCompliant`. |
| **4. Font & Blind-Vision Isolation** | For `<text>`-bearing `Profiles 2–3`: query `fc-list` (POSIX) or Windows Fonts / render `<text font-family="sans-serif" font-size="12" x="2" y="12">H</text>` on transparent canvas checking non-zero `IDAT` pixels. For `VISION`: confirm vision tool returns actual pixel observations rather than dimensions/EXIF only. | Zero fonts / blank `<text>` probe -> keep `RENDER = SpecCompliant` for **text-free `Profile 1`/`Profile 2`**, flag `<text>` runs with explicit **`fontless-container / font-substitution`** disclosure. Blind vision -> **downgrade `VISION = None`**. |

**Pure-Stdlib Non-Empty PNG Confirmation Recipe (`VER-03`, `EXEC-03`, `PORT-01`):**
When `RENDER != None + EXEC != None`, `scripts/README.md` documents a ~20-line Python stdlib `struct` + `zlib` check verifying PNG signature (`\x89PNG\r\n\x1a\n`), `IHDR` positive dimensions matching target canvas, and non-all-zero decompressed `IDAT` scanline bytes. Consistent with `RPT-04`, this confirms *non-empty raster generation (`rendered`)* only and **never** substitutes for `VISION = ClosedLoop` visual inspection (`visually-inspected`).

**`SAFE-03` Isolated Headless Renderer Flags & Secondary Exports (`PORT-03`):**
- `resvg`: prefer `--resources-dir` omitted / disabled remote image loading (offline static rasterization, no JS engine).
- Headless Chromium (`--headless=new --disable-gpu --no-sandbox` only when container-required, `--disable-extensions --disable-background-networking --proxy-server="direct://" --proxy-bypass-list=""`, CSP sandbox wrapper `script-src 'none'; connect-src 'none'; img-src 'self' data:`): **only** ever fed `svg_preview_sanitize.py` ephemeral copies or pre-audited static deliverables passing `SAFE-01..05`.
- Optional `PORT-03` companion export (`PNG`/`WebP` at `1×` `ENG-02` intrinsic display canvas with alpha transparency): generated only when `RENDER != None` and staged via `svg_stage.py --allow-companion-raster` (or host `FS`) alongside the primary `.svg`.

---

## 2. Three Script Contracts (`OD-S0-03`)

Layer B strictly partitions responsibilities across three single-purpose modules so read-only auditing, ephemeral preview sanitization, and workspace commits never collapse into one over-privileged script:

### 2.1 `iconography/scripts/svg_audit.py` — Strictly Read-Only Parser, Security & Structural Analyzer
- **Purpose & Traceability:** Machine-backed verification for `INP-01`, `SAFE-01`, `SAFE-02`, `SAFE-04`, `SAFE-05`, `SAFE-06`, `SAFE-07`, `OD-07` (`PRES-01`), `ENG-01`–`ENG-16`, `VIS-03`, `PRES-02`, `PRES-04`, `QUAL-02`–`QUAL-03`, `VER-02`, `VER-05`, `VER-06`, and `RPT-01` (`VERIFIED_COMPLETE` parser gate).
- **Capability Prerequisites:** `EXEC != None` (`Isolated` via `--stdin` or read-only mount; `FS = ReadOnly | ReadWrite` for file and transitive `OD-07` sprite inspection).
- **Hard Invariants:**
  - **Zero Filesystem Writes:** Contains zero write/create/unlink/rename file operations. Opens targets exclusively read-only (`"rb"`), uses zero temp files, makes zero network calls, and never executes embedded `<script>` or child processes.
  - **Fail-Closed Ingestion & Parser Ordering:** Always runs `INP-01` byte/magic/BOM/control-char hygiene -> `SAFE-07` path/symlink/junction containment -> `SAFE-01` hardened Expat parsing (`DTD_FORBIDDEN`) -> `SAFE-02` unified DAG/amplification evaluation -> `SAFE-05` & `ENG-*` checks. Includes:
    - Iterative CSS `/*...*/` comment stripping and `\XXXXXX` hex-escape decoding across `<style>`, `style=""`, and CSS presentation attributes (`fill`, `stroke`, `filter`, `clip-path`, `mask`, `marker-start`, `marker-mid`, `marker-end`, `cursor`) (`SEC-REV-03`).
    - Full-payload decoded magic-byte and container-header validation for `data:image/(png|jpeg|webp)` across all modes: PNG requires `len(raw) >= 24`, `\x89PNG\r\n\x1a\n` signature, and `raw[12:16] == b"IHDR"`; JPEG requires `len(raw) >= 4`, `\xff\xd8\xff` signature, and valid marker `0xC0 <= raw[3] <= 0xFE`; WebP requires `len(raw) >= 16`, `RIFF....WEBP`, and `VP8 ` / `VP8L` / `VP8X` chunk framing at `raw[12:16]`—rejecting non-base64 smuggling, `>96 B` padded payloads, and header-prefix polyglots (`\x89PNG\r\n\x1a\n<svg...`, `RIFF....WEBP<svg...`, `\xff\xd8\xff<svg...`) even in `repair`/`audit` (`SEC-REV-03`, `SEC-REV-10`).
    - Shared `_parse_svg_doc` security/structural analysis and unified `(file_key, frag_id)` cross-file DAG traversal across all `OD-07` workspace sprites (`MAX_EXPANDED_ELEMENTS = 50,000`), incorporating path command-arity implicit-`L` vertex counting, `<polyline>`/`<polygon>` vertex counting, and static `<style>` selector `marker-*` bindings (`SEC-REV-04`, `SEC-REV-05`).
    - CSS unit conversion (`px|pt|pc|in|cm|mm|q` at 96 DPI), implicit `viewBox` canvas bounds, both `filterUnits="objectBoundingBox"` and `filterUnits="userSpaceOnUse"` area checks, and `NaN`/`inf` fail-closed guards (`SEC-REV-06`).
    - Never falls back to permissive parsing or regex-only security claims (`ERR-01`).
  - **Mode-Aware Scoping & `CR-04` Alignment (`PRES-02`, `MODE-05`, `#41.4`):**
    - `--mode create|vary|batch`: enforces full greenfield `ENG-*` + `SAFE-04`/`SAFE-06` hygiene (zero `<![CDATA[...]]>`, zero `data:`, zero `<image>`, transform nesting `<= 2`). Any SMIL (`<animate>`, `<set>`, etc.) and newly authored `mix-blend-mode` (`ENG-12`) are `Blocking`; `textLength` emits `ENG-13` `Advisory` (*Discouraged / Avoid*, not `ENG-16` global ban).
    - **SMIL Security vs. Benign Preservation (`SEC-REV-07`, `#41.4`):** Prefix-stripped SMIL `attributeName` mutations targeting `href`/`xlink:href`/`on*`, dangerous URI schemes in `from`/`to`/`values`/`by`, and `<discard>` emit `Blocking` `SAFE-05` (`HAZARD_DETECTED`, `exit 2` in `svg_audit.py check`; blocked `exit 3` in `svg_stage.py` / `svg_preview_sanitize.py`). Pre-existing benign visual-only SMIL (`<animate attributeName="opacity"...>`) in `audit`/`edit`/`repair`/`optimize` emits `Advisory` (`PRES-01`, `rendering_risk_flag: true`, `ast_summary.preview_quarantine_required: true`, `exit 0`), preserving `Mode 5` `NO_DEFECTS_FOUND`.
    - `--mode repair|audit|edit|optimize`: preserves `PRES-01`/`PRES-02` contracts—pre-existing valid transform nesting `> 2`, unused `<defs>`, single-child `<g>`, trailing `.0` noise, unused `xmlns:xlink`, editor namespaces, pre-existing `mix-blend-mode` (`Advisory` `PRES-01`), `OD-07` verified sprites, and **benign CSS `<style><![CDATA[...]]></style>`** (zero `<`, zero CSS hazards) emit `Advisory` or are exempt from Confirmed Defects so `Mode 5` cleanly preserves `NO_DEFECTS_FOUND`. HTML5-breakout CDATA (`</style>`, `<script`, `on*=`) remains `Blocking` `SAFE-05` (`HAZARD_DETECTED`) in all modes.
    - **Phase 2 vs. Phase 3 Check Boundary:** Phase 2 `proto_svg_audit.py` enforces security/amplification filter ceilings (`MAX_FILTER_STDDEV`, `MAX_FILTER_PRIMITIVES`, `MAX_FILTER_AREA_MULTIPLIER`) and deterministic `ENG-01/06/12/13/15/16` checks; Phase 3 production `svg_audit.py` adds full geometric `ENG-11` filter padding verification (`Profile 1` `<filter>` = `Blocking`; `Profiles 2–3` `pad < 2σ + |offset|` or primary clip = `Blocking`; `2σ + |offset| <= pad < 3σ + |offset|` = `Major`, `rendering_risk_flag: true`).
    - Cyclic reference diagnostic (`SAFE-02`): fails closed (`CIRCULAR_REFERENCE`, exit `3`) when evaluation/rendering/creation is requested; when `--unexpanded-ast-on-cycle` (or `--mode repair|audit`) is active, returns bounded unexpanded AST findings flagged `unexpanded_ast_only: true` with exact `cycle_chain[]` so `Mode 5` / `Inspect & Audit` can diagnose or break unambiguous cycles without expanding or rendering them.
    - **Zero-False-Alarm Structural Diff (`ARCH-REV-01`):** `diff` parses baseline and candidate into key-aligned AST trees (`id` / tag-occurrence / `#text` / `comment` keys), detecting both `text_nodes` and `comments` (`scope_covers[]`) without false-alarm index-shift warnings on `#untouched` siblings when elements are inserted inside `--change-set-targets`.

### 2.2 `iconography/scripts/svg_preview_sanitize.py` — Isolated Ephemeral Sanitized-Preview Emitter
- **Purpose & Traceability:** Satisfies `SAFE-03`, `PRES-01`, and `VER-01` (`[sanitized-copy]` caveat) when an existing or `PRES-01` hazard-retaining SVG must be visually inspected via `RENDER` or `InteractiveDOM` without executing active/external hazards or mutating user files. Supports file paths and `--stdin [--stdin-name <virtual.svg>]` (`INT-02`).
- **Capability Prerequisites:** `EXEC != None` with OS ephemeral temp-dir write capability, invoked strictly when `HasRenderEngine` exists and pre-audit detects active/external hazards.
- **Hard Invariants:**
  - **Ephemeral Out-of-Workspace Temp Only:** Writes strictly inside `tempfile.gettempdir()` (creating `iconography_preview_*`), verifying via `SAFE-07` canonicalization + NTFS junction/symlink checks that `--out-dir` never resolves inside or as an ancestor of `--workspace-root` (`PATH_VIOLATION`, `exit 3`) and always resides inside `tempfile.gettempdir()` (`PREVIEW_BLOCKED_UNSAFE`, `exit 3`) (`SEC-REV-02`).
  - **Zero Source Mutation:** Opens source SVG read-only (or reads `--stdin`); never modifies original user files or workspace sprite files. Deletes half-written preview files automatically if any exception occurs.
  - **Mandatory Pre-Sanitize Security Gate & Self-Reaudit:** Calls `svg_audit` `INP-01` + `SAFE-01` + `SAFE-02` + `SAFE-07` **before** AST transformation (`unexpanded_ast_on_cycle=False`, refusing cycles/DTD/DoS with `PREVIEW_BLOCKED_UNSAFE`). Emits static allowlist markup stripping `<script>`, `on*`, dangerous/remote URI schemes, workspace-relative `<use>` sprites (blocked in isolated previews per `VER-03`), `<foreignObject>`, `<?xml-stylesheet?>`, `<![CDATA[...]]>`, SMIL elements/triggers, `<handler>`, `<listener>`, CSS `/*...*/` + hex-escaped `@import`/`@font-face`/`expression`/`cursor`/`url(...)` rules, and non-raster/`data:image/svg+xml` URIs while keeping `EXEC`-verified benign raster `<image>` (`data:image/png|jpeg|webp`) intact (`SAFE-04`, `PRES-01`) and promoting `xmlns:xlink` onto root `<svg>` whenever `xlink:*` attributes survive allowlisting (`SEC-REV-02`). Re-audits its own sanitized output (`status == "OK"` and `hazards == []`; aborts `PREVIEW_BLOCKED_UNSAFE` pre-write if non-clean) before returning `"re_audit_verdict": "CLEAN"` and `"re_audit_outcome": "VERIFIED_WITH_CAPABILITY_GAPS"`.

### 2.3 `iconography/scripts/svg_stage.py` — Authorized Workspace-Contained Staging & Per-File Atomic Commit Helper
- **Purpose & Traceability:** Implements `PRES-03`, `ERR-03` (`Halt-Before-First-Overwrite`, `atomic-all` default vs. authorized `commit-valid-with-ledger`), `SAFE-07`, `OUT-03` deterministic disk-state ledger, and `PORT-03` optional companion raster persistence.
- **Capability Prerequisites:** **Requires BOTH `FS = ReadWrite` AND `EXEC = WorkspaceWritable`.** Unavailable under `EXEC = None` or `EXEC = Isolated`.
- **Hard Invariants:**
  - **Strictly NOT a General-Purpose FS Writer:** Permits writing **only** `.svg` files (plus `.png`/`.webp` verified by magic bytes strictly when `--allow-companion-raster` is explicitly passed per `PORT-03`). Rejects `.tsx`, `.jsx`, `.vue`, `.html`, `.py`, `.json`, `.md`, `.txt`, and arbitrary extensions (`TYPE_MISMATCH` / `OD-06`).
  - **Strict `SAFE-07` Path, `item_id` & Reparse-Point Containment (`SEC-REV-01`):** Constrains manifest `item_id` strictly to `^[A-Za-z0-9_-]{1,64}$` verified inside `stage_real`, rejects `../` traversal, protocol/UNC paths, `.git/`, Windows reserved device names (`CON`, `PRN`, `AUX`, `NUL`, `COM1..9`, `LPT1..9`), duplicate batch target paths, and any symlink or Windows NTFS directory junction across both `--workspace-root` prefixes and `--staging-dir` (re-checked right before `os.replace()`). `_resolve_verified_staged_file()` fails closed with `PATH_VIOLATION` on any missing/escaped receipt `staged_file` path (zero raw-path fallback), and `cleanup-stage` requires a verified `_stage_receipt.json` sentinel matching `staging_dir` before removing `--staging-dir` (`PATH_VIOLATION`).
  - **Fail-Closed Overwrite Gate & Optimistic CAS (`HASH_MISMATCH`):** Overwriting any existing workspace file (`existed=True`) requires `--allow-overwrite` + explicit item flag + live listing in a **non-empty** `--authorized-overwrite-targets` + live target SHA-256 matching `expected_sha256` at both `stage-validate` and pre-swap `commit` (`AUTHORIZATION_REQUIRED` / `HASH_MISMATCH`); omitting or passing an empty `--authorized-overwrite-targets` never bypasses overwrite authorization (`SEC-REV-01`).
  - **No Silent Stripping or Execution (`PRES-01`):** Never executes or silently strips `<script>`, `on*`, `<foreignObject>`, SMIL, `<handler>`, or `<listener>`. Rejects active hazards in `create`/`batch`/`vary` unless `--allow-preserved-hazards` (mapping to Meta-Consumer `pre_authorizations.strip_hazards = false` with explicit preserve-consent per `#43`) is passed for authorized `Mode 2`/`Mode 5`/`Mode 3`-retained edits.
  - **Cross-Drive `EXDEV`-Safe Per-File Swap & Honest Rollback (`OD-05`, `ERR-03`):** Stages and validates all `N` candidates completely inside `--staging-dir` before touching any live file (`Halt-Before-First-Overwrite`). During `commit`, writes each validated payload to a same-directory hidden temp file (`target.parent / f".{target.name}.iconography-tmp-{pid}-{hex}"`), calls `flush()` + best-effort `os.fsync()`, and swaps via `os.replace()` (immune to cross-drive/cross-mount `EXDEV` between OS temp staging and workspace drives). Never promises multi-file OS crash atomicity.

---

## 3. Permission & Write-Scope Matrix

| Script / Artifact | Required Axes | Input Read Scope | Permitted Write Scope | Network / External Exec | Temp / Staging / Cache Artifacts | Symlink & Junction Enforcement (`SAFE-07`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`scripts/README.md`** | `CORE` (loaded on `EXEC != None` or `RENDER != None`) | Read-only instruction doc | **None** | Documents lazy `EXEC-02`/`03` local binary probes only | Recommends `python -B` (`sys.dont_write_bytecode`) | Delegates path validation to scripts |
| **`scripts/svg_audit.py`** | `EXEC != None` (`Isolated` or `WorkspaceWritable`); `FS != None` or `--stdin` | Target SVGs + `--workspace-root` `OD-07` relative sprites (read-only `"rb"`) | **Strictly ZERO writes** | **None** (`ExternalEntityRefHandler` returns `0`; 0 child procs) | **None** (0 temp files; 0 `__pycache__`) | Full ancestor `islink` + `isjunction` + `FILE_ATTRIBUTE_REPARSE_POINT` + `realpath` check |
| **`scripts/svg_preview_sanitize.py`** | `EXEC != None` + ephemeral temp write (`HasRenderEngine`) | Source SVG / `--stdin` + `--workspace-root` containment check (read-only `"rb"`) | **Strictly OS system temp subdir** (`tempfile.gettempdir()/iconography_preview_*` disjoint from `--workspace-root`) | **None** (0 child procs; strips external URIs/CSS escapes/`cursor`/sprites) | Single ephemeral `*.sanitized-preview.svg`; unlinks partial file on error; `cleanup` deletes verified temp preview subdirs (`removed_dir`) | Rejects symlinks/junctions on source, `--out-dir`, and `--workspace-root`; `--out-dir` workspace overlap -> `PATH_VIOLATION`, non-temp -> `PREVIEW_BLOCKED_UNSAFE` |
| **`scripts/svg_stage.py`** | `FS = ReadWrite` **AND** `EXEC = WorkspaceWritable` | `--manifest` JSON (`candidate_bytes`), candidate SVGs/companion rasters, existing baselines (read-only) | **Strictly `--staging-dir` + validated `.svg`/`.png`/`.webp` inside `--workspace-root`** (blocks `.git/`, reserved names, `.tsx`/`.html`) | **None** (in-process `svg_audit` import with `dont_write_bytecode=True`) | Staging receipt `_stage_receipt.json` inside `--staging-dir`; ephemeral same-dir `.iconography-tmp-*` cleaned in `finally`; `cleanup-stage` requires sentinel (`removed_dir`) | `^[A-Za-z0-9_-]{1,64}$` `item_id`, fail-closed receipt verification, ancestor reparse-point checks at `stage-validate` AND immediately pre-`os.replace()` |

---

## 4. CLI & JSON Interface Specifications (`schema_version: "1.0.0"`)

### 4.1 Shared JSON Envelope, `findings[]` & `hazards[]` Schemas

Aligned 1:1 with `@security` (`SEC_INGESTION_ARCHITECTURE.md` §8.2), `@qa-arch` (`QA_VERIFICATION_ARCHITECTURE.md` §7.2.3), and `@svg-eng` (`SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md` §7.1):

- **Top-Level Envelope Keys (Present on `--json` output across all scripts):**
  `schema_version` (`"1.0.0"`), `tool`, `subcommand`, `status`, `error_code` (`null` on clean pass), `exit_code`, plus subcommand-specific payload fields. Note: per `QA_VERIFICATION_ARCHITECTURE.md` §4.2, `Asset Audit Verdict` carries strictly four values (`CLEAN`, `DEFECTS_FOUND`, `HAZARD_DETECTED`, `DEFECTS_AND_HAZARDS`) or `null` pre-audit — never a 5th `"BLOCKED"` verdict token; `svg_audit.py` maps `CLEAN` -> `"status": "OK"`, while pre-audit/staging/preview blocks emit `"status": "BLOCKED_PRECONDITION"`.
- **Canonical 12-Key `findings[]` Item Schema:**
  ```json
  {
    "id": "F-001",
    "severity": "Blocking | Major | Advisory",
    "layer": 1,
    "rule_id": "SAFE-01",
    "code": "DTD_FORBIDDEN",
    "error_code": "DTD_FORBIDDEN",
    "target": "<!DOCTYPE svg ...>",
    "file": "icon.svg",
    "line": 2,
    "column": 1,
    "message": "<!DOCTYPE> declaration forbidden per SAFE-01",
    "rendering_risk_flag": false
  }
  ```
  *(Note: `rendering_risk_flag` is boolean `true` whenever the finding involves `<filter>`, `<text>`, `<mask>`, `currentColor`, `stdDeviation`, `mix-blend-mode`, `textLength`, or benign preserved SMIL per `RPT-06`.)*
- **Canonical `hazards[]` Item Schema:**
  ```json
  {
    "id": "H-001",
    "rule_id": "SAFE-05",
    "vector": "script | event-attr | uri | css-import | css-expr | external-sprite | smil-attr | smil-uri-payload | foreignObject | handler | xml-stylesheet | html5-cdata-breakout",
    "severity": "Blocking",
    "target": "<script>",
    "file": "sprites_evil.svg",
    "line": 1,
    "column": 57,
    "message": "Executable <script> element detected",
    "quarantine_required": true
  }
  ```
  *(Note: `file` identifies the containing primary SVG or transitive `OD-07` sprite file; active `hazards[]` entries remain strictly distinct from `Advisory` `PRES-01` benign visual-only SMIL `findings[]`, which signal quarantine via `ast_summary.preview_quarantine_required: true`.)*

### 4.2 `scripts/svg_audit.py` CLI & Output Contract

- **Subcommand 1 — `check`:**
  ```text
  python -B svg_audit.py check [<path>...] [--stdin] [--stdin-name <virtual.svg>]
    [--workspace-root <dir>] [--profile p1|p2|p3] [--baseline auto|strict11|modern]
    [--mode create|edit|vary|batch|repair|audit|optimize] [--min-size <px>]
    [--embed-context standalone|inline-informative|inline-decorative|inline-schematic|unknown]
    [--allow-w3c-doctype-strip] [--unexpanded-ast-on-cycle]
    [--max-bytes <int>] [--timeout-ms <int>] [--json]
  ```
  - **Defaults:** `--profile p1`, `--baseline auto` (resolving to `strict11` under `p1` and `modern` under `p2`/`p3`), `--mode audit`, `--embed-context unknown`, `--max-bytes 5242880` (`5 MiB`), `--timeout-ms 5000`, `--min-size` defaulting to intrinsic `viewBox`/canvas size (or `16` px UI floor under `VIS-03`).
  - **JSON Output Keys:** `schema_version`, `tool`, `subcommand`, `status` (`OK` | `DEFECTS_FOUND` | `HAZARD_DETECTED` | `DEFECTS_AND_HAZARDS` | `BLOCKED_PRECONDITION`), `error_code`, `exit_code`, `file`, `input_sha256`, `dtd_stripped` (`bool`), `encoding` (`{detected, bytes}`), `context` (`{profile, baseline, mode, min_size_px, embed_context}`), `ast_summary` (`{ast_elements, expanded_elements_estimate, defined_ids_count, defined_ids[], transform_max_depth, editor_namespaces[], raster_images_count, doctype_virtually_stripped, viewBox, width, height, preview_quarantine_required}` — never `metrics`), `unexpanded_ast_only` (`bool`), `cycle_chain` (`list[str]|null`), `findings[]`, `hazards[]`, `sprites_checked[]`, `checks_executed[]`, `checks_skipped[]`, `scope_note`.
- **Subcommand 2 — `outline`:**
  ```text
  python -B svg_audit.py outline [<path>...] [--stdin] [--stdin-name <virtual.svg>] [--workspace-root <dir>] [--json]
  ```
  - **JSON Output Keys:** `schema_version`, `tool`, `subcommand`, `status`, `error_code`, `exit_code`, `file`, `input_sha256`, `ast_summary`, `hazards_count`, `sprites_checked[]`, enforcing `INP-01` + `SAFE-01..02` + `SAFE-07` first.
- **Subcommand 3 — `diff` (`VER-06`, `PRES-02`, `ARCH-REV-01`):**
  ```text
  python -B svg_audit.py diff <baseline_path> [<candidate_path> | --candidate-stdin]
    [--change-set-targets <comma_ids>] [--workspace-root <dir>] [--json]
  ```
  - **JSON Output Keys:** `schema_version`, `tool`, `subcommand`, `status`, `error_code`, `exit_code`, `baseline_sha256`, `candidate_sha256`, `diff_mode` (`"structural-ast-and-line-diff"` here; Layer A/fallback uses `"structural-ast-diff" | "line-text-diff" | "manual-located-diff" | null` in `iconography.report.v1`), `identical_bytes`, `ast_identical`, `baseline_elements`, `candidate_elements`, `changed_line_count`, `changed_lines[]`, `out_of_scope_mutations[]`, `scope_covers[]` (`["ast_elements","attributes","ids","tree_order","text_nodes","comments","whitespace","attribute_formatting","editor_namespaces"]`), `scope_excludes[]` (`["visual_rendered_appearance"]`), `scope_note`, `baseline_audit_status`, `candidate_audit_status`.
- **Subcommand 4 — `batch-check` (`VER-05`, `QUAL-03`, `ENG-15`, `SEC-REV-08`):**
  ```text
  python -B svg_audit.py batch-check [<path...>] [--manifest <plan.json>] [--workspace-root <dir>]
    [--profile p1|p2|p3] [--baseline auto|strict11|modern] [--mode batch|vary|repair|audit] [--json]
  ```
  - Accepts file paths and/or `--manifest <plan.json>` (shared `items[].candidate_bytes` / `candidate_path` schema with `svg_stage.py`), audits 100% of items, detects cross-file ID collisions (`cross_file_id_collisions[]`), checks Set Style Contract uniformity (`set_style_contract_summary`), and enforces both `MAX_BATCH_FILES` (`100`) and `MAX_BATCH_TOTAL_BYTES` (`25 MiB`, returning `total_bytes`, `item_count`, `items[]`).

### 4.3 `scripts/svg_preview_sanitize.py` CLI & Output Contract

- **Subcommand 1 — `sanitize-preview`:**
  ```text
  python -B svg_preview_sanitize.py sanitize-preview [<source_svg> | --stdin [--stdin-name <virtual.svg>]]
    [--out-dir <temp_outside_ws>] [--workspace-root <dir>] [--allow-w3c-doctype-strip] [--json]
  ```
  - **JSON Output Keys:** `schema_version`, `tool`, `subcommand`, `status`, `error_code`, `exit_code`, `source_file`, `input_sha256`, `sanitized_preview_path`, `sanitized_sha256`, `ephemeral_out_dir`, `caveat` (`"sanitized-copy"`), `re_audit_verdict` (`"CLEAN"`), `re_audit_outcome` (`"VERIFIED_WITH_CAPABILITY_GAPS"`), `stripped_vectors[]`, `preserved_raster_images`, `source_mutated` (`false`).
- **Subcommand 2 — `cleanup`:**
  ```text
  python -B svg_preview_sanitize.py cleanup <preview_dir> [--workspace-root <dir>] [--json]
  ```
  - Removes only verified subdirectories under `tempfile.gettempdir()` strictly disjoint from `--workspace-root`; JSON keys: `schema_version`, `tool`, `subcommand`, `status`, `error_code`, `exit_code`, `removed_dir`.

### 4.4 `scripts/svg_stage.py` CLI & Output Contract

- **Subcommand 1 — `stage-validate`:**
  ```text
  python -B svg_stage.py stage-validate --workspace-root <dir> --staging-dir <dir> --manifest <plan.json>
    [--profile p1|p2|p3] [--baseline auto|strict11|modern]
    [--edit-mode create|edit|vary|batch|repair|optimize]
    [--allow-overwrite] [--allow-companion-raster] [--allow-preserved-hazards] [--json]
  ```
  - **Manifest Input (`plan.json`):**
    ```json
    {
      "items": [
        {
          "item_id": "ic-check",
          "target_rel_path": "icons/check.svg",
          "kind": "svg",
          "candidate_bytes": "<svg ...>...</svg>",
          "overwrite_authorized": true,
          "expected_sha256": "<64-hex-or-null>"
        }
      ]
    }
    ```
    *(Also accepts `"candidate_path"` when loading a candidate payload from disk; `item_id` must match `^[A-Za-z0-9_-]{1,64}$`.)*
  - **JSON Output Keys:** `schema_version`, `tool`, `subcommand`, `status`, `error_code`, `exit_code`, `live_files_touched` (`0` guaranteed), `valid_count`, `total_count`, `staging_dir`, `ledger[]` (`item_id`, `target_rel_path`, `kind`, `preflight_status`, `error_code`, `findings[]`, `staged_file`, `candidate_sha256`, `expected_sha256_of_existing`).
- **Subcommand 2 — `commit`:**
  ```text
  python -B svg_stage.py commit --workspace-root <dir> --staging-dir <dir>
    [--policy atomic-all|commit-valid-with-ledger] [--confirm-partial-commit]
    [--authorized-overwrite-targets <rel1,rel2,...>] [--json]
  ```
  - **JSON Output Keys (`OUT-03` Disk-State Ledger):** `schema_version`, `tool`, `subcommand`, `status` (`OK` | `COMPLETED_PARTIAL` | `BLOCKED_PRECONDITION` | `FAILED_VERIFICATION`), `error_code`, `exit_code`, `policy`, `commit_guarantee` (`"per-file-os-replace-only (no multi-file OS transaction)"`), `compensating_rollback_attempted` (`bool`), `rollback_incomplete` (`bool`), `committed_count`, `ledger[]` (`item_id`, `target_rel_path`, `disk_state`, `error_code`, `committed_sha256`, `error_detail`). Note: modifying any existing target (`existed=True`) fails closed (`AUTHORIZATION_REQUIRED`, `exit 3`) if `--authorized-overwrite-targets` is omitted, empty, or excludes that target.
- **Subcommand 3 — `cleanup-stage`:**
  ```text
  python -B svg_stage.py cleanup-stage --staging-dir <dir> [--workspace-root <dir>] [--json]
  ```
  - Verifies `_stage_receipt.json` sentinel matches `staging_dir` before removing; JSON keys: `schema_version`, `tool`, `subcommand`, `status`, `error_code`, `exit_code`, `removed_dir`.

---

## 5. Error-Code Taxonomy & Exit Code Matrix

Aligned identically with `@security` (`SEC_INGESTION_ARCHITECTURE.md` §8.1) and `@qa-arch` (`QA_VERIFICATION_ARCHITECTURE.md` §4.4):

| Exit Code | Script / Condition |
| :---: | :--- |
| **`0`** | Clean pass (`OK` / `NO_DEFECTS_FOUND`, including existing-file `Advisory` `PRES-01` benign SMIL / clean `stage-validate` / full `commit` / `cleanup` / `cleanup-stage`) |
| **`2`** | Audit/verification findings (`DEFECTS_FOUND`, `HAZARD_DETECTED`, `DEFECTS_AND_HAZARDS`, `XML_SYNTAX_ERROR`, `FAILED_VERIFICATION` preflight defect or `0`-item commit). *(Active `SAFE-05` hazards including hostile SMIL emit `HAZARD_DETECTED` `exit 2` in `svg_audit.py check` and fail closed at `exit 3` in `svg_stage.py` / `svg_preview_sanitize.py`.)* |
| **`3`** | Fail-closed precondition block (`BLOCKED_PRECONDITION`, `Asset Audit Verdict = null` pre-audit): `TYPE_MISMATCH`, `DTD_FORBIDDEN`, `RESOURCE_LIMIT_EXCEEDED`, `CIRCULAR_REFERENCE`, `PREVIEW_BLOCKED_UNSAFE`, `PATH_VIOLATION`, `HASH_MISMATCH`, `AUTHORIZATION_REQUIRED`, `atomic-all` Halt-Before-First-Overwrite (incl. active hazards without `--allow-preserved-hazards`) |
| **`4`** | Authorized partial commit (`COMPLETED_PARTIAL` via `commit-valid-with-ledger` with `k >= 1` verified items persisted) |
| **`5`** | Runtime OS commit I/O failure (`IO_COMMIT_ABORTED` -> `FAILED_VERIFICATION` under `atomic-all`, or `0` committed) |
| **`64`** | CLI argument / usage error (`EX_USAGE`) |

| Canonical Error / Status Token | Trigger Condition | Scripts Emitting | Outcome State Mapping |
| :--- | :--- | :--- | :--- |
| `TYPE_MISMATCH` | Binary magic bytes (PNG/JPEG/GIF/WebP/BMP/ICO/PDF/ZIP/gzip `.svgz`/PE/ELF), UTF-32 BOM, BOM-less/odd UTF-16, invalid UTF-8, `U+0000`, XML control chars, `.tsx`/`.vue`/`.html`, non-`<svg>` root, disallowed `svg_stage.py` extension, corrupt companion PNG/WebP magic | `svg_audit`, `svg_preview_sanitize` *(wrapped as `PREVIEW_BLOCKED_UNSAFE`)*, `svg_stage` | `BLOCKED_PRECONDITION` (`3`) |
| `XML_SYNTAX_ERROR` | `ExpatError` malformed XML, unclosed tags, `--` in comments, HTML named entities (`&nbsp;`), unbound prefix | `svg_audit`, `svg_preview_sanitize` *(as `PREVIEW_BLOCKED_UNSAFE`)*, `svg_stage` | `FAILED_VERIFICATION` / `DEFECTS_FOUND` (`2`) |
| `DTD_FORBIDDEN` | Any `<!DOCTYPE>` or `<!ENTITY>` (`SAFE-01`) unless `--allow-w3c-doctype-strip` cleanly strips an entity-free standard W3C SVG header | `svg_audit`, `svg_preview_sanitize` *(as `PREVIEW_BLOCKED_UNSAFE`)*, `svg_stage` | `BLOCKED_PRECONDITION` (`3`) |
| `RESOURCE_LIMIT_EXCEEDED` | Any `TQ-02` ceiling exceeded (file/sprite/text/attr bytes, depth, raw AST, DAG expansion, `MAX_REF_DEPTH`, sprite hops/files, viewport px, filter bounds/primitives, batch size, timeout) | `svg_audit`, `svg_preview_sanitize` *(as `PREVIEW_BLOCKED_UNSAFE`)*, `svg_stage` | `BLOCKED_PRECONDITION` (`3`) |
| `CIRCULAR_REFERENCE` | Intra-file or cross-file `OD-07` cycle (`<use>`, `<marker>`, `<feImage>`, `<pattern>`, `<clipPath>`, `<mask>`, `<textPath>`, gradients) | `svg_audit`, `svg_preview_sanitize` *(as `PREVIEW_BLOCKED_UNSAFE`)*, `svg_stage` | `BLOCKED_PRECONDITION` (`3`) or `unexpanded_ast_only` `DEFECTS_FOUND` (`2`) in `repair`/`audit` |
| `PREVIEW_BLOCKED_UNSAFE` | `svg_preview_sanitize.py` refuses unsafe/unparseable/cyclic input, self-reaudit failure, or `--out-dir` outside system temp; Layer A under `EXEC=None` refusing raw preview | `svg_preview_sanitize`, Layer A (`EXEC=None`) | `BLOCKED_PRECONDITION` (`3`) or `VERIFIED_WITH_CAPABILITY_GAPS` (preview-only abort) |
| `PATH_VIOLATION` | `../` traversal, protocol/UNC URI, `.git/`, Windows reserved device (`CON`/`PRN`/`AUX`/`NUL`/`COM1..9`/`LPT1..9`), duplicate manifest target, symlink or Windows NTFS junction escape, workspace-overlapping `--out-dir` | `svg_audit`, `svg_preview_sanitize`, `svg_stage` | `BLOCKED_PRECONDITION` (`3`) |
| `HASH_MISMATCH` | Live workspace file SHA-256 differs from `expected_sha256` (or disappeared, or staged file drifted pre-commit) | `svg_stage` | `BLOCKED_PRECONDITION` (`3`) |
| `AUTHORIZATION_REQUIRED` | Existing target overwritten without `--allow-overwrite` + target authorization; `commit-valid-with-ledger` without `--confirm-partial-commit`; unapproved hazard preservation | `svg_stage` *(+ Meta-Consumer Tier 3)* | `BLOCKED_PRECONDITION` (`3`) |
| `IO_COMMIT_ABORTED` / `IO_ROLLBACK_FAILED` | Mid-commit `OSError` before/during `os.replace()`; `IO_ROLLBACK_FAILED` if compensating restoration itself fails | `svg_stage` | `FAILED_VERIFICATION` (`5`) or `COMPLETED_PARTIAL` (`4`) |
| `SECURITY_UNVERIFIED_NO_PARSER` | Emitted by Layer A / QA when `EXEC = None` cannot run deterministic Expat AST parsing on untrusted SVGs or `OD-07` sprites | Layer A / QA only | `VERIFIED_WITH_CAPABILITY_GAPS` (or `BLOCKED_PRECONDITION`) |
| `NO_DEFECTS_FOUND` | `Mode 5` (`--mode repair`) completes cleanly with zero Confirmed Defects (`status: "OK"`) | `svg_audit` + Layer A | `VERIFIED_COMPLETE` or `VERIFIED_WITH_CAPABILITY_GAPS` (`0`) |
| `REFINEMENT_LIMIT_REACHED` | `PORT-04` closed-loop visual refinement cap exhausted; Layer A withholds live `FS` / `svg_stage.py` commit | Layer A / QA only | `FAILED_VERIFICATION` |

**`OUT-03` Per-Item Disk-State Tokens (`svg_stage.py commit`):** `COMMITTED`, `STAGED_ROLLED_BACK`, `ROLLBACK_FAILED`, `SKIPPED_BLOCKED`, `SKIPPED_FAILED`, `IO_ABORTED`, `UNTOUCHED` (7 active commit states; Layer A / `QA_VERIFICATION_ARCHITECTURE.md` §4.4 completes the 10-token canonical ledger with `SKIPPED_IO_ABORTED`, `EMITTED`, and `PENDING`).

---

## 6. Resource Ceilings (`TQ-02`), Preview Isolation & Compensating Rollback Model (`OD-05` / `ERR-03`)

### 6.1 Calibrated `TQ-02` Resource & Amplification Ceilings

Per `SPECIFICATION.md` §17.1 #4, every numeric ceiling is calibrated identically across `SEC_INGESTION_ARCHITECTURE.md` and Layer B from geometric, memory, and parser-runtime bounds:

| Ceiling Constant | Calibrated Value | Scope | Engineering / Resource Justification |
| :--- | :---: | :--- | :--- |
| `MAX_INPUT_BYTES` | `5 MiB` (`5,242,880 B`) | Primary SVG input | Covers `0.3–50 KB` Profile 1–3 assets (>100× headroom) and `PRES-04` user SVGs with embedded rasters while keeping Expat DOM memory under `~50 MiB`. |
| `MAX_SPRITE_BYTES` | `2 MiB` (`2,097,152 B`) | Single `OD-07` sprite file | Typical workspace icon sheets hold `50–500` symbols (`50–750 KB`); `2 MiB` gives ~3× margin without reading multi-MB assets. |
| `MAX_SPRITE_TOTAL_BYTES` | `8 MiB` (`8,388,608 B`) | Transitive sprite closure | Bounds cumulative memory across multi-sheet workspace sprite imports. |
| `MAX_SPRITE_FILES` | `16` | Distinct sprite files traversed | Sufficient for modular multi-domain sprite sets while blocking wide workspace file-enumeration fanout. |
| `MAX_SPRITE_HOPS` | `4` | Cross-file sprite chain depth | Covers `icon -> shared-sprite -> symbol-kit` composition without deep transitive recursion. |
| `MAX_XML_DEPTH` | `64` | Element nesting depth | Complex `Profile 3` schematics rarely exceed `8–15` nested groups; `64` gives >4× headroom while halting stack exhaustion cleanly. |
| `MAX_AST_ELEMENTS` | `10,000` | Raw XML elements per file | Covers dense unminified brownfield SVGs (historically checked on `E:\New\svgs\` `~232` elements; Phase 3 benchmarks use synthetic cleanroom equivalents as default per `PROD-08`) with >40× headroom at `< 50 ms` parse latency. |
| `MAX_EXPANDED_ELEMENTS` | `50,000` | DAG-weighted expanded nodes | Evaluated via `O(V+E)` memoized DFS (`direct_nodes[u] + sum(w * dfs(v))`) across `<use>`, `<marker>` (command-arity implicit-`L` path & `<polyline>`/`<polygon>` vertex count + `<style>` selector `marker-*` rules), `<feImage>`, `<pattern>`, `<clipPath>`, `<mask>`, `<textPath>`, gradient `href`, and unified `(file_key, frag_id)` cross-file `OD-07` sprites. Halts `781 B` `3^10 = 59,049` bomb in `0.99 ms`! |
| `MAX_REF_DEPTH` | `16` | Intra-file reference hops | Caps deep linear non-cyclic reference chains without restricting normal symbol composition. |
| `MAX_ATTRS_PER_ELEMENT` | `128` | Attributes on one element | Standard SVG elements carry `1–15` attributes; `128` blocks attribute-flood hash-collision DoS. |
| `MAX_ATTR_VALUE_BYTES` | `256 KiB` (`1 MiB` for `href`/`xlink:href`) | Single attribute string | Allows rich path `d` strings while protecting regex/CSS tokenizers; `1 MiB` allows `PRES-04` base64 raster `<image>` payloads. |
| `MAX_TOTAL_TEXT_BYTES` | `4 MiB` | Cumulative text/CDATA/comment buffer | Prevents memory amplification from multi-part character data chunks inside `MAX_INPUT_BYTES`. |
| `MAX_RENDER_AXIS_PX` | `8,192 px` | Single `width` / `height` / `viewBox` axis | Evaluates CSS lengths (`px\|pt\|pc\|in\|cm\|mm\|q` at 96 DPI), implicit `viewBox` width/height fallback, and `NaN`/`inf` checks; supports banners within pixel budget while halting OOM dimensions. |
| `MAX_RENDER_VIEWPORT_PX` | `16,777,216 px²` (`4096×4096`) | Total `width × height` raster area | Caps 32-bit RGBA rasterizer pixel buffer at `64 MiB` raw pixels (`4096 × 4096 × 4 B`), enforcing unit conversion and `NaN`/`inf` checks. |
| `MAX_FILTER_STD_DEV` | `256.0` | `<feGaussianBlur stdDeviation>` | `3σ = 768 px` blur radius exceeds any bounded V1 asset canvas; rejects `NaN`/`inf` and stops multi-thousand-tap convolution CPU hangs. |
| `MAX_FILTER_PRIMITIVES` | `64` | `<fe*>` children per `<filter>` | Legitimate drop/inner shadows use `2–8` primitives (`SE-30..34`). |
| `MAX_FILTER_AREA_MULTIPLIER` | `16.0` | Filter area vs object/viewport box | Validates both `filterUnits="objectBoundingBox"` (`width%`/unitless multiplier) and `filterUnits="userSpaceOnUse"` (`width×height` vs viewport area) + `NaN`/`inf`, halting scratch-buffer OOM. |
| `MAX_BATCH_FILES` / `BYTES` | `100` files / `25 MiB` | `batch-check` / `svg_stage.py` | Covers icon library generation batches while enforcing cumulative `MAX_BATCH_TOTAL_BYTES` (`total_bytes <= 25 MiB`) pre-commit. |
| `PARSE_TIMEOUT_MS` / `RENDER_TIMEOUT_MS` | `5,000 ms` / `15,000 ms` | Watchdog ceiling | Valid prototype SVGs inside limits audited well within `PARSE_TIMEOUT_MS` on the Phase 2 test workstation (`116`-test suite + subprocesses totaled `3997.66 ms`); `RENDER_TIMEOUT_MS` (`15,000 ms`) is a downstream Phase 3 ceiling unexercised by Layer B prototypes (`RENDER = None`). |

### 6.2 `SAFE-03` Temp-Dir Preview Isolation & Staging Lifecycle

1. **Disjoint Temp Path Verification:** `svg_preview_sanitize.py` computes `sys_tmp = realpath(tempfile.gettempdir())`. When `--out-dir` is omitted, `tempfile.mkdtemp(prefix="iconography_preview_")` guarantees uniqueness. When `--out-dir` is provided, every path component is verified free of symlinks/NTFS junctions, canonicalized inside `sys_tmp`, and asserted disjoint from `--workspace-root` (neither inside nor parent of `--workspace-root`).
2. **Error-Path Cleanup:** Writing `<slug>.sanitized-preview.svg` wraps write/audit in cleanup guards so failed writes unlink partial temp outputs immediately. `cleanup` refuses deleting `sys_tmp` itself or anything inside `--workspace-root`.
3. **Zero Staging Residue:** `svg_stage.py stage-validate` writes candidates and `_stage_receipt.json` solely inside `--staging-dir` (outside live workspace target folders). `cleanup-stage` removes `--staging-dir` after commit or abort (`PRES-03` zero orphaned artifacts).

### 6.3 Cross-Drive `os.replace()`, `Halt-Before-First-Overwrite`, and Compensating Rollback (`OD-05`, `ERR-03`)

1. **Cross-Drive `EXDEV` Prevention:** Staging in `tempfile.gettempdir()` (`C:\Users\...\Temp` on Windows or `/tmp` `tmpfs` on POSIX) while targeting a workspace on another volume (`E:\Antigravity\Projects\Iconography` or `/home/...`) would raise `OSError(EXDEV)` / `WinError 17` if `os.replace(staged_file, live_target)` were called directly across volumes. Therefore `svg_stage.py commit` copies each preflight-verified payload into a **same-directory hidden temp file** (`target.parent / f".{target.name}.iconography-tmp-{pid}-{hex}"`), calls `flush()` + best-effort `os.fsync()`, and executes `os.replace(tmp_path, target)` on the exact same filesystem/volume. `finally` guarantees `tmp_path` removal on any fault.
2. **Preflight `Halt-Before-First-Overwrite`:** `commit --policy atomic-all` verifies 100% of manifest items are `PREFLIGHT_VALID`, re-hashes staged files against `_stage_receipt.json`, re-verifies live target SHA-256 against `expected_sha256` (TOCTOU guard), and re-checks ancestor reparse points **before** issuing the first `os.replace()`. Any failure returns `BLOCKED_PRECONDITION` with `0` live disk mutations.
3. **Mid-Commit `OSError` Compensating Rollback:**
   - **Under `atomic-all`:** If `OSError` strikes item `k` (during temp write, `fsync`, or `os.replace`), commit halts immediately (items `k+1..N` remain `UNTOUCHED`). The tool iterates backward across committed items `k-1..0`, restoring captured baseline bytes via `_atomic_swap_same_dir()` (for overwritten files) or unlinking newly created files. Every item reports exact final disk truth (`STAGED_ROLLED_BACK` if restored, or `ROLLBACK_FAILED` with `rollback_incomplete: true` if compensating restoration itself hits an I/O error!).
   - **Under `commit-valid-with-ledger` (Tier 3 Explicit Authorization + `--confirm-partial-commit`):** Persists preflight-valid items (`k >= 1`), skips blocked/failed items (`SKIPPED_BLOCKED` / `SKIPPED_FAILED`), and if an I/O error strikes mid-loop, keeps `1..k-1` `COMMITTED`, cleans item `k`'s temp file (`IO_ABORTED`), leaves `k+1..N` `UNTOUCHED`, and emits `COMPLETED_PARTIAL` (exit `4`) or `FAILED_VERIFICATION` (exit `5` if `0` committed).
   - **Invariant Guarantee:** Every `commit` output explicitly stamps `"commit_guarantee": "per-file-os-replace-only (no multi-file OS transaction)"`.

---

## 7. Capability Fallback Behavior (`PORT-02`, `ERR-03`, `PRES-03`)

| Host Capability Profile | Layer B Availability | Audit & Security Path (`VER-02`, `SAFE-01..07`) | Preview Path (`SAFE-03`) | Persistence Path (`PRES-03`, `ERR-03`) | Mandatory Reporting & Outcome Cap (`RPT-01..03`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`EXEC = None`, `FS = None/ReadOnly`** *(Pure Chat / Text-Only)* | None (`EXEC-01`: 0 probes) | Manual source review (`source-syntax-reviewed`, `structurally-audited [manual]`); lexical `SAFE-07` check + host-symlink reliance note. | If `PREVIEW = InteractiveDOM` or `PassiveArtifact`: block raw untrusted / `PRES-01` hazard SVGs (**`PREVIEW_BLOCKED_UNSAFE`**; never manual regex sanitize!). | Fenced untruncated XML blocks; `OUT-01` phased batching (`COMPLETED_PARTIAL` + full *N*-item ID ledger) if large. | Emit `SECURITY_UNVERIFIED_NO_PARSER` on untrusted/`OD-07` inputs; Outcome State **strictly capped at `VERIFIED_WITH_CAPABILITY_GAPS`**. |
| **`EXEC = None`, `FS = ReadWrite`** *(IDE Host Tools Only)* | None (`EXEC-01`: 0 probes) | Same manual checks unless `PREVIEW = InteractiveDOM` provides strict `image/svg+xml` DOM parse diagnostics (`VER-02`). | Same `SAFE-03` restriction (`PREVIEW_BLOCKED_UNSAFE` on untrusted/`PRES-01` hazards). | Read all `N` baselines + validate all `N` outputs **in memory** before first host `FS` write (`Halt-Before-First-Overwrite`); sequential scoped host `FS` writes + post-write read-back diff (`PRES-03`). On mid-commit host `FS` error, attempt host-FS compensating restore from memory baselines & emit exact `OUT-03` disk-state ledger (never claiming OS atomicity). | Cap at `VERIFIED_WITH_CAPABILITY_GAPS` (`SECURITY_UNVERIFIED_NO_PARSER` on untrusted SVGs); disclose host-`FS` atomicity reliance. |
| **`EXEC = Isolated`, `FS = ReadWrite \| ReadOnly \| None`** | `svg_audit.py` (`--stdin` or read-only mount); `svg_preview_sanitize.py` if temp writable; **no `svg_stage.py`** | Full `svg_audit.py` Expat/AST/DAG checks + `diff --candidate-stdin` pre-write & post-write verification (`XML/parser-checked`, `[tool-backed]`). | Ephemeral temp `svg_preview_sanitize.py` if temp dir writable; else `PREVIEW_BLOCKED_UNSAFE` on `PRES-01` hazards. | In-memory validate all `N` (backed by `svg_audit.py`) -> sequential host `FS` writes (`FS=ReadWrite`) + read-back `svg_audit.py diff` -> disclose host-`FS` reliance (or fenced XML if `FS != ReadWrite`). | Can reach `VERIFIED_COMPLETE` only if `FS=ReadWrite`/`None` delivery succeeded + `HasRenderEngine` + `HasVisualLoop` passed all required layers cleanly. |
| **`EXEC = WorkspaceWritable`, `FS = ReadWrite`** *(Full Layer B)* | All 3 scripts active (`svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py`) | Full `svg_audit.py check`, `outline`, `diff`, `batch-check`, and `OD-07` transitive sprite checks. | Full `svg_preview_sanitize.py` ephemeral out-of-workspace copy (`[sanitized-copy]` caveat). | Full `svg_stage.py stage-validate` -> `commit` (same-dir temp + `os.replace()`) -> `cleanup-stage` + `OUT-03` ledger. | `VERIFIED_COMPLETE` reachable (unless `[sanitized-copy]` or `RENDER=Limited` or `VISION != ClosedLoop` downgrades to `VERIFIED_WITH_CAPABILITY_GAPS`). |

---

## 8. Tooling Test Strategy & Mandatory Prototype Verification (`TQ-01`, `TQ-02`, `TQ-09`)

### 8.1 Prototype Harness Inventory (Isolated Scratch)

Four isolated Python `3.14.10` (`expat_2.9.0`) prototype files were authored and executed in `C:\Users\toppe\.gemini\antigravity\brain\bbf949ed-c006-4c2a-8e1f-a606a83b79b8\scratch\phase2_prototypes\tooling\` (mirroring the strict 3-script production topology with zero 4th runtime module and zero `__pycache__` artifacts):

1. [`proto_svg_audit.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/proto_svg_audit.py) — Implements `INP-01`, `SAFE-01..02`, `SAFE-04..07`, `OD-07` unified cross-file DAG, CSS comment/escape + decoded raster checks, unit/filter/`NaN` bounds, SMIL security vs. benign `PRES-01`, `MAX_BATCH_TOTAL_BYTES`, `--baseline auto`/`--max-bytes`/`--timeout-ms`, key-aligned `diff` (`text_nodes` + `comments`), `outline`, and `batch-check`.
2. [`proto_svg_preview_sanitize.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/proto_svg_preview_sanitize.py) — Implements OS temp isolation, `PATH_VIOLATION` workspace-overlap vs. `PREVIEW_BLOCKED_UNSAFE` non-temp rejection, `--stdin`, CSS/escape/`cursor` stripping, `xmlns:xlink` promotion, pre-sanitize security gate, mandatory self-reaudit, and `cleanup` (`removed_dir`).
3. [`proto_svg_stage.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/proto_svg_stage.py) — Implements `^[A-Za-z0-9_-]{1,64}$` `item_id` + fail-closed receipt verification, `stage-validate`, `commit` (`atomic-all` vs. `commit-valid-with-ledger`, mandatory non-empty `--authorized-overwrite-targets`, same-dir `os.replace()`, TOCTOU CAS, simulated mid-commit `OSError` rollback), and sentinel-gated `cleanup-stage` (`removed_dir`).
4. [`run_tooling_prototypes.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/tooling/run_tooling_prototypes.py) — End-to-end `116`-test automated runner exercising library APIs, CLI subprocesses (`-B`), Windows NTFS directory junctions, `E:\New\svgs\english-svg.svg` auditing, and all Stage G / G.2 adversarial PoC regressions.

### 8.2 Exact Prototype Execution Results (`116/116 PASSED` in `3997.66 ms`)

Command executed: `python -B "...\run_tooling_prototypes.py"` on Windows (`win32`), Python `3.14.10`, `expat_2.9.0` -> **`SUMMARY: 116/116 PASSED in 3997.66 ms`** (`0` failed, `pycache_exists=False`). *(Coverage note: exercises Phase 2 stdlib prototypes + real host NTFS junctions/`english-svg.svg`; does not execute deferred Phase 3 `RENDER`/`resvg`/`Chromium` integrations.)*

| Verification Group | Benchmark Category (§17.2) | Cases Exercised | Exact Observed Outcome |
| :--- | :---: | :---: | :--- |
| **`INP-01` Encoding & Masquerades** (`TQ-09`) | Cat 11, 12 | `26` | Valid UTF-8, UTF-8 BOM, UTF-16LE BOM (`<?xml encoding="UTF-16"?>`), UTF-16BE BOM all pass `OK`. Rejected as `TYPE_MISMATCH`: BOM-less UTF-16, UTF-32LE BOM, odd-byte truncated UTF-16, invalid UTF-8, `U+0000`, `U+0007`, 0-byte input, 11 binary signatures (`PNG`, `JPEG`, `GIF`, `WebP`, `BMP`, `ICO`, `PDF`, `ZIP`, `gzip/.svgz`, `PE MZ`, `ELF`), `.tsx`, `.vue`, masqueraded TSX-in-`.svg`, and `<html>` root. |
| **`SAFE-01` Expat Hardening** (`TQ-01`) | Cat 11 | `5` | `StartDoctypeDeclHandler` + `EntityDeclHandler` + `ExternalEntityRefHandler` + `SetParamEntityParsing` aborted XXE (`file:///etc/passwd`), Billion Laughs, and plain W3C `<!DOCTYPE>` before entity expansion (`DTD_FORBIDDEN`). Authorized `--allow-w3c-doctype-strip` cleanly stripped standard W3C SVG 1.1 header (`status=OK`) while **still rejecting** internal-subset `[<!ENTITY ...>]` XXE as `DTD_FORBIDDEN`. |
| **`SAFE-02` `TQ-02` Ceilings & `Mode 5` Scoping** | Cat 6, 11 | `10` | Caught depth `>64`, `3^10` `<use>` diamond bomb (`781 B`, `RESOURCE_LIMIT_EXCEEDED` in `0.99 ms`), `50000×50000` viewport (`>16 MP`), `1000%×1000%` filter area (`>16×`), `70` `<feOffset>` primitives (`>64`), and `298`-vertex `<marker>` × `200`-node subtree bomb. Intra-file cycle blocked in `create` (`CIRCULAR_REFERENCE`) and returned `unexpanded_ast_only=True` + `cycle_chain=['intra.svg#a','intra.svg#b','intra.svg#a']` in `repair`. Benign CSS CDATA passed `OK` (`Advisory`) in `repair` vs `HAZARD_DETECTED` in `create`; real fixture `E:\New\svgs\english-svg.svg` (`232` elements) passed `repair` cleanly (`status=OK, hazards=0`); pre-existing transform nesting `>2` + unused `<defs>` passed `repair` (`OK`, `findings=[]`). |
| **`SAFE-05` Multi-Vector Evasion** (`TQ-01`) | Cat 11 | `15` | Detected `<script>`, `onload=`, `xlink:href="javascript:"`, `xmlns:x` alias `x:href="javascript:"`, XML charref `&#x6a;&#97;vascript:`, double-URL-encoded `data%3Aimage/svg%2Bxml`, single-URL-encoded & Base64 `data:image/svg+xml`, PNG-MIME-spoofed `<svg` polyglot, CSS `\40 import`, `<?xml-stylesheet?>`, HTML5 `</style><script>` CDATA breakout, `<foreignObject>`, SMIL `attributeName="href"`, and `<handler>`. |
| **`SAFE-07` & `OD-07` Containment/Sprites** (`TQ-09`) | Cat 11 | `12` | Real Windows NTFS directory junction (`cmd /c mklink /J`) verified `os.path.islink()==False` and `os.path.isjunction()==True`, blocked alongside `../`, `.git/config`, `CON.svg`, `sub/NUL.svg`, `https://`, and `\\127.0.0.1\c$` with `PATH_VIOLATION`. Clean `sprites.svg#icon-check` verified (`status=OK`); transitive `<script>` in `sprites_evil.svg` caught (`HAZARD_DETECTED`, `file="sprites_evil.svg"`); cross-file cycle `cyc_main.svg -> cyc_a.svg#a -> cyc_b.svg#b -> cyc_a.svg#a` blocked in `create` and surfaced `cycle_chain` in `repair`. |
| **`SAFE-03` Preview Isolation** | Cat 11 | `4` | Rejected `--out-dir` inside workspace (`PATH_VIOLATION`) and outside temp/workspace (`PREVIEW_BLOCKED_UNSAFE`); emitted sanitized temp copy outside workspace (`stripped=3`, `preserved_raster_images=1`, `source_mutated=False`, live source SHA-256 unchanged, `re_audit_verdict="CLEAN"`, `re_audit_outcome="VERIFIED_WITH_CAPABILITY_GAPS"`); verified `cleanup` removed temp dir (`removed_dir`). |
| **`ERR-03`/`OD-05` Staging & Rollback** | Cat 4, 8, 12 | `10` | Validated: `Halt-Before-First-Overwrite` on item-2 hazard (`live_files_mutated=0`), `.tsx`/unauth-overwrite/`HASH_MISMATCH`/duplicate-target rejections (`['TYPE_MISMATCH','AUTHORIZATION_REQUIRED','HASH_MISMATCH','PATH_VIOLATION']`), cross-drive (`C:` temp staging -> `E:` workspace) `atomic-all` swap with zero `.iconography-tmp-*` leftovers, simulated mid-commit `OSError` at `k=2` restoring `0..1` (`['STAGED_ROLLED_BACK','STAGED_ROLLED_BACK','IO_ABORTED','UNTOUCHED']`), simulated rollback fault flagging `rollback_incomplete=True` + `ROLLBACK_FAILED`, `commit-valid-with-ledger` (`COMPLETED_PARTIAL` exit `4`, requiring `--confirm-partial-commit`), `PRES-01` authorized script preservation without silent stripping, `cleanup-stage` (`removed_dir`), TOCTOU live drift (`HASH_MISMATCH`), and `PORT-03` companion PNG magic validation. |
| **CLI, Diff, Batch, PNG Probe & Cache** | Cat 4, 5, 8, 12 | `7` | Verified `diff` catching out-of-scope mutation (`oob=1`), `batch-check` catching duplicate `#ic-dot`, live CLI subprocess execution (`-B --json`) of all 3 scripts (`rc=0`), stdlib `struct`+`zlib` PNG non-empty probe (`opaque=True`, `blank=False`), and zero `__pycache__` emission (`pycache_exists=False`). |
| **Stage G / G.2 Adversarial PoCs (`SEC-REV-01..08, 10`, `ARCH-REV-01`, `CR-04`, `INT-02`)** | Cat 6, 8, 11, 12 | `27` | Verified: empty/omitted `--authorized-overwrite-targets` fail-closed (`AUTHORIZATION_REQUIRED`), `item_id` traversal `../escaped_payload` + tampered receipt `staged_file` + unguarded `cleanup-stage` blocked (`PATH_VIOLATION`); preview strips CSS `/*...*/` + `\68` hex escapes + `cursor` `@import` without leaving URL payloads and promotes `xmlns:xlink`, plus `sanitize-preview --stdin --json` CLI (`rc=0`); `svg_audit` catches presentation CSS escape+`cursor`, non-b64 `data:image/png` smuggling, `>96 B` padded b64 polyglot, PNG `IHDR`/WebP `VP8`/JPEG marker prefix polyglots (`SEC-REV-10`), implicit-`L` `<marker>` & `<style>` selector bombs, multi-hop `OD-07` `80k` sprite DAG bomb & sprite CSS `@import`/`style`, CSS `50000pt` / `viewBox=50000` / `filterUnits` OBB & `userSpaceOnUse` / `stdDeviation="NaN"` (`RESOURCE_LIMIT_EXCEEDED`), benign SMIL `repair`=`OK` (`exit 0`, quarantine flag) vs. `create`=`DEFECTS_FOUND` (`exit 2`), hostile SMIL `x:href` & `values` `SAFE-05` `Blocking`, `>25 MiB` `batch-check` rejection, key-aligned `diff` catching `text_node` + `comment` (`D1`) with zero false `#untouched` alarm (`D2`), and `--baseline auto` / `--max-bytes` / `--change-set-targets` / `batch-check --manifest` CLIs. |

### 8.3 Downstream Phase 3+ Production Test Plan (Golden Benchmark Alignment)
When authoring production `iconography/scripts/*.py` and `tests/`:
1. Port the `116` prototype assertions into `tests/cases/` mapped across Benchmark Categories 4, 6, 7, 8, 11, and 12 (`SPECIFICATION.md` §17.2).
2. Add symlink (`POSIX` / Developer-Mode Windows) + NTFS junction tests in CI matrix across Linux, macOS, and Windows runners.
3. Add real `resvg` / `rsvg-convert` / headless Chromium `EXEC-03` smoke-qualification integration tests gated on host availability (`Not Tested` until executed in Phase 3+).

---

## 9. Technical Decisions (`9-Field Evidence Format`)

### `TDR-TL-01` — Zero 4th Shared Module via `sys.dont_write_bytecode` + `svg_audit` Reuse
- **Problem:** `svg_preview_sanitize.py` and `svg_stage.py` both need `INP-01`, `SAFE-01..02`, and `SAFE-07` validation, yet `OD-S0-03` constrains Layer B to 3 scripts and skill install folders may be read-only or intolerant of `__pycache__/`.
- **Phase 1 Requirement(s):** Principle B, `PORT-01`, `EXEC-04`, `INP-01`, `SAFE-01..07`.
- **Options Considered:** (a) Create a 4th `svg_common.py` module; (b) Duplicate ~400 lines of security/path/Expat logic across all 3 scripts; (c) Have `svg_audit.py` remain strictly zero-write and expose Python helpers imported by the other two scripts after setting `sys.dont_write_bytecode = True`.
- **Technical Reasoning:** Option (a) violates the 3-script split without demonstrated impossibility. Option (b) guarantees security parser drift between audit and preview/stage. Option (c) keeps zero write logic in `svg_audit.py`, preserves a single authoritative security gate, and avoids `__pycache__/` emission (verified `pycache_exists=False` across all `116` prototype tests).
- **Selection:** Option (c).
- **Trade-offs:** `svg_preview_sanitize.py` and `svg_stage.py` expect `svg_audit.py` as a sibling file in `iconography/scripts/` (always true in the `iconography/` package).
- **Failure Conditions:** Fails if someone copies `svg_stage.py` alone without `svg_audit.py` (`ImportError` surfaces explicitly per `ERR-01`).
- **Verification Method:** `run_tooling_prototypes.py` CLI subprocess checks + assertion that `TOOLING_DIR / "__pycache__"` does not exist.
- **Residual Limits:** Direct `python svg_preview_sanitize.py` invocation still respects `sys.dont_write_bytecode = True` before local import; caller passing `-B` is recommended as belt-and-suspenders.

### `TDR-TL-02` — Same-Directory Temp + `os.replace()` for Cross-Drive `EXDEV` Immunity
- **Problem:** Staging in `tempfile.gettempdir()` (`C:` / `/tmp`) and calling `os.replace(staged, workspace_target)` (`E:` / `/workspace`) fails with `EXDEV` / `WinError 17` across volumes.
- **Phase 1 Requirement(s):** `PRES-03`, `ERR-03`, `OD-05`.
- **Options Considered:** (a) Stage directly in target workspace subdirectories during `stage-validate`; (b) Call `shutil.move` across volumes; (c) Isolate `stage-validate` inside `--staging-dir` (zero target dir touches), then during `commit` copy validated bytes into a same-directory hidden temp file + `fsync` + `os.replace()`.
- **Technical Reasoning:** Option (a) litters workspace folders with `.tmp` artifacts if preflight fails (`Halt-Before-First-Overwrite`). Option (b) falls back to non-atomic copy-truncate on target files across drives! Option (c) achieves zero live touches on preflight failure AND true per-file atomic swap on the target volume during `commit`.
- **Selection:** Option (c).
- **Trade-offs:** Requires brief same-directory write of one hidden `.iconography-tmp-*` file per committed target during `commit`, removed unconditionally in `finally`.
- **Failure Conditions:** OS permission error or disk full during temp write/swap; handled cleanly by halting loop and executing compensating rollback.
- **Verification Method:** Prototype test G3 (`C:\Users\...\Temp` staging -> `E:\...\workspace` target commit with `0` tmp leftovers) and G4/G5 fault-injection tests.
- **Residual Limits:** Does not provide multi-file OS filesystem transaction semantics (`OD-05`); honestly reported via `commit_guarantee`.

### `TDR-TL-03` — Windows NTFS Junction & Ancestor Reparse-Point Detection (`SAFE-07`)
- **Problem:** Empirical testing on Windows + Python `3.14.10` showed unprivileged `os.symlink()` fails with `WinError 1314`, while `cmd /c mklink /J` succeeds and `os.path.islink()` returns `False` for NTFS junctions.
- **Phase 1 Requirement(s):** `SAFE-07`, `OD-07`.
- **Options Considered:** (a) Check `os.path.islink()` + `Path.resolve()` only; (b) Inspect every path ancestor for `os.path.islink()`, `os.path.isjunction()`, and `stat.FILE_ATTRIBUTE_REPARSE_POINT` via `os.lstat()`, plus `os.path.realpath()` containment under `--workspace-root` at both preflight and pre-`os.replace()`.
- **Technical Reasoning:** Option (a) misses intermediate NTFS junctions when checking non-existent subpaths or lexical joins. Option (b) blocks both POSIX symlinks and Windows NTFS junctions across existing components and catches canonical escape targets.
- **Selection:** Option (b).
- **Trade-offs:** Adds minor `lstat()` ancestor overhead (`O(path depth)`, <0.1 ms).
- **Failure Conditions:** Kernel-level TOCTOU race between `lstat()` and `open()` cannot be 100% eliminated in portable stdlib Python on Windows without `O_NOFOLLOW`/dir-fd handles, though re-checking right before `_atomic_swap_same_dir` narrows the window cleanly.
- **Verification Method:** Prototype Group E creating a real `mklink /J` junction and verifying `islink=False`, `isjunction=True`, and `PATH_VIOLATION` rejection.
- **Residual Limits:** Under `EXEC = None`, host OS symlink/junction enforcement remains relied upon and disclosed (`SAFE-07`).

### `TDR-TL-04` — `O(V+E)` `direct_nodes` + Marker/Selector/Cross-File Weighted DAG Expansion Evaluation (`TQ-02`)
- **Problem:** Counting only `1` per referenced ID missed `<marker id="mk"><use href="#heavy_200_nodes"/></marker>` attached to implicit-`L` `<path>` commands, `<polyline>`/`<polygon>` vertices, `<style>` class/id selector `marker-*` bindings, and multi-hop `OD-07` cross-file sprite expansions (`> 50,000` nodes from small inputs).
- **Phase 1 Requirement(s):** `SAFE-02`, `OD-07`, `ERR-01`.
- **Options Considered:** (a) Naive AST node count only; (b) Full materialization of `<use>`/`<marker>` trees up to ceiling; (c) Unified memoized `O(V+E)` DFS across primary + transitive `OD-07` sprites using per-ID `direct_nodes` counts, containment edges, command-arity implicit-`L` & vertex-weighted marker edges (including `<style>` selector rules), capped at `MAX_EXPANDED_ELEMENTS = 50,000` and `MAX_REF_DEPTH = 16`.
- **Technical Reasoning:** Option (a) fails amplification bombs. Option (b) wastes memory allocating expanded nodes. Option (c) catches `<use>`, `<marker>`, `<feImage>`, `<pattern>`, `<clipPath>`, `<mask>`, `<textPath>`, gradient bombs, and multi-hop `OD-07` sprite bombs in `< 1 ms`–`few ms` with negligible RAM.
- **Selection:** Option (c).
- **Trade-offs:** Marker vertex weighting conservatively estimates `max(2, vertex_count)` from path command arity & `<polyline>`/`<polygon>` points without full subpath clipping simulation.
- **Failure Conditions:** Dynamic runtime DOM mutations would fall outside static Expat/`<style>` selector analysis (blocked up front by `SAFE-05` banning scripts and CSS hazards).
- **Verification Method:** Prototype Groups C (`3^10` `<use>` bomb `0.99 ms`) and Stage G PoCs `C1`, `C2`, `C4a` (implicit-`L`, `<style>` selector marker bomb, multi-hop `OD-07` 80k sprite DAG bomb -> `RESOURCE_LIMIT_EXCEEDED`).
- **Residual Limits:** Unbounded `viewBox` geometric complexity inside a single path `d` string is bounded instead by `MAX_ATTR_VALUE_BYTES = 256 KiB` and `MAX_INPUT_BYTES = 5 MiB`.

### `TDR-TL-05` — Hardened Expat with Closed-Allowlist Literal W3C DOCTYPE Strip (`TQ-01`)
- **Problem:** Python stdlib `xml.etree.ElementTree.fromstring()` silently parses plain `<!DOCTYPE>`, `<?xml-stylesheet?>`, `<![CDATA[...]]>`, and `300 KB` Billion Laughs payloads (`SEC_INGESTION_ARCHITECTURE.md` `TQ-01`), while `SAFE-01` requires fail-closed `DTD_FORBIDDEN` by default with optional user-authorized literal stripping of entity-free W3C SVG DOCTYPEs.
- **Phase 1 Requirement(s):** `SAFE-01`, `INP-01`, `ERR-01`.
- **Options Considered:** (a) Regex strip `<!DOCTYPE ...>` blindly; (b) Reject every DOCTYPE unconditionally with no override flag; (c) Fail closed via Expat `StartDoctypeDeclHandler`/`EntityDeclHandler`/`ExternalEntityRefHandler`, and under explicit `--allow-w3c-doctype-strip` allow ONLY `has_internal_subset == 0` matching closed W3C SVG 1.0/1.1 `(publicId, systemId)` pairs, strip using Expat's parsed byte boundary, and re-parse strictly with unconditional `DTD_FORBIDDEN`.
- **Technical Reasoning:** Option (a) risks comment/nested-bracket bypasses. Option (b) blocks authorized legacy W3C SVG 1.1 exports (`SAFE-01`). Option (c) guarantees zero entity expansion and two-pass strict verification.
- **Selection:** Option (c).
- **Trade-offs:** Custom non-W3C DTDs or any internal subset `[...]` still require user pre-cleaning outside the skill (`DTD_FORBIDDEN`).
- **Failure Conditions:** Fails closed (`DTD_FORBIDDEN`) if literal DOCTYPE syntax deviates from standard W3C SVG header syntax.
- **Verification Method:** Prototype Group B testing XXE, Billion Laughs, plain DOCTYPE fail-closed, and authorized strip pass + XXE strip rejection.
- **Residual Limits:** Does not strip non-W3C vendor DOCTYPE declarations.

### `TDR-TL-06` — Pure-Stdlib `struct`+`zlib` PNG Non-Empty Probe for `EXEC-03` / `VER-03`
- **Problem:** `VER-03` requires `EXEC != None + RENDER != None` to confirm non-empty raster output programmatically without Pillow or NumPy (`PORT-01`, Principle B).
- **Phase 1 Requirement(s):** `PORT-01`, `EXEC-03`, `VER-03`, `RPT-04`.
- **Options Considered:** (a) File-size `> 0` check only; (b) Require Pillow; (c) Document a ~20-line stdlib `struct` + `zlib` PNG chunk probe (`IHDR` dims + non-zero `IDAT` scanline check) in `scripts/README.md`.
- **Technical Reasoning:** Option (a) misses empty `0×0` or all-transparent PNGs (`16×16` transparent RGBA compresses to valid ~70-byte PNG!). Option (b) violates Principle B. Option (c) reliably confirms valid dimensions and non-blank pixel emission with zero dependencies.
- **Selection:** Option (c).
- **Trade-offs:** Supports PNG probes (the standard output of `resvg`, `rsvg-convert`, `inkscape`, and headless Chrome `--screenshot`); WebP companion validation checks `RIFF....WEBP` magic bytes only unless rendered pixels are viewed via `VISION`.
- **Failure Conditions:** Solid-opaque non-black background SVG rendered by an engine failing to draw foreground shapes would show non-zero pixels—consistent with `RPT-04`, this check proves `rendered` only, never `visually-inspected`.
- **Verification Method:** Prototype test comparing `16×16` opaque black PNG (`opaque=True`) vs `16×16` transparent PNG (`blank=False`).
- **Residual Limits:** Never used for `VER-04` visual quality or `QUAL-01..03` contrast/fidelity claims (`RPT-04`).

---

## 10. Layer B Acceptance Criteria (`SPECIFICATION.md` §17.1 #4 Compliant)

| Criterion ID | Applicability Scope | Observable Invariant | Verification Method | Falsification Condition | Capability Degradation Rule |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`AC-TL-01`** *(Universal Independence)* | All Layer A workflows & `SKILL.md` (`PORT-01`, `EXEC-01`) | Layer A executes 100% of core workflows with Python uninstalled and `scripts/` absent; `EXEC=None + RENDER=None` triggers `0` probing calls. | Trace `CORE`-only execution (`FS=None, EXEC=None, RENDER=None`) across Benchmark Categories 1 & 12. | Any Layer A workflow failing on missing `python`/`scripts/` or emitting probe commands under `EXEC=None`. | Under `EXEC=None`, degrade cleanly to `[manual]` checks, `SECURITY_UNVERIFIED_NO_PARSER`, and `VERIFIED_WITH_CAPABILITY_GAPS`. |
| **`AC-TL-02`** *(Least-Privilege Script Isolation)* | `svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py` (`OD-S0-03`) | `svg_audit.py` performs `0` writes; `svg_preview_sanitize.py` writes strictly inside `gettempdir()` disjoint from workspace; `svg_stage.py` writes strictly `.svg`/authorized `.png`/`.webp` inside `--workspace-root` and leaves `0` `__pycache__/`. | Static source inspection + read-only filesystem test + `run_tooling_prototypes.py` isolation tests. | `svg_audit.py` writes any file, `svg_preview_sanitize.py` writes inside workspace, `svg_stage.py` writes `.tsx`/`.html`/`.py`, or `__pycache__/` appears. | Missing `EXEC=WorkspaceWritable` disables `svg_stage.py` and falls back to in-memory validation + host `FS`. |
| **`AC-TL-03`** *(Parser & Ingestion Fail-Closed)* | All XML/file inputs (`INP-01`, `SAFE-01`, `ERR-01`) | Binary signatures, UTF-32, BOM-less UTF-16, `U+0000`, XML control chars, `.tsx`/`.vue`/`.html` return `TYPE_MISMATCH` before XML parse; any `<!DOCTYPE>`/`<!ENTITY>` aborts pre-expansion with `DTD_FORBIDDEN` unless explicitly authorized entity-free W3C strip passes strict re-parse. | Automated adversarial suite (`run_tooling_prototypes.py` Groups A & B, Benchmark Cat 11). | Any DTD/XXE/Billion-Laughs payload expands, plain DOCTYPE passes silently, or valid UTF-16LE/BE BOM SVG fails ingestion. | Under `EXEC=None`, disclose `INP-01` host pre-decoding boundary and emit `SECURITY_UNVERIFIED_NO_PARSER`. |
| **`AC-TL-04`** *(`TQ-02` & `OD-07` Graph Protection)* | All parsed SVGs & workspace sprites (`SAFE-02`, `SAFE-05`, `OD-07`) | Depth `>64`, `AST>10,000`, expanded DAG `>50,000` (incl. implicit-`L`/`<style>` markers & multi-hop sprites), CSS unit/`viewBox` `>16 MP`, filter bounds `>16×`/`>64` prims/`>256` stdDev/`NaN`, batch `>25 MiB`, or sprite cycles abort cleanly (`RESOURCE_LIMIT_EXCEEDED`/`CIRCULAR_REFERENCE`), while `repair`/`audit` supports `unexpanded_ast_only`. | Prototype Groups C, D, E & Stage G PoCs `C1`–`C4`, `D3` (`3^10` `<use>`, implicit-`L`/`<style>` `<marker>`, `cyc_main -> cyc_a -> cyc_b -> cyc_a`, `english-svg.svg`). | Expansion blowup > `50,000` nodes passes, OOM/timeout occurs, or `english-svg.svg` benign CSS CDATA / valid transform nesting `>2` causes false `Mode 5` mutations. | Under `EXEC=None`, block rendering untrusted deep-ref inputs (`SECURITY_UNVERIFIED_NO_PARSER`, `PREVIEW_BLOCKED_UNSAFE`). |
| **`AC-TL-05`** *(NTFS Junction & Path Containment)* | All file reads/writes & sprites (`SAFE-07`, `OD-07`) | `../`, UNC/protocol URIs, `.git/`, Windows reserved devices, duplicate targets, symlinks, invalid `item_id`, tampered receipt `staged_file`, unguarded `cleanup-stage`, and Windows NTFS junctions escaping `--workspace-root` or `--staging-dir` abort prior to I/O with `PATH_VIOLATION`. | Prototype Group E (`mklink /J` junction test + traversal suite) & Stage G PoCs `A2`, `A3a`, `A4`. | Any symlink or NTFS junction escape reads or writes outside `--workspace-root`, or `cleanup-stage` deletes an unverified dir. | Under `EXEC=None`, enforce lexical containment and disclose reliance on host `FS` sandbox. |
| **`AC-TL-06`** *(`Halt-Before-First-Overwrite` & Honest Rollback)* | `svg_stage.py` & batch writes (`PRES-03`, `ERR-03`, `OD-05`) | Preflight failure on item `k` under `atomic-all` causes `0` live writes; omitted/empty `--authorized-overwrite-targets` fails closed (`AUTHORIZATION_REQUIRED`); live drift triggers `HASH_MISMATCH`; mid-commit `OSError` halts immediately, attempts compensating rollback, reports exact `OUT-03` disk state (incl. `ROLLBACK_FAILED`), and always stamps `"per-file-os-replace-only (no multi-file OS transaction)"`. | Prototype Group G (`G1`–`G9`, cross-drive `C:`->`E:`, simulated `OSError` at `k=2` + rollback failure, TOCTOU drift) & Stage G PoC `A1`. | Any live file modified on `atomic-all` preflight failure, `EXDEV` crash across volumes, missing `HASH_MISMATCH`/overwrite auth, or false OS transaction claim. | Without `EXEC=WorkspaceWritable`, validate all `N` in memory first, execute sequential host `FS` writes with compensating restore + honest disclosure. |
| **`AC-TL-07`** *(`PRES-01` & `SAFE-03` Quarantine)* | Hazard-retaining SVGs (`PRES-01`, `SAFE-03`, `VER-01`) | `svg_stage.py` never silently strips or executes `<script>`/`on*`/SMIL; `svg_preview_sanitize.py` strips CSS escapes/comments/`cursor`, promotes `xmlns:xlink`, outputs clean ephemeral copy (`re_audit_verdict="CLEAN"`, `re_audit_outcome="VERIFIED_WITH_CAPABILITY_GAPS"`, `source_mutated=False`) preserving benign `data:image/{png,jpeg,webp}` rasters while rejecting workspace `--out-dir` (`PATH_VIOLATION`). | Prototype Groups F, G7, & Stage G PoCs `B1b`, `I2b`, `B3a`, `B3b`. | Original hazard file mutated during preview, script silently stripped during edit commit, external URL leaked in preview CSS, or raw hazard emitted to preview. | Under `EXEC=None`, emit `PREVIEW_BLOCKED_UNSAFE` without attempting manual regex sanitization. |
| **`AC-TL-08`** *(Engine Qualification Honesty)* | `scripts/README.md` (`EXEC-02`, `EXEC-03`, `VER-03`, `RPT-04`) | Discovered renderers undergo smoke probes classifying `None` / `Limited` / `SpecCompliant` and fontless containers accurately; stdlib PNG probe confirms `rendered` non-empty pixels without claiming `visually-inspected`. | Prototype Group H PNG probe + Phase 3+ simulated broken/filter-dropping/fontless renderer harness. | Broken or filter-dropping renderer reported `SpecCompliant`, or PNG pixel check claimed as `visually-inspected`. | When `RENDER=None` or fontless, degrade to `Unverified / Not Run` or `fontless-container` disclosure with zero fabricated exports. |
