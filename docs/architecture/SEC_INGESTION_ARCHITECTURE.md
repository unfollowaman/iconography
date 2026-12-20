# ICONOGRAPHY — Security & Ingestion Architecture (`SAFE-01`–`SAFE-07`, `INP-01`, `OD-07`)

**Workstream:** Phase 2 Agent 1 — Security Architecture Engineer  
**Authoritative Spec:** [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) (v2.0, `OD-01`–`OD-07` Ratified)  
**Shared Contract:** [`WORKSTREAM_LEDGER.md`](file:///E:/Antigravity/Projects/Iconography/docs/architecture/WORKSTREAM_LEDGER.md)  
**Stage 0 Audit Traceability:** `CF-05`, `CF-06`, `CF-07`, `CF-08`, `CF-09`, `CF-10`, `OD-S0-03`, `TQ-01`, `TQ-02`, `TQ-09`  
**Empirical Prototype Suite (Python 3.14.10 / Expat 2.9.0):** [`sec_prototype.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/security/sec_prototype.py) · [`test_sec_prototype.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/security/test_sec_prototype.py) (`23/23` tests passed in `2.411s` under `python -B`, `pycache_exists=False`)  
**Aligned Peer Contracts:** `@tooling` (`EXECUTION_TOOLING_ARCHITECTURE.md`, `#22`, `#25`, `#35`, `#41`, `#49`), `@qa-arch` (`QA_VERIFICATION_ARCHITECTURE.md`, `#21`, `#25`, `#30`, `#47`), `@svg-eng` (`#13`, `#23`, `#44`), `@core-arch` (`#45`), `@portability` (`#24`, `#46`), Coordinator Stage G / G.2 (`#41`, `#43`, `#53`, `#54`)

---

## 1. SVG Threat Model

SVG is an active XML/DOM/CSS/SMIL compound document format rather than an inert bitmap. Treating SVG ingestion or rendering as plain-text formatting exposes agent hosts, local filesystems, headless rasterizers, and user browsers to deterministic parser, filesystem, rendering, and execution exploits.

### 1.1 Trust Boundaries & Assets at Risk

| Boundary ID | Crossing | Untrusted Inputs | Protected Assets & Host Invariants |
| :--- | :--- | :--- | :--- |
| **TB-1: Host Ingestion** | User upload / workspace file read → `CORE` / `svg_audit.py` | Malformed bytes, binary files renamed `.svg`, `.tsx`/`.vue`/`.html` host code (`OD-06`), `.svgz`, NUL/control bytes (`INP-01`), oversized files | Parser availability, encoding integrity, host component files, strict `TYPE_MISMATCH` separation |
| **TB-2: XML Parser & Entity Engine** | Raw UTF-8/UTF-16 XML text → `xml.parsers.expat` | `<!DOCTYPE>`, `<!ENTITY>`, parameter entities, external DTDs, Billion Laughs, `<?xml-stylesheet?>` (`SAFE-01`) | Local file confidentiality (XXE), internal network endpoints (SSRF), memory/CPU availability |
| **TB-3: Graph & Geometry Evaluator** | Parsed AST → reference resolver / renderer | Deep nesting, attribute floods, cyclic `#ref`, `<use>`/`<marker>`/`<feImage>`/`<pattern>`/gradient amplification DAGs, extreme `viewBox`/`stdDeviation` (`SAFE-02`) | Renderer & host RAM/CPU/timeout bounds (`RESOURCE_LIMIT_EXCEEDED`, `CIRCULAR_REFERENCE`) |
| **TB-4: Workspace Filesystem & Sprite Links** | File paths / batch specs / `<use href="sprites.svg#id">` → `FS` | `../` traversal, absolute/UNC paths, `file://`/`http://`, `.git/`, Windows reserved devices (`CON`, `NUL`), NTFS junctions/symlinks, transitive hostile sprites (`SAFE-07`, `OD-07`) | Workspace containment, repo integrity, zero unauthorized reads/writes |
| **TB-5: Preview & Artifact Surface** | Existing/audited SVG → `RENDER`, `PREVIEW=InteractiveDOM`, `PREVIEW=PassiveArtifact` | `<script>`, `on*`, `javascript:`/`data:image/svg+xml`, HTML5 `<![CDATA[...]]>` breakouts, `<foreignObject>`, SMIL mutations/triggers, CSS `@import`/`url()`/`\xx` escapes (`SAFE-03`, `SAFE-05`) | IDE/browser session origin, artifact panel DOM, user credentials (UNC/SSRF) |
| **TB-6: Deliverable Emission** | Agent synthesis / edit → `.svg` output / fenced XML | LLM hallucinated `<image>` wrappers (`SAFE-06`), raw `<![CDATA[...]]>`, unescaped `data:`, silent removal of `PRES-01` scripts/sprites (`SAFE-04`, `PRES-01`) | Downstream consumer XSS safety (`Strict SVG 1.1` / `Modern Static`), user asset preservation contracts |

### 1.2 Threat Categories & Canonical Mitigations

| Threat ID | Vector Family | Concrete Attack Payloads | Governing Reqs | Primary Control |
| :--- | :--- | :--- | :--- | :--- |
| **TH-01** | **Binary & Framework Masquerade** | PNG/JPEG/GIF/WebP/PDF/ZIP/MZ/ELF/gzip-`.svgz` bytes, UTF-32 BOM, invalid UTF-8/UTF-16, `U+0000` NUL, XML control chars `U+0001..001F`, `.tsx`/`.vue`/`.html` files | `INP-01`, `OD-06` | Bounded byte sniff + strict UTF-8/UTF-16 BOM decode + disallowed char regex + root `<svg>` check → `TYPE_MISMATCH` |
| **TH-02** | **DTD, XXE & Entity Expansion** | External `SYSTEM`/`PUBLIC` DTDs, `%pe;` parameter XXE, `file://`/`http://` entities, Billion Laughs (`&lol6;`), plain legacy `<!DOCTYPE svg ...>` | `SAFE-01`, `ERR-01` | Prolog-scoped guard + all 8 Expat DTD/entity handlers armed to abort before internal subset → `DTD_FORBIDDEN` |
| **TH-03** | **Structural & Amplification DoS** | Depth `> 64`, `> 10k` raw elements, `> 128` attrs/node, `<use>`/`<feImage>` diamond DAGs (`4^10`), implicit-`L` `<marker>` & `<style>` selector bombs, `href` gradient cycles, `50000×50000` `viewBox` / `50000pt` units, `filter width="50"` / `stdDeviation="NaN"` | `SAFE-02`, `TQ-02` | Streaming element/depth/attr/byte counters + `O(V+E)` cross-file command-arity marker & `<style>` DAG DP + CSS unit/finite-float/axis/area/filter caps → `RESOURCE_LIMIT_EXCEEDED` / `CIRCULAR_REFERENCE` |
| **TH-04** | **Direct & Obfuscated Active XSS** | `<script>`, `on*` (`onload`, `onbegin`, `onfocusin`), `xmlns:x=".../xlink" x:href`, `&#x6a;ava&#x09;script:`, double URL-encoded `data:image/svg+xml`, MIME-spoofed `data:image/png;base64,<svg...>`, `<foreignObject><iframe>`, SVG Tiny `<handler>`/`<listener>` | `SAFE-04`, `SAFE-05` | Namespace-aware Expat AST (`namespace_prefixes=True`), iterative URI decode, Base64/raster magic-byte verification, static element/attr allowlist |
| **TH-05** | **HTML5 `<![CDATA[...]]>` Breakout & Polyglots** | `<style><![CDATA[</style><script>alert(1)</script>]]></style>`, `<title><![CDATA[</title><svg onload=...>]]></title>`, `<?xml-stylesheet href="..."?>` | `SAFE-04`, `SAFE-05`, `CF-07` | Expat `StartCdataSectionHandler`/`EndCdataSectionHandler` + `ProcessingInstructionHandler` (preserving boundaries discarded by `ElementTree`) |
| **TH-06** | **SMIL & CSS Injection / SSRF** | `<animate attributeName="xlink:href" values="javascript:...">`, `begin="accessKey(a)"`, `<set attributeName="fill" to="url(https://...)">`, CSS `@import`, `@font-face`, `\75\72\6c(...)` escapes, presentation-attr `filter="url(http://...)"` | `SAFE-05`, `PRES-01` | CSS comment strip + hex escape decoder + `url(...)` extractor across `<style>`, `style=""`, presentation attrs, and SMIL `attributeName`/`from`/`to`/`values` |
| **TH-07** | **Traversal, Junction Escape & Transitive Sprite Poison** | `../`, `\\server\share`, `.git/config.svg`, `CON.svg`, NTFS `mklink /J` junctions (`os.path.islink()==False`), `<use href="sprites.svg#id">` where `sprites.svg` carries XSS/DTD/cross-file cycle/amplification | `SAFE-07`, `OD-07`, `PRES-01` | `os.lstat()` ancestor walk (`isjunction` + `FILE_ATTRIBUTE_REPARSE_POINT` + `S_ISLNK`), `realpath` + `commonpath`, transitive sprite DAG budget & visited-file stack |
| **TH-08** | **Unsafe Preview Mounting & Pipeline Inversion** | Rendering/mounting raw untrusted SVGs before parse/security checks (`CF-06`), LLM text "sanitization" under `EXEC=None`, echoing `PRES-01` active hazards into `PassiveArtifact` | `SAFE-03`, `ERR-01` | Parse/security strictly BEFORE render/preview; `svg_preview_sanitize.py` out-of-workspace ephemeral copy; `PREVIEW_BLOCKED_UNSAFE` under `EXEC=None` |
| **TH-09** | **Disguised Raster Wrapper** | Wrapping untraced PNG/JPEG/WebP inside `<svg><image href="data:image/png;..."/></svg>` as a vector deliverable | `SAFE-06`, §16 | Zero `<image>` elements allowed in newly authored/reconstructed deliverables (`Mode 1`, `Mode 4`, new `Mode 3` elements) |

---

## 2. Security Architecture

ICONOGRAPHY enforces defense-in-depth across three architecturally separated layers without compromising `PORT-01` zero-dependency execution under `CORE=AlwaysPresent`.

### 2.1 Layered Security Controls

1. **Universal Core (`Layer A` — `CORE = AlwaysPresent`):**
   - Enforces `SAFE-04` (zero-`script`, zero-`on*`, zero-`data:`, zero-`<![CDATA[...]]>`, zero-`<foreignObject>`, zero-SMIL, zero-external URI) and `SAFE-06` (zero `<image>`) by construction on all newly authored/reconstructed markup.
   - Executes lexical `INP-01` / `SAFE-01` / `SAFE-05` / `SAFE-07` inspections manually when `EXEC=None`, **explicitly prohibits** claiming machine parser/XSS clearance (`SECURITY_UNVERIFIED_NO_PARSER`), and **forbids** LLM-eyeball preview sanitization (`PREVIEW_BLOCKED_UNSAFE`, `SAFE-03`).
2. **Optional Hardened Tooling (`Layer B` — Python 3 Stdlib, `Python >= 3.10.3` / `expat >= 2.4.0`, verified on `Python 3.14.10` / `expat_2.9.0`, `OD-S0-03`):**
   - **Least-Privilege Three-Script Split:**
     - `scripts/svg_audit.py`: **Zero filesystem writes.** Performs `INP-01` byte/BOM/encoding validation, `SAFE-01` fail-closed Expat DTD/entity rejection, `SAFE-02` DAG amplification/cycle analysis, `SAFE-05` evasion-resistant hazard detection, `SAFE-07` symlink/junction containment, and `OD-07` transitive workspace sprite auditing.
     - `scripts/svg_preview_sanitize.py`: **Writes strictly to an isolated OS ephemeral temp directory outside `--workspace-root`.** Enforces full `svg_audit.py` preflight (`INP-01` + `SAFE-01..02`) before emitting an AST-allowlisted static preview copy (`SAFE-03`), re-auditing the sanitized output before returning `sanitized_preview_path` + `sanitized_sha256`.
     - `scripts/svg_stage.py`: **Authorized SVG-only staging & per-file `os.replace()` commit (`EXEC=WorkspaceWritable` + `FS=ReadWrite`).** Invokes `svg_audit.py` preflight across all *N* items (`Halt-Before-First-Overwrite`, `ERR-03`), enforces `SAFE-07` target containment, never silently strips/executes scripts (`PRES-01`), and never claims OS-level multi-file crash atomicity (`OD-05`).
3. **External Execution Sandboxes (`RENDER` / `PREVIEW = InteractiveDOM`):**
   - Headless renderers (`resvg`, `rsvg-convert`, `inkscape`, headless browser) execute **only after** Layer B (or clean newly authored `SAFE-04` generation + `SAFE-03` gate) clears the asset, with scripting disabled, outbound network/local-file/UNC access disabled (`http://`, `https://`, `//`, `file://`, `\\...`), CSP `script-src 'none'` where browser-hosted, and `SAFE-02` viewport/timeout caps (`scripts/README.md`).

### 2.2 Precedence (`INP-02`), Autonomy Tiers (`AUTO-01`) & Fail-Closed Invariant (`ERR-01`)

- **Precedence (`INP-02`):** Hard security invariants (`SAFE-01..07`, Autonomy Tier 4) occupy Precedence Level 1 and outrank user style requests, reference visuals, and defaults. For existing assets in `Modes 2, 3, 5`, `Optimize`, and `Inspect & Audit`, `SAFE-04`/`SAFE-06` apply strictly to newly authored/added elements, while pre-existing active/external constructs follow `PRES-01` quarantine/Tier 3 preservation under Precedence Level 3.
- **Autonomy Tier Security Mapping (`AUTO-01`):**
  - **Tier 1 (Autonomous):** Emitting `SAFE-04`-clean static XML; disabling DTD/XXE/external entities/network in parsers and renderers; running read-only `Inspect & Audit`; enforcing `SAFE-07` containment.
  - **Tier 3 (Pre-Action Authorization / Meta-Consumer `BLOCKED_PRECONDITION`):**
    1. Stripping pre-existing `PRES-01` active hazards (`<script>`, `on*`, SMIL, `<foreignObject>`, non-sprite external refs) in `Modes 2, 3, 5` or `Optimize` (Meta-Consumer key: `strip_hazards`; CLI preserve opt-in on `svg_stage.py`: `--allow-preserved-hazards` mapping to `strip_hazards: false` + explicit preserve consent).
    2. Stripping an **entity-free standard W3C SVG `<!DOCTYPE>` header** literally without expanding entities (`SAFE-01`; CLI flag `--allow-w3c-doctype-strip`, canonical Meta-Consumer key: `allow_w3c_doctype_strip`).
    3. Retaining hazards on `Mode 3` derived variants (otherwise `Mode 3` defaults derived assets to static `SAFE-04` outputs).
    *(Full canonical 12-key Meta-Consumer `pre_authorizations` set aligned in §8.1 per `#43`.)*
  - **Tier 4 (Hard Refusal):** Executing untrusted `<script>`/`on*`; enabling DTD/XXE/external entity resolution; allowing SSRF/UNC/local reads in renderers; path-traversal writes; wrapping rasters inside `<image>` as vector deliverables (`SAFE-06`); manual LLM preview sanitization under `EXEC=None` (`SAFE-03`); retrying failed parses/renders with weakened security controls (`ERR-01`).

### 2.3 Six-Axis Security Capability Matrix & `RPT-01` Gating

| Capability State | Security Verification Reachable | Preview Isolation (`SAFE-03`) | Max `RPT-01` Outcome State | Required Security Caveats / Tokens |
| :--- | :--- | :--- | :--- | :--- |
| `EXEC != None` (`Isolated` or `WorkspaceWritable`) + `RENDER=SpecCompliant` (or full `InteractiveDOM`) + `VISION=ClosedLoop` | Full Python 3 stdlib `expat` AST + `INP-01` + `SAFE-01..07` + `OD-07` transitive sprites | Clean SVGs preview directly; `PRES-01` hazard SVGs preview ONLY via `svg_preview_sanitize.py` (`sanitized-copy`) or isolated non-script CSP sandbox | `VERIFIED_COMPLETE` *(capped at `VERIFIED_WITH_CAPABILITY_GAPS` if `sanitized-copy` used or `OD-07` sprite render waived)* | `rendered [sanitized-copy]` + `visually-inspected [sanitized-copy]` when sanitized copy rendered (`VER-01`) |
| `EXEC != None` + `VISION != ClosedLoop` / `RENDER=Limited` / `None` | Full deterministic AST security clearance (`XML/parser-checked`) | Same `SAFE-03` quarantine; `RENDER=None` skips render | `VERIFIED_WITH_CAPABILITY_GAPS` | `Unverified / Not Run` visual/render gaps; zero `SECURITY_UNVERIFIED_NO_PARSER` |
| `EXEC = None` + `PREVIEW = InteractiveDOM` | Host XML DOM parse diagnostics for clean newly authored SVG only; **no** Python `INP-01` raw byte/BOM or `OD-07` sprite AST | Newly authored `SAFE-04`-clean SVGs may render; untrusted/`PRES-01` SVGs **blocked** (`PREVIEW_BLOCKED_UNSAFE`) unless host enforces non-script/network CSP `<img>` sandbox | `VERIFIED_WITH_CAPABILITY_GAPS` *(strictly forbidden from `VERIFIED_COMPLETE` by `RPT-01`)* | `SECURITY_UNVERIFIED_NO_PARSER` on untrusted inputs; `PREVIEW_BLOCKED_UNSAFE` if preview blocked; lexical `SAFE-07` host-symlink reliance disclosure |
| `EXEC = None` + `PREVIEW = PassiveArtifact` | Manual source audit only (`source-syntax-reviewed`) | **Never** echo untrusted/`PRES-01` active-hazard SVGs into auto-rendered artifact panels (`PREVIEW_BLOCKED_UNSAFE`); clean `SAFE-04` only | `VERIFIED_WITH_CAPABILITY_GAPS` | `SECURITY_UNVERIFIED_NO_PARSER` + `PREVIEW_BLOCKED_UNSAFE` (zero `HasRenderEngine` credit) |
| `EXEC = None` + `PREVIEW = None` (`CORE`-Only) | Manual source audit only | None | `VERIFIED_WITH_CAPABILITY_GAPS` | `SECURITY_UNVERIFIED_NO_PARSER` on untrusted inputs + host symlink disclosure (`SAFE-07`) |

---

## 3. Corrected Ingestion & Validation Sequence (`CF-06` Fix)

Stage 0 Audit finding `CF-06` identified a **Blocking Security Inversion** in the recovered v1.x documents (`E:\New\ARCHITECTURE.md` §9.2 and `E:\New\quality-assurance.md` §9), where rendering and visual inspection (Stage 6) executed **before** XML parsing, DTD blocking, DoS checks, and script scanning (Stage 7). Under ICONOGRAPHY Phase 2, **no untrusted or pre-existing SVG may ever reach a rasterizer, browser DOM, or artifact preview panel before passing Ingestion and Security Clearance**.

```
[Input SVG / Batch / Sprite Graph]
   │
   ▼
Phase 0: Capability Introspection & Path Containment (EXEC-01, SAFE-07)
   ├─ Determine 6-axis context from session (zero probes if EXEC=None & RENDER=None)
   ├─ Validate all target/input paths against --workspace-root BEFORE opening files
   │  └─ Traversal / .. / UNC / scheme / .git / Windows reserved / symlink or NTFS junction ─▶ [PATH_VIOLATION -> BLOCKED_PRECONDITION]
   │
   ▼
Phase 1: Bounded Byte Intake & Encoding Integrity (INP-01, OD-06)
   ├─ Read up to MAX_INPUT_BYTES (5 MiB; 2 MiB per sprite); abort if exceeded ──────────────▶ [RESOURCE_LIMIT_EXCEEDED -> BLOCKED_PRECONDITION]
   ├─ Reject .tsx/.jsx/.vue/.html extensions, binary magic bytes, .svgz, UTF-32 BOM ────────▶ [TYPE_MISMATCH -> BLOCKED_PRECONDITION]
   ├─ Decode strictly as UTF-8 or BOM-declared UTF-16 (LE/BE)
   └─ Reject U+0000, unpaired surrogates, XML-illegal control chars, HTML/JS prologs ───────▶ [TYPE_MISMATCH -> BLOCKED_PRECONDITION]
   │
   ▼
Phase 2: Prolog DTD Guard & Hardened Expat Streaming AST Parse (SAFE-01, TQ-01, TQ-02)
   ├─ Prolog-scoped lexical check (outside comments): reject <!DOCTYPE>/<!ENTITY>
   │  └─ (Exception ONLY if --allow-w3c-doctype-strip authorized & literal matches entity-free W3C SVG 1.0/1.1/Basic/Tiny)
   ├─ Parse with xml.parsers.expat.ParserCreate("UTF-8", " "), namespace_prefixes=True
   │  ├─ All 8 DTD/entity handlers armed to abort before internal subset expansion ─────────▶ [DTD_FORBIDDEN -> BLOCKED_PRECONDITION]
   │  ├─ Validate XmlDeclHandler encoding (UTF-8 or UTF-16-matched), track PIs & CDATA sections
   │  └─ Enforce depth<=64, ast<=10k, attrs<=128, attr<=256KiB (1MiB data:), text<=4MiB, 5s ─▶ [RESOURCE_LIMIT_EXCEEDED -> BLOCKED_PRECONDITION]
   └─ Verify well-formed root <svg> in http://www.w3.org/2000/svg ───────────────────────────▶ [XML_SYNTAX_ERROR / TYPE_MISMATCH]
   │
   ▼
Phase 3: Graph Ceilings, Hazard Scan & Transitive OD-07 Sprite Closure (SAFE-02, SAFE-05, OD-07)
   ├─ Check CSS-unit-normalized viewBox/width/height <= 8192px & 16,777,216px^2; finite floats (no NaN/Inf); filter stdDev<=256, prims<=64, OBB<=16x ──▶ [RESOURCE_LIMIT_EXCEEDED -> BLOCKED_PRECONDITION]
   ├─ O(V+E) cross-file command-arity marker & <style>-selector DAG DP across <use>, <marker>, <feImage>, <pattern>, <clipPath>, <mask>, <textPath>, gradients:
   │  ├─ Amplification > 50,000 expanded nodes or ref_depth > 16 ──────────────────────────▶ [RESOURCE_LIMIT_EXCEEDED -> BLOCKED_PRECONDITION]
   │  └─ Cycle detected:
   │     ├─ Evaluation/preview/create modes -> abort immediately ────────────────────────────▶ [CIRCULAR_REFERENCE -> BLOCKED_PRECONDITION]
   │     └─ Mode 5 / Inspect & Audit (--unexpanded-ast-on-cycle) -> log exact cycle path, continue bounded unexpanded AST scan [VERIFIED_WITH_CAPABILITY_GAPS + unexpanded-ast-only]
   ├─ Scan AST + decoded URIs + unescaped CSS + CDATA + PIs + SMIL for SAFE-04/05/PRES-01 hazards
   └─ Resolve relative <use href="sprites.svg#id"> via SAFE-07 -> recurse Phases 1-3 (hops<=4, files<=16, total<=8MiB, shared 50k DAG budget)
   │
   ▼
Phase 4: Static Engineering Audit & SAFE-03 Preview Isolation Gate (VER-02, SAFE-03, PRES-01)
   ├─ Run ENG-01..16 / profile / baseline / bounds / NCName / typed-ref checks on AST
   ├─ Evaluate SAFE-03 quarantine requirement:
   │  ├─ Newly authored SAFE-04 clean & zero external refs ─▶ Eligible for direct HasRenderEngine
   │  ├─ PRES-01 active/external hazard + EXEC != None ────▶ Must run svg_preview_sanitize.py (out-of-workspace temp) [sanitized-copy]
   │  ├─ PRES-01 / untrusted + EXEC = None ────────────────▶ Abort preview [PREVIEW_BLOCKED_UNSAFE] + [SECURITY_UNVERIFIED_NO_PARSER]
   │  └─ PREVIEW = PassiveArtifact + active hazard ────────▶ Do NOT auto-render artifact; code/text disclosure only
   │
   ▼
Phase 5: Isolated Render & Closed-Loop Visual Inspection (VER-03, VER-04, VER-05)
   ├─ Execute ONLY on cleared asset or sanitized-copy with JS/network/file/UNC disabled
   └─ Run multi-scale / light-dark / contact-sheet checks (bounded by PORT-04 retry budget)
   │
   ▼
Phase 6: Post-Final-Artifact Currency, Diff & Capability-Scoped Delivery (VER-01, VER-06, PRES-03, ERR-03)
   ├─ ANY edit in Phase 5 loops back through Phases 1-5 on exact final artifact (VER-01!)
   └─ Stage/commit via svg_stage.py (EXEC=WorkspaceWritable) or in-memory validated host FS + read-back diff, or fenced XML
```

*(Greenfield authoring exception: In `Mode 1` / `Mode 4` where no pre-existing SVG is ingested, Phases 1–4 run on the **synthesized candidate SVG** strictly BEFORE Phase 5 rendering/preview mounting.)*

---

## 4. Parser-Hardening Design (`TQ-01` & `TQ-02`)

### 4.1 Why Python Stdlib `xml.etree.ElementTree` Alone Fails `SAFE-01` and `SAFE-02` (`TQ-01`)

Empirical testing on **Python 3.14.10 (`expat_2.9.0`)** proved that naive `xml.etree.ElementTree.fromstring()` violates both `SAFE-01` and `SAFE-02` (`test_14_stdlib_elementtree_negative_baseline_vs_hardened_expat`, [`probe_expat.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/security/probe_expat.py)):

1. **Silently Accepts `<!DOCTYPE>`:** `ElementTree.fromstring()` accepted a plain `<!DOCTYPE svg PUBLIC ...>` declaration with zero error (`SAFE-01` violation; `CF-05` regression).
2. **Silently Expands Sub-Threshold Billion Laughs:** `ElementTree.fromstring()` silently expanded a 5-level `10^5` Billion Laughs payload (`<!ENTITY l6 ...>`) to **300,000 characters** (`len("".join(et_root.itertext())) == 300_000`) because Expat's built-in Billion Laughs activation threshold is multi-megabyte by default.
3. **Discards `<?xml-stylesheet?>`:** `ElementTree.fromstring()` silently accepted and discarded `<?xml-stylesheet href="http://evil/x.css"?>` without surfacing it in the tree (`SAFE-01`/`SAFE-05` blind spot).
4. **Erases `<![CDATA[...]]>` Boundaries:** `ElementTree.fromstring()` flattened `<style><![CDATA[</style><script>alert(1)</script>]]></style>` into normal element text, destroying evidence that a `<![CDATA[...]]>` section existed (`SAFE-04`/`SAFE-05` blind spot).
5. **Resolves Namespace Aliases Only Indirectly:** Checking `xlink:href` via raw regex misses `<use xmlns:x="http://www.w3.org/1999/xlink" x:href="javascript:..."/>`.

### 4.2 Hardened Expat Architecture & Verified Traps

Layer B (`svg_audit.py` and `svg_preview_sanitize.py`) uses **`xml.parsers.expat.ParserCreate("UTF-8", " ")`** directly with `p.namespace_prefixes = True`, wrapped behind two mandatory pre-parse gates:

1. **Bounded Byte & BOM/Encoding Gate (`INP-01`):**
   - Check `len(raw) <= MAX_INPUT_BYTES` before decoding.
   - Check UTF-32 BOMs (`\xff\xfe\x00\x00`, `\x00\x00\xfe\xff`) **before** UTF-16 LE BOM (`\xff\xfe`) because UTF-32 LE shares the `\xff\xfe` prefix.
   - Reject binary magic bytes (PNG, JPEG, GIF87a/89a, WebP, BMP, ICO/CUR, PDF, ZIP, GZIP/SVGZ, PE `MZ`, ELF, Mach-O) and `.tsx`/`.jsx`/`.vue`/`.html` extensions/signatures.
   - Decode strictly (`errors="strict"`) as UTF-16 LE/BE (when BOM-declared) or UTF-8 (stripping optional UTF-8 BOM `\xef\xbb\xbf`).
   - Reject `U+0000` (`NUL`), unpaired UTF-16 surrogates (`\ud800-\udfff`), and disallowed XML 1.0 control characters (`\x00-\x08`, `\x0b-\x0c`, `\x0e-\x1f`, `\ufffe-\uffff`) with line/column/byte offset diagnostics.
2. **Prolog-Scoped DTD Lexical Guard & Closed W3C Strip (`SAFE-01`):**
   - Scans strictly the XML prolog (prior to the first non-comment/non-PI `<tag` start) ignoring XML comments (`<!-- ... -->`) so `<!-- <!DOCTYPE svg> -->` inside comments and `<!DOCTYPE` inside `<text>`/`<![CDATA[` do **not** false-positive, while truncated/malformed prologs (`<!DOCTYPE svg PUBLIC "unclosed`) still fail closed with `DTD_FORBIDDEN`.
   - When `--allow-w3c-doctype-strip` is explicitly passed (representing Tier 3 user consent or Meta-Consumer `allow_w3c_doctype_strip`), matches ONLY a closed allowlist of exact **entity-free W3C SVG DOCTYPE literals** (SVG 1.0 `REC-SVG-20010904`, SVG 1.1 `Graphics/SVG/1.1/DTD/svg11.dtd`, SVG 1.1 Basic/Tiny) with zero `[` internal subset and zero `<!ENTITY`, strips only that literal span, sets `dtd_stripped: true`, and still runs the full parser with all DTD abort handlers armed.
3. **Verified UTF-16 XML Declaration Trap Fix:**
   - **Empirical Finding (`probe_expat_deep.py`):** Passing UTF-8-reencoded bytes of a file containing `<?xml version="1.0" encoding="UTF-16"?>` to `expat.ParserCreate(None)` fails with `ExpatError: encoding specified in XML declaration is incorrect`. Passing `ParserCreate("UTF-8", " ")` overrides Expat's input decoder cleanly so valid UTF-16 LE/BE BOM SVGs parse without error, while `XmlDeclHandler(version, encoding, standalone)` enforces that any declared `encoding="..."` matches the input (`utf-8` for UTF-8 inputs; `utf-16`/`utf-16le`/`utf-16be`/`utf-8` for BOM-declared UTF-16 inputs), rejecting legacy encodings like `ISO-8859-1` (`TYPE_MISMATCH`).
4. **Expat Callback & Defense-in-Depth Configuration:**
   - **Fail-Closed DTD/Entity Handlers** (raising `SecurityAbort("DTD_FORBIDDEN")` immediately): `StartDoctypeDeclHandler`, `EntityDeclHandler`, `UnparsedEntityDeclHandler`, `NotationDeclHandler`, `ElementDeclHandler`, `AttlistDeclHandler`, `ExternalEntityRefHandler`, `SkippedEntityHandler`. *Empirically verified (`probe_expat_deep.py`)*: `StartDoctypeDeclHandler` fires **before** parsing the internal `[...]` subset, halting even malformed internal subsets before any entity table allocation.
   - **Expat 2.9.0 Hardening Calls:** `SetParamEntityParsing(expat.XML_PARAM_ENTITY_PARSING_NEVER)`, `SetBillionLaughsAttackProtectionMaximumAmplification(2.0)`, `SetBillionLaughsAttackProtectionActivationThreshold(10_000)` (unified with `EXECUTION_TOOLING_ARCHITECTURE.md`; `StartDoctypeDeclHandler` already aborts prior to any entity declaration).
   - **Security-Visibility Handlers:** `ProcessingInstructionHandler` (catches `<?xml-stylesheet?>`), `StartCdataSectionHandler` / `EndCdataSectionHandler` (preserves `<![CDATA[...]]>` spans and parent element context), `CommentHandler` (checks cumulative text budget and `--` violations per `ENG-01`), and `StartElementHandler` / `EndElementHandler` (tracks `CurrentLineNumber`, `CurrentColumnNumber`, `CurrentByteIndex`, namespaces, depth, and element/attribute caps across `65,536`-byte streaming chunks).

### 4.3 Calibrated Resource & Amplification Ceilings (`TQ-02`, Aligned with `@tooling`)

Every numeric ceiling below carries an explicit engineering/resource rationale per `SPECIFICATION.md` §17.1 #4 and triggers `RESOURCE_LIMIT_EXCEEDED` (`BLOCKED_PRECONDITION`, exit code `3`) when breached:

| Ceiling Constant | Value | Scope | Geometric / Resource Justification |
| :--- | :--- | :--- | :--- |
| `MAX_INPUT_BYTES` | `5 MiB` (`5,242,880 B`) | Primary input SVG | Accommodates large bloated legacy SVGs (e.g., `E:\New\svgs\` at `25–43 KiB`, `100×` headroom) and legitimate `1 MiB` embedded raster advisories while bounding UTF-8/AST RAM (`~40 MiB` peak) and CLI latency. |
| `MAX_SPRITE_BYTES` | `2 MiB` (`2,097,152 B`) | Single `OD-07` sprite file | Multi-hundred-icon `<symbol>` sprite sheets average `50–400 KiB`; `2 MiB` gives `>5×` headroom without risking OOM across 16 sprite files. |
| `MAX_SPRITE_TOTAL_BYTES` | `8 MiB` (`8,388,608 B`) | Cumulative transitive sprites | Bounds total disk bytes read across a transitive sprite dependency tree. |
| `MAX_SPRITE_FILES` | `16` | Transitive distinct sprite files | Prevents wide fanout filesystem reading across deep workspace sprite graphs. |
| `MAX_SPRITE_HOPS` | `4` | Cross-file sprite chain depth | Legitimate sprite architecture is 1–2 hops (`icon -> sprites.svg`); 4 hops allows nested symbol partials while catching runaway chains. |
| `MAX_XML_DEPTH` | `64` | XML element nesting depth | `Profile 1–3` SVG hierarchies rarely exceed `12–20` nested `<g>`/`<defs>` levels; `64` provides `>3×` headroom while blocking recursive XML stack-overflow payloads well below Python's recursion limit (`1000`). |
| `MAX_AST_ELEMENTS` | `10,000` | Raw AST nodes per file | `Profile 1–3` static vectors contain `5–500` elements (bloated `E:\New\svgs\english-svg.svg` has `<1,000`); `10,000` allows complex schematics while capping parse/scan time (`<100 ms`). |
| `MAX_EXPANDED_ELEMENTS` | `50,000` | Cumulative DAG-weighted instances | Computed in `O(V+E)` time & `O(V)` memory via unified cross-file DAG DP (`(file_key, id)`) across `<use>`, `<marker>` (command-arity path vertices incl. implicit `L` after `M` + `<style>` selector rules), `<feImage>`, `<pattern>`, `<clipPath>`, `<mask>`, `<textPath>`, and gradient `href` chains—catching `4^10` diamonds & `30,000`-vertex implicit-`L` marker bombs in `<1 ms`. |
| `MAX_REF_DEPTH` | `16` | Intra-file reference chain hops | Caps deep linear chains (`g1 -> g2 -> ... -> g17`) for gradients, `<use>`, and `<feImage>` distinct from cross-file sprite hops. |
| `MAX_ATTRS_PER_ELEMENT` | `128` | Attributes on any single element | Standard SVG elements carry `1–20` attributes; `128` stops single-element attribute-hash flooding. |
| `MAX_ATTR_VALUE_BYTES` | `256 KiB` (`1 MiB` for `href`/`xlink:href` `data:`) | Single attribute byte length | Prevents multi-megabyte `d="..."` or `style="..."` parser stalls while allowing `PRES-01`/`PRES-04` embedded `data:image/png` / `jpeg` / `webp` inspection up to `1 MiB`. |
| `MAX_TOTAL_TEXT_BYTES` | `4 MiB` | Cumulative text/CDATA/comment bytes | Bounds memory from repeated large comment/text nodes within `MAX_INPUT_BYTES`. |
| `MAX_RENDER_AXIS_PX` | `8,192` px | Single `viewBox` / CSS-unit `width` / `height` / `userSpaceOnUse` filter axis | Parses `px`/`pt`/`pc`/`in`/`cm`/`mm`/`Q` & scientific notation; rejects `NaN`/`Inf`; allows `8K` banners (`8192 × 1024`) while blocking `50000pt` / `1e6` OOM allocations. |
| `MAX_RENDER_VIEWPORT_PX` | `16,777,216` px² (`4096×4096`) | Total render canvas area | `4096×4096` RGBA8 framebuffer = `64 MiB` uncompressed; blocks `viewBox="0 0 5000 5000"` (`25 MP`) and `width="5000" height="5000"` OOM crashes. |
| `MAX_FILTER_STD_DEV` | `256.0` | `<feGaussianBlur stdDeviation>` | `3σ = 768` user units blur radius; rejects `NaN`/`Inf` (`not math.isfinite`) and multi-thousand-pixel kernel CPU hangs. |
| `MAX_FILTER_PRIMITIVES` | `64` | `<fe*>` primitives per `<filter>` | Complex drop/inner shadows use `2–8` primitives; `64` prevents filter-graph fanout DoS. |
| `MAX_FILTER_AREA_MULTIPLIER` | `16.0` | `objectBoundingBox` filter `width`/`height` scale (`%` or unitless) | Handles BOTH percentage (`10000%`) and unitless (`width="50"`) OBB multipliers, plus `userSpaceOnUse` pixel bounds against `MAX_RENDER_*`. |
| `PARSE_TIMEOUT_MS` | `5,000` ms | Wall-clock parse/audit timeout | Checked every 256 elements & per 64 KiB chunk; fails closed with `RESOURCE_LIMIT_EXCEEDED`. |
| `MAX_BATCH_FILES` / `BYTES` | `100` files / `25 MiB` | `batch-check` / `svg_stage.py` | Prevents unbounded batch memory exhaustion (`@tooling` `#22`). |

---

## 5. Hazard Classification & Multi-Vector Evasion Matrix

Security inspection strictly separates **Hard Blocks**, **Active/External Hazards**, and **Preserved Safe/Advisory Constructs**, scoped by operating mode (`SAFE-04` for newly authored/added elements vs. `SAFE-05`/`PRES-01`/`MODE-05` for pre-existing assets).

### 5.1 Three-Class Security Classification

| Class | Category | Examples | `Inspect & Audit` Verdict & Severity | Mutating / Preview Handling |
| :--- | :--- | :--- | :--- | :--- |
| **Class A** | **Ingestion & Parser Hard-Blocks** | Binary magic bytes, `.tsx`/`.vue`/`.html`, `.svgz`, `U+0000`, invalid UTF-8/UTF-16, `<!DOCTYPE>`/`<!ENTITY>`, `MAX_*` limit breach, eval-blocking `CIRCULAR_REFERENCE`, `PATH_VIOLATION` *(pre-audit)*; `XML_SYNTAX_ERROR` | Pre-audit halt: `asset_audit_verdict = null` (`Outcome State = BLOCKED_PRECONDITION`, `Blocking`, exit `3`); `XML_SYNTAX_ERROR` (`FAILED_VERIFICATION` / `DEFECTS_FOUND`, exit `2`); `--unexpanded-ast-on-cycle` (`repair` / `audit`): `VERIFIED_WITH_CAPABILITY_GAPS` + `DEFECTS_FOUND` / `DEFECTS_AND_HAZARDS`, exit `2` | **Halt (`BLOCKED_PRECONDITION` / `FAILED_VERIFICATION`)**; zero rendering, zero preview, zero writes (`ERR-01`). |
| **Class B1** | **Active Executable & Polyglot XSS** | `<script>`, `on*` (`onload`, `onbegin`, `onerror`, ...), `javascript:`/`vbscript:`/`blob:`/`filesystem:`, `data:image/svg+xml`/`text/html`/`xhtml` (raw, URL-encoded, Base64, MIME-spoofed), HTML5 `<![CDATA[...]]>` breakout (`</style>`, `<script`, `on*=`), `<foreignObject>` HTML/iframe, SVG Tiny `<handler>`/`<listener>`, **SMIL URI/event target attrs** (`href`/`xlink:href`/`on*`/CSS `url()` in `attributeName`/`from`/`to`/`values`/`by` or `accessKey(...)`) | `HAZARD_DETECTED` (`Blocking`, `SAFE-05` / `SAFE-01`); ALL `SAFE-05` audit hazards (including SMIL URI/event XSS) return **`exit 2`**, **`error_code: null`** in `svg_audit.py check` (`exit 3` reserved strictly for pre-audit `BLOCKED_PRECONDITION` / `svg_preview_sanitize.py` / `svg_stage.py`) | **Quarantine (`SAFE-03`)**; never mount raw in `InteractiveDOM` or `PassiveArtifact`; warn + pause at Tier 3 (`PRES-01` / `strip_hazards`) before stripping/modifying; **strictly forbidden** in new `SAFE-04` outputs. |
| **Class B2** | **External / SSRF / UNC Fetch Vectors** | `http://`, `https://`, `//`, `file://`, `\\...` UNC, `<?xml-stylesheet?>`, CSS `@import`/`@font-face`/`url(...)` external, non-`<use>` relative `<image>`/`<feImage>`/`<a>` external targets | `HAZARD_DETECTED` (`Blocking`, `SAFE-05` / `SAFE-01`, `exit 2`) | Same `SAFE-03` quarantine & Tier 3 consent (`PRES-01`); zero network/UNC execution in renderers. |
| **Class B3** | **Declarative Dynamic & Legacy Pre-Existing Features** | Benign visual-only SMIL `<animate*>`/`<set>` (zero URI/event targets), CSS `@keyframes`/`transition*`, benign legacy CSS `<![CDATA[...]]>` in `--mode repair` / `audit` / `edit` / `optimize` (zero `<` / zero CSS hazards) | Existing `audit`/`edit`/`repair`: **`Advisory`** (`PRES-01` benign SMIL carries `rendering_risk_flag: true`, `quarantine_required: true`, **`exit 0`**, leaving `Asset Audit Verdict = CLEAN` when no defects/active hazards exist; benign legacy CSS CDATA keeps `CLEAN`, `Mode 5` `NO_DEFECTS_FOUND`). New `create`/`vary`/`batch`: **`Blocking`** (`SAFE-04`/`ENG-16`, `exit 2`). | Benign SMIL quarantined in `SAFE-03` static preview (`svg_preview_sanitize.py` strips SMIL for static copy) while preserved untouched in `Mode 2`/`5` (`ERR-02`); benign legacy CDATA unwrapped/removed only on explicit `Optimize` or preview sanitization. |
| **Class C** | **Validated Workspace Sprites & Verified Benign Advisories** | `OD-07` relative `<use href="sprites.svg#id">` (passing `SAFE-07` + transitive `SAFE-01..05`), `EXEC`-verified benign PNG/JPEG/WebP `<image>` (`data:` magic-byte matched), unreferenced local metadata export paths (`PRES-04`) | `CLEAN` (`Advisory` for `PRES-04` payload share / metadata privacy) | Workspace sprites preserved cleanly (`PRES-01`); verified benign rasters preserved as `PRES-04` advisories (prohibited in newly authored `SAFE-06` outputs). Note: unverified `data:` `<image>` under `EXEC=None` remains Class B quarantine (`SECURITY_UNVERIFIED_NO_PARSER`). |

### 5.2 `SAFE-05` Multi-Vector Evasion Detection Rules

`svg_audit.py` inspects **all** vectors below case-insensitively on the Expat-decoded namespace-resolved AST:
1. **Prefix Aliasing:** Uses Expat `ns_attrs` (`namespace_uri == "http://www.w3.org/1999/xlink"`), catching `<use xmlns:x="http://www.w3.org/1999/xlink" x:href="javascript:...">` identically to `xlink:href` and SVG 2 `href`.
2. **Whitespace, Control & Iterative Percent-Encoding:** Strips `[\x00-\x20\x7f]+`, runs bounded 2-pass `urllib.parse.unquote` (after Expat already decoded XML entities such as `&#x6a;ava&#x09;script:`), catching `data:image/svg+xml,%3Csvg...` and double-encoded schemes.
3. **Base64 & Raster MIME / Chunk-Header Verification (`SEC-REV-03`, `SEC-REV-10`):** For `data:image/png|jpeg|webp`, decodes Base64 (`validate=True`) or percent-bytes and verifies **actual binary magic & framing headers**: PNG requires `len(raw) >= 24`, `\x89PNG\r\n\x1a\n`, and `raw[8:16] == b"\x00\x00\x00\rIHDR"` (`raw[12:16] == b"IHDR"`); JPEG requires `len(raw) >= 4`, `\xff\xd8\xff`, and valid `raw[2:4]` marker (`0xC0 <= raw[3] <= 0xFE`); WebP requires `len(raw) >= 16` and `RIFF` + `WEBPVP8 ` / `WEBPVP8L` / `WEBPVP8X`. Any MIME-spoofed or polyglot payload (including `>96B`-padded payloads and magic-prefix stubs such as `\x89PNG\r\n\x1a\n<svg...>`) fails validation and triggers `SAFE-05` `HAZARD_DETECTED`.
4. **CSS Comment Loop & Escape Decoding:** Strips `/*...*/` comments **iteratively in a fixed-point loop** before and after decoding `\HH`–`\HHHHHH` CSS hex escapes (e.g., `u/*x*/rl(...)`, `@im/*x*/port`, `\75\72\6c(...)`), and scans `<style>`, `style=""`, and presentation attributes (`fill`, `stroke`, `filter`, `clip-path`, `mask`, `marker`, `marker-*`, `cursor`) for `@import`, `@font-face`, `expression()`, `-moz-binding`, `behavior:`, non-local `url(...)` (with quoted-string parsing so `)` inside `url("data:...alert(1)")` never truncates detection), and bare dangerous URI schemes.
5. **SMIL Weaponization Inspection:** Scans `<animate>`, `<animateTransform>`, `<animateMotion>`, `<animateColor>`, `<set>`, `<mpath>`, `<discard>` for `on*`, `accessKey(...)`, **prefix-stripped** `attributeName` (catching both `xlink:href` and aliased `x:href` -> `href`, `style`, `src`, `data`, `action`, `formaction`, `attributeName`, `on*`), and dangerous URI schemes or `url(...)` inside `values`/`from`/`to`/`by` (`Blocking`, `SAFE-05`, `HAZARD_DETECTED`, **`exit 2`**, **`error_code: null`** in `svg_audit.py check`).
6. **HTML5 Breakout Polyglots:** Flags `<![CDATA[...]]>` spans containing `</style>`, `</title>`, `</desc>`, `<script`, `<iframe`, `<svg`, `<foreignObject`, or `on\w+=` (`HTML_BREAKOUT_RE`).

---

## 6. Preview Isolation Contract (`SAFE-03`, Aligned with `@qa-arch`)

Untrusted SVGs, unverified user inputs, and any asset retaining `PRES-01` active hazards **must never** be mounted directly into a live script/network-enabled browser DOM (`PREVIEW = InteractiveDOM`) or echoed into auto-rendering user artifact panels (`PREVIEW = PassiveArtifact`).

### 6.1 `PREVIEW` × `EXEC` × Asset State Decision Matrix

| `PREVIEW` Axis | `EXEC` Axis | Asset Security Posture | Required Action & Isolation Rule | Claim & Outcome Impact (`VER-01`, `RPT-01`) |
| :--- | :--- | :--- | :--- | :--- |
| `InteractiveDOM` | `!= None` | Newly authored `SAFE-04`-clean OR audited `CLEAN` (zero Class B hazards) | Render directly inside isolated non-script, network/file/UNC-disabled browser context (`SAFE-03`), bounded by `TQ-02` ceilings | Eligible for `rendered` + `visually-inspected` + `VERIFIED_COMPLETE` (if all `RPT-01` preconditions hold) |
| `InteractiveDOM` | `!= None` | Pre-existing / `PRES-01` hazard-retaining (Class B1/B2/B3) | **Do NOT mount raw source.** Run `svg_preview_sanitize.py sanitize-preview` writing strictly to an out-of-workspace ephemeral temp directory (`tempfile.mkdtemp(prefix="iconography_preview_")`); mount only `sanitized_preview_path`; delete temp dir on completion | `rendered [sanitized-copy]` + `visually-inspected [sanitized-copy]` (static preview layer only; preserved hazards unverified); **caps Outcome State at `VERIFIED_WITH_CAPABILITY_GAPS`** |
| `InteractiveDOM` | `None` | Newly authored `SAFE-04`-clean (`Mode 1`/`Mode 4` zero-hazard self-emission) | May render in `InteractiveDOM` if host enforces strict XML `image/svg+xml` / CSP isolation | `VERIFIED_WITH_CAPABILITY_GAPS` (`EXEC=None` lacks Python AST security clearance; `RPT-01` prohibits `VERIFIED_COMPLETE`) |
| `InteractiveDOM` | `None` | Pre-existing / untrusted / `PRES-01` hazard-retaining | **HARD BAN on LLM manual/regex sanitization.** Abort preview unless host guarantees verified script-disabled/network-disabled CSP `script-src 'none'` `<img>` sandbox | Emit `PREVIEW_BLOCKED_UNSAFE` + `SECURITY_UNVERIFIED_NO_PARSER`; preserve safe text edits/audits under `VERIFIED_WITH_CAPABILITY_GAPS` (or `BLOCKED_PRECONDITION` if live preview was the sole goal) |
| `PassiveArtifact` | Any | Newly authored `SAFE-04`-clean (verified `CLEAN` if `EXEC!=None`) | Artifact panel may render; yields **zero `HasRenderEngine` credit** | Never claim `rendered` or `visually-inspected`; Outcome State `VERIFIED_WITH_CAPABILITY_GAPS` |
| `PassiveArtifact` | Any | Untrusted / unverified / `PRES-01` hazard-retaining | **NEVER** echo raw `.svg` into auto-rendered user artifact panel; present diagnostics/fenced text only or block preview | Emit `PREVIEW_BLOCKED_UNSAFE` (`+ SECURITY_UNVERIFIED_NO_PARSER` if `EXEC=None`) |
| `None` | Any | Any | No DOM/artifact preview surface; rely on `RENDER` CLI (if `!= None` and cleared) or text-only delivery | `Unverified / Not Run` for missing preview/render/vision layers |

### 6.2 `svg_preview_sanitize.py` Ephemeral Sandbox Guarantees

1. **System-Temp & Workspace Containment (`--out-dir` Rules):** `--out-dir` (or auto-created `tempfile.mkdtemp(prefix="iconography_preview_")`) is canonicalized via ancestor `os.lstat` check + `os.path.realpath`. Any `--out-dir` overlapping `--workspace-root` or containing symlinks/junctions aborts with **`PATH_VIOLATION`** (`exit 3`); any `--out-dir` outside `--workspace-root` AND outside `sys_tmp = realpath(tempfile.gettempdir())` (or equal to `sys_tmp` itself) aborts with **`PREVIEW_BLOCKED_UNSAFE`** (`exit 3`).
2. **Mandatory Security Preflight (`ERR-01`):** Executes `INP-01` + `SAFE-01` + `SAFE-02` + `SAFE-07` first. Any `DTD_FORBIDDEN`, `TYPE_MISMATCH`, `RESOURCE_LIMIT_EXCEEDED`, `CIRCULAR_REFERENCE`, `PATH_VIOLATION`, or `XML_SYNTAX_ERROR` fails closed with `PREVIEW_BLOCKED_UNSAFE` without writing a preview file.
3. **AST-Allowlist Transformation (`SAFE-04`):** Strips `<script>`, `on*`, `<foreignObject>`, SVG Tiny `<handler>`/`<listener>`/`<prefetch>`, SMIL elements, dangerous/remote/sprite `href`/`xlink:href` URIs, unsafe CSS blocks/attributes (including `url(...)`/schemes/CSS escapes on presentation attributes `filter`, `fill`, `stroke`, `clip-path`, `mask`, `marker`, `marker-*`, `cursor` after iterative `/*...*/` stripping), and non-allowlisted elements; promotes `xmlns:xlink` onto root `<svg>` whenever any kept descendant uses `XLINK_NS`; preserves `EXEC`-verified benign raster `<image>` (`data:image/png|jpeg|webp` verified magic bytes); unwraps benign legacy CSS `<![CDATA[...]]>` inside `<style>` only when `<`, `>`, `&`, and CSS hazards are zero (otherwise drops the `<style>` block).
4. **Mandatory Post-Emit Self-Audit & `cleanup` Confinement:** Re-audits the serialized preview bytes via `svg_audit.py` strict `create` rules (`CLEAN` required); if **any** defect, hazard, or syntax error remains, immediately **deletes the preview output file** and aborts (`PREVIEW_BLOCKED_UNSAFE`, `exit 3`). `cleanup <preview_dir>` verifies `preview_dir` is a verified preview subdir strictly inside `sys_tmp` and disjoint from `--workspace-root` (refusing `sys_tmp` itself), removing it and emitting JSON key **`removed_dir`**.

---

## 7. Sprite Validation & Containment Rules (`OD-07`, `SAFE-07`)

Resolves Stage 0 conflict `CF-08`: explicitly referenced workspace-relative `<use href="sprites.svg#id">` (and `xlink:href`) links in existing project SVGs are **preserved cleanly** (`OD-07`, `PRES-01`) rather than blindly rejected, subject to strict `SAFE-07` containment and transitive `SAFE-01..05` verification.

### 7.1 `SAFE-07` Workspace Path Containment Algorithm

Every file read, write, batch manifest target, and `OD-07` relative sprite path must pass **all** containment gates before `open()`:
1. **Lexical Rejections (Applies to Both `EXEC != None` and `EXEC = None`):**
   - Reject empty paths, NUL bytes (`\x00`), network/UNC prefixes (`//`, `\\`), protocol/drive prefixes (`^[A-Za-z][A-Za-z0-9+.-]*:`), leading `/` or `\`, parent traversal (`..`), any `.git` path segment (case-insensitive), NTFS alternate data stream colons (`:`), trailing spaces or dots (Windows filename normalization trap), and Windows reserved device names (`CON`, `PRN`, `AUX`, `NUL`, `COM1`–`COM9`, `LPT1`–`LPT9`, with or without `.svg` extension).
   - Derive generated output filenames (`Mode 3`, `Mode 4`, `OUT-03`) solely from sanitized `[a-z0-9-]+` kebab-case slugs (never raw `<title>`/`id` strings containing slashes, dots, or OS reserved names).
2. **Canonical Symlink & NTFS Junction Check (`EXEC != None` with `FS` stat access):**
   - **Verified Windows Empirical Finding (`@tooling` `#22` & `test_12`):** Unprivileged Windows `os.symlink()` fails with `WinError 1314`, whereas `cmd /c mklink /J` creates an NTFS directory junction where `os.path.islink()` returns `False`! Therefore `SAFE-07` walks **every** path component from `realpath(workspace_root)` downward via `os.lstat()` and rejects if **any** holds: `stat.S_ISLNK(st.st_mode)`, `os.path.isjunction(cur)` (Python 3.12+/3.14), `st.st_reparse_tag != 0`, or `st.st_file_attributes & FILE_ATTRIBUTE_REPARSE_POINT` (`0x400`).
   - **Cross-Drive Safety (`SEC-REV-08`):** Use `os.path.commonpath()` + `Path.relative_to()` rather than raw `os.path.relpath()` so cross-drive Windows paths (e.g., `Z:\...` vs `C:\ws`) fail closed with `PATH_VIOLATION` (`exit 3`) rather than raising uncaught `ValueError`.
   - Verify `os.path.commonpath([realpath(workspace_root), realpath(target)]) == realpath(workspace_root)`.
   - Any failure aborts prior to I/O with **`PATH_VIOLATION`** (`BLOCKED_PRECONDITION`).
3. **`EXEC = None` Honest Degradation:** When `EXEC = None` (or `EXEC` lacks workspace `os.lstat` introspection), execute full lexical containment (step 1) and explicitly disclose reliance on the host `FS` tool sandbox for OS symlink/junction resolution (`SAFE-07`).

### 7.2 `OD-07` Transitive Sprite Validation Rules

1. **Scope:** Applies to relative workspace `<use href="rel/path.svg#id">` and `xlink:href="rel/path.svg#id"` in existing assets (`Modes 2, 3, 5`, `Inspect & Audit`, `Optimize`). Any protocol scheme (`http:`, `https:`, `file:`, `//`, `\\`) or `data:image/svg+xml` in `<use>` triggers `SAFE-05` `HAZARD_DETECTED`.
2. **Fragment Requirement:** Verify `#fragment` is non-empty and exists as an `id` on a compatible SVG element (`<symbol>`, `<g>`, graphics element) in the resolved sprite file (`ENG-15`); missing `#fragment` emits `Major` (`INVALID_SPRITE_REF` / `DANGLING_SPRITE_FRAGMENT`).
3. **Transitive Security & Cycle Closure:**
   - Resolve relative path against the referencing SVG's parent directory, then validate containment inside `--workspace-root` via `SAFE-07`.
   - Maintain a `visited_files` recursion stack and `hop_depth` counter (`<= MAX_SPRITE_HOPS = 4`, `<= MAX_SPRITE_FILES = 16`, `<= MAX_SPRITE_TOTAL_BYTES = 8 MiB`). Re-entering any canonical file in `visited_files` immediately raises **`CIRCULAR_REFERENCE`**.
   - Execute full Phases 1–3 (`INP-01`, `SAFE-01..05`, including `<style>` and `style=""` CSS hazards inside sprites) transitively on every referenced sprite file, evaluating one unified cross-file `O(V+E)` weighted DAG DP keyed by `(file_key, node_id)` against the shared `MAX_EXPANDED_ELEMENTS = 50,000` ceiling and `MAX_REF_DEPTH = 16` (catching multi-hop cross-file `<use>` amplification bombs and `a#x -> b#y -> a#z` cycles).
4. **Capability Fallbacks & Render Waiver:**
   - Under `EXEC = None`: emit `SECURITY_UNVERIFIED_NO_PARSER` flagging unverified external sprite targets (`SAFE-05`).
   - Under `RENDER != None` when isolated renderer blocks local sprite file reads (`SAFE-03`): waive non-empty external sprite render failure per `VER-03` and disclose the external-ref render gap explicitly (`RPT-03`).

---

## 8. Security Error Taxonomy, CLI & JSON Schema (`TQ-09`, Aligned with `@tooling` & `@qa-arch`)

All error codes, CLI flags, exit codes, and JSON fields below conform strictly to `WORKSTREAM_LEDGER.md` (zero retired v1.x tokens).

### 8.1 Canonical Security & Operational Status Tokens

*(Per `SPECIFICATION.md` §14.2 & `#41` Item 2: `Asset Audit Verdict` accepts strictly four values `{CLEAN, DEFECTS_FOUND, HAZARD_DETECTED, DEFECTS_AND_HAZARDS}`, or `null` when halted pre-audit at `BLOCKED_PRECONDITION` — zero `"BLOCKED"` 5th verdict anywhere.)*

| Canonical Token | Origin / Trigger Condition | Mapped Outcome State | `Asset Audit Verdict` Impact (`SUP-02`) | Script Exit Code |
| :--- | :--- | :--- | :--- | :---: |
| `TYPE_MISMATCH` | Binary magic bytes, `.svgz`, `.tsx`/`.vue`/`.html` (`OD-06`), invalid UTF-8/UTF-16, UTF-32 BOM, `U+0000`, XML-illegal control chars, non-`<svg>` root | `BLOCKED_PRECONDITION` | `null` *(halted pre-audit)* | `3` |
| `XML_SYNTAX_ERROR` | Well-formedness error from Expat (`ExpatError`) or missing canonical SVG namespace `xmlns="http://www.w3.org/2000/svg"` | `FAILED_VERIFICATION` *(mutation/verify)* · `VERIFIED_COMPLETE` / `VERIFIED_WITH_CAPABILITY_GAPS` *(read-only audit)* | `DEFECTS_FOUND` | `2` |
| `DTD_FORBIDDEN` | Any `<!DOCTYPE>` or `<!ENTITY>` detected by prolog guard or Expat DTD/entity handlers (`SAFE-01`), unless authorized literal W3C strip succeeded | `BLOCKED_PRECONDITION` | `null` *(halted pre-audit)* | `3` |
| `RESOURCE_LIMIT_EXCEEDED` | Any `TQ-02` ceiling exceeded (bytes, depth, raw AST, DAG expanded `> 50,000`, attrs, viewport px, blur `stdDeviation`, filter bounds, batch size, timeout, sprite hops/files) | `BLOCKED_PRECONDITION` | `null` *(halted pre-audit)* | `3` |
| `CIRCULAR_REFERENCE` | Intra-file or cross-file `OD-07` cycle in `<use>`, `<marker>`, `<feImage>`, `<pattern>`, `<clipPath>`, `<mask>`, `<textPath>`, or gradient `href` | `BLOCKED_PRECONDITION` *(eval/render/create)* · `VERIFIED_WITH_CAPABILITY_GAPS` *(Mode 5 / audit `--unexpanded-ast-on-cycle`)* | `null` *(pre-audit block)* · `DEFECTS_FOUND` or `DEFECTS_AND_HAZARDS` *(`unexpanded_ast_only: true`)* | `3` *(or `2`)* |
| `PATH_VIOLATION` | `../` traversal, UNC/protocol URI in workspace ref, `.git/`, Windows reserved device, ADS `:`, symlink or NTFS junction escape, workspace-overlapping preview `--out-dir` (`SAFE-07`) | `BLOCKED_PRECONDITION` | `null` *(halted pre-audit)* | `3` |
| `PREVIEW_BLOCKED_UNSAFE` | `EXEC=None` refusing raw untrusted/`PRES-01` preview (`SAFE-03`), `PassiveArtifact` hazard block, or `svg_preview_sanitize.py` out-of-temp/parse/re-audit refusal | `VERIFIED_WITH_CAPABILITY_GAPS` *(preview aborted, text/audit preserved)* or `BLOCKED_PRECONDITION` *(if preview sole task or script refused)* | `HAZARD_DETECTED` *(if audited)* or `null` *(if halted pre-audit)* | `3` *(script)* |
| `SECURITY_UNVERIFIED_NO_PARSER` | `EXEC = None` inspecting untrusted user SVGs or external `OD-07` sprites without deterministic XML/AST parser (`SAFE-05`, `RPT-01`) | `VERIFIED_WITH_CAPABILITY_GAPS` *(or `BLOCKED_PRECONDITION` if AST security clearance required)* | Qualifies `CLEAN` to executed layers only | N/A (`CORE`) |
| `AUTHORIZATION_REQUIRED` | Missing Tier 3 / Meta-Consumer consent (`pre_authorizations` 12-key contract: boolean gates `allow_overwrite`, `allow_partial_commit`, `allow_w3c_doctype_strip`, `allow_lossy_optimize`, `strip_hazards`, `allow_viewbox_expansion`, `allow_coarse_1b`, `dominant_style_match`, `allow_unrendered_high_risk`, `include_machine_report` + mode policies `canonical_defect_policy`, `mode_1b_interpretation`; CLI `--allow-preserved-hazards` maps to `strip_hazards: false` + preserve consent) | `BLOCKED_PRECONDITION` | `null` | `3` |
| `HASH_MISMATCH` | Existing target SHA-256 changed between preflight and `svg_stage.py commit` (or staged file tamper) | `BLOCKED_PRECONDITION` | `null` | `3` |
| `IO_COMMIT_ABORTED` / `IO_ROLLBACK_FAILED` | Mid-commit OS I/O error during `svg_stage.py` or sequential host `FS` (`ERR-03`); `IO_ROLLBACK_FAILED` if compensating restore fails (`OUT-03` 10-token disk ledger: `COMMITTED`, `STAGED_ROLLED_BACK`, `ROLLBACK_FAILED`, `SKIPPED_BLOCKED`, `SKIPPED_FAILED`, `SKIPPED_IO_ABORTED`, `IO_ABORTED`, `UNTOUCHED`, `EMITTED`, `PENDING`) | `FAILED_VERIFICATION` *(atomic-all or 0 committed)* or `COMPLETED_PARTIAL` *(commit-valid-with-ledger `k>=1`)* | N/A | `5` / `4` |
| `REFINEMENT_LIMIT_REACHED` | `PORT-04` closed-loop visual refinement budget exhausted with unresolved defects (live writes withheld) | `FAILED_VERIFICATION` | N/A | N/A |
| `NO_DEFECTS_FOUND` | `Mode 5` confirms zero defects & zero active hazards (ignoring valid bloat, `PRES-01` sprites, benign visual SMIL `Advisory`, & benign legacy CSS CDATA) | `VERIFIED_COMPLETE` or `VERIFIED_WITH_CAPABILITY_GAPS` | `CLEAN` | `0` |

### 8.2 Aligned Layer B CLI & JSON Contract (`schema_version: "1.0.0"`, `#41` Stage G Contract)

- **Shared JSON Envelope (All Subcommands):** `schema_version` (`"1.0.0"`), `tool`, `subcommand`, `status`, `error_code` (`str|null`), `exit_code`.
- **`scripts/svg_audit.py` (Exit Codes: `0` OK/Advisory-only, `2` Audit/Verify Findings incl. all `SAFE-05` hazards with `error_code: null`, `3` pre-audit `BLOCKED_PRECONDITION` only, `64` CLI usage):**
  - Subcommands: `check [<path...>]`, `outline [<path...>]`, `diff <baseline> (<candidate> | --candidate-stdin) [--change-set-targets <comma_ids>]`, `batch-check <manifest_or_paths...>`.
  - Shared Flags: `--workspace-root <dir>`, `--profile p1|p2|p3`, `--baseline auto|strict11|modern` (**default `"auto"`**: resolves `"strict11"` for `p1`, `"modern"` for `p2`/`p3`, echoed in `context`), `--mode create|edit|vary|batch|repair|audit|optimize`, `--min-size <px>`, `--embed-context standalone|inline-informative|inline-decorative|inline-schematic|unknown`, `--allow-w3c-doctype-strip`, `--unexpanded-ast-on-cycle`, `--max-bytes <int>`, `--timeout-ms <int>`, `--stdin`, `--stdin-name <name>`, `--json`.
  - JSON Output Keys (`check` / `batch-check`): `schema_version`, `tool`, `subcommand`, `status`, `error_code`, `exit_code`, `outcome_state`, `asset_audit_verdict` (`CLEAN | DEFECTS_FOUND | HAZARD_DETECTED | DEFECTS_AND_HAZARDS | null`), `encoding`, `input_sha256`, `dtd_stripped`, `unexpanded_ast_only`, `context{profile, baseline, mode, ...}`, `checks_executed[]`, `checks_skipped[]`, `findings[]` (`{id, severity, layer, rule_id, code, error_code, target, file, line, column, message, rendering_risk_flag}`), `hazards[]` (`{id, rule_id, vector, target, file, line, column, message, quarantine_required}`), `sprites_checked[]`, `scope_note`, `ast_summary{}` *(retired `metrics`)*, `preview_quarantine_required`.
  - JSON Output Keys (`diff`): canonical `diff_mode` enum `"structural-ast-and-line-diff" | "structural-ast-diff" | "line-text-diff" | "manual-located-diff" | null`, `scope_covers[]`, `scope_excludes[]`, `out_of_scope_mutations[]`, `baseline_sha256`, `candidate_sha256`.
- **`scripts/svg_preview_sanitize.py` (Exit Codes: `0` OK, `3` `PATH_VIOLATION` / `PREVIEW_BLOCKED_UNSAFE`, `64` CLI usage):**
  - Subcommands: `sanitize-preview (<source_svg> | --stdin [--stdin-name <label>]) [--out-dir <temp_outside_ws>] [--workspace-root <dir>] [--allow-w3c-doctype-strip] [--json]`, `cleanup <temp_dir> [--workspace-root <dir>] [--json]`.
  - JSON Output Keys: `schema_version`, `tool`, `subcommand`, `status`, `error_code`, `exit_code`, `input_sha256`, `sanitized_preview_path`, `sanitized_sha256`, `ephemeral_out_dir`, `stripped_vectors[]`, `re_audit_verdict`, `re_audit_outcome`, `caveat: "sanitized-copy"`, `source_mutated` (`false`); `cleanup` returns **`removed_dir`**.
- **`scripts/svg_stage.py` Boundary Alignment (`EXECUTION_TOOLING_ARCHITECTURE.md`):** Uses manifest key **`candidate_bytes`** (`candidate_bytes` inline/buffered; `cleanup-stage` requires verified `_stage_receipt.json` sentinel and returns **`removed_dir`**; `commit` validates `item_id` `^[A-Za-z0-9_-]{1,64}$`, `staged_file` containment without candidate fallback, and fails closed `AUTHORIZATION_REQUIRED` if any existing target is missing from non-empty `--authorized-overwrite-targets`).

---

## 9. Adversarial Test Scenarios & Empirical Prototype Results (`TQ-01`, `TQ-02`, `TQ-09`)

All **23** adversarial test groups below (`15` baseline tests + `8` Stage G `@reviewer` PoC & Stage G.2 `CR-07`/`SEC-REV-10` regression suites) were implemented and executed live on **Python 3.14.10** (`expat_2.9.0`, Windows 64-bit) via `python -B -m unittest discover -s ... -p "test_sec_prototype.py" -v` in [`test_sec_prototype.py`](file:///C:/Users/toppe/.gemini/antigravity/brain/bbf949ed-c006-4c2a-8e1f-a606a83b79b8/scratch/phase2_prototypes/security/test_sec_prototype.py), passing **23/23** (`Ran 23 tests in 2.411s — OK`, `pycache_exists=False`) and directly covering Golden Benchmark Category 11 (`SPECIFICATION.md` §17.2):

| Test ID | Benchmark Category 11 / Stage E PoC Vector | Observed Prototype Result (Python 3.14.10 `-B`) |
| :--- | :--- | :--- |
| `test_01` | Valid UTF-8, UTF-8 BOM, UTF-16 LE/BE BOMs with `encoding="UTF-16"` XML decl | **PASS** — `exit_code=0`, `CLEAN`, 64-hex SHA-256, `ast_summary` populated |
| `test_02` | PNG, JPEG, GIF, WebP, BMP, ICO, PDF, ZIP, `.svgz` gzip, PE `MZ`, ELF, UTF-32 LE BOM, invalid UTF-8 | **PASS** — 13/13 rejected pre-parse with `TYPE_MISMATCH` (`exit_code=3`, `asset_audit_verdict=None`) |
| `test_03` | Decoded `U+0000` (UTF-8 & UTF-16LE), `U+0007` control char, `.tsx` file (`OD-06`), `<!DOCTYPE html>` | **PASS** — All rejected with `TYPE_MISMATCH`, line/col/byte diagnostics |
| `test_04` | Plain W3C `<!DOCTYPE>`, `SYSTEM` file XXE, `%pe;` param SSRF XXE, Billion Laughs, external DTD, `<!ENTITY>`, unclosed `<!DOCTYPE` | **PASS** — 7/7 fail closed before entity expansion with `DTD_FORBIDDEN` (`exit_code=3`, `asset_audit_verdict=None`) |
| `test_05` | Commented `<!-- <!DOCTYPE svg> -->`, authorized `--allow-w3c-doctype-strip`, entity-smuggling W3C DOCTYPE `[<!ENTITY x>]` | **PASS** — Commented DOCTYPE `CLEAN`; authorized entity-free W3C header stripped (`dtd_stripped=True`); entity-bearing hybrid still blocked `DTD_FORBIDDEN` |
| `test_06` | `<style><![CDATA[</style><script>alert(1)</script>]]></style>`, benign legacy CSS CDATA (`create` vs `repair`), `<?xml-stylesheet?>` | **PASS** — Breakout CDATA & PI caught as `HAZARD_DETECTED` (`exit_code=2`); benign CDATA fails `create` (`SAFE-04`) but stays `Advisory`/`CLEAN` in `repair` |
| `test_07` | `&#x6a;ava&#x09;script:`, `xmlns:x` aliased `x:href="data:image/svg+xml,%3Csvg..."`, Base64 SVG, MIME-spoofed `data:image/png;base64,<svg...>`, remote `<feImage>`, benign PNG `data:` | **PASS** — All 5 evasion hazards caught; verified genuine 1×1 PNG `data:` passes `CLEAN` without false quarantine |
| `test_08` | CSS `@import`, CSS `\75\72\6c(...)` hex escape with `)` inside quotes, `style="filter:url(http://...)"`, SMIL `xlink:href`/`fill="url(https://...)"`, `accessKey(a)`, `onbegin`, `<foreignObject><iframe>`, `<handler>` | **PASS** — All 8 active evasion vectors detected (`HAZARD_DETECTED`, `exit_code=2`, `error_code=None`) |
| `test_09` | 80-deep XML nesting, `<use>` `4^10` diamond DAG (`<2 KiB` -> `1M+` nodes), 100-vertex `<polyline>` × 600-node `<marker>`, `<feImage>` DAG via `style="filter:url(...)"`, `50000×50000` `viewBox`, `stdDeviation="5000"` | **PASS** — 6/6 aborted instantaneously with `RESOURCE_LIMIT_EXCEEDED` (`exit_code=3`) |
| `test_10` | Intra-file `<use>` cycle (`create` vs `repair --unexpanded-ast-on-cycle`), `<linearGradient href>` cycle | **PASS** — `create` blocks (`exit_code=3`, `verdict=None`); `repair` emits `VERIFIED_WITH_CAPABILITY_GAPS` + `DEFECTS_FOUND` (`exit_code=2`, `unexpanded_ast_only=True`) |
| `test_11` | Valid `OD-07` `sprites.svg#check`, transitive `onload` XSS inside `sprites.svg`, cross-file `55×1000` `<use>` amplification, cross-file `sprites.svg <-> b.svg` cycle | **PASS** — Valid sprite `CLEAN`; transitive XSS `HAZARD_DETECTED`; cross-file amp `RESOURCE_LIMIT_EXCEEDED`; cross-file cycle `CIRCULAR_REFERENCE` |
| `test_12` | `../`, `..\`, `.git/config.svg`, `file://`, `//server`, `\\server`, `CON.svg`, `nul.svg`, `icon.svg:ads`, NTFS `mklink /J` junction escape | **PASS** — 10/10 rejected prior to read with `PATH_VIOLATION` (`exit_code=3`) |
| `test_13` | `svg_preview_sanitize.py` rejecting in-workspace `--out-dir` (`PATH_VIOLATION`), sanitizing `<script>`/`onload`/`<animate>` while preserving benign PNG `<image>`, re-auditing `CLEAN`, failing closed on DTD (`PREVIEW_BLOCKED_UNSAFE`) | **PASS** — Workspace `--out-dir` raises `PATH_VIOLATION`; DTD raises `PREVIEW_BLOCKED_UNSAFE`; clean static preview passes re-audit `CLEAN` |
| `test_14` | Negative baseline: `xml.etree.ElementTree.fromstring()` vs hardened Expat | **PASS** — Empirically proved `ET.fromstring` accepts plain DOCTYPE and expands 300 KB Billion Laughs while `sec_prototype` blocks both (`DTD_FORBIDDEN`) |
| `test_15` | Historical Phase 2 dev check on external read-only samples (`E:\New\svgs\english-svg.svg` with legacy `<style><![CDATA[...]]></style>` + `Horizon\...\class-10.svg`); Phase 3 production benchmarks default to synthetic cleanroom equivalents (`OD-P2-02`, `PROD-08`) | **PASS** — Both audit `CLEAN` (`exit_code=0`) in `--mode repair` / `audit` with zero false positives |
| `test_16` | **`SEC-REV-02` PoC 1a/1b & `--out-dir`/`cleanup`:** `filter`/`fill`/`cursor` `url(...)` & CSS escapes, `u/*x*/rl(...)`, `@im/*x*/port`, child `xmlns:x` `xlink:href` promotion, outside-temp `--out-dir` (`PREVIEW_BLOCKED_UNSAFE`), `cleanup` refusing `sys_tmp` & returning `removed_dir` | **PASS** — All vectors stripped cleanly, `xmlns:xlink` promoted, re-audit `CLEAN`, out-dir & cleanup containment verified |
| `test_17` | **`SEC-REV-03` & `SEC-REV-10`:** Iterative CSS `/*...*/` + presentation escapes + `cursor`, non-base64 `data:image/png,%3Csvg...%3E`, `>96B`-padded Base64, PNG `IHDR`/JPEG `[2:4]`/WebP `VP8*` polyglots (`\x89PNG\r\n\x1a\n<svg...>`), valid JPEG/WebP | **PASS** — All smuggling & polyglot vectors caught (`HAZARD_DETECTED`); genuine JPEG/WebP pass `CLEAN` |
| `test_18` | **`SEC-REV-04` PoC 3a/3b:** Implicit-`L` path (`M` + `30,000` coord pairs) × `<marker>`, `<style>.p { marker-mid: url(#m); }</style>` matching 1,000-vertex `<path class="p">`, unused `.nope` rule | **PASS** — Implicit-`L` & `<style>` marker bombs abort (`RESOURCE_LIMIT_EXCEEDED`, `exit_code=3`); unused rule stays `CLEAN` |
| `test_19` | **`SEC-REV-05` PoC 2a/2b/C4b:** Un-ID'd `<svg>` root `52k` expansion, 3-file `10×20×400` (`80k+`) multi-hop sprite multiplication, sprite `<style>` `@import` + `style="fill:url(...)"`, cross-file `a#x -> b#y -> a#z` cycle | **PASS** — Un-ID'd & multi-hop bombs -> `RESOURCE_LIMIT_EXCEEDED`; sprite CSS -> `HAZARD_DETECTED`; cross-file cycle -> `CIRCULAR_REFERENCE` |
| `test_20` | **`SEC-REV-06` PoC 4a–4e:** `viewBox="0 0 5000 5000"`, `width="50000pt"`, `width="1e6"`, `<filter width="50">`, `<filter filterUnits="userSpaceOnUse" width="1000000">`, `stdDeviation="NaN"` & `"inf"` | **PASS** — 7/7 abort with `RESOURCE_LIMIT_EXCEEDED` (`exit_code=3`, `asset_audit_verdict=None`) |
| `test_21` | **`SEC-REV-07` / `CR-04` / `CR-07` PoC B3a/B3b:** SMIL `<set attributeName="x:href" to="javascript:..."/>` vs benign `<animate attributeName="opacity"/>` (`audit`/`edit`/`repair` vs `create`) | **PASS** — Hostile SMIL -> `Blocking` `SAFE-05` `exit_code=2`, `error_code=None`; benign SMIL -> `Advisory` `PRES-01` (`rendering_risk_flag=True`, `quarantine_required=True`, `exit_code=0`, `CLEAN`) in existing modes, `Blocking` `SAFE-04` (`exit_code=2`) in `create` |
| `test_22` | **`SEC-REV-08` / `09` / `CR-01`:** `batch_check_items` `>25 MiB` (26 files) & `>100` files (101 files), cross-drive path (`Z:\`), `XML_SYNTAX_ERROR` (`FAILED_VERIFICATION` / `DEFECTS_FOUND`, `exit 2`), `None` verdict on pre-audit blocks | **PASS** — Batch limits -> `RESOURCE_LIMIT_EXCEEDED`; cross-drive -> `PATH_VIOLATION`; syntax error -> `DEFECTS_FOUND` (`exit 2`); zero `"BLOCKED"` verdict |
| `test_23` | **CLI `-B` & Schema Contract:** Subprocess `python -B sec_prototype.py check --stdin --profile p2 --baseline auto --max-bytes ... --timeout-ms ... --json` & `sanitize-preview --stdin --json` | **PASS** — `schema_version="1.0.0"`, `context.baseline="modern"`, `ast_summary` (no `metrics`), `exit_code=3` over `--max-bytes`, `pycache_exists=False` |

---

## 10. Technical Decision Records (9-Field Evidence Format) & Security Acceptance Criteria

### 10.1 Technical Decision Records (`TDR-SEC-01` – `TDR-SEC-07`)

#### `TDR-SEC-01`: Hardened `xml.parsers.expat` Streaming Parser vs. `ElementTree` or Regex (`TQ-01`)
1. **Problem:** Python stdlib `xml.etree.ElementTree` silently permits `<!DOCTYPE>`, expands sub-threshold Billion Laughs, drops `<?xml-stylesheet?>`, and erases `<![CDATA[...]]>` boundaries, while regex scanning fails on namespace aliases (`xmlns:x`) and nested XML grammars.
2. **Phase 1 Requirement:** `SAFE-01`, `SAFE-02`, `SAFE-05`, `PORT-01` / Principle B (Python stdlib only, zero external `pip` XML dependencies).
3. **Options Considered:** (a) Naive `ElementTree.fromstring()` + regex pre-scan; (b) `defusedxml` third-party package; (c) Direct Python stdlib `xml.parsers.expat.ParserCreate("UTF-8", " ")` with `namespace_prefixes=True` and fail-closed DTD/entity callbacks.
4. **Reasoning:** Option (b) violates Principle B/`EXEC-04` zero-install constraints; Option (a) empirically failed `test_14` (expanding 300 KB Billion Laughs and dropping CDATA/PI structure). Option (c) uses Python stdlib C-backed Expat directly, intercepting `StartDoctypeDeclHandler` **before** internal subset parsing while preserving exact PI, CDATA, namespace URI, and line/col/byte offsets.
5. **Selection:** Option (c) — direct hardened `xml.parsers.expat` streaming AST parser.
6. **Trade-Offs:** Slightly more Python handler boilerplate (~120 lines) than a 1-line `ET.fromstring()` call, in exchange for deterministic zero-dependency `SAFE-01`/`02`/`05` security.
7. **Failure Conditions:** Fails if an application bypasses `svg_audit.py` and calls `ElementTree` directly, or if `ParserCreate(None)` is called on UTF-8 bytes carrying `encoding="UTF-16"` in the XML declaration.
8. **Verification Method:** `probe_expat.py`, `probe_expat_deep.py`, and `test_sec_prototype.py` (`test_01`, `test_04`, `test_06`, `test_14`) executed on Python 3.14.10.
9. **Residual Limits:** `EXEC=None` environments lack Expat entirely and must degrade honestly via `SECURITY_UNVERIFIED_NO_PARSER` (`SAFE-05`, `RPT-01`).

#### `TDR-SEC-02`: Prolog-Scoped Lexical Guard & Closed W3C DOCTYPE Strip Allowlist (`SAFE-01`)
1. **Problem:** Blind whole-file regex scanning for `<!DOCTYPE` false-positives on `<!-- <!DOCTYPE svg> -->` comments, while unguarded `StartDoctypeDeclHandler` alone raises `ExpatError` instead of `DTD_FORBIDDEN` on truncated prologs, and legacy W3C SVGs need an authorized entity-free literal strip path.
2. **Phase 1 Requirement:** `SAFE-01`, `ERR-01`, `AUTO-01` Tier 3.
3. **Options Considered:** (a) Whole-file regex rejecting any `<!DOCTYPE` text; (b) Expat-only without prolog check; (c) Comment-aware prolog scanner paired with closed entity-free W3C SVG 1.0/1.1/Basic/Tiny literal regexes (gated behind explicit `--allow-w3c-doctype-strip`) plus unconditional Expat DTD abort handlers.
4. **Reasoning:** Restricting lexical scanning strictly to the prolog outside `<!--...-->` avoids false positives inside comments/CDATA while catching malformed prolog DOCTYPEs, and re-parsing stripped text through an always-armed Expat parser guarantees zero entity expansion even if a hybrid payload appends `[<!ENTITY ...>]`.
5. **Selection:** Option (c).
6. **Trade-Offs:** Requires maintaining exact W3C public/system DTD strings in the closed allowlist; non-standard vendor DOCTYPEs (e.g., proprietary Illustrator `<!DOCTYPE` with custom entities) remain blocked and require user pre-cleaning.
7. **Failure Conditions:** Reordering the pipeline to strip DOCTYPEs silently by default (would reintroduce `CF-05`) or loosening the regex to match `[` internal subsets.
8. **Verification Method:** `test_04` (7 hostile DTD payloads) and `test_05` (commented DOCTYPE, default block, authorized W3C strip, hybrid `[<!ENTITY>]` block).
9. **Residual Limits:** Non-W3C entity-free vendor DOCTYPE headers require user manual removal when `--allow-w3c-doctype-strip` does not match the closed allowlist.

#### `TDR-SEC-03`: Calibrated `TQ-02` Resource Ceilings & `O(V+E)` Marker-Weighted DAG DP (`SAFE-02`)
1. **Problem:** Small `<2 KiB` SVGs with diamond `<use>`/`<feImage>` DAGs (`4^10 = 1,048,576` instances), multi-vertex `<marker>` polylines, or `50000×50000` `viewBox` attributes cause OOM/hangs even with DTDs disabled; naive recursive DOM expansion would itself OOM inside the validator.
2. **Phase 1 Requirement:** `SAFE-02`, §17.1 #4, `TQ-02`.
3. **Options Considered:** (a) Raw byte size limit only; (b) Actual DOM tree expansion up to node cap; (c) Static caps (`MAX_*`) + `O(V+E)` memoized DAG dynamic programming weighted by `<marker>` vertex count, shared transitively across `OD-07` sprites.
4. **Reasoning:** Option (a) fails on `<2 KiB` `4^10` DAG bombs; Option (b) allocates unnecessary memory; Option (c) evaluates exact expanded instance counts in linear time (`O(V+E)`) and aborts at `>50,000` nodes in `<1 ms`, while cleanly diagnosing cycles via gray-set DFS.
5. **Selection:** Option (c) aligned with `@tooling` ceilings (`5 MiB` input, `64` depth, `10k` AST, `50k` expanded, `16,777,216` px², `256` blur, `5s` timeout) plus 5 sub-ceilings (`128` attrs/node, `16` ref depth, `8192` px axis, `64` filter prims, `16×` filter region, `4 MiB` text).
6. **Trade-Offs:** Extremely dense legitimate schematics exceeding `10,000` raw elements or `4096×4096` viewBox are rejected cleanly rather than risking host crash (such outputs already exceed `Profile 3` `Simple Static Labeled Schematic` bounds).
7. **Failure Conditions:** Memoizing node visits without multiplying/accumulating subgraph counts (would miss DAG bombs), counting path letters instead of command-arity coordinate tuples (would miss implicit-`L` marker bombs), omitting `<style>` rule matching or `style="filter:url(...)"` from DAG edges, or comparing `NaN`/`Inf` floats without `math.isfinite()`.
8. **Verification Method:** `test_09`, `test_10`, `test_11`, `test_18`, `test_19`, `test_20` on Python 3.14.10 (`-B`).
9. **Residual Limits:** Complex CSS4 pseudo-classes or attribute selectors (`[data-role="..."]`) and media-query-conditional CSS rules inside `<style>` are not evaluated by the simple compound selector matcher (`tag`/`#id`/`.class`) and remain scoped to `Modern Static` runtime review.

#### `TDR-SEC-04`: Enforcing Parse & Security Clearance Before Render/Preview (`CF-06`)
1. **Problem:** Legacy v1.x flow (`E:\New\ARCHITECTURE.md` §9.2 Stage 6 before Stage 7; `quality-assurance.md` §9 Step 2 before Steps 4–5) renders and visually inspects SVGs before XML/security validation.
2. **Phase 1 Requirement:** `INP-01`, `SAFE-01..03`, `SAFE-05`, `ERR-01`, `VER-01..03`.
3. **Options Considered:** (a) Retain render-first ordering with diagnostic parse fallback; (b) Enforce Phases 0–4 (`SAFE-07` -> `INP-01` -> `SAFE-01..02` -> `SAFE-05` -> `SAFE-03` quarantine) unconditionally before any `RENDER`/`InteractiveDOM`/`PassiveArtifact` touch.
4. **Reasoning:** Rendering untrusted SVGs prior to DTD/DoS/XSS checks exposes headless browsers, Chromium DOMs, and rasterizers directly to XXE, SSRF, OOM, and stored XSS.
5. **Selection:** Option (b).
6. **Trade-Offs:** Adds one fast (`<50 ms`) pre-render audit step on every existing SVG workflow; strictly required by `SAFE-01..03`.
7. **Failure Conditions:** Any workflow shortcutting directly to `RENDER` or emitting raw user SVG to `PassiveArtifact` on intake.
8. **Verification Method:** Pipeline order inspection across `SEC_INGESTION_ARCHITECTURE.md` §3, `QA_VERIFICATION_ARCHITECTURE.md`, and `EXECUTION_TOOLING_ARCHITECTURE.md`.
9. **Residual Limits:** Under `EXEC=None`, Phase 2–3 AST assurance is manual; compensated by `SAFE-03` hard block on raw untrusted preview (`PREVIEW_BLOCKED_UNSAFE`).

#### `TDR-SEC-05`: Mode-Scoped Benign Legacy CDATA & Magic-Byte Verified Rasters (`SAFE-04`, `SAFE-05`, `MODE-05`)
1. **Problem:** Pre-existing legacy SVGs (observed in historical Phase 2 dev inspection of `E:\New\svgs\english-svg.svg`; modeled via **synthetic cleanroom legacy fixtures as default** under `OD-P2-02`) contain benign `<style><![CDATA[...]]></style>` (zero HTML5 breakout) that must return `NO_DEFECTS_FOUND` in `Mode 5`, while `SAFE-04` bans `<![CDATA[` in new SVGs and `data:image/png` could smuggle `<svg onload=...>`.
2. **Phase 1 Requirement:** `SAFE-04`, `SAFE-05`, `MODE-05`, `PRES-01`, `PRES-04`.
3. **Options Considered:** (a) Treat any `<![CDATA[...]]>` as `Blocking` hazard across all modes and trust `data:image/png` MIME headers; (b) Scope benign CDATA as `Blocking`/`Major` in `create|vary|batch` (`SAFE-04`) vs `Advisory` in `repair|audit|edit|optimize` (while flagging HTML5-breakout CDATA as `Blocking` `SAFE-05` in ALL modes), and verify decoded magic bytes on `data:image/png|jpeg|webp`.
4. **Reasoning:** Empirically confirmed by `test_15` (`english-svg.svg` falsely failed `exit_code=2` under Option (a), breaking `Mode 5` `NO_DEFECTS_FOUND`), and `test_07` (catching `data:image/png;base64,<svg...>` MIME smuggling).
5. **Selection:** Option (b).
6. **Trade-Offs:** Requires Expat `StartCdataSectionHandler` + mode flag `--mode` + binary magic check inside `classify_uri`.
7. **Failure Conditions:** Treating breakout CDATA (`</style><script>`) as benign, or permitting benign `<![CDATA[` in `Mode 1`/`3`/`4` greenfield outputs.
8. **Verification Method:** `test_06`, `test_07`, and `test_15` (historical Phase 2 dev check on `english-svg.svg` and `Horizon\...\class-10.svg`; Phase 3 production `SAC-08` verification uses **synthetic cleanroom legacy fixtures as default** per `OD-P2-02`).
9. **Residual Limits:** Under `EXEC=None`, Base64 raster magic bytes cannot be deterministically decoded, so `data:image/png` stays under `SECURITY_UNVERIFIED_NO_PARSER` + `SAFE-03` quarantine (`PRES-01`).

#### `TDR-SEC-06`: `SAFE-03` Preview Quarantine & Out-of-Workspace `svg_preview_sanitize.py` (`OD-S0-03`)
1. **Problem:** Visual inspection (`VER-04`) of `PRES-01` hazard-retaining SVGs cannot mutate user source (`PRES-01`/`PRES-02`) and cannot run raw `<script>`/`on*`/SMIL/external refs inside `InteractiveDOM`/`PassiveArtifact`, nor rely on LLM text "sanitization" under `EXEC=None`.
2. **Phase 1 Requirement:** `SAFE-03`, `PRES-01`, `VER-01`, `RPT-01`, `OD-S0-03`.
3. **Options Considered:** (a) Refuse all visual checks on `PRES-01` files even with `EXEC!=None`; (b) Allow LLM text stripping under `EXEC=None`; (c) Isolate `svg_preview_sanitize.py` to out-of-workspace ephemeral temp directories when `EXEC!=None` (reporting `rendered [sanitized-copy]` capping at `VERIFIED_WITH_CAPABILITY_GAPS`), and fail closed (`PREVIEW_BLOCKED_UNSAFE`) under `EXEC=None`.
4. **Reasoning:** Directly satisfies `SAFE-03`, `OD-S0-03`, and `VER-01` without risking source corruption or `EXEC=None` security theater.
5. **Selection:** Option (c), aligned with `@tooling` (`#22`) and `@qa-arch` (`#21`).
6. **Trade-Offs:** Preserved active hazards (e.g., runtime JS visuals) are excluded from the static preview and remain unverified (`sanitized-copy` caveat).
7. **Failure Conditions:** Allowing `--out-dir` inside `--workspace-root` (must emit `PATH_VIOLATION`) or outside system temp (`PREVIEW_BLOCKED_UNSAFE`), skipping presentation-attribute `url(...)` stripping, failing to promote child `xmlns:xlink`, passing failed post-emit re-audits, or claiming `VERIFIED_COMPLETE` from a sanitized preview.
8. **Verification Method:** `test_13` & `test_16` (`sanitize_for_ephemeral_preview` + `cleanup_ephemeral_preview`).
9. **Residual Limits:** Hosts lacking `EXEC!=None` cannot visually preview `PRES-01` assets unless the host provides an externally attested scriptless/networkless CSP `<img>` sandbox.

#### `TDR-SEC-07`: NTFS Junction / Symlink Containment & `OD-07` Transitive Sprite Closure (`SAFE-07`, `OD-07`)
1. **Problem:** On Windows, `os.path.islink()` returns `False` for unprivileged NTFS directory junctions (`mklink /J`), allowing workspace escapes; meanwhile legacy `svg-engineering.md` banned all relative links (`CF-08`), breaking project `<use href="sprites.svg#id">` architectures.
2. **Phase 1 Requirement:** `SAFE-07`, `OD-07`, `PRES-01`, `VER-03`, `TQ-09`.
3. **Options Considered:** (a) Lexical `..` check + `os.path.islink()` only; (b) Blanket ban on relative `<use>`; (c) Ancestor `os.lstat()` walk checking `S_ISLNK` + `os.path.isjunction` + `FILE_ATTRIBUTE_REPARSE_POINT`/`st_reparse_tag` + `realpath`/`commonpath`, paired with `OD-07` transitive sprite cycle/DAG/hazard checks.
4. **Reasoning:** Empirically confirmed via `test_12` on Windows that `cmd /c mklink /J` bypasses naive `islink()`, whereas `lstat` reparse checks + `isjunction()` block it deterministically (`PATH_VIOLATION`), and `test_11` validates transitive sprite XSS and cross-file cycles.
5. **Selection:** Option (c).
6. **Trade-Offs:** Legitimate symlinks/junctions inside an icon directory pointing to shared external design libraries are rejected by default (`PATH_VIOLATION`) unless explicitly mounted as `--workspace-root` directly.
7. **Failure Conditions:** Omitting ancestor directory `lstat` checks (checking only the leaf file), or auditing only the root SVG without recursing into referenced workspace sprite files.
8. **Verification Method:** `test_11` and `test_12` executed on Windows Python 3.14.10.
9. **Residual Limits:** Under `EXEC=None`, symlink/junction OS attributes are invisible to Layer A; Layer A enforces lexical containment and discloses host `FS` sandbox reliance (`SAFE-07`).

---

### 10.2 Security Acceptance Criteria (§17.1 #4 Format)

| ID | Applicability Scope | Observable Invariant | Verification Method | Falsification Condition | Capability Degradation Rule |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`SAC-01`** | All SVG/non-SVG file or stdin intake (`INP-01`, `OD-06`) | Binary magic bytes, `.svgz`, `.tsx`/`.vue`/`.html`, UTF-32 BOM, invalid UTF-8/16, `U+0000`, XML-illegal control chars reject pre-parse with `TYPE_MISMATCH` (`exit=3`); valid UTF-8/UTF-16 BOM SVGs decode cleanly. | `svg_audit.py check` across `test_01`–`test_03` fixtures | Any binary/`U+0000`/`.tsx` reaches Expat or mutates; valid UTF-16 BOM fails to parse | `EXEC=None`: manual extension/prolog inspection; disclose pre-decoded host `FS` limitation across raw bytes/BOM (`INP-01`). |
| **`SAC-02`** | All XML/SVG parsing (`SAFE-01`, `ERR-01`, `TQ-01`) | `<!DOCTYPE>` and `<!ENTITY>` abort before entity expansion with `DTD_FORBIDDEN` (`exit=3`), unless explicitly authorized `--allow-w3c-doctype-strip` matches entity-free W3C SVG literal; never retries insecurely. | `test_04`, `test_05`, `test_14` (vs `ET` baseline) | Any DTD/XXE/Billion-Laughs payload expands, reads local files, or triggers permissive fallback | `EXEC=None`: manual scan rejects `<!DOCTYPE>`/`<!ENTITY>` as `DTD_FORBIDDEN`; emits `SECURITY_UNVERIFIED_NO_PARSER`. |
| **`SAC-03`** | All parsed SVGs & `OD-07` sprites (`SAFE-02`, `TQ-02`) | Any breach of `TQ-02` ceilings (`5 MiB`, `64` depth, `10k` AST, `50k` cross-file DAG expanded incl. implicit-`L` marker & `<style>` selectors, CSS-unit/finite-float viewport `8192px`/`16 MP`, `256` blur, `16×` filter OBB, `5s`, `25 MiB`/`100`-file batch) aborts with `RESOURCE_LIMIT_EXCEEDED` (`exit=3`, `verdict=null`); `--mode repair` / `audit --unexpanded-ast-on-cycle` diagnoses cycles safely (`VERIFIED_WITH_CAPABILITY_GAPS` + `DEFECTS_FOUND`, `unexpanded_ast_only=True`, `exit=2`). | `test_09`–`test_11`, `test_18`–`test_20`, `test_22` | Validator/renderer OOMs or hangs on `<2 KiB` amplification/cycle/implicit-`L`/`NaN` payload | `EXEC=None`: heuristic nesting/count inspection only; untrusted multi-`<use>`/`<feImage>` trees blocked from `InteractiveDOM` (`SECURITY_UNVERIFIED_NO_PARSER`). |
| **`SAC-04`** | All newly authored / added elements (`SAFE-04`, `SAFE-06`) | Zero `<script>`, `on*`, `data:` URIs, external schemes, `<foreignObject>`, DTD/`<?xml-stylesheet?>`, raw `<![CDATA[...]]>`, SMIL, `<handler>`/`<listener>`, or `<image>` elements. | `svg_audit.py check --mode create` / `vary` / `batch` (`test_06`, `test_21`) | Any newly emitted deliverable contains `<image>`, `data:`, `<![CDATA[`, SMIL, or active construct | `EXEC=None`: mandatory manual allowlist check; `RPT-01` caps at `VERIFIED_WITH_CAPABILITY_GAPS`. |
| **`SAC-05`** | All existing-asset security audits (`SAFE-05`, `PRES-01`) | Detects `xmlns:x` aliased `xlink:href`, whitespace/entity/double-URL-encoded `javascript:`/`data:image/svg+xml`, non-base64/`>96B`-padded/polyglot `data:image/*` (enforcing PNG `len>=24`+`IHDR`, JPEG `[2:4]` marker, WebP `VP8*`), HTML5 `<![CDATA[...]]>` breakouts, iterative CSS `/*...*/`/escapes/`@import`/`url()`/`cursor`, and prefix-resolved SMIL URI/event XSS (`HAZARD_DETECTED`, `exit=2`, `error_code=null`), while keeping benign visual SMIL `Advisory` (`PRES-01`, `rendering_risk_flag=True`, `quarantine_required=True`, `exit=0`). | `test_06`–`test_08`, `test_17`, `test_21` | Any obfuscated XSS/SSRF vector returns `CLEAN` or `Advisory`, or benign SMIL false-fails `Mode 5` (`exit=2`) | `EXEC=None`: manual hazard scan + mandatory `SECURITY_UNVERIFIED_NO_PARSER` (never claims XSS clearance). |
| **`SAC-06`** | All rendering & preview flows (`SAFE-03`, `CF-06`, `VER-01`) | Phases 1–4 always precede Phase 5; raw untrusted/`PRES-01` assets never mount in `InteractiveDOM` or `PassiveArtifact`; `EXEC!=None` uses system-temp `svg_preview_sanitize.py` (deleting output & aborting `PREVIEW_BLOCKED_UNSAFE` if post-emit re-audit is not `CLEAN`, rejecting workspace `--out-dir` with `PATH_VIOLATION`; `rendered [sanitized-copy]` capping Outcome at `VERIFIED_WITH_CAPABILITY_GAPS`). | Pipeline trace + `test_13`, `test_16`, `test_23` | Renderer executes `<script>`/network/UNC, leaks `u/*x*/rl` or presentation `url()`, writes preview inside workspace, or LLM manually sanitizes under `EXEC=None` | `EXEC=None`: preview aborts (`PREVIEW_BLOCKED_UNSAFE`), preserving safe text edits/audits under `VERIFIED_WITH_CAPABILITY_GAPS`. |
| **`SAC-07`** | All workspace file reads/writes & sprite refs (`SAFE-07`, `OD-07`) | Rejects `..`, UNC, protocol schemes, `.git/`, Windows reserved devices, ADS `:`, symlinks & NTFS junctions (`PATH_VIOLATION`) prior to I/O; validates `OD-07` relative `<use href="sprites.svg#id">` transitively for cycles, `SAFE-01..05`, and `#id` existence. | `test_11`, `test_12` (incl. Windows `mklink /J`) | Any traversal, junction escape, or hostile `sprites.svg` payload succeeds | `EXEC=None`: lexical containment only + explicit host-`FS` symlink disclosure + `SECURITY_UNVERIFIED_NO_PARSER` on external sprites; `VER-03` external-sprite render gap waived & disclosed when isolated renderer blocks local reads. |
| **`SAC-08`** | All `Mode 5` / `Inspect & Audit` runs on valid legacy SVGs (`MODE-05`, `PRES-01`) | Valid bloated SVGs and legacy benign `<style><![CDATA[...]]></style>` (zero `<`, zero CSS hazards) return `NO_DEFECTS_FOUND` / `CLEAN` (`Advisory` only) in `--mode repair` / `audit` with zero mutations. | **Synthetic cleanroom legacy & bloated SVG fixtures (default `OD-P2-02`)**, grounded by historical Phase 2 `test_15` dev check (`E:\New\svgs\english-svg.svg`, `Horizon\class-10.svg`) | `Mode 5` modifies a defect-free SVG or flags benign legacy CSS CDATA as `HAZARD_DETECTED` | Same non-mutation contract under `CORE`; manual diff/check scope stated per `RPT-02`. |
