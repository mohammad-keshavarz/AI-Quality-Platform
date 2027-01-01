# AI-Driven Software Quality Engineering Platform

# 13 — Architecture Decision Records (ADR Register)

**Document ID:** ADR-001  
**Version:** Draft R1  
**Document Type:** Architecture Decision Record Register  
**Project Phase:** Phase 3 — System Architecture  
**Status:** DRAFT R1 — UNDER REVIEW  
**Approval Status:** NOT APPROVED (Gate-3 pending)  
**Issue Date:** 2027-01-01  
**Parent Documents:** `00-Master-Plan.md` (Baseline R3); `06-MVP-Requirements-Specification.md` (Baseline R1); `12-System-Architecture.md` (ARC-001)  
**Related Documents:** `01-Decision-Log.md`; `03-Open-Questions.md`; `02-Risk-Register.md`

---

## Document Control

### Revision History

| Version | Date | Change Summary | Status |
|---|---|---|---|
| Draft R1 | 2027-01-01 | Initial ADR set: architectural directions and proposed decisions | Under review |

### Approval Record

| Role | Name | Decision | Date |
|---|---|---|---|
| Product Owner | Mohammad (acting) | Pending | — |
| Technical Authority | Mohammad (acting) | Pending | — |
| QA Authority | Mohammad (acting) | Pending | — |
| Security Authority | Mohammad (acting) | Pending | — |

No approval is implied by authorship. Gate-3 is NOT PASSED. No ADR below selects a technology product or vendor.

---

## 1. Purpose and Status Model

This register records architecture-shaping decisions and the proposed options that need a decision at Gate-3 or later.

| Status | Meaning |
|---|---|
| DIRECTION — BASELINE DERIVED | Already set by an approved baseline decision (D-0xx); the ADR records the architectural consequence. A change needs change control (C-005). |
| PROPOSED — NOT APPROVED | A recommended option with alternatives; requires the Gate-3 decision or later phase. |
| OPEN — DEFERRED | The decision is postponed; an open question or later gate owns it. |

No ADR in this register approves a technology choice. Technology choices require a separate ADR with option comparison, security review, operational analysis, and cost analysis (Master Plan §18.2; D-025).

---

## 2. ADR Index

| ADR ID | Title | Status | Gate | Related |
|---|---|---|---|---|
| ADR-001 | Web-first client with an application-service boundary | DIRECTION — BASELINE DERIVED | Gate-3 | D-021; ARC-C-01 |
| ADR-002 | One modular application service (modular monolith) as the starting shape | PROPOSED — NOT APPROVED | Gate-3 | ARC-OPEN-06 |
| ADR-003 | Human-initiated asynchronous task runs | DIRECTION — BASELINE DERIVED | Gate-3 | D-019; FR-REV-008 |
| ADR-004 | Model access through a single adapter port; provider not selected | PROPOSED — NOT APPROVED (provider deferred) | Gate-4 | OQ-012; FR-AIG-005 |
| ADR-005 | Format processing adapters for DOCX and text-based PDF with explicit partial states | DIRECTION — BASELINE DERIVED | Gate-3 | D-001, D-030; C-002 |
| ADR-006 | Append-only history for source revisions, artifact revisions, review decisions, and audit events | DIRECTION — BASELINE DERIVED | Gate-3 | D-002, D-005; NFR-MNT-001 |
| ADR-007 | Identity and session behind an identity port; provider not selected | OPEN — DEFERRED | Gate-3 / Phase 5 | D-004; OQ-011 |
| ADR-008 | Separate metadata and evidence-content storage behind storage ports | PROPOSED — NOT APPROVED | Gate-3 | ARC-OPEN-04 |
| ADR-009 | No discovery, execution, or database-access capability in the MVP | DIRECTION — BASELINE DERIVED | Gate-3 | D-024; FR-SEC-005 |
| ADR-010 | Deployment model selection | OPEN — DEFERRED | Before Gate-3 approval / Phase 5 | OQ-010 |

---

## 3. ADR Records

### ADR-001 — Web-First Client with an Application-Service Boundary

