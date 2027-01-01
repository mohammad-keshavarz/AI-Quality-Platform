# AI-Driven Software Quality Engineering Platform

# 06 — MVP Requirements Specification

**Document ID:** REQ-001  
**Version:** Draft R1  
**Document Type:** Requirements Specification  
**Project Phase:** Phase 1 — Requirements and MVP Definition  
**Status:** APPROVED WITH CONDITIONS — BASELINE R1  
**Approval Status:** APPROVED WITH CONDITIONS (Gate-1, 2027-01-01; self-review — C-001 open)  
**Issue Date:** 2027-01-01  
**Parent Documents:** `00-Master-Plan.md` (Baseline R3); `01-Product-Charter.md` (Baseline R3); `02-Product-Scope.md` (Baseline R5); `AI-Quality-Platform-Gate0-Governance-Package/G0-04-Gate-0-Decision-Record.md`  
**Related Documents:** `01-Decision-Log.md`; `03-Open-Questions.md`; `02-Risk-Register.md`; `07-MVP-Prioritized-Backlog.md`

---

## Document Control

### Revision History

| Version | Date | Change Summary | Status |
|---|---|---|---|
| Draft R1 | 2027-01-01 | Initial Phase 1 requirements derived from the approved baseline (Master Plan R3, Charter R3, Scope R5) and MVP feature contracts MVP-001 through MVP-SEC-007 | Under review |

### Approval Record

| Role | Name | Decision | Date |
|---|---|---|---|
| Product Owner | Mohammad (acting) | APPROVED WITH CONDITIONS | 2027-01-01 |
| Technical Authority | Mohammad (acting) | APPROVED WITH CONDITIONS | 2027-01-01 |
| QA Authority | Mohammad (acting) | APPROVED WITH CONDITIONS | 2027-01-01 |
| Security Authority | Mohammad (acting) | APPROVED WITH CONDITIONS | 2027-01-01 |

No approval is implied by authorship. Approved by the acting authority; this is self-review, not independent human review. Condition C-001 remains open and blocks implementation authorization until an independent human review is recorded.

---

## 1. Purpose and Authority

### 1.1 Purpose

This document defines the functional and non-functional requirements for the mandatory MVP. It converts the approved Product Scope feature contracts (`MVP-*`), the mandatory journey (`J-01`–`J-12`), and the acceptance criteria (`AC-001`–`AC-032`) into atomic, testable requirements.

### 1.2 Authority and Constraints

- This document is derived from the approved baseline and does not change approved scope.
- The Product Scope remains the authority for feature scope, exclusions, data semantics, and acceptance criteria. This document references them and does not replace them.
- Requirements must not add features, change priorities, or invent numeric targets.
- Gate-0 conditions C-001 through C-005 remain open and apply to this document and the Phase 1 backlog.
- Implementation remains NOT AUTHORIZED until Gate-5.

### 1.3 Canonical References

| Topic | Authority |
|---|---|
| Feature scope and priorities | `02-Product-Scope.md` §§6, 11 |
| MVP acceptance criteria | `02-Product-Scope.md` §13 (AC-001–AC-032) |
| Classification values | Master Plan R3 §9 (canonical); Product Scope §9.1.1 |
| Relationship and metric rules | Product Scope §§9.2–9.6 |
| Journey | Product Scope §5 (J-01–J-12) |

---

## 2. Requirement Conventions

- **FR:** Functional requirement (system behaviour).
- **NFR:** Non-functional and cross-cutting requirement.
- **Priority:** `MUST` = required for MVP acceptance; `SHOULD` = desirable and deferrable by explicit scope decision; `COULD`/`OUT` are recorded but not mandatory.
- Each requirement is atomic, testable, and traceable to a `MVP-*` feature and, where applicable, an acceptance criterion.
- Requirement IDs are stable. A change to an approved requirement requires formal change control (condition C-005).
- No requirement may claim execution, verification, risk mitigation, or full coverage beyond what the baseline permits.

