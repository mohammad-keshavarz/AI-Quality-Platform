# AI-Driven Software Quality Engineering Platform

# 12 — System Architecture

**Document ID:** ARC-001  
**Version:** Draft R1  
**Document Type:** System Architecture Description  
**Project Phase:** Phase 3 — System Architecture  
**Status:** DRAFT R1 — UNDER REVIEW  
**Approval Status:** NOT APPROVED (Gate-3 pending)  
**Issue Date:** 2027-01-01  
**Parent Documents:** `00-Master-Plan.md` (Baseline R3); `02-Product-Scope.md` (Baseline R5); `06-MVP-Requirements-Specification.md` (Baseline R1); `AI-Quality-Platform-Phase2-Domain-Review-R1/Gate2-Decision-Record.md` (GOV-GATE2-001)  
**Related Documents:** `04-Product-Glossary.md`; `08-Source-Evidence-Knowledge-Model.md`; `09-Relationship-Model.md`; `10-Risk-Domain-Model.md`; `11-Test-Domain-Model.md`; `13-Architecture-Decision-Records.md`; `03-Open-Questions.md`; `02-Risk-Register.md`

---

## Document Control

### Revision History

| Version | Date | Change Summary | Status |
|---|---|---|---|
| Draft R1 | 2027-01-01 | Initial logical architecture: context, container and component views, data architecture, security architecture | Under review |

### Approval Record

| Role | Name | Decision | Date |
|---|---|---|---|
| Product Owner | Mohammad (acting) | Pending | — |
| Technical Authority | Mohammad (acting) | Pending | — |
| QA Authority | Mohammad (acting) | Pending | — |
| Security Authority | Mohammad (acting) | Pending | — |

No approval is implied by authorship. Gate-3 is NOT PASSED. Implementation is NOT AUTHORIZED until Gate-5.

---

## 1. Purpose and Scope

This document defines the logical system architecture for the mandatory MVP. It contains:

- the system context view;
- the container view;
- the component view;
- the data architecture;
- the security architecture.

It is a logical architecture. It does not select a technology stack, product, vendor, AI model, database, or deployment topology. Those selections require option analysis, security review, and approval under the ADR process (`13-Architecture-Decision-Records.md`).

**Architecture boundary:** this is a document-led product. It does not include live application discovery, test execution, database access, or production changes (D-024, FR-SEC-005).

---

## 2. Constraints from the Approved Baseline

| ID | Constraint | Source |
|---|---|---|
| ARC-C-01 | Web-first product experience | D-021; Master Plan §18.1 |
| ARC-C-02 | No mandatory UI/API test execution or application-behavior verification | D-024; Scope §3, §11 |
| ARC-C-03 | No live application discovery in the mandatory MVP | FR-SEC-005 |
| ARC-C-04 | Human-initiated generation only; no scheduled, event-driven, or externally triggered generation | D-019; FR-REV-008 |
| ARC-C-05 | AI/system assistance is allowed; multi-agent architecture is not required; use the simplest architecture that meets requirements | D-025; FR-AIG-005; Master Plan §15.1 |
| ARC-C-06 | Technology stack, AI provider, database, and deployment are not selected | D-025; Master Plan §18.2; OQ-010, OQ-012 |
| ARC-C-07 | Three distinct version contexts: Project/Application Baseline, Source Revision, Artifact Revision | D-002; NFR-MNT-001 |
| ARC-C-08 | Independent-review classification, self-review, and `INDEPENDENCE_UNDETERMINED` must be preserved as distinct states | D-005, D-017; FR-REV-006 |
| ARC-C-09 | Relationship lifecycle status and review-independence classification are separate; link existence is not acceptance | D-012; FR-TRC-005 |
| ARC-C-10 | Risk disposition status and treatment path are separate; no mitigation claim from a link or a test | D-003, D-011; FR-RSK-006, FR-RSK-007 |
| ARC-C-11 | No generic `VERIFIED` validation state; source-link `MATCHED` is not source truth or behavior verification | D-018; FR-KNO-007; FR-EVD-007 |
| ARC-C-12 | PDF table extraction has approved limitations (layout-aware reconstruction; synthetic fixtures only). Real-world validation is condition C-002 before format implementation | D-030; spike report |
| ARC-C-13 | Numeric performance, scalability, and AI quality targets are not set; no invented targets | OQ-007, OQ-008; NFR-PERF-001, NFR-SCA-001 |
| ARC-C-14 | Implementation is not authorized until Gate-5 | D-026; GOV-GATE2-001 |