- **Status:** DIRECTION — BASELINE DERIVED (D-021). No technology selected.
- **Context:** The primary product experience is web-first (D-021). Users need review workflows, traceability views, and reports.
- **Decision:** Provide a browser-based client that talks to an application service boundary. The client holds no domain rules; authorization and invariants live in the service.
- **Consequences:** A native desktop application is not the initial direction. The frontend framework stays open. A local execution runner is not implied.
- **Revisit trigger:** Validated customer, security, or operational requirements require another delivery form.

### ADR-002 — One Modular Application Service (Modular Monolith) as the Starting Shape

- **Status:** PROPOSED — NOT APPROVED (Gate-3 decision).
- **Context:** Domain modules have clear ownership (ARC-001 §6). The MVP audience, scale, and deployment model are not yet known (OQ-010, OQ-014). Risk R-010 (excessive architectural complexity) is open.
- **Options:**
  - A. One deployable application service with strict internal module boundaries and separate module-owned data.
  - B. A small set of services split by domain group.
  - C. Fully distributed services or serverless functions per module.
- **Evaluation criteria:** fit with NFR-SCA-001 (no enterprise-scale commitment), operational cost, security review, testability, team size, migration path to B, vendor neutrality.
- **Recommendation (proposed):** Option A. It matches the simplest architecture that meets the requirements (Master Plan §15.1, D-025) and keeps a future split possible if module boundaries stay clean.
- **Consequences:** Requires enforced module boundaries and no cross-module writes (AP-01, CR-01). Does not decide language, framework, or runtime.
- **Revisit trigger:** Measured workload, deployment constraint from OQ-010, or a security boundary that forces separation.

### ADR-003 — Human-Initiated Asynchronous Task Runs

- **Status:** DIRECTION — BASELINE DERIVED (D-019; FR-REV-008).
- **Context:** Material AI/system generation must be started by an authenticated human. Document processing and generation can take time.
- **Decision:** Processing and generation run as task runs with a recorded initiator, run reference, state, and outcome. No scheduler, event trigger, or external trigger is enabled in the MVP. Run state is visible to the user.
- **Consequences:** The Task Orchestrator records run provenance (FR-AIG-003). Failures and partial results remain explicit (NFR-REL-001). Background code must not start generation without a recorded human initiation.
- **Revisit trigger:** A later release decision for scheduled or event-driven generation with approved provenance controls.

### ADR-004 — Model Access Through a Single Adapter Port; Provider Not Selected

- **Status:** PROPOSED — NOT APPROVED; provider selection deferred to Gate-4 / OQ-012.
- **Context:** No model or provider is selected (D-025; Master Plan §18.2). Multi-agent architecture is not required (FR-AIG-005). Risk R-008 (vendor lock-in) and R-016 (external model dependency) are open.
- **Decision (proposed):** All model calls pass through one adapter with a stable internal contract: bounded input, schema-validated structured output, recorded model/workflow version where available, and policy checks before the call. A single model-assisted workflow is the default candidate; multi-agent orchestration needs a separate justification.
- **Options for provider (deferred):** external hosted provider, customer-private deployment, local/self-hosted model, or a mix. Evaluation needs OQ-010 data-handling terms and OQ-012.
- **Consequences:** Data-handling and residency terms from OQ-010 must be approved before any external provider call is enabled (SEC-11). Schema validity does not mean factual correctness (Master Plan §15.2).
- **Revisit trigger:** OQ-012 decision; Gate-4 AI/workflow architecture.

### ADR-005 — Format Processing Adapters with Explicit Partial States

- **Status:** DIRECTION — BASELINE DERIVED (D-001, D-030, D-015). Real-world validation is condition C-002.
- **Context:** DOCX and text-based PDF are the mandatory source formats. The spike gave DOCX `PASS` and PDF `PASS_WITH_APPROVED_LIMITATIONS` on synthetic fixtures.
- **Decision:** Format processing sits behind one format port with a DOCX adapter and a text-based PDF adapter. Each returns structured content, locators, and an explicit state: success, partial, unsupported, encrypted/protected, missing text layer, or failure. PDF table extraction uses layout-aware reconstruction, with its limitation disclosed.
- **Consequences:** Downstream modules must handle all states and must not treat unextracted content as absent (FR-SRC-004, FR-SRC-009). Implementation of either format needs C-002 closed on real-world fixtures.
- **Revisit trigger:** C-002 results; a format change request (OQ-001 is decided, so a change needs C-005).

### ADR-006 — Append-Only History for Revisions, Reviews, and Audit