---

## 3. Epics

| Epic ID | Epic | Features | Journey Steps |
|---|---|---|---|
| EP-01 | Project Foundation | MVP-PRO-001–006 | J-01, J-02 |
| EP-02 | Source Ingestion and Processing | MVP-SRC-001–008 | J-03, J-04 |
| EP-03 | Evidence Management | MVP-EVD-001–007 | J-05 |
| EP-04 | Knowledge Construction | MVP-KNO-001–011 | J-06 |
| EP-05 | Human Review and Provenance | MVP-REV-001–008 | J-07, J-10 |
| EP-06 | Risk Intelligence | MVP-RSK-001–007 | J-08 |
| EP-07 | Test Engineering | MVP-TST-001–010 | J-09 |
| EP-08 | Traceability and Metrics | MVP-TRC-001–008 | J-11 |
| EP-09 | Reporting and Export | MVP-RPT-001–007 | J-12 |
| EP-10 | AI Quality and Governance | MVP-AIG-001–005 | Cross-cutting |
| EP-11 | Security and Project Governance | MVP-SEC-001–007 | Cross-cutting |
| EP-12 | Cross-Cutting Quality (NFR) | Product Scope §12 | Cross-cutting |

---

## 4. Functional Requirements

### 4.1 EP-01 — Project Foundation

| Req ID | Requirement | Priority | Source | Acceptance / Notes |
|---|---|---|---|---|
| FR-PRO-001 | The system shall allow an authenticated user to create a project with a stable project ID. | MUST | MVP-PRO-001 | AC-001 |
| FR-PRO-002 | The system shall record target application identity and a Project/Application Baseline identifier, and shall record unknown baseline values explicitly without inference. | MUST | MVP-PRO-002 | AC-001 |
| FR-PRO-003 | The system shall display basic project and processing status. | MUST | MVP-PRO-003 | — |
| FR-PRO-004 | The system shall distinguish contributor and authorized reviewer roles at minimum. | MUST | MVP-PRO-004 | AC-007 |
| FR-PRO-005 | The system shall support a reversible archived project state that does not imply data deletion or change retention obligations. | SHOULD | MVP-PRO-005 | AC-020 |

### 4.2 EP-02 — Source Ingestion and Processing

| Req ID | Requirement | Priority | Source | Acceptance / Notes |
|---|---|---|---|---|
| FR-SRC-001 | The system shall accept DOCX and text-based PDF files as mandatory source formats. | MUST | MVP-SRC-001 | AC-002; implementation limited by C-002 real-world validation |
| FR-SRC-002 | The system shall register each source with source ID, filename/title, media type, project, source revision, application-baseline context where known, upload time, and processing state. | MUST | MVP-SRC-002 | AC-001 |
| FR-SRC-003 | The system shall extract supported text and basic document structure and preserve source locators (page, heading, paragraph, or table context where feasible). | MUST | MVP-SRC-003 | AC-004; PDF table limitations recorded in spike |
| FR-SRC-004 | The system shall report success, partial extraction, unsupported format, encrypted/protected input, missing PDF text layer, and processing failure distinctly. | MUST | MVP-SRC-004 | AC-003; no false success |
| FR-SRC-005 | The system shall accept an agreed OpenAPI format as an optional source only when supplied. | SHOULD | MVP-SRC-005 | Exact versions open (OQ-002) |
| FR-SRC-007 | The system shall preserve each uploaded source revision distinctly and shall not silently overwrite evidence context tied to an earlier revision. | MUST | MVP-SRC-007 | — |
| FR-SRC-008 | The system shall accept UTF-8 `.txt` and `.md` sources only if included after feasibility testing. | SHOULD | MVP-SRC-008 | Deferrable |
| FR-SRC-009 | The system shall return an explicit unsupported or needs-conversion state for image-only/scanned PDFs, encrypted inputs, and unlisted formats, and shall not treat unextracted content as absent. | MUST | Product Scope §6.2 | AC-003; OCR not required for MVP |