---

## 3. Architecture Principles

| ID | Principle | Rationale |
|---|---|---|
| AP-01 | Domain modules own their data and rules; no shared write access across modules | Modular domain design; traceability integrity |
| AP-02 | Evidence first; every derived artifact keeps links to its sources and to its provenance | Product thesis; FR-AIG-003, FR-REV-007 |
| AP-03 | Append-only history for source revisions, artifact revisions, review decisions, and audit events | NFR-MNT-001; FR-SEC-003 |
| AP-04 | Candidate output is visibly separate from reviewed or approved output | Master Plan §15.2 |
| AP-05 | External dependencies (AI model, identity provider, storage) sit behind adapter boundaries | Vendor lock-in risk R-008; OQ-010, OQ-012 |
| AP-06 | Explicit unknown, partial, and failure states; no silent success | NFR-REL-001; FR-SRC-004 |
| AP-07 | Deny by default; least privilege; project-scoped authorization on every action | Master Plan §14.1; FR-SEC-001, FR-SEC-002 |
| AP-08 | Report limitations with every metric; `Not Applicable` for zero or undefined denominators | Scope §§9.3–9.6; FR-RPT-008 |

---

## 4. Context View

```text
                 +---------------------------------------------+
                 |   MVP System: AI-Driven Quality Platform    |
                 |                                             |
  QA Engineer -->|  Documents -> Evidence -> Knowledge ->      |--> Review history,
  QA Lead   ----->|  Risks -> Test Design -> Traceability       |    reports, exports
  Admin     ----->|  (document-led, human-reviewed)             |
  Auditor   ----->|                                             |
                 +----------------------+----------------------+
                                        |
                      optional external:  v
                     AI model provider (adapter boundary;
                     OQ-010, OQ-012 — not selected)
```

| Actor / System | Interaction | Notes |
|---|---|---|
| QA Engineer (contributor) | Creates projects, uploads sources, starts human-initiated generation, reviews artifacts | Primary user hypothesis; requires customer validation (OQ-014) |
| QA Lead (authorized reviewer) | Approves and rejects knowledge, risks, tests, relationships; accepts traceability links | Primary reviewer hypothesis; permissions open (OQ-011) |
| Admin | Manages users, project access, and configuration | Exact MVP permissions open (OQ-011) |
| Auditor | Reads audit trail, reports, and review history | Read-only view of recorded history |
| AI system operator | Runs and monitors generation runs; handles failures | Operational role; details in Phase 4 |
| External AI model provider (optional) | Receives bounded prompt context and returns model output | Adapter boundary; provider, data handling, and residency open (OQ-010, OQ-012) |
| Target application (discovery / execution) | NOT connected in mandatory MVP | Out of scope; requires separate authorization |

---

## 5. Container View

Containers are logical units. Their technology is not selected. One or more containers may be deployed together (ADR-002, proposed).