- **Status:** DIRECTION — BASELINE DERIVED (D-002, D-005, D-018; NFR-MNT-001).
- **Context:** Version contexts must stay separate. Review independence and decision history must be attributable and preserved.
- **Decision:** Source Revisions, Artifact Revisions, review decisions, relationship status transitions, and audit events are append-only records. A current-state pointer shows the active record; history is never overwritten.
- **Consequences:** Corrections create new revisions with a reason. Misclassification of review independence stays visible and correctable only by a new record.
- **Revisit trigger:** A data-governance decision under OQ-010 changes retention or deletion rules.

### ADR-007 — Identity and Session Behind an Identity Port; Provider Not Selected

- **Status:** OPEN — DEFERRED (OQ-011; Phase 5 Security Design).
- **Context:** Authenticated identity and session lifecycle are mandatory (D-004; FR-SEC-007). The identity provider and the role matrix are undecided.
- **Options:** local identity store, an external identity provider, or enterprise federation. Evaluation criteria: security review, operational cost, pilot customer requirements, vendor neutrality.
- **Consequences:** The architecture uses an identity port so the provider can be chosen later without changing domain rules. Approval actions require the reviewer identity and independence check (SEC-06).
- **Revisit trigger:** OQ-011 decision; pilot customer constraints.

### ADR-008 — Separate Metadata and Evidence-Content Storage Behind Storage Ports

- **Status:** PROPOSED — NOT APPROVED (Gate-3 decision).
- **Context:** Structured entities and links (metadata) and source bytes / extracted content (content) have different access, integrity, and size properties. Technology is not selected (OQ-010; ARC-OPEN-04).
- **Decision (proposed):** Define a metadata storage port and a content storage port. Each domain module owns its metadata. Evidence content is referenced by stable content reference and integrity value.
- **Options:** a single database with both roles; a relational store plus an object store; other combinations. Evaluation criteria: integrity, access control, backup and recovery, operational cost, search need, portability.
- **Consequences:** Search/vector technology stays open. A failed content write must not leave a dangling metadata pointer (DA-02).
- **Revisit trigger:** OQ-010 deployment decision; measured data volume.

### ADR-009 — No Discovery, Execution, or Database-Access Capability in the MVP

- **Status:** DIRECTION — BASELINE DERIVED (D-024; FR-SEC-005; Scope §3, §11).
- **Context:** The MVP validates document-led knowledge construction, risk identification, test design, and traceability.
- **Decision:** The MVP architecture has no discovery scanner, no test execution engine, no database connector, and no credential broker. No such capability is reachable from the application.
- **Consequences:** Reports must not imply execution, verification, or risk mitigation. Any future discovery or execution capability needs a separately approved scope, a Discovery Authorization Record where relevant, and security design.
- **Revisit trigger:** An approved later-release scope.

### ADR-010 — Deployment Model Selection

- **Status:** OPEN — DEFERRED (OQ-010).
- **Context:** SaaS, single-tenant cloud, on-premises, or hybrid deployment is undecided. It affects tenant isolation, residency, encryption, retention, model-provider data handling, backup, and cost.
- **Decision:** None. Recorded as open.
- **Consequences:** Gate-3 approval should not be treated as complete while deployment and data-governance constraints remain open; see `AI-Quality-Platform-Phase3-Architecture-Review-R1/Gate3-Readiness-Record.md`.
- **Revisit trigger:** OQ-010 answer from customer discovery and security/privacy assessment.

---

## 4. Technology Candidate Evaluation (Not a Decision)

No technology is selected. When a candidate is evaluated, the ADR must show at least: requirements served, options compared, evaluation criteria, security review, operational analysis, cost, risks, rejected options, and the revisit trigger (Master Plan §§18.2, 20.1, D-025).

---

## 5. Status

```text
Document: Architecture Decision Records (ADR-001, Draft R1)
Baseline-Derived Directions: ADR-001, ADR-003, ADR-005, ADR-006, ADR-009
Proposed Decisions: ADR-002, ADR-004, ADR-008
Open / Deferred: ADR-007, ADR-010
Gate-3: NOT PASSED — UNDER REVIEW
Technology Selection: NOT DECIDED
Implementation Authorization: NOT AUTHORIZED (Gate-5 required)
```

---

**End of Document — ADR-001 / Draft R1**