### 4.3 EP-03 — Evidence Management

| Req ID | Requirement | Priority | Source | Acceptance / Notes |
|---|---|---|---|---|
| FR-EVD-001 | The system shall create identifiable evidence items from extracted source passages or structured locations. | MUST | MVP-EVD-001 | AC-004 |
| FR-EVD-002 | The system shall preserve a source locator (page, section, paragraph, or equivalent structured location) where available. | MUST | MVP-EVD-002 | AC-004 |
| FR-EVD-003 | The system shall link every source-derived evidence item to its originating source revision. | MUST | MVP-EVD-003 | REL-01 |
| FR-EVD-004 | The system shall allow a user to preview the relevant excerpt or location in context. | MUST | MVP-EVD-004 | AC-004 |
| FR-EVD-005 | The system shall record evidence provenance as document, user-supplied, observed, or execution-derived where applicable. | MUST | MVP-EVD-005 | — |
| FR-EVD-006 | The system shall record integrity/version metadata that helps detect source changes. | SHOULD | MVP-EVD-006 | Mechanism open |
| FR-EVD-007 | The system shall record Evidence Source-Link Check Status (`NOT_CHECKED`, `MATCHED`, `MISMATCHED`, `INDETERMINATE`) with source revision, locator, method, time, and checker; mismatches must be surfaced; `MATCHED` must not imply source truth or application-behavior verification. | MUST | MVP-EVD-007 | AC-032 |

### 4.4 EP-04 — Knowledge Construction

| Req ID | Requirement | Priority | Source | Acceptance / Notes |
|---|---|---|---|---|
| FR-KNO-001 | The system shall generate structured requirement drafts from supported source content. | MUST | MVP-KNO-001 | AC-005 |
| FR-KNO-002 | The system shall generate business rule drafts and distinguish them from requirements where the information supports the distinction. | MUST | MVP-KNO-002 | AC-005 |
| FR-KNO-003 | The system shall support optional candidate feature identification linked to supporting knowledge, without gating MVP acceptance. | SHOULD | MVP-KNO-003 | AC-019 |
| FR-KNO-004 | The system shall assign stable IDs to requirements, rules, and other supported knowledge artifacts. | MUST | MVP-KNO-004 | — |
| FR-KNO-005 | The system shall link source-derived knowledge claims to one or more supporting evidence items where applicable. | MUST | MVP-KNO-005 | REL-02 |
| FR-KNO-006 | The system shall record Information Origin and Claim Basis separately using the canonical values, and shall not combine either with validation status. | MUST | MVP-KNO-006 | AC-006 |
| FR-KNO-007 | The system shall use the validation states `UNREVIEWED`, `REVIEWED`, `REJECTED`, `NEEDS_UPDATE`; it shall not use a generic `VERIFIED` status in the MVP. | MUST | MVP-KNO-007 | AC-006 |
| FR-KNO-008 | The system shall surface conflicting or ambiguous source interpretations for review rather than silently selecting one. | MUST | MVP-KNO-008 | — |
| FR-KNO-009 | The system shall permit authorized users to correct and annotate extracted artifacts. | MUST | MVP-KNO-009 | — |
| FR-KNO-010 | The system shall represent unknown or missing information as a separate Knowledge Gap record linked to the baseline and related artifacts, not as a verified claim. | MUST | MVP-KNO-010 | — |
| FR-KNO-011 | The system shall preserve a stable artifact identity with distinct revisions and a history of material changes, separate from application baseline and source revision. | MUST | MVP-KNO-011 | — |

### 4.5 EP-05 — Human Review and Provenance