```text
+------------------+        +------------------------------------+
|  Web Client      |        |  Application / API Service         |
|  (browser UI)    |<------>|  - Authorisation boundary          |
+------------------+        |  - Domain modules (§6)             |
                            |  - Report and export builder       |
                            +----+-----------+--------------+----+
                                 |           |              |
                  +--------------+     +-----v------+  +----v-------------+
                  |                    | Task       |  | Audit Log        |
                  v                    | Orchestrator| | (append-only)   |
          +---------------+            +-----+------+  +------------------+
          | Identity and  |                  |
          | Session Port  |                  v
          +---------------+        +--------------------+
                                   | AI Model Adapter   |
                                   | (provider behind   |
                                   |  port; optional)   |
                                   +--------------------+

  +---------------------+   +---------------------+   +----------------------+
  | Document Processing |   | Metadata Store      |   | Content / Evidence   |
  | (DOCX, PDF formats) |   | (entities, links,   |   | Store (source bytes, |
  | behind format port  |   |  revisions, audit)  |   |  extracted content)  |
  +---------------------+   +---------------------+   +----------------------+
```

| Container | Responsibility | Key requirements |
|---|---|---|
| Web Client | Review workflows, traceability views, reports, status display | FR-PRO-003, FR-REV-001, FR-EVD-004; web-first (ARC-C-01) |
| Application / API Service | Authentication boundary, authorization checks, domain rules, invariants, orchestration entry point | FR-SEC-001, FR-SEC-002, FR-TRC-005; AP-07 |
| Identity and Session Port | Authenticated identity, session lifecycle, role mapping | D-004; FR-SEC-007; identity provider open (OQ-011) |
| Task Orchestrator | Runs human-initiated processing and generation jobs; records run state | D-019; FR-REV-008; FR-AIG-003 |
| Document Processing | Extracts text and structure from DOCX and text-based PDF; reports partial, unsupported, encrypted, missing-text-layer, and failed states | FR-SRC-001, FR-SRC-003, FR-SRC-004, FR-SRC-009; ARC-C-12 |
| AI Model Adapter | Sends bounded context to a model provider; returns structured output; records model/workflow version where available | D-025; FR-AIG-001, FR-AIG-003; OQ-012 |
| Metadata Store | Stores entities, revisions, typed relationships, review decisions, and audit events | NFR-MNT-001; FR-SEC-003 |
| Content / Evidence Store | Stores source bytes, extracted content, and evidence snapshots by content reference | FR-EVD-003; MVP-EVD-006 |
| Audit Log | Append-only record of material content, approval, identity, and access-control events | FR-SEC-003 |

**Not in the container scope of the MVP:** discovery scanner, test execution engine, database connector, CI/CD integration, credential broker. These require a separate approved scope and authorization (ARC-C-02, ARC-C-03).

---

## 6. Component View

Components are domain modules inside the Application / API Service. Each module owns its data (AP-01).

| Module | Main responsibilities | Domain model | Requirements |
|---|---|---|---|
| Identity and Access | Authenticated identity, sessions, role checks, project membership | — | FR-SEC-001, FR-SEC-002, FR-SEC-007; FR-PRO-004 |
| Project and Baseline | Project record, target application identity, Project/Application Baseline, reversible archive state | DOM-002 §4.1–4.2 | FR-PRO-001, FR-PRO-002, FR-PRO-005; NFR-MNT-001 |
| Source Ingestion | Source and Source Revision records, format dispatch, processing states, integrity metadata | DOM-002 §4.3–4.4 | FR-SRC-001–FR-SRC-009 |
| Evidence | Evidence Item records, locators, source-link checks, handling restrictions | DOM-002 §4.5 | FR-EVD-001–FR-EVD-007; REL-01 |
| Knowledge | Knowledge artifact identity, revisions, origin, claim basis, validation state, conflicts, Knowledge Gaps | DOM-002 §4.6–4.7 | FR-KNO-001–FR-KNO-011; REL-02 |
| Review and Provenance | Review queue, decisions, reviewer identity, review-independence classification, provenance records | DOM-002 §5; DOM-003 §5.2 | FR-REV-001–FR-REV-008 |
| Risk | Risk identity, revisions, disposition status, treatment path, rationale | DOM-004 | FR-RSK-001–FR-RSK-007; REL-03 |
| Test Design | Test Scenario, Test Case, origin classification, review states | DOM-005 | FR-TST-001–FR-TST-010; REL-04, REL-05 |
| Traceability | Typed relationships, lifecycle status, independence classification, acceptance | DOM-003 | FR-TRC-001, FR-TRC-004, FR-TRC-005; REL-06 |
| Metrics | Eligibility rules, Test Design Traceability Rate, Requirement Inventory Review Completeness | DOM-003 §9; DOM-004 §9; DOM-005 §9 | FR-TRC-002, FR-TRC-003, FR-TRC-006 |
| Reporting and Export | Project knowledge report, risk report, test design report, traceability report, limitations, export | — | FR-RPT-001–FR-RPT-008 |
| Audit | Append-only audit events for content, approval, identity, and access-control events | — | FR-SEC-003; NFR-OBS-001 |

