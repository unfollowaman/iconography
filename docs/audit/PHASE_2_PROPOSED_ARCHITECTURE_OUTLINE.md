# ICONOGRAPHY — Phase 2, Stage 0: Proposed Architecture Outline

**Authoritative Baseline:** [`SPECIFICATION.md`](file:///E:/Antigravity/Projects/Iconography/SPECIFICATION.md) — Version 2.0 (`OD-01`–`OD-07` Ratified)  
**Status:** Stage 0 Architecture Outline (Pre-Drafting Plan; **Not** the final `ARCHITECTURE.md` and **No scripts or skill files implemented**)  
**Ratified Stage 0 Decisions Incorporated:** `OD-S0-01` (`SPECIFICATION.md` canonical), `OD-S0-02` (Layer A supporting operations + `SUP-04` + `typography.md`), `OD-S0-03` (Layer B 3-script split: `svg_audit.py`, `svg_preview_sanitize.py`, `svg_stage.py`).

---

## 1. Proposed Repository Structure

Retains the proven two-level separation from recovered [`E:\New\ARCHITECTURE.md`](file:///E:/New/ARCHITECTURE.md) §1.2–§3 (`AD-02`, `TREE-01..05`) so development documents, audit records, tests, fixtures, and build outputs never leak into user-installed skill folders, while expanding the package internals to satisfy Phase 1 v2.0 and `OD-S0-02`/`OD-S0-03` within strict one-level package depth (`TREE-04`).

```
<project-root>/                         # E:\Antigravity\Projects\Iconography\
├── SPECIFICATION.md                    # Authoritative Phase 1 v2.0 baseline (immutable)
├── ARCHITECTURE.md                     # Final Phase 2 architecture document (to be drafted)
├── PLATFORMS.md                        # Layer C: verified platform install/packaging guide
├── README.md                           # User-facing overview linking to PLATFORMS.md
├── CHANGELOG.md                        # Version history & v1.x -> v2.0 ID/provenance log
├── docs/
│   └── audit/                          # Stage 0 recovery & reconciliation artifacts (5 files)
├── tests/                              # Development/verification only (never packaged)
│   ├── fixtures/                       # Clean, broken, XSS/XXE/DoS, sprite, brownfield SVGs
│   └── cases/                          # Test specs mapped to §17.2 12 Golden Benchmark Categories
├── dist/                               # Generated ZIP & lite bundle (not versioned)
│
└── iconography/                        # ◀── DISTRIBUTABLE SKILL PACKAGE (17 files, depth <= 1)
    ├── SKILL.md                        # Entry point, mode/operation router, load map, B hook
    ├── references/                     # Passive domain engineering & verification knowledge (5)
    │   ├── visual-analysis.md          # Observation, [O/I/R/U], blueprint -> VIS-01 Plan, SVG inspect
    │   ├── design-language.md          # SUP-04 brownfield/tokens, Style Profiles, Set Contracts, DL-07..09
    │   ├── svg-engineering.md          # ENG-01..16, OD-04 baselines, SE-40..44, PRES-01..02
    │   ├── typography.md               # Profiles 2–3 live <text>, ENG-13 clearances, a11y labels
    │   └── quality-assurance.md        # 4 Quality Layers, 5 Outcomes, 7 Claims, VER-01..06, RPT-01..06
    ├── workflows/                      # Strictly the 5 Primary User-Facing Modes (OD-01) (5)
    │   ├── create-from-reference.md    # MODE-01 (1A/1B, 1B-Exact vs 1B-Metaphor, AUTO-03)
    │   ├── modify-existing-svg.md      # MODE-02 (Change Set, CSS cascade, viewBox overflow, PRES-03)
    │   ├── create-variations.md        # MODE-03 (Canonical gate, lockup transitions, ID scoping)
    │   ├── batch-generation.md         # MODE-04 (Set Style Contract, pilot gate, ERR-03, OUT-01/03)
    │   └── debug-and-repair.md         # MODE-05 (Confirmed Defects only, zero silent optimize)
    ├── operations/                     # Non-Mode Supporting Operations (OD-01, OD-S0-02) (2)
    │   ├── optimize.md                 # SUP-01 (Hook-Safe Lossless vs Tier 3 Lossy)
    │   └── inspect-and-audit.md        # SUP-02 (Read-only 1..N -> 0 writes, Verdict, RPT-06)
    └── scripts/                        # Layer B: Optional Python 3 stdlib helpers (4)
        ├── README.md                   # Capability probe, engine qualification (EXEC-03), recipes
        ├── svg_audit.py                # Read-only parser, security/INP-01/OD-07/bounds/outline/diff
        ├── svg_preview_sanitize.py     # Isolated ephemeral sanitized preview generator (SAFE-03)
        └── svg_stage.py                # Authorized workspace-contained staging & atomic commit
```

**Traceability to Phase 1:** Satisfies Principle B (`PORT-01`), `OD-01` (5 modes strictly separated from `SUP-01`/`SUP-02`), `TREE-04` (every subdirectory stays 1 level below `SKILL.md`), and `AD-02` (clean separation of package vs. dev/audit artifacts).

---

## 2. Document Responsibilities (Zero-Duplication Ownership)

| File | Primary Ownership | Must NOT Duplicate | Loaded When |
| :--- | :--- | :--- | :--- |
| `SKILL.md` | Frontmatter (`<= 500` chars); 6-axis Capability Context introspection (`EXEC-01`); 5-mode + `SUP-01..04` intent/compound router (`SUP-03`); 3 Asset Profile classifier (`OUT-02`); Autonomy Tier 1–4 summary; single `SKILL.md` load map (`AD-11`); `[[id]]` resolution rule; `RPT-05` summary rule; single Layer B conditional hook. | Detailed geometry rules, defect catalogs, full QA checklists, script CLI flags, platform paths. | Always (Level 1). |
| `references/visual-analysis.md` | Raster & existing-SVG observation (`[O/I/R/U]` tags, `1000`-unit ratio frame); Analysis Depth (`0–2`); `INP-03` ambiguity/blur gating; `1B-Exact` vs. `1B-Metaphor` (`MODE-01`); internal `BLUEPRINT` template + projection to visible `VIS-01` Pre-Flight Design Plan; existing-SVG structural/contract/hazard inventory (`SUP-02`, Modes 2/5). | Cross-asset Style Profile reconciliation (`design-language`), SVG construction syntax (`svg-engineering`), QA claim rules (`quality-assurance`). | Modes 1, 3, 4; `Inspect & Audit`; conditionally Modes 2, 5. |
| `references/design-language.md` | `SUP-04` brownfield exemplar extraction & design-token resolution (`OUT-04` traceability); `Style Profile` / `Set Style Contract`; `DL-07..09` uncertainty vs. estimation tolerance; anti-drift (`DL-31..34`); tonal ramps (`DL-22`); `DQ-01..12` set-consistency checks. | Single-image observation passes (`visual-analysis`), XML syntax (`svg-engineering`), Mode 4 batch I/O ledger mechanics (`batch-generation`). | Modes 3, 4; multi-file `Inspect & Audit`; conditionally Modes 1, 2 when `SUP-04` exemplars or tokens are supplied. |
| `references/svg-engineering.md` | `ENG-01..16` (excluding deep live-text layout in `typography.md`); `OD-04` (`Strict SVG 1.1` vs `Modern Static`); `VIS-03`/`VIS-04`; `SAFE-04`/`SAFE-06` output allowlist; `OD-07` workspace sprite rules; `SE-40..44` surgical editing (`PRES-02`); `SE-50..61` animation/script preservation (`PRES-01`). | `Optimize` authorization flow (`operations/optimize.md`), `Mode 5` triage workflow (`debug-and-repair.md`), verification state machine (`quality-assurance.md`). | Modes 1, 3, 4, 5; `Optimize`; `Inspect & Audit`; conditionally Mode 2 (non-trivial edits). |
| `references/typography.md` | `ENG-13` live `<text>` & `<tspan>` rules (`Profiles 2–3` only); `0.35em` `dy` centering vs. `dominant-baseline`; `>= 20%` H / `>= 25%` V clearances; generic stacks; RTL/CJK margin notes; `Profile 1` zero-`<text>` / `1–3` char geometric monogram gate; `ENG-14` `<text>`/`graphics-document` accessibility. | General path geometry (`svg-engineering`), non-text visual analysis (`visual-analysis`). | Any workflow (`Modes 1–5`, `Inspect & Audit`) when live `<text>` or monogram requests appear in `Profiles 2–3` (or `Profile 1` rejection/monogram check). |
| `references/quality-assurance.md` | 4-Layer Quality Model (§9.1); 5 Outcome States + `Asset Audit Verdict` + 7 Claim Categories (§14.2); `VER-01..06` verification gates; `SAFE-01..07` verification safety checks; `PORT-04` refinement stop rules; `QT-*` justified tolerances; `RPT-01..06` human 3-field & Meta-Consumer report formats. | Mode-specific editing procedures (`workflows/*`), SVG construction tutorials (`svg-engineering`), `Inspect & Audit` intake orchestration (`operations/inspect-and-audit.md`). | Every workflow (`Modes 1–5`, `Optimize`, `Inspect & Audit`). |
| `workflows/*.md` (5 files) | Step-by-step mode procedure, inputs, Tier 3 gates (`AUTO-01..03`), `PRES-03` write rules, `ERR-03` batch preflight/ledger (`Mode 4`), `NO_DEFECTS_FOUND` non-mutation guard (`Mode 5`). | Restating `SKILL.md` load map (`AD-11`), duplicating `ENG-*` standards or `QA` claim tables, calling scripts directly (`DEP-06`). | Selected per primary mode (or compound list via `SUP-03`). |
| `operations/optimize.md` | `SUP-01` two-level optimization (`Hook-Safe Lossless` vs. Tier 3 `Lossy Simplification`), `VER-04` visual equivalence check requirement, size-delta reporting (`RPT-02`). | Defect repair rules (`debug-and-repair.md`); never loaded implicitly by Mode 5. | **Only** on explicit user optimization/cleanup request. |
| `operations/inspect-and-audit.md` | `SUP-02` strictly non-mutating (`1..N -> 0` writes) single/multi-file audit workflow emitting severity-ranked `RPT-06` findings + `Asset Audit Verdict` + execution `Outcome State`. | File modification, `Optimize`, or silent repair prompts (except reporting remediation options). | When inspection/audit is requested without edit authorization (or Phase 1 of compound `Audit + Repair`). |

---

## 3. Universal Core (`Layer A`) Boundaries

1. **Zero Runtime Dependencies (`PORT-01`, Principle B):** Layer A requires **only `CORE = AlwaysPresent`**. It must execute completely without Python, shell access, filesystem access, external packages, renderers, or network access.
2. **Tool-Neutrality (`DEP-02`, `DEP-03`, `DEP-06`):** No Layer A document may name host platform products (Claude, Codex, Antigravity, Gemini) or external CLI binaries (`resvg`, `inkscape`, Playwright), and workflows/operations/references must never invoke `scripts/*.py` directly. Only `SKILL.md` contains the conditional Layer B discovery pointer to `scripts/README.md` (`EXEC != None`).
3. **Internal Cross-Reference Rule (`AD-12`):** Layer A documents reference one another strictly by document stem (`[[svg-engineering]]`, `[[quality-assurance]]`) and Phase 1 v2.0 IDs (`ENG-01`, `SAFE-05`)—never by relative path—ensuring lite-bundle concatenation remains valid without rewriting prose.
4. **Proportional Friction & Meta-Consumer Safety (`AUTO-01..04`, `OD-03`):**
   - Routine `Profile 1` icons, flat `Profile 2` graphics without `<filter>`/`<mask>`/`<text>`, and simple `Mode 2`/`5` edits execute in one pass (`AUTO-02`) with concise 3-field reporting (`RPT-05`).
   - `AUTO-03` (`HasVisualLoop = false`) pauses at Tier 3 only for high-risk unrendered tasks (`Profile 2` with `<filter>`/`<mask>`/multi-plane or `Profile 3` `1B` reconstructions; newly authored/lockup `Profile 2/3` using `<filter>`/`<mask>`/live `<text>`).
   - Non-interactive Meta-Consumers convert every Tier 3 pause immediately into fail-closed `BLOCKED_PRECONDITION` (`AUTO-01`) with machine-extractable diagnostics.

---

## 4. Optional Execution (`Layer B`) Boundaries (`OD-S0-03`)

Layer B (`iconography/scripts/`) is **100% optional**. Missing Python or script failure degrades cleanly to `CORE`-only manual procedures (`VER-02` `[manual]` tags, `SECURITY_UNVERIFIED_NO_PARSER`, host-FS fallback) with **zero silent bypasses** (`ERR-01`). All three scripts use **Python 3 standard library only** (`PORT-01`, `EXEC-04`, zero network, zero `pip install`). **Parser-backed XML/AST inspection is mandatory for all security and structural decisions; regex-only scanning is strictly prohibited for SVG security decisions.**

### 4.1 `scripts/svg_audit.py` — Strictly Read-Only Parser, Security & Structural Analyzer

- **Purpose & Traceability:** Provides deterministic machine-backed verification for `INP-01`, `SAFE-01`, `SAFE-02`, `SAFE-04`, `SAFE-05`, `SAFE-06`, `SAFE-07`, `OD-07` (`PRES-01`), `ENG-01..16`, `PRES-02`, `PRES-04`, `QUAL-02..03`, `VER-02`, `VER-05`, `VER-06`, and `RPT-01` (`VERIFIED_COMPLETE` AST gate).
- **Permission Scope:** **Strictly zero filesystem writes.** Opens target files read-only; makes zero temp writes, zero workspace edits, zero network calls, and never executes embedded `<script>` or external programs.
- **Interfaces (CLI Subcommands):**
  - `check <path...> [--workspace-root <dir>] [--profile p1|p2|p3] [--baseline strict11|modern] [--mode create|edit|vary|batch|repair|audit|optimize] [--allow-dtd-strip-check] [--json]` — Runs full `INP-01` + `SAFE-01..07` + `OD-07` transitive sprite + `ENG-*` static/bounds/NCName/typed-ref checks.
  - `outline <path...> [--json]` — Token-efficient structural tree summary (`viewBox`, `<defs>`, IDs, groups, text nodes, animations, external refs, hazards, External Coupling Contracts).
  - `diff <baseline_path> <candidate_path> [--json]` — Structural element/attribute/text/comment/order delta verifying `Change Set` confinement (`VER-06`, `PRES-02`).
  - `batch-check <manifest_or_paths...> [--workspace-root <dir>] [--json]` — Cross-file ID collision check (`ENG-15`), Set Style Contract metric comparison (`QUAL-03`), and 100% item audit (`VER-05`).
- **Input / Output Contract:**
  - Accepts file paths (or `--stdin` for `FS=None` + `EXEC=Isolated` scenarios where XML string is passed via pipe).
  - Outputs deterministic JSON (plus human-readable summary mode) listing: `status`, `exit_code`, `encoding`, `checks_executed[]`, `checks_skipped[]`, `findings[]` (`severity: Blocking|Major|Advisory`, `rule_id`, `target_xpath_or_line`, `message`), `hazards[]`, `sprites_checked[]`, `scope_note` (explicitly stating what `diff` compared).
- **Fail-Closed Failure Behavior:**
  - Binary magic bytes (PNG/JPEG/GIF/WebP/BMP/ICO/PDF/ZIP/gzip/PE/ELF), invalid UTF-8/UTF-16, `U+0000` (`NUL`), illegal XML control chars, or non-`<svg>` root -> **`TYPE_MISMATCH`** (non-zero exit, zero XML parse attempt).
  - Any `<!DOCTYPE>` or `<!ENTITY>` detected via pre-parse byte/token inspection and hardened `xml.parsers.expat` (`StartDoctypeDeclHandler` / `EntityDeclHandler` / `ExternalEntityRefHandler` aborting before expansion) -> **`DTD_FORBIDDEN`** (`SAFE-01`, non-zero exit; never silently accepts plain `<!DOCTYPE>`!).
  - `<?xml-stylesheet?>`, excessive depth/byte size, cyclic `#ref` across file or transitive `OD-07` sprites, or expanded `<use>`/`<marker>`/`<feImage>`/gradient amplification exceeding finite Phase 2 bounds -> **`CIRCULAR_REFERENCE`** or **`RESOURCE_LIMIT_EXCEEDED`** (`SAFE-02`; for `Mode 5` / `Inspect & Audit` diagnostics, supports bounded unexpanded AST pass explicitly flagged `unexpanded-ast-only`).
  - Path traversal (`../`), protocol URIs, `.git/` target, or unexpected symlink (`os.path.realpath` escaping `--workspace-root`) -> **`PATH_VIOLATION`** (`SAFE-07`).
- **Capability Prerequisites:** `EXEC != None` (`Isolated` works via stdin/read paths; `FS = ReadOnly | ReadWrite` for file/sprite traversal).

### 4.2 `scripts/svg_preview_sanitize.py` — Isolated Ephemeral Sanitized-Preview Emitter

- **Purpose & Traceability:** Satisfies `SAFE-03` and `VER-01` (`sanitized-copy` caveat) when a user-supplied or `PRES-01` hazard-retaining SVG (`<script>`, `on*`, SMIL, `<foreignObject>`, external `<use>`/`<image>`, `<?xml-stylesheet?>`, `<![CDATA[...]]>`) must be visually inspected via `RENDER` or `InteractiveDOM` without executing hazards or mutating user source.
- **Permission Scope:** **Reads input read-only; writes strictly to an isolated OS ephemeral temp directory** (`tempfile.mkdtemp(prefix="iconography_preview_")` outside the workspace, or explicit caller-verified temp preview path outside workspace source directories). **Never writes into user source files, workspace asset directories, or arbitrary user paths.** Automatically enforces `SAFE-01`/`SAFE-02` ceilings prior to AST transformation.
- **Interfaces (CLI):**
  - `sanitize-preview <source_svg> --out-dir <isolated_temp_dir> [--workspace-root <dir>] [--json]`
- **Input / Output Contract:**
  - Input: Existing `.svg` passing `INP-01` & `SAFE-01..02` (or explicitly authorized entity-free W3C header strip per `SAFE-01`, never expanding entities).
  - Output: Ephemeral `<temp_dir>/<slug>.sanitized-preview.svg` stripped via AST allowlist (`SAFE-04`: removes `<script>`, `on*`, dangerous URI schemes, `<foreignObject>`, remote refs, `<![CDATA[...]]>`, SMIL active triggers) + JSON manifest listing every stripped hazard vector and the exact ephemeral path.
- **Fail-Closed Failure Behavior:**
  - Refuses execution (`PREVIEW_BLOCKED_UNSAFE`, non-zero exit) on `DTD_FORBIDDEN`, `RESOURCE_LIMIT_EXCEEDED`, `CIRCULAR_REFERENCE`, unparseable XML, or if `--out-dir` resolves inside workspace source directories or via symlink escape (`SAFE-07`).
  - Never modifies input file; deletes half-written temp file on error.
- **Capability Prerequisites:** `EXEC != None` (with ephemeral temp-write permission; used only alongside `HasRenderEngine`).

### 4.3 `scripts/svg_stage.py` — Authorized Workspace-Contained Staging & Atomic Commit Helper

- **Purpose & Traceability:** Implements `PRES-03`, `ERR-03` (`Halt-Before-First-Overwrite`, `atomic-all` default vs. authorized `commit-valid-with-ledger`), `SAFE-07`, and `OUT-03` deterministic disk-state reporting when `EXEC = WorkspaceWritable` and `FS = ReadWrite`.
- **Permission Scope:** **Strictly scoped SVG batch/single-asset staging and commit utility — NEVER a general-purpose filesystem writer.** Rejects non-`.svg`/non-companion-raster (`.png`/`.webp` per `PORT-03`) outputs, rejects targets outside `--workspace-root` or inside `.git/` or through untargeted symlinks (`SAFE-07`), and refuses to run without explicit preflight validation and authorization flags. Never silently strips, executes, or alters scripts/handlers (`PRES-01`).
- **Interfaces (CLI Subcommands):**
  - `stage-validate --workspace-root <dir> --staging-dir <isolated_stage_dir> --manifest <plan.json> [--mode single|batch] [--allow-overwrite] [--json]` — Writes candidate SVGs into isolated staging, invokes `svg_audit.py` parser/security/profile checks on **all N items**, checks `OUT-03` uniqueness and `SAFE-07` containment, and aborts with zero workspace writes on any failure.
  - `commit --workspace-root <dir> --staging-dir <isolated_stage_dir> --policy atomic-all|commit-valid-with-ledger --authorized-overwrite-targets <list> [--json]` — Performs pre-commit target verification, captures in-memory/backup baselines for rollback attempt, commits per-file using same-filesystem temp write + `os.replace()` atomic per-file swap, and emits exact per-file `OUT-03` disk state.
  - `cleanup-stage --staging-dir <isolated_stage_dir>` — Removes temporary staging directories cleanly (`PRES-03` zero orphaned artifacts).
- **Input / Output Contract:**
  - Input: Staging plan JSON mapping `item_id -> {target_rel_path, candidate_source_file_or_stdin, expected_sha256_of_existing_target_if_overwrite}`.
  - Output: JSON Status Ledger (`OUT-03`) reporting per-item state (`COMMITTED`, `STAGED_ROLLED_BACK`, `SKIPPED_BLOCKED`, `SKIPPED_FAILED`, `IO_ABORTED`), `commit_guarantee: "per-file-os-replace-only (no multi-file OS transaction)"`, and exact bytes/paths written.
- **Fail-Closed Failure Behavior:**
  - Any `SAFE-07` path violation, symlink escape, `.git/` target, or unverified overwrite mismatch -> `BLOCKED_PRECONDITION` prior to touching any live workspace file.
  - Under `atomic-all`: if item `k` of `N` fails preflight validation -> zero workspace writes (`Halt-Before-First-Overwrite`). If a mid-commit `os.replace()` OS I/O error occurs after items `1..k-1` committed, halts immediately, attempts compensating restoration of `1..k-1` from captured baselines, explicitly discloses whether restoration succeeded or failed, and **never claims OS-level multi-file crash atomicity** (`ERR-03`, `OD-05`).
  - Under `commit-valid-with-ledger`: requires explicit `--policy commit-valid-with-ledger` (only after Tier 3 user authorization); persists preflight-valid items while leaving failed/aborted items untouched and restoring only a half-aborted item if needed.
- **Capability Prerequisites:** `FS = ReadWrite` AND `EXEC = WorkspaceWritable`. When `EXEC != WorkspaceWritable` (`None` or `Isolated`), `svg_stage.py` is unavailable; agent falls back to in-memory preflight validation + host `FS` scoped write + post-write read-back diff (`PRES-03`, `ERR-03`) with honest host-FS disclosure.

### 4.4 `scripts/README.md` — Probe, Qualification & External Tool Recipes

- Documents `EXEC-01` (zero-probe rule when `EXEC=None` and `RENDER=None`), `EXEC-02` (lazy POSIX/Windows capability lookup without arbitrary traversal), and `EXEC-03` **Engine Smoke Qualification** (verifying whether discovered `resvg`, `rsvg-convert`, `inkscape`, `chromium`/headless browser actually executes cleanly, distinguishing `RENDER=SpecCompliant` vs. filter-dropping `RENDER=Limited` vs. broken `RENDER=None`, distinguishing fontless containers for text-free `Profile 1–2` vs. `<text>`-bearing `Profile 2–3`, and isolating `SAFE-03` headless flags with network/JS disabled).
- Documents optional `PORT-03` secondary raster companion export (`PNG`/`WebP`) recipe when `RENDER != None`, and optional external optimizer guidance gated strictly behind `operations/optimize.md` (`SUP-01`).

---

## 5. Platform Adapter (`Layer C`) Boundaries

- **Single Skill Format (`AD-01`, `AD-04`):** `iconography/` remains the single distributable skill directory; `PLATFORMS.md` in project root holds all install routes, packaging commands, and Meta-Consumer CI invocation notes without duplicating or altering Layer A instructions (`DEP-05`, `PLAT-03`).
- **Verification Discipline (`PLAT-02`):** Every entry in `PLATFORMS.md` carries explicit provenance status (`Tested`, `Documented`, `Reported`, `Proposed`, `Unverified`). All `2026-11-05` vendor paths from `E:\New\ARCHITECTURE.md` §7.2 (Claude app ZIP, Claude Code, Codex CLI/IDE, Antigravity IDE, Gemini Gems) are marked **`Needs Re-Verification`** until checked against current vendor docs and tested.
- **Meta-Consumer Support (`Section 4.1`, `AUTO-01`):** `PLATFORMS.md` documents how headless CI/multi-agent orchestrations invoke `iconography` non-interactively (passing explicit pre-authorization flags or consuming fail-closed `BLOCKED_PRECONDITION` / machine-extractable ledgers).

---

## 6. Workflow Organization & Corrected Execution Pipeline

### 6.1 Primary Modes vs. Supporting Operations & Compound Routing

- **Strictly 5 Primary Modes (`workflows/`):** `create-from-reference.md` (`MODE-01`), `modify-existing-svg.md` (`MODE-02`), `create-variations.md` (`MODE-03`), `batch-generation.md` (`MODE-04`), `debug-and-repair.md` (`MODE-05`).
- **2 Supporting Operations (`operations/`):** `optimize.md` (`SUP-01`), `inspect-and-audit.md` (`SUP-02`).
- **Internal Compound Router (`SUP-03`, in `SKILL.md`):** Decomposes multi-part requests into `Intent[] × Input Context × Cardinality` (e.g., `Inspect & Audit + Batch × Mode 5`, or `Mode 1 + Mode 3` light/dark), enforcing the **union** of all active invariants and guaranteeing immediate delivery of completed read-only `Inspect & Audit` findings if a subsequent mutating phase pauses at Tier 3.
- **Brownfield & Token Engine (`SUP-04`, in `design-language.md`):** Triggered conditionally by `Modes 1–4` whenever exemplar SVGs or design tokens are supplied (`OUT-04` traceability required on delivery).

### 6.2 Corrected Execution Pipeline (Fixing Recovered Stage 6/7 Security Inversion)

```
1. INTAKE & CAPABILITY ROUTING (SKILL.md)
   ├─ Detect 6-axis context from session (EXEC-01; zero probes if EXEC=None & RENDER=None)
   ├─ Classify Primary Mode(s) / SUP-01 / SUP-02 / Compound plan (SUP-03) + Asset Profile (1–3)
   └─ Load workflow/operation + required references from SKILL.md load map

2. INPUT INTEGRITY & PRE-RENDER SECURITY GATE (INP-01..03, SAFE-01..05, SAFE-07)
   ├─ Existing SVGs / Sprites (OD-07): run INP-01 + SAFE-01..05 + SAFE-07 FIRST
   │  └─ (EXEC!=None -> svg_audit.py check; EXEC=None -> manual checks + SECURITY_UNVERIFIED_NO_PARSER)
   ├─ Fail closed immediately on DTD_FORBIDDEN / TYPE_MISMATCH / RESOURCE_LIMIT_EXCEEDED
   └─ Quarantine PRES-01 active hazards (SAFE-03: never mount raw into InteractiveDOM/PassiveArtifact)

3. ANALYSIS, CONTRACT LOCK & PRE-FLIGHT GATES (VIS-01..02, SUP-04, AUTO-01..04)
   ├─ Check Tier 4 Scope Exclusions (Section 16 -> decline cleanly + offer V1 alternative)
   ├─ Run visual-analysis passes / SUP-04 exemplar & token extraction (without mutating sources)
   ├─ Emit visible VIS-01 Pre-Flight Design Plan (if Tier 3, pilot gate, Profile 3, or filtered/masked Profile 2)
   └─ Enforce Tier 3 gates (AUTO-03 unrendered high-risk, 1B ownership, viewBox overflow, Optimize lossy,
      Mode 4 unanchored pilot, canonical defect, script strip) — Interactive pause OR Meta-Consumer BLOCKED_PRECONDITION

4. AUTHORING / SURGICAL EDITING / DERIVATION / REPAIR (ENG-01..16, PRES-01..03)
   ├─ Apply workflow invariants (Mode 1..5, Optimize, or Inspect & Audit read-only 0-write)
   └─ Mode 4: Execute Halt-Before-First-Overwrite preflight across ALL N items (ERR-03)

5. POST-FINAL-ARTIFACT VERIFICATION LOOP (VER-01..06, PORT-04) — Currency Enforced!
   ├─ (a) Structural & Security Parse (VER-02): svg_audit.py check/diff (or manual review)
   ├─ (b) Safe Render (VER-03): if HasRenderEngine & safe (or svg_preview_sanitize.py copy for PRES-01)
   ├─ (c) Visual Inspection (VER-04/05): if HasVisualLoop, inspect required scales & light/dark backdrops + batch contact sheet
   ├─ (d) Bounded Refinement (PORT-04): fix defects root-cause-first within finite retry budget; re-run affected checks (VER-01)
   │      └─ Budget exhausted? -> FAILED_VERIFICATION (REFINEMENT_LIMIT_REACHED), withhold live writes
   └─ (e) Baseline Diff (VER-06): svg_audit.py diff (or read/text diff) confirming Change Set & PRES-02

6. STAGING, COMMIT & EVIDENCE-GATED DELIVERY (PRES-03, ERR-03, OUT-01..04, RPT-01..06)
   ├─ FS=ReadWrite: svg_stage.py (if EXEC=WorkspaceWritable) OR in-memory validated host FS write + read-back diff
   ├─ FS=None/ReadOnly: fenced SVG XML blocks (or OUT-01 phased batch slices / requested <symbol> sprite)
   └─ Emit RPT-01..06 output: routine 3-field plain-English summary OR full structured audit/batch/failure ledger + Meta-Consumer fields
```

---

## 7. Six-Axis Capability Detection & Degradation Strategy

Capabilities are evaluated independently across all six axes (`PORT-02`, `EXEC-01..03`) rather than collapsing into linear host tiers:

| Axis | Detection Method (`EXEC-01..03`) | Graceful Degradation When Reduced / Absent |
| :--- | :--- | :--- |
| `CORE` | `AlwaysPresent` | Full authoring, surgical editing, blueprint/Pre-Flight planning, manual structural auditing, fenced XML delivery. |
| `FS` | Session tool declaration (`None` / `ReadOnly` / `ReadWrite`) | `None`/`ReadOnly` -> fenced XML blocks + `OUT-01` phased batching; `ReadOnly` still inspects exemplars/sprites (`SUP-04`, `OD-07`). |
| `EXEC` | Session tool declaration + `scripts/README.md` check (`None` / `Isolated` / `WorkspaceWritable`) | `None` -> manual `VER-02`, `SECURITY_UNVERIFIED_NO_PARSER`, zero `VERIFIED_COMPLETE`, lexical `SAFE-07` check with host-symlink disclosure; `Isolated` -> `svg_audit.py` via stdin/read, host-FS writes per `PRES-03`. |
| `RENDER` | Lazy probe only if workflow needs render (`EXEC-02`), smoke-qualified via `EXEC-03` (`None` / `Limited` / `SpecCompliant`) | `None` -> skip `VER-03`, zero raster exports (`PORT-03`), `Unverified / Not Run` disclosure; `Limited` -> disclose dropped features (`VER-03`, `ERR-02`). |
| `VISION` | Session multimodal capability + `EXEC-03` image-pixel readback verification (`None` / `UserSuppliedOnly` / `ClosedLoop`) | `None` -> skip `1B` image reads (`INP-01/03`); `!= ClosedLoop` -> never claim `visually-inspected` / `reference-matched`, trigger `AUTO-03` on high-risk unrendered assets. |
| `PREVIEW` | Session tool declaration (`None` / `PassiveArtifact` / `InteractiveDOM`) | `PassiveArtifact` -> zero `HasRenderEngine` credit, blocks echoing raw `PRES-01` hazards (`SAFE-03`); `InteractiveDOM` -> strict `SAFE-03` isolation (`svg_preview_sanitize.py` when `EXEC!=None` on untrusted/hazard inputs, `PREVIEW_BLOCKED_UNSAFE` under `EXEC=None`). |

---

## 8. Quality & Reporting Integration

Retires the competing `L1–L5` nomenclature (`quality-assurance.md` §2) while preserving its exact **evidence boundaries** inside Phase 1 v2.0's single unified model:

| Old Concept (`E:\New`) | Reconciled Phase 1 v2.0 Architecture Mapping |
| :--- | :--- |
| `L1 Generated / Source-reviewed` | `Syntax Checked` (`source-syntax-reviewed`) + `Structurally Audited` (`[manual]`) + Quality Layers 1–2 partial -> `VERIFIED_WITH_CAPABILITY_GAPS` |
| `L2 Structurally validated` | `Syntax Checked` (`XML/parser-checked` via `svg_audit.py`) + `Structurally Audited` (`[tool-backed]`) + `SAFE-01..05` AST clearance -> satisfies `EXEC` gate of `VERIFIED_COMPLETE` |
| `L3 Rendered` | `Rendered` (`rendered`, with `sanitized-copy` or `RENDER=Limited` / `OD-07` external-sprite caveats) via `HasRenderEngine` (`VER-03`) |
| `L4 Visually inspected` | `Visually Inspected` (`visually-inspected`) + `Reference Matched` (`reference-matched`) + `Batch Verified` (`batch-verified`) via `HasVisualLoop` (`VER-04`, `VER-05`) |
| `L5 Browser-tested` | `Rendered` + `Visually Inspected` sourced from `PREVIEW = InteractiveDOM` (`QA-12`), explicitly naming browser engine without claiming untested browsers or design editors (`RPT-02`) |
| `§5.1` Diff Evidence Tiers | `Modification Scoped` (`modification-scoped` with `HasVisualLoop`, else `structurally-modification-scoped` backed by `svg_audit.py diff` or text/manual diff scope, `VER-06`) |
| `Critical / Major / Minor / Note` | `RPT-06` Pinpoint Severities: `Blocking` / `Major` / `Advisory` |
| Fixed 10-line report (§11.1) | **Dual `RPT-05` Reporting:** (A) Routine single-asset human 3-field plain-English summary; (B) Full itemized tables/ledgers (`Modes 3–5`, complex `Mode 2`, `Optimize`, `Inspect & Audit`, failures, quarantines) + deterministic Meta-Consumer extractable fields (`Outcome State`, optional `Asset Audit Verdict`, `Claims`, `Unverified / Not Run`, `OUT-03` ledger). |

*Phase 2 Calibration Requirement (§17.1 #4):* Retained numeric heuristics (`QT-01..08` tolerances, `SAFE-02` ceilings, `PORT-04` retry limit) will carry explicit geometric, perceptual, or resource-budget derivations in `quality-assurance.md` and `scripts/README.md`.

---

## 9. Testing & Benchmark Organization

`tests/fixtures/` and `tests/cases/` will mirror the **12 Mandatory Golden Benchmark Categories** (`SPECIFICATION.md` §17.2) with automated test runners (outside `iconography/`) exercising both Layer A behaviors and Layer B script contracts:

| Test Group | Benchmark Coverage (§17.2) | Key Fixtures Required (`tests/fixtures/`) |
| :--- | :--- | :--- |
| `01-core-text-creation` | Cat 1: `1A` `CORE`-Only Host | Zero-tool profile mocks; underspecified prompts |
| `02-visual-ref-1b` | Cat 2: `1B` Sketch & Screenshot | Clean sketches, UI screenshots, blurry/ambiguous multi-target crops, user vs. brand logos |
| `03-brownfield-tokens` | Cat 3: Brownfield Library & Tokens | Uniform icon set (Horizon clean subset), inconsistent exemplar set, JSON/CSS token lists |
| `04-mode2-modify` | Cat 4: Contract-Preserving Modify | Inline `<style>` cascade SVGs, `id`/`class`/`data-*`/`aria-*`/editor-NS fixtures, `viewBox`-collision stroke edits |
| `05-mode3-variations` | Cat 5: Standalone Variations | Canonical valid & canonical defective SVGs, lockup wordmarks, multi-scale targets |
| `06-mode5-vs-optimize` | Cat 6: Repair vs. Separate `Optimize` | Broken winding, acute miter spikes, zero-width `<line>` `objectBoundingBox` collapse, bloated valid SVGs (`E:\New\svgs\` candidates) |
| `07-inspect-audit` | Cat 7: Read-Only `Inspect & Audit` | Single & multi-file clean/defective/hazard SVGs verifying `0` disk writes |
| `08-mode4-batch-isolation` | Cat 8: Batch Generation & `ERR-03` | Anchored vs. unanchored briefs, injected item-*k* failure, simulated mid-commit sequential `FS` I/O error |
| `09-compound-routing` | Cat 9: `SUP-03` Compound Cross-Axis | `"PNG -> dark/light variants"`, `"Audit & repair folder"` (partial read-only audit + Tier 3 pause) |
| `10-profiles-2-3-gate` | Cat 10: Profiles 2–3 & `AUTO-03` Gate | Filtered/masked `Profile 2`, labeled `Profile 3` schematics, RTL/CJK labels, `HasVisualLoop=false` differentiation |
| `11-security-ingestion-sprites` | Cat 11: `SAFE-01..07`, `INP-01`, `OD-07` | XXE/DTD, Billion-Laughs, `<use>`/`<marker>`/`<feImage>`/gradient bombs, URL-encoded `data:image/svg+xml`, HTML5 `CDATA`, SMIL XSS, traversal, valid UTF-16, `.tsx`/`.vue`/PNG masquerades, workspace `sprites.svg` + cyclic sprite |
| `12-asymmetric-meta-scope` | Cat 12: Asymmetric Profiles, Meta-Consumer, Scope & Degradation | Browser-only (`EXEC=None, InteractiveDOM`), Headless (`VISION=None`), `<symbol>` sprite bundles, Meta-Consumer fail-closed calls, V1 non-goal prompts, degraded/fontless engines |

---

## 10. Distribution Strategy

1. **Canonical Spec & Staging:** `SPECIFICATION.md` remains canonical at workspace root; `E:\New` remains untouched during Phase 2 drafting (copying only approved reusable excerpts into `iconography/`).
2. **Three Distribution Forms (`ARCHITECTURE.md` §7.1):**
   - **Folder (`iconography/`):** Primary Agent Skills distribution (`SKILL.md` + 4 subdirectories, 17 files).
   - **ZIP (`dist/iconography.zip`):** Single top-level `iconography/` directory archive for skill-upload UIs.
   - **Lite Bundle (`dist/iconography-lite.md`):** Deterministic script/command concatenation of **Layer A** (`SKILL.md` + `references/*` + `workflows/*` + `operations/*`, excluding `scripts/`) using `## [[document-id]]` headings (`BUNDLE-01..03`).
3. **Budget Verification Gate:** Before Phase 2 sign-off, measure exact line/token totals of `SKILL.md` (`F3` `< 500` lines / `< 5,000` tokens) and `dist/iconography-lite.md`, verifying against current vendor platform limits (`TQ-05`, `TQ-08`, `OD-P2-01`).