| Req ID | Requirement | Priority | Source | Acceptance / Notes |
|---|---|---|---|---|
| FR-REV-001 | The system shall provide a review queue of artifacts awaiting review. | MUST | MVP-REV-001 | — |
| FR-REV-002 | The system shall support approve, reject, correct, and needs-clarification review actions as applicable. | MUST | MVP-REV-002 | AC-007 |
| FR-REV-003 | The system shall record the authenticated reviewer identity, action, and timestamp for each review decision. | MUST | MVP-REV-003 | AC-007 |
| FR-REV-004 | The system shall capture a reason or comment for material rejection or correction. | SHOULD | MVP-REV-004 | — |
| FR-REV-005 | The system shall preserve material changes and review state transitions. | MUST | MVP-REV-005 | — |
| FR-REV-006 | The system shall record review-independence classification (`UNREVIEWED`, `SELF_REVIEWED`, `INDEPENDENTLY_REVIEWED`, `INDEPENDENCE_UNDETERMINED`) and its basis, and shall never label self-review or undetermined provenance as independent review. | MUST | MVP-REV-006 | AC-007, AC-021, AC-024, AC-025 |
| FR-REV-007 | The system shall record creating actor, initiation mode, authenticated human initiator where applicable, generation/task run reference, and review-independence basis for every material knowledge, risk, test, and traceability artifact. | MUST | MVP-REV-007 | AC-007, AC-024 |
| FR-REV-008 | The system shall not enable scheduled, event-driven, or externally triggered generation in the MVP. | MUST | MVP-REV-008 | AC-025, AC-030 |

### 4.6 EP-06 — Risk Intelligence

| Req ID | Requirement | Priority | Source | Acceptance / Notes |
|---|---|---|---|---|
| FR-RSK-001 | The system shall propose candidate quality risks from reviewed requirements, rules, optional features, and available evidence. | MUST | MVP-RSK-001 | — |
| FR-RSK-002 | The system shall describe a risk as a potential event or condition and its possible quality consequence in reviewable language. | MUST | MVP-RSK-002 | — |
| FR-RSK-003 | The system shall link a candidate or accepted risk to relevant requirements, rules, features, or evidence. | MUST | MVP-RSK-003 | AC-008; REL-03 |
| FR-RSK-004 | The system shall capture rationale and agreed assessment attributes; it shall not apply an unapproved numerical scoring scale. | MUST | MVP-RSK-004 | Scoring model open (OQ-004) |
| FR-RSK-005 | The system shall use the risk review/disposition states `CANDIDATE`, `ACCEPTED`, `REJECTED`, `DEFERRED`, `NEEDS_CLARIFICATION`, `OUT_OF_SCOPE`. | MUST | MVP-RSK-005 | AC-023 |
| FR-RSK-006 | The system shall assign exactly one treatment path to each accepted risk from `TEST_BASED_ANALYSIS`, `DESIGN_OR_PROCESS_CONTROL`, `MONITORING_OR_OPERATIONAL_CONTROL`, `RISK_ACCEPTANCE`, with rationale; non-accepted risks shall have no treatment path. | MUST | MVP-RSK-006 | AC-008, AC-023 |
| FR-RSK-007 | The system shall not claim risk mitigation, reduction, or closure from a risk-to-test link or test case existence. | MUST | Product Scope §6.6, §9.6 | Negative-claim check |

### 4.7 EP-07 — Test Engineering