### 6.1 Component interaction rules

| ID | Rule |
|---|---|
| CR-01 | Only Review and Provenance writes review decisions. Other modules read review state; they do not set it. |
| CR-02 | Only Traceability writes relationship lifecycle status and independence classification. Acceptance requires an authorized reviewer who is not the proposer (D-012). |
| CR-03 | Metrics and Reporting are read-only projections. They compute from stored states and never change states. |
| CR-04 | AI output enters the system only as a candidate through the schema-validation step, with a recorded generation run and human initiator (FR-AIG-001, FR-AIG-003). |
| CR-05 | Document Processing reports states; downstream modules must accept partial, unsupported, encrypted, or failed states and must not treat missing extraction as absent content (FR-SRC-009). |
| CR-06 | Risk-to-test and requirement-to-test links do not modify risk disposition, test approval, or metric eligibility (D-003, D-007). |
| CR-07 | The Audit module receives events from all modules; no module may edit or delete audit events. |
| CR-08 | No module calls a model provider directly; model calls go through the AI Model Adapter (AP-05). |

---

## 7. Data Architecture

### 7.1 Data ownership

| Data class | Owner module | Write rule |
|---|---|---|
| Project, Baseline | Project and Baseline | Revisioned updates |
| Source, Source Revision, extracted content reference | Source Ingestion | Source Revision is immutable after registration; a new upload creates a new revision (FR-SRC-007) |
| Evidence Item, source-link check record | Evidence | Evidence records are append-only; check records reference method, checker, and time (FR-EVD-007) |
| Knowledge artifact, Artifact Revision, Knowledge Gap | Knowledge | Current pointer moves; prior revisions are retained (FR-KNO-011) |
| Review decision, provenance record | Review and Provenance | Append-only decisions with reviewer identity and time (FR-REV-003, FR-REV-005) |
| Risk, Risk Revision | Risk | Prior revisions retained |
| Test Scenario, Test Case, revisions | Test Design | Prior revisions retained |
| Relationship | Traceability | Status changes are recorded as history; no silent overwrite (FR-TRC-005) |
| Audit event | Audit | Append-only; no update or delete (FR-SEC-003) |

### 7.2 Version contexts

Three version contexts stay separate and are never merged into one generic version field (ARC-C-07):

1. **Project/Application Baseline** — scopes the knowledge of the target application.
2. **Source Revision** — one upload of one source; immutable.
3. **Artifact Revision** — one change to a knowledge, risk, test, or relationship artifact.

### 7.3 Integrity and retention rules

| ID | Rule |
|---|---|
| DA-01 | Source moments and Integrity metadata: a cryptographic hash or equivalent stable reference is recorded where feasible (MVP-EVD-006 is SHOULD). |
| DA-02 | Content/Evidence Store keeps content by stable reference; Metadata Store holds the pointer. Both stores stay consistent through the Task Orchestrator; a failed write must not leave a dangling reference. |
| DA-03 | Derived output from candidate risks or unresolved knowledge stays marked provisional (D-007, FR-TST-010, DOM-005). |
| DA-04 | Reports record metric name, formula, scope, denominator, baseline/version, reporting period, inclusion/exclusion rules, and data timestamp (Master Plan §11.5). |
| DA-05 | Reversible project archive is a state flag; it does not delete data or promise retention or deletion (D-006, FR-PRO-005). |
| DA-06 | Permanent deletion, retention periods, residency, backup, and recovery remain outside the MVP until OQ-010 is decided. |

