# ICONOGRAPHY Documentation Index

All repository documentation outside the self-contained skill package (`iconography/`) lives here, organized by authority and lifecycle stage.

---

## 1. Release Status & Verification Reports *(Current Truth)*

| Document | Purpose |
| :--- | :--- |
| [`ICONOGRAPHY_COMPLETION_STATUS.md`](./architecture/validation/ICONOGRAPHY_COMPLETION_STATUS.md) | Gate-by-gate completion ledger (`Gates 0–7`), verified offline scope vs. blocked external dependencies. |
| [`ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md`](./architecture/validation/ICONOGRAPHY_FINAL_VERIFICATION_REPORT.md) | Exact test counts, CLI probes, 9 functional §8.1 scenarios, and 45-subcase verification summary. |
| [`ICONOGRAPHY_RELEASE_MANIFEST.md`](./architecture/validation/ICONOGRAPHY_RELEASE_MANIFEST.md) | Candidate `v2.0.0` `dist/` archive sizes, SHA-256 digests, provenance, and end-user installation summary. |
| [`ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md`](./architecture/validation/ICONOGRAPHY_REQUIREMENT_TRACEABILITY.md) | End-to-end requirement (`77/77`) and owner-decision (`7/7`) implementation & test mapping. |
| [`ICONOGRAPHY_OWNER_HANDOFF.md`](./architecture/validation/ICONOGRAPHY_OWNER_HANDOFF.md) | Scoped checklist of items requiring Owner sign-off (`Gate 6`) or external environments (`EXT-01..05`). |

---

## 2. External Validation Campaign Packages (`EXT-01`–`EXT-05`)

Located under [`docs/architecture/validation/external-validation/`](./architecture/validation/external-validation/README.md):
- [`benchmark-reconciliation.md`](./architecture/validation/external-validation/benchmark-reconciliation.md) & [`f03-closure-analysis.md`](./architecture/validation/external-validation/f03-closure-analysis.md) — Subcase accounting (`45` subcases) and `F-03` closure criteria.
- [`live-model-validation/`](./architecture/validation/external-validation/live-model-validation/README.md) — `36`-scenario manual LLM evaluation catalogue and evidence templates.
- [`renderer-validation/`](./architecture/validation/external-validation/renderer-validation/README.md) — `resvg` / `rsvg-convert` / Chromium SVG rendering test protocols and supplemental gap fixtures.
- [`native-os-validation/`](./architecture/validation/external-validation/native-os-validation/README.md) — Step-by-step native Windows (`nt`) and macOS (`darwin`) test guides.
- [`platform-compatibility/`](./architecture/validation/external-validation/platform-compatibility/README.md) — Standalone host install & smoke guides across `8` target platforms.
- [`platforms/FIVE_PLATFORM_PREPARATION.md`](./platforms/FIVE_PLATFORM_PREPARATION.md) — Canonical-mirror (`skills/iconography/`) & Layer C manifest preparation across `skills.sh`, Tessl, Cursor, Claude Directory, and Awesome GitHub Copilot.

---

## 3. Core System Architecture & Product Alignment

- **Subsystem Architectures (`docs/architecture/`):**
  - [`CORE_LAYER_A_ARCHITECTURE.md`](./architecture/CORE_LAYER_A_ARCHITECTURE.md) · [`SEC_INGESTION_ARCHITECTURE.md`](./architecture/SEC_INGESTION_ARCHITECTURE.md) · [`EXECUTION_TOOLING_ARCHITECTURE.md`](./architecture/EXECUTION_TOOLING_ARCHITECTURE.md)
  - [`SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md`](./architecture/SVG_ENGINEERING_COMPATIBILITY_ARCHITECTURE.md) · [`QA_VERIFICATION_ARCHITECTURE.md`](./architecture/QA_VERIFICATION_ARCHITECTURE.md) · [`PORTABILITY_DISTRIBUTION_ARCHITECTURE.md`](./architecture/PORTABILITY_DISTRIBUTION_ARCHITECTURE.md)
  - [`ARCHITECTURE_MATRICES.md`](./architecture/ARCHITECTURE_MATRICES.md) · [`TECHNICAL_DECISION_RECORD.md`](./architecture/TECHNICAL_DECISION_RECORD.md) · [`WORKSTREAM_LEDGER.md`](./architecture/WORKSTREAM_LEDGER.md)
- **Product Alignment (`docs/architecture/product-alignment/`):**
  - Local-first privacy, open-source distribution, security review, portability, and QA alignment specs (`LOCAL_FIRST_AND_PRIVACY_ARCHITECTURE.md`, `OPEN_SOURCE_DISTRIBUTION_ARCHITECTURE.md`, `PRODUCT_ARCHITECTURE_ALIGNMENT.md`, and companions).

---

## 4. Historical Audit & Phase Milestones

- **Stage 0 & Conflict Audits (`docs/audit/`):** Early Phase 2 recovery audit, source inventory, conflict register, architecture outline, and requirement reconciliation matrix (`PHASE_2_*.md`).
- **Historical Phase Reports (`docs/architecture/validation/`):** Phase 2 and Phase 3A–3E milestone closure, remediation, and review logs (`PHASE_2_*.md`, `PHASE_3*.md`, `ARCHITECTURE_REVIEW_REPORT.md`, `CONTRADICTION_AND_RISK_REPORT.md`, `INTEGRATION_AND_COVERAGE_REPORT.md`, `SECURITY_REVIEW_REPORT.md`).