| Req ID | Requirement | Priority | Source | Acceptance / Notes |
|---|---|---|---|---|
| FR-TST-001 | The system shall generate test scenarios from reviewed knowledge and accepted risks; candidate risks may be used only for explicitly exploratory drafts. | MUST | MVP-TST-001 | AC-009 |
| FR-TST-002 | The system shall generate structured test cases with purpose, preconditions, steps, test data guidance, and expected results where applicable. | MUST | MVP-TST-002 | AC-009 |
| FR-TST-003 | The system shall suggest relevant positive and negative test conditions when supported by the requirement. | MUST | MVP-TST-003 | — |
| FR-TST-004 | The system shall suggest boundary value, equivalence partitioning, decision table, or state transition techniques when appropriate. | SHOULD | MVP-TST-004 | Deferrable |
| FR-TST-005 | The system shall link each applicable test artifact to one or more requirements or record why it is exploratory or unmapped. | MUST | MVP-TST-005 | REL-04 |
| FR-TST-006 | The system shall link tests to relevant risks where applicable without implying risk mitigation. | MUST | MVP-TST-006 | AC-013; REL-05 |
| FR-TST-007 | The system shall support draft, approved, rejected, and needs-revision test artifact states with review independence recorded. | MUST | MVP-TST-007 | AC-007 |
| FR-TST-008 | The system shall identify potentially redundant test artifacts for reviewer consideration. | SHOULD | MVP-TST-008 | Deferrable |
| FR-TST-009 | The system shall suggest non-sensitive test data characteristics without provisioning test data. | SHOULD | MVP-TST-009 | Deferrable |
| FR-TST-010 | The system shall preserve whether a test draft originated from an accepted risk, candidate risk, or exploratory prompt; candidate-risk-derived tests remain provisional until risk, test, and relationship are separately reviewed and accepted. | MUST | MVP-TST-010 | AC-013 |

### 4.8 EP-08 — Traceability and Metrics

| Req ID | Requirement | Priority | Source | Acceptance / Notes |
|---|---|---|---|---|
| FR-TRC-001 | The system shall store explicit typed traceability relationships with type, source artifact, target artifact, provenance, baseline context, and review status. | MUST | MVP-TRC-001 | REL-01–REL-06 |
| FR-TRC-002 | The system shall show requirement-to-test design traceability for eligible, in-scope, independently accepted requirements linked to independently approved test cases through accepted and independently reviewed relationships. | MUST | MVP-TRC-002 | AC-010, AC-012 |
| FR-TRC-003 | The system shall show risk-to-test traceability for independently accepted, in-scope risks with the `TEST_BASED_ANALYSIS` treatment path linked to independently approved test cases through accepted and independently reviewed relationships. | MUST | MVP-TRC-003 | AC-013 |
| FR-TRC-004 | The system shall identify requirements, risks, knowledge gaps, or tests without expected relationships. | MUST | MVP-TRC-004 | AC-011 |
| FR-TRC-005 | The system shall store relationship lifecycle status (`PROPOSED`, `ACCEPTED`, `REJECTED`, `SUPERSEDED`) separately from review-independence classification (including `INDEPENDENCE_UNDETERMINED`) and shall not infer acceptance from link existence. | MUST | MVP-TRC-005 | AC-010, AC-029 |
| FR-TRC-006 | The system shall calculate Test Design Traceability Rate and report Requirement Inventory Review Completeness with full inventory disposition, independence shares, formulas, denominators, and `Not Applicable` for zero/undefined denominators. | MUST | MVP-TRC-006 | AC-012, AC-021, AC-026 |

### 4.9 EP-09 — Reporting and Export

| Req ID | Requirement | Priority | Source | Acceptance / Notes |
|---|---|---|---|---|
| FR-RPT-001 | The system shall produce a project knowledge report covering sources, extracted knowledge, validation state, evidence source-link check status, knowledge gaps, and limitations. | MUST | MVP-RPT-001 | AC-014, AC-015, AC-017 |
| FR-RPT-002 | The system shall produce a risk report covering candidate and accepted risks, treatment paths, rationale, and relationships. | MUST | MVP-RPT-002 | — |
| FR-RPT-003 | The system shall produce a test design report presenting scenarios, cases, approval/self-review states, originating risk status, and linked requirements/risks. | MUST | MVP-RPT-003 | AC-014 |
| FR-RPT-004 | The system shall produce a traceability and inventory report showing design traceability rates, full inventory counts, unlinked artifacts, and denominator definitions. | MUST | MVP-RPT-004 | AC-011, AC-012 |
| FR-RPT-005 | The system shall provide at least one agreed machine-readable or human-readable export format. | SHOULD | MVP-RPT-005 | Format open (OQ-006) |
| FR-RPT-007 | The system shall provide a candidate feature inventory only when optional feature identification is enabled; its absence shall not fail core MVP acceptance. | SHOULD | MVP-RPT-007 | AC-019 |
| FR-RPT-008 | The system shall not present coverage percentages or design traceability as proof of execution, verified correctness, or risk mitigation, and shall report limitations and excluded populations. | MUST | Product Scope §§9.3–9.6, 13 | AC-015 |