### 7.4 Store separation (proposed)

Evidence content storage and structured metadata storage are separated behind storage ports (ADR-008, proposed). The number and type of physical stores are not selected.

---

## 8. Security Architecture

### 8.1 Security scope

Security controls cover identity, session, project boundary, reviewer authorization, secret handling, audit, and access to external model providers (NFR-SEC-001; FR-SEC-001–FR-SEC-007).

### 8.2 Controls

| ID | Control | Related requirement | Status |
|---|---|---|---|
| SEC-01 | Authenticated identity for all project access, review decisions, and audit attribution | FR-SEC-007 | Required; identity provider open (OQ-011) |
| SEC-02 | Controlled session lifecycle: issue, expiry, revocation, re-authentication for sensitive actions | FR-SEC-007 | Required; exact lifetimes open (OQ-011) |
| SEC-03 | Role-based authorization with at least contributor and authorized reviewer; approval actions limited to authorized reviewers | FR-PRO-004, FR-SEC-002 | Required; permission matrix open (OQ-011) |
| SEC-04 | Project-scoped access boundary; every read and write is checked against project membership | FR-SEC-001 | Required |
| SEC-05 | Deny by default; least privilege; no implicit cross-project access | Master Plan §14.1 | Required |
| SEC-06 | Review-independence check at approval time: the authenticated reviewer must be distinct from the generation initiator and the proposer; otherwise the decision is recorded as self-review or undetermined | D-005; FR-REV-006 | Required |
| SEC-07 | Audit trail of material content, approval, identity, and access-control events | FR-SEC-003 | Required; append-only |
| SEC-08 | Secret handling: secrets are kept in a secret store or environment configuration; credentials never appear in reports, prompts, or evidence previews | FR-SEC-004 | Required; secret store open |
| SEC-09 | No credentials are required for the document-led MVP; if credentials are introduced, a separate secret-handling policy is required | Scope §13.1 | Constraint |
| SEC-10 | No live discovery, database connection, or state-changing action; no discovery tooling exists in the MVP container scope | FR-SEC-005 | Constraint |
| SEC-11 | External model call boundary: only bounded prompt context leaves the system; provider data handling, residency, and training-use terms must be approved before any external call is enabled | Master Plan §14.1, §14.3; OQ-010; OQ-012 | Open — blocks external-provider use |
| SEC-12 | Encryption in transit and at rest | Master Plan §14.3 | Required; mechanism and scope pending OQ-010 |
| SEC-13 | Error and log hygiene: logs do not contain full source content or secrets; failures remain visible without exposing sensitive content | NFR-PRV-001; NFR-OBS-001 | Required; detail in operational design (Phase 5) |

### 8.3 Threat considerations (high level)

| Threat | Relevant project risk | Mitigation direction |
|---|---|---|
| Unsupported or incorrect AI claims presented as fact | R-002 | Candidate states, evidence links, validation states, review gates (AP-04) |
| Cross-project data leakage | R-014 | Project-scoped checks on every access (SEC-04, SEC-05) |
| Uncontrolled permissions or self-approval counted as independent | R-015 | Authorization matrix (SEC-03) and independence check (SEC-06) |
| Sensitive data exposure in prompts, logs, or reports | R-006 | Minimisation, redaction, secret handling (SEC-08, SEC-13) |
| External model dependency and data handling | R-016 | Adapter boundary, provider approval gate (SEC-11) |
| Misleading traceability or coverage claims | R-009 | Read-only metrics, explicit limitation text, eligibility rules (AP-08) |
| Uncontrolled knowledge version changes | R-017 | Separate version contexts, append-only history (AP-03, §7.2) |