### 4.10 EP-10 — AI Quality and Governance

| Req ID | Requirement | Priority | Source | Acceptance / Notes |
|---|---|---|---|---|
| FR-AIG-001 | The system shall validate generated artifacts against agreed schemas and required fields before presenting them as candidate artifacts. | MUST | MVP-AIG-001 | — |
| FR-AIG-002 | The system shall flag missing source support, ambiguity, conflicts, and model uncertainty where applicable. | MUST | MVP-AIG-002 | — |
| FR-AIG-003 | The system shall preserve AI/system producing actor, generation run/task reference, model/workflow version where available, initiation mode, human initiator, and relevant project/baseline context. | MUST | MVP-AIG-003 | AC-024 |
| FR-AIG-004 | The system shall record evaluation outcomes for agreed test cases and review samples. | SHOULD | MVP-AIG-004 | Deferrable; evaluation framework pending (C-004) |
| FR-AIG-005 | The system shall not require a multi-agent architecture; the implementation approach remains open. | MUST (constraint) | MVP-AIG-005 | Architecture decision later |

### 4.11 EP-11 — Security and Project Governance

| Req ID | Requirement | Priority | Source | Acceptance / Notes |
|---|---|---|---|---|
| FR-SEC-001 | The system shall prevent unauthorized access to project content under the approved MVP access model. | MUST | MVP-SEC-001 | AC-016 |
| FR-SEC-002 | The system shall restrict approval actions to authenticated, authorized reviewers. | MUST | MVP-SEC-002 | AC-016 |
| FR-SEC-003 | The system shall record material content, approval, identity, and access-control events in an audit trail. | MUST | MVP-SEC-003 | AC-016 |
| FR-SEC-004 | The system shall not expose credentials in ordinary reports, prompts, or evidence previews. | MUST | MVP-SEC-004 | — |
| FR-SEC-005 | The system shall not include live application discovery in the mandatory MVP; any optional experiment requires a current approved Discovery Authorization Record. | MUST (constraint) | MVP-SEC-005 | AC-022; non-gating |
| FR-SEC-007 | The system shall establish an authenticated user identity and a controlled session lifecycle for project access, review decisions, and audit attribution. | MUST | MVP-SEC-007 | AC-016; identity provider open |

---

## 5. Non-Functional Requirements

Numeric targets are not set here. The approved baseline assigns numerical thresholds to the Product Evaluation Framework and later architecture work (OQ-007, OQ-008; condition C-004).