A formal threat model and security review are required under Phase 5 and before implementation authorization.

---

## 9. Deployment and Technology Status

| Area | Status | ADR / open item |
|---|---|---|
| Backend language/framework | Not decided | ADR-002; Gate-3 / Phase 5 |
| Frontend framework | Not decided | ADR-001 direction only |
| Primary database | Not decided | ADR-008 |
| Search/vector technology | Not decided | ADR-008 |
| AI model/provider strategy | Not decided | ADR-004; OQ-012 |
| Agent framework | Not decided; multi-agent not required | ADR-004; D-025 |
| Document processing | DOCX and text-based PDF; C-002 validation before implementation | ADR-005 |
| Test execution engine | Not in MVP scope | ARC-C-02 |
| Deployment model | Not decided | ADR-010; OQ-010 |
| Identity provider | Not decided | ADR-007; OQ-011 |
| Observability stack | Not decided | Phase 5 operational design |

---

## 10. Constraint Verification Map

| Requirement | Architecture response |
|---|---|
| FR-AIG-005 | No multi-agent requirement; the simplest architecture that meets requirements is chosen; model interactions sit behind one adapter | §5, §6, ADR-004 |
| NFR-MNT-001 | Three version contexts; append-only revisions; stable IDs | §7.2, DA-01, AP-03 |
| NFR-REL-001 | Explicit partial, unsupported, encrypted, missing-text-layer, and failure states; no silent success | §5, §7, CR-05 |
| NFR-OBS-001 | Run state, processing states, audit events; diagnostics | §5, §8.2 SEC-13 |
| NFR-SEC-001 | Security controls defined at architecture level; details in Phase 5 | §8 |
| FR-SEC-003 | Append-only audit log | §5, CR-07, SEC-07 |
| FR-SEC-005 | No discovery in MVP container scope | §5, SEC-10 |

---

## 11. Open Architecture Issues

| ID | Issue | Related | Owner |
|---|---|---|---|
| ARC-OPEN-01 | Deployment model, tenant isolation, residency, retention, encryption scope, backup and recovery are undecided | OQ-010; ADR-010 | Mohammad (acting) |
| ARC-OPEN-02 | Identity provider, session lifetimes, and the permission matrix for contributor, reviewer, admin, and auditor are undecided | OQ-011; ADR-007 | Mohammad (acting) |
| ARC-OPEN-03 | AI model provider, model/workflow versioning detail, and external-call data handling are undecided; Gate-4 covers AI/workflow architecture | OQ-012; ADR-004 | Mohammad (acting) |
| ARC-OPEN-04 | Store topology and search capability are undecided | ADR-008 | Mohammad (acting) |
| ARC-OPEN-05 | Performance, scalability, accessibility, and availability targets are unset | NFR-PERF-001, NFR-SCA-001, NFR-ACC-001; OQ-007, OQ-008 | Mohammad (acting) |
| ARC-OPEN-06 | Whether one deployable unit or more is used is a proposed decision; needs Gate-3 and security review | ADR-002 | Mohammad (acting) |
| ARC-OPEN-07 | The read model/report generation strategy for traceability metrics is not yet designed in detail | Phase 5 detailed design | Mohammad (acting) |

---

## 12. Status

```text
Document: System Architecture (ARC-001, Draft R1)
Gate-2: APPROVED WITH CONDITIONS (2027-01-01) — SELF-REVIEW BY ACTING AUTHORITY
Gate-3: NOT PASSED — UNDER REVIEW
Independent Human Review: NOT COMPLETED (C-001 OPEN)
Technology Selection: NOT DECIDED
Implementation Authorization: NOT AUTHORIZED (Gate-5 required)
```

---

**End of Document — ARC-001 / Draft R1**