| Req ID | Requirement | Priority | Quality Area | Target / Definition |
|---|---|---|---|---|
| NFR-REL-001 | Processing failures and partial extraction shall remain visible; the system shall never report silent success. | MUST | Reliability | Product Scope §12 |
| NFR-PRV-001 | The system shall minimize sensitive data; permanent deletion and retention guarantees remain outside MVP until policy is approved. | MUST | Privacy and data handling | Data Governance Decision / NFRs |
| NFR-USA-001 | Users shall be able to inspect sources, review artifacts, and understand traceability gaps. | MUST | Usability | UX requirements; validation in pilot |
| NFR-PERF-001 | Acceptable processing and interaction targets shall be defined after representative workload selection and baseline measurement. | MUST (definition) | Performance | Numeric target TBD in Evaluation Framework |
| NFR-SCA-001 | MVP shall make no enterprise-scale commitment; constraints and assumptions shall be recorded. | MUST | Scalability | Architecture and deployment evaluation |
| NFR-MNT-001 | Stable identifiers and separate application-baseline, source-revision, and artifact-revision contexts with change history shall be preserved. | MUST | Maintainability | Domain and architecture design |
| NFR-OBS-001 | Material processing failures and actions shall be diagnosable. | MUST | Observability | Operational design |
| NFR-AIQ-001 | AI quality shall be evaluated with defined datasets, rubrics, baselines, and human review before MVP acceptance. | MUST | AI quality | Evaluation framework; AC-018; OQ-007, OQ-008; C-004 |
| NFR-ACC-001 | User-facing accessibility requirements shall be identified during UX design. | MUST (definition) | Accessibility | UX/NFR specification |
| NFR-SEC-001 | Security controls for identity, session, project boundary, reviewer authorization, secret handling, and audit shall be defined before implementation. | MUST | Security | Security Requirements and Architecture |

---

## 6. Scope Boundaries and Deferred Requirements

- `OUT` features (MVP-PRO-006, MVP-REV-008, MVP-TRC-007, MVP-TRC-008, MVP-RPT-006, MVP-AIG-005, MVP-SEC-005 mandatory exclusion, and Product Scope `EX-001`–`EX-016`) are not MVP requirements.
- `COULD` features (MVP-SRC-006, MVP-RSK-007, MVP-SEC-006) are recorded for later release consideration and are not in the initial backlog.
- Optional discovery, execution, result intelligence, verification outcomes, and enterprise integrations remain outside the mandatory MVP.
- Requirement details that depend on Domain Design or Architecture (taxonomy enums, schema, identity provider, storage, scoring model) are tracked as open questions and are not decided by this document.

---

## 7. Traceability and Acceptance Mapping

- Every requirement in Section 4 maps to one `MVP-*` feature and the journey steps in Section 3.
- Acceptance criteria remain in `02-Product-Scope.md` §13 (`AC-001`–`AC-032`). This document references them and does not restate or replace them.
- Test Design Traceability Rate, Risk-to-Test Traceability Rate, and Requirement Inventory Review Completeness must follow the definitions in Product Scope §§9.3–9.6.
- A requirement is considered implemented only when it has verification evidence accepted under the Gate-1/Gate-5 process and, where required, independent human review.

---

## 8. Phase 1 Constraints and Gate-0 Conditions

| Condition | Effect on Requirements Engineering |
|---|---|
| C-001 | Independent human review with separation of duties is carried as a condition. This document is approved with conditions by the acting authority as self-review; independent review is required before implementation authorization (Gate-5). |
| C-002 | DOCX/PDF table extraction and locators must be validated on real-world representative fixtures before format implementation. FR-SRC-001 and FR-SRC-003 retain this constraint. |
| C-003 | Open-question owners must be assigned at their decision horizons. |
| C-004 | Pilot/customer validation and the Product Evaluation Framework are required before MVP acceptance; no numeric thresholds are set by this document. |
| C-005 | Any change to approved scope or requirements requires formal change control. |

---

## 9. Status

```text
Document: MVP Requirements Specification (Baseline R1)
Gate-1: APPROVED WITH CONDITIONS (2027-01-01) — SELF-REVIEW BY ACTING AUTHORITY
Requirement IDs: FR-PRO-001 through FR-SEC-007; NFR-REL-001 through NFR-SEC-001
Independent Review: NOT COMPLETED (C-001 OPEN)
Phase 2: MAY BEGIN UNDER CONDITIONS
Implementation Authorization: NOT AUTHORIZED (Gate-5 required)
```

---

**End of Document — REQ-001 / Baseline R1**
