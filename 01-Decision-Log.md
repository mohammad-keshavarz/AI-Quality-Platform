# AI-Driven Software Quality Engineering Platform

# 01 — Decision Log

**Document ID:** GOV-DEC-001  
**Version:** Draft R3  
**Document Type:** Authoritative Decision Register  
**Project Phase:** Phase 0 — Product Foundation  
**Status:** ACTIVE REGISTER — UPDATED 2027-01-01  
**Approval Status:** N/A — REGISTER (NOT A BASELINE DOCUMENT)  
**Issue Date:** 2026-12-30  
**Applies To:** Master Plan Draft R3; Product Charter Draft R3; Product Scope Draft R5  
**Register Owner:** Mohammad (acting)  

---

## 1. Purpose

This register is the single authoritative location for material project and product decisions. It consolidates proposed directions and scope decisions already recorded in the current planning documents. It prevents decision statements from being copied into multiple documents and later diverging.

This register does not turn a proposal in a draft document into an approved decision. Unless a record explicitly shows an authorized approval, its status remains proposed or approval-pending.

## 2. Authority and Rules

1. A decision is not approved merely because it appears in a Master Plan, Charter, Scope, review report, or assistant-generated draft.
2. Each decision must have a unique ID and a recorded status.
3. An approved decision must identify the authorized approver, decision date, rationale, and any conditions.
4. A changed or replaced decision must remain in this register as superseded; do not silently delete it.
5. Related documents should reference decision IDs rather than maintain competing decision registers.
6. Scope decisions originating as `PS-D-xxx` retain that source reference in this register.
7. Technical choices must be supported by option analysis and, where applicable, an Architecture Decision Record (ADR).
8. Formal authority assignments remain open until named individuals and delegations are recorded.

## 3. Decision Status Model

| Status | Meaning |
|---|---|
| PROPOSED — NOT APPROVED (initial proposal status) | Documented proposal; no formal approval recorded. |
| AGREED DIRECTION — FORMAL APPROVAL PENDING | Direction is stated as agreed in planning, but formal baseline approval is pending. |
| UNDER REVIEW | Submitted to the relevant authority for decision. |
| APPROVED | Authorized approver and date are recorded. |
| APPROVED WITH CONDITIONS | Approval is conditional; each condition needs an owner and closure evidence. |
| REJECTED | Considered and rejected by an authorized decision-maker. |
| DEFERRED | Decision intentionally postponed; revisit trigger/date must be recorded. |
| SUPERSEDED | Replaced by a later decision; retain the historical record. |

## 4. Decision Register Summary

| Decision ID | Decision Title | Current Status | Source Reference |
|---|---|---|---|
| D-001 | Mandatory source formats | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-001 |
| D-002 | Separate version contexts | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-002 |
| D-003 | Risk treatment path and metric eligibility | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-003 |
| D-004 | Authenticated identity and session management | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-004 |
| D-005 | Review independence and provenance | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-005 |
| D-006 | Archive and permanent deletion boundary | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-006 |
| D-007 | Risk-status propagation into derived test artifacts | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-007 |
| D-008 | Representation of unknown information | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-008 |
| D-009 | Authorization record for application discovery | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-009 |
| D-010 | Feature Inventory is optional/non-gating | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-010 |
| D-011 | Separate risk disposition and treatment taxonomies | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-011 |
| D-012 | Independent acceptance for traceability relationships | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-012 |
| D-013 | Flat-root document references for current repository baseline | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-013 |
| D-014 | Artifact provenance fields | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-014 |
| D-015 | Separately authorized source-format feasibility spike | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-015 |
| D-016 | Requirement inventory review-disposition reporting | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-016 |
| D-017 | Relationship independence includes undetermined state | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-017 |
| D-018 | Separate knowledge validation and evidence source-link checks | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-018 |
| D-019 | Human-initiated generation only in MVP | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-019 |
| D-020 | Reproducible source-locator sampling | APPROVED WITH CONDITIONS (G0-02) | Product Scope PS-D-020 |
| D-021 | Web-first product direction | APPROVED WITH CONDITIONS (G0-02) | Master Plan §18; Assumption A-001 |
| D-022 | Evidence-driven, traceability-centered product positioning | APPROVED WITH CONDITIONS (G0-02) | Master Plan §§2–4; Charter §§2–4 |
| D-023 | Document-led MVP validation journey | APPROVED WITH CONDITIONS (G0-02) | Master Plan §§6–7; Charter §10; Scope §5 |
| D-024 | UI/API execution is not mandatory MVP scope | APPROVED WITH CONDITIONS (G0-02) | Master Plan §6; Charter §10; Scope §§3, 11, 20 |
| D-025 | Multi-agent architecture is not mandated; technology remains open | APPROVED WITH CONDITIONS (G0-02) | Master Plan §§18–19; Charter §17 |
| D-026 | Formal phase gates; implementation authorization only after Gate-5 | APPROVED WITH CONDITIONS (G0-02) | Master Plan §§19, 26 |
| D-027 | Human accountability for consequential quality decisions | APPROVED WITH CONDITIONS (G0-02) | Master Plan §15; Charter §17 |
| D-028 | Authority assignment (acting, one person holds four roles) | APPROVED — ACTING ASSIGNMENT | G0-01; OQ-013 |
| D-029 | Formal approval of Master Plan R3, Charter R3, Scope R5 with conditions | APPROVED WITH CONDITIONS | G0-02 |
| D-030 | Source-format feasibility spike authorized and executed | EXECUTED — DOCX PASS; PDF PASS_WITH_APPROVED_LIMITATIONS | G0-03; spike report |
| D-031 | Gate-0 recorded APPROVED WITH CONDITIONS | APPROVED WITH CONDITIONS | G0-04 |
| D-032 | Gate-1 requirements and backlog approved with conditions (self-review; C-001 open) | APPROVED WITH CONDITIONS | 06; 07; Gate1-Decision-Record |
| D-033 | Gate-2 domain and QA models approved with conditions (self-review; C-001 open) | APPROVED WITH CONDITIONS | DOM-001..DOM-005; Gate2-Decision-Record |

## 5. Decision Records

### D-001 — Mandatory Source Formats

- **Statement:** DOCX and text-based PDF are the proposed mandatory source-format baseline. Markdown and UTF-8 plain text are optional formats, subject to validation.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Context:** The document-led MVP depends on reliable source ingestion and reproducible evidence locators.
- **Rationale:** These formats are named as the initial baseline in Product Scope, but their feasibility has not been demonstrated.
- **Conditions:** Each format must undergo a separately authorized, non-production feasibility spike. A per-format `PASS` or `PASS_WITH_APPROVED_LIMITATIONS` outcome is required before that format is retained as mandatory for implementation.
- **Not implied:** Spike authorization and results are recorded separately in G0-03 and D-030.
- **Revisit trigger:** A format fails or is inconclusive in the feasibility spike, or pilot users establish a different mandatory format need.
- **Source:** Product Scope PS-D-001, PS-D-015; §§3, 13.1, 14.

### D-002 — Separate Version Contexts

- **Statement:** Project/Application Baseline, Source Revision, and Artifact Revision are distinct contexts and must not be collapsed into one generic version field.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** The target application may evolve independently of uploaded source documents and derived requirements, risks, or tests.
- **Consequences:** Domain and data design must preserve these three contexts and define their relationships.
- **Revisit trigger:** Domain modeling identifies a necessary additional version context or a justified refinement.
- **Source:** Product Scope PS-D-002; §§3, domain/version-context discussions.

### D-003 — Risk Treatment Path and Metric Eligibility

- **Statement:** Risk treatment path is distinct from risk disposition. Only an independently accepted, in-scope risk assigned exactly one `TEST_BASED_ANALYSIS` treatment path is eligible for the Risk-to-Test Traceability Rate.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** Test linkage is relevant only where testing is the selected treatment route; it must not be confused with mitigation.
- **Consequences:** Risk disposition, treatment path, independent review, test approval, and relationship acceptance must be separately recorded.
- **Revisit trigger:** QA Domain Design approves a refined taxonomy or metric definition.
- **Source:** Product Scope PS-D-003, PS-D-011; §§6.6, 9.5–9.6.

### D-004 — Authenticated Identity and Session Management

- **Statement:** Authenticated identity and session management are mandatory MVP capabilities. Identity provider and authentication mechanism remain undecided.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** The product needs attributable project activity, human initiation, review independence, and controlled access.
- **Consequences:** Security Requirements and Architecture must define authentication, session controls, identity lifecycle, and authorization mapping without assuming a provider.
- **Revisit trigger:** Security and architecture evaluation.
- **Source:** Product Scope PS-D-004; §4.1 and security-related scope.

### D-005 — Review Independence and Provenance

- **Statement:** Independent-review classification must consider producing actor/creator, initiation mode, identifiable human initiator, generation run, reviewer, and independence basis. A user who initiated generation cannot have the review counted as independent. Missing or incomplete provenance is undetermined, not independent.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** An AI/system producer does not remove the need to identify the human who initiated the work and the human who reviewed it.
- **Consequences:** Provenance must be captured consistently for knowledge, risk, test, and relationship artifacts; self-review and undetermined cases remain visible and are excluded from metrics requiring independent review.
- **Revisit trigger:** Domain and security review of identity/provenance semantics.
- **Source:** Product Scope PS-D-005, PS-D-014, PS-D-016, PS-D-017; §§6.5, 9, 13.

### D-006 — Archive and Permanent Deletion Boundary

- **Statement:** Reversible project archival may be optional. Permanent deletion and retention guarantees are outside MVP until data-governance decisions are approved.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** Retention, recovery, evidence integrity, and deletion obligations depend on customer and deployment requirements.
- **Consequences:** MVP must not imply a permanent deletion guarantee or a complete retention policy.
- **Revisit trigger:** Data governance and target-customer requirements.
- **Source:** Product Scope PS-D-006; data governance sections.

### D-007 — Risk-Status Propagation

- **Statement:** Test artifacts derived from candidate or not-yet-accepted risks remain provisional. They do not count as accepted risk coverage until risk, test, and relationship approval conditions are met.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** Derived artifacts must preserve the state and provenance of their originating risk.
- **Consequences:** Status and provenance propagation is required in workflow and reporting design.
- **Revisit trigger:** QA Domain Design.
- **Source:** Product Scope PS-D-007; §§6.6, 9.5–9.6.

### D-008 — Unknown Information Representation

- **Statement:** Unknown information must be represented as a Knowledge Gap/Open Question record, not as a verified software claim.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** Explicit unknowns prevent unsupported inference from being presented as established knowledge.
- **Consequences:** Domain Design must define Knowledge Gap fields, lifecycle, ownership, and links to affected requirements/risks.
- **Revisit trigger:** Domain modeling.
- **Source:** Product Scope PS-D-008; knowledge and gap handling sections.

### D-009 — Application Discovery Authorization

- **Statement:** Every optional application-discovery experiment requires a current, scope-specific, approved Discovery Authorization Record.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** Supplying a URL does not itself authorize unrestricted access to reachable resources.
- **Consequences:** Any later discovery design must define approved target scope, environment, methods, rate limits, credentials, data handling, logging, and stop controls.
- **Revisit trigger:** Security review and a separately proposed discovery experiment.
- **Source:** Product Scope PS-D-009; Master Plan §14; Charter §16.

### D-010 — Feature Inventory Is Optional/Non-Gating

- **Statement:** Feature identification and Feature Inventory are SHOULD/non-gating enrichment, not a mandatory MVP acceptance requirement.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** The MVP must prove a bounded knowledge-to-test-design journey without expanding into broad application reconstruction.
- **Consequences:** Missing Feature Inventory must not block MVP acceptance if all mandatory scope criteria are met.
- **Revisit trigger:** Pilot evidence or a release-specific scope change.
- **Source:** Product Scope PS-D-010.

### D-011 — Separate Risk Disposition and Treatment Taxonomies

- **Statement:** Risk disposition uses six states: `CANDIDATE`, `ACCEPTED`, `REJECTED`, `DEFERRED`, `NEEDS_CLARIFICATION`, and `OUT_OF_SCOPE`. Accepted risks must have exactly one of four treatment paths: `TEST_BASED_ANALYSIS`, `DESIGN_OR_PROCESS_CONTROL`, `MONITORING_OR_OPERATIONAL_CONTROL`, or `RISK_ACCEPTANCE`. Non-accepted risks have no treatment path.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** Disposition answers whether/how a risk is accepted for project scope; treatment path describes the chosen response.
- **Consequences:** Scoring scale and thresholds remain open for QA Domain Design.
- **Revisit trigger:** QA Domain Design.
- **Source:** Product Scope PS-D-011; §§6.6, 9.5.

### D-012 — Independent Acceptance of Traceability Relationships

- **Statement:** A traceability relationship counts in primary traceability metrics only after independent acceptance by an authorized human reviewer distinct from its proposer.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** A stored relationship is not proof of a correct relationship.
- **Consequences:** Relationship proposer, reviewer, provenance, independence state, and acceptance evidence must be separately recorded.
- **Revisit trigger:** Domain and QA review.
- **Source:** Product Scope PS-D-012; relationship and metric sections.

### D-013 — Current Flat-Root Repository References

- **Statement:** For the current working baseline, project-level documents are referenced relative to repository root; review artifacts remain in their named review folders.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** The current project is maintained in a flat-root structure.
- **Consequences:** Cross-document paths must match the actual repository layout. A later move to `docs/` requires a controlled path update.
- **Revisit trigger:** Repository restructuring.
- **Source:** Product Scope PS-D-013; document control and related-document references.

### D-014 — Artifact Provenance Fields

- **Statement:** Producing actor, initiation mode, identifiable human initiator, generation run, reviewer, and independence basis must be recorded separately.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** Producer identity, human initiation, and review independence are different facts.
- **Consequences:** These fields must be modeled for knowledge, risk, test, and relationship artifacts.
- **Revisit trigger:** Domain and security model validation.
- **Source:** Product Scope PS-D-014; §6.5 and related acceptance criteria.

### D-015 — Separately Authorized Source-Format Feasibility Spike

- **Statement:** DOCX/PDF feasibility must be evaluated through a bounded, non-production spike with a separate written authorization, approved fixture manifest, pre-registered rubric, per-format outcome, and go/no-go decision.
- **Status:** APPROVED WITH CONDITIONS — SPIKE AUTHORIZED AND EXECUTED (G0-03).
- **Rationale:** Feasibility must be demonstrated without silently authorizing production implementation.
- **Consequences:** No format is technically validated by the document alone. Each format with `FAIL` or `INCONCLUSIVE` must be removed or downgraded through scope change before it can remain mandatory for implementation.
- **Revisit trigger:** Named Product, Technical, QA, and applicable Security/Privacy authorities are assigned and approve the spike brief.
- **Source:** Product Scope PS-D-015; §13.1.

### D-016 — Requirement Inventory Review Reporting

- **Statement:** Requirement Inventory Review Completeness must report self-reviewed, independently reviewed, and independence-undetermined terminal dispositions separately, with explicit counts and denominators.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** Overall disposition completeness is not the same as independent-review completeness.
- **Consequences:** Reports must not conflate a fully dispositioned inventory with an independently reviewed inventory.
- **Revisit trigger:** QA metric review.
- **Source:** Product Scope PS-D-016; acceptance criteria and reporting sections.

### D-017 — Relationship Independence State Set

- **Statement:** Relationship review-independence classification includes `UNREVIEWED`, `SELF_REVIEWED`, `INDEPENDENTLY_REVIEWED`, and `INDEPENDENCE_UNDETERMINED`.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** Unknown provenance must remain visible and cannot be treated as independent.
- **Consequences:** Records in `SELF_REVIEWED` or `INDEPENDENCE_UNDETERMINED` are excluded from metrics requiring independent review.
- **Revisit trigger:** Domain validation.
- **Source:** Product Scope PS-D-017; §9 and AC-029.

### D-018 — Separate Knowledge Validation and Evidence Source-Link Checks

- **Statement:** Knowledge validation status is `UNREVIEWED`, `REVIEWED`, `REJECTED`, or `NEEDS_UPDATE`. Evidence source-link check status is separate: `NOT_CHECKED`, `MATCHED`, `MISMATCHED`, or `INDETERMINATE`. Application-behavior verification is outside mandatory MVP.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** A matched locator confirms correspondence between source revision, locator, and excerpt only; it does not establish source truth or application behavior.
- **Consequences:** UI, schema, and reports must prevent `MATCHED` from being interpreted as claim truth or behavior verification.
- **Revisit trigger:** Domain and QA validation.
- **Source:** Product Scope PS-D-018; Master Plan §9; Charter §12.

### D-019 — Human-Initiated Generation in MVP

- **Statement:** Material AI/system generation in MVP must be explicitly initiated by an authenticated human. Scheduled, event-driven, and externally triggered generation are excluded from MVP.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** Human initiation provides attributable intent and a bounded operating model for the first release.
- **Consequences:** Generation records must capture the authenticated human initiator and run provenance. Later automation triggers require a separate release decision and provenance controls.
- **Revisit trigger:** Later release planning after workflow-owner and trigger governance are defined.
- **Source:** Product Scope PS-D-019; AC-030.

### D-020 — Reproducible Source-Locator Sampling

- **Statement:** Critical locators in DOCX/PDF feasibility fixtures are checked exhaustively. Non-critical locators are either checked exhaustively or selected through an exact frozen list or reproducible rule/seed registered before execution. Post-hoc sample substitution is prohibited.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** Source-location evidence must be reproducible and resistant to outcome-driven sample selection.
- **Consequences:** Fixture manifest, version/hash, locator check set, and result ledger are required.
- **Revisit trigger:** QA approval of the source-format feasibility brief.
- **Source:** Product Scope PS-D-020; §13.1 and AC-031.

### D-021 — Web-First Product Direction

- **Statement:** The primary product experience is web-first.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** This is the direction stated in Master Plan R3 and Product Charter R3.
- **Consequences:** Native desktop application is not the initial product direction. Local execution runner remains undecided and is not implied by web-first.
- **Revisit trigger:** Validated customer, security, or operational requirements show that another delivery form is necessary.
- **Source:** Master Plan §§2–3, 18; Charter §2; Master Plan assumption A-001.

### D-022 — Evidence-Driven, Traceability-Centered Positioning

- **Statement:** The product's central value proposition is to connect source information, evidence, knowledge claims, requirements, business rules, risks, test artifacts, and (in later releases) execution/verification evidence.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** This is the central product thesis in Master Plan and Charter.
- **Consequences:** Product requirements and metrics should prioritize trustworthy links and transparent limitations, not just output volume.
- **Revisit trigger:** Product discovery disproves the value hypothesis or indicates a better validated positioning.
- **Source:** Master Plan §§2–4; Charter §§2–4.

### D-023 — Document-Led MVP Journey

- **Statement:** The proposed MVP journey is project/application baseline → supported information ingestion → source-linked extraction → human validation → initial risk identification → test scenario/case design → requirement/risk traceability → design traceability reporting.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** The workflow is bounded and does not depend on unrestricted discovery or execution.
- **Consequences:** Mandatory MVP capabilities must directly support this journey; optional experiments must not become hidden acceptance dependencies.
- **Revisit trigger:** Product Scope approval or pilot evidence.
- **Source:** Master Plan §§6–7; Charter §10; Product Scope §§3, 5.

### D-024 — UI/API Execution Is Not Mandatory MVP Scope

- **Statement:** Full UI/API test execution, execution coverage, and application-behavior verification are outside mandatory MVP acceptance.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** The initial MVP is intended to validate knowledge construction, risk identification, test design, and traceability.
- **Consequences:** No report may imply execution or verification without a later authorized execution capability and execution record.
- **Revisit trigger:** A separately approved later release scope.
- **Source:** Master Plan §6; Charter §10; Product Scope §§3, 11, 20.

### D-025 — Technology-Neutral and Architecture-Minimal Approach

- **Statement:** No technology stack, AI provider, agent framework, database, deployment topology, or local runner is selected by the current planning documents. Multi-agent orchestration is not mandatory; the simplest architecture meeting validated requirements should be selected.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** Master Plan and Charter defer technology decisions to requirements, architecture, security, operational, and cost evaluation.
- **Consequences:** Do not create technology commitments in the Decision Log without an ADR or equivalent approved evaluation.
- **Revisit trigger:** Requirements and Architecture phases.
- **Source:** Master Plan §§18–19; Charter §17.

### D-026 — Phase Gates and Implementation Authorization

- **Statement:** Project progression is governed by gates G0–G8. Implementation authorization is Gate-5 and must not be inferred from document completion, Gate-0 review, or a feasibility spike.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** The Master Plan separates product foundation, requirements, domain, architecture, AI/workflow design, implementation, verification, pilot, and release decisions.
- **Consequences:** Code and infrastructure work remain unauthorized until the relevant approval record exists.
- **Revisit trigger:** Formal governance approval.
- **Source:** Master Plan §§19, 24, 26.

### D-027 — Human Accountability for Consequential Quality Decisions

- **Statement:** AI assists professional QA and engineering users; authorized humans retain accountability for consequential knowledge, test, risk, and release decisions.
- **Status:** APPROVED WITH CONDITIONS (G0-02).
- **Rationale:** Product principles and AI governance require human review and controlled autonomy.
- **Consequences:** Approval workflows, role delegation, audit history, and escalation paths must be defined before implementation.
- **Revisit trigger:** Governance and security design; no removal without formal product/governance review.
- **Source:** Master Plan §§2, 15; Charter §§2, 17–18.

### D-028 — Authority Assignment (Acting)

- **Statement:** Mohammad (Repository Owner / Project Sponsor) is recorded as acting Product Owner, Technical Authority, QA Authority, and Security/Privacy Authority for Phase 0. One person holds all four roles; the self-review limitation is condition C-001.
- **Status:** APPROVED — ACTING ASSIGNMENT (2026-12-31).
- **Approver:** Mohammad (acting), under delegated sponsor instruction.
- **Consequences:** OQ-013 is decided. Independent human review with separation of duties is required before Gate-1 and implementation authorization.
- **Source:** `AI-Quality-Platform-Gate0-Governance-Package/G0-01-Authority-Assignment-Record.md`.

### D-029 — Formal Approval of the Three Baseline Documents with Conditions

- **Statement:** Master Plan Draft R3, Product Charter Draft R3, and Product Scope Draft R5 are approved with conditions C-001 through C-005.
- **Status:** APPROVED WITH CONDITIONS (2026-12-31).
- **Approver:** Mohammad (acting Product Owner, Technical Authority, QA Authority, Security Authority).
- **Conditions:** C-001 independent review; C-002 real-world fixture validation; C-003 open-question owners; C-004 pilot/evaluation before MVP acceptance; C-005 change control.
- **Not implied:** No implementation, production code, deployment, or discovery is authorized.
- **Source:** `G0-02-Formal-Approval-Record.md`.

### D-030 — Source-Format Feasibility Spike Authorized and Executed

- **Statement:** The bounded DOCX/text-based PDF spike was authorized, executed on synthetic fixtures, and evaluated against pre-registered manifests and rubric.
- **Status:** EXECUTED — 2026-12-31. DOCX `PASS`; PDF `PASS_WITH_APPROVED_LIMITATIONS` (layout-aware table reconstruction; synthetic fixtures only; real-world validation is C-002).
- **Approver:** Mohammad (acting Product Owner, Technical Authority, QA Authority, Security Authority). Security approval recorded N/A for synthetic local data.
- **Not implied:** Spike authorization is not implementation authorization.
- **Source:** `G0-03-Source-Format-Feasibility-Spike-Brief.md`; `spike/G0-03a-Spike-Report.md`; `spike/results/spike_results.json`.

### D-031 — Gate-0 Recorded APPROVED WITH CONDITIONS

- **Statement:** Gate-0 (Product Foundation Approval) is recorded as APPROVED WITH CONDITIONS on 2026-12-31. Phase 1 Requirements Engineering is authorized under conditions C-001 through C-005.
- **Status:** APPROVED WITH CONDITIONS (2026-12-31).
- **Approver:** Mohammad (acting Product Owner, Technical Authority, QA Authority, Security Authority).
- **Not implied:** Implementation authorization requires Gate-5.
- **Source:** `G0-04-Gate-0-Decision-Record.md`.

### D-032 — Gate-1 Requirements and Backlog Approved with Conditions

- **Statement:** The MVP Requirements Specification (R1) and Prioritized Backlog (R1) are approved with conditions by the acting authority.
- **Status:** APPROVED WITH CONDITIONS (2027-01-01).
- **Approver:** Mohammad (acting Product Owner, Technical Authority, QA Authority, Security Authority).
- **Self-review qualification:** This approval is self-review by the acting authority, not independent human review. Condition C-001 remains open and is carried to before implementation authorization (Gate-5).
- **Conditions:** C-001 (independent human review before Gate-5), C-002 (real-world DOCX/PDF fixture validation), C-003 (in progress — owners assigned), C-004 (evaluation framework and pilot validation before MVP acceptance), C-005 (change control).
- **Consequences:** Phase 2 Domain and QA Model work may begin under conditions. Implementation is NOT authorized until Gate-5.
- **Source:** `AI-Quality-Platform-Phase1-Requirements-Review-R1/Gate1-Decision-Record.md`.

### D-033 — Gate-2 Domain and QA Models Approved with Conditions

- **Statement:** The Phase 2 domain and QA models (DOM-001 Glossary, DOM-002 Source/Evidence/Knowledge Model, DOM-003 Relationship Model, DOM-004 Risk Domain Model, DOM-005 Test Domain Model, all Draft R1) are approved with conditions by the acting authority as the working baseline.
- **Status:** APPROVED WITH CONDITIONS (2027-01-01).
- **Approver:** Mohammad (acting Product Owner, Technical Authority, QA Authority, Security Authority).
- **Self-review qualification:** This approval is self-review by the acting authority, not independent human review. Condition C-001 remains open and is carried to before implementation authorization (Gate-5).
- **Conditions:** C-001 (independent human review before Gate-5), C-002 (real-world DOCX/PDF fixture validation before format implementation), C-003 (in progress — owners assigned), C-004 (evaluation framework and pilot validation before MVP acceptance), C-005 (change control).
- **Consequences:** Phase 3 System Architecture work may begin under conditions. Open modeling issues (RSK-OPEN-01..05, TST-OPEN-01..06, REL-OPEN-01..04) remain tracked. Implementation is NOT authorized until Gate-5.
- **Source:** `AI-Quality-Platform-Phase2-Domain-Review-R1/Gate2-Decision-Record.md`.

---

## 6. Pending Approvals

| Decision Group | Required Authority | Named Person | Status |
|---|---|---|---|
| Product identity, scope, MVP | Product Owner / Executive Sponsor | Mohammad (acting) | APPROVED WITH CONDITIONS (2026-12-31) |
| Technical direction and feasibility | Technical Authority / CTO | Mohammad (acting) | APPROVED WITH CONDITIONS (2026-12-31) |
| QA semantics and metrics | QA Authority | Mohammad (acting) | APPROVED WITH CONDITIONS (2026-12-31) |
| Security, privacy, discovery | Security/Privacy Authority | Mohammad (acting) | APPROVED WITH CONDITIONS (2026-12-31) |
| Source-format feasibility spike | Product, Technical, QA, and applicable Security/Privacy authorities | Mohammad (acting) | AUTHORIZED AND EXECUTED — DOCX PASS; PDF PASS_WITH_APPROVED_LIMITATIONS |
| Gate-1 requirements and backlog | Product Owner, Technical, QA, Security | Mohammad (acting) | APPROVED WITH CONDITIONS (2027-01-01) — self-review; C-001 open |
| Gate-2 domain and QA models | Product Owner, Technical, QA, Security | Mohammad (acting) | APPROVED WITH CONDITIONS (2027-01-01) — self-review; C-001 open |

## 7. Change Control

A decision change request must record: Change ID; affected decision ID; reason; alternatives; impact on product scope, requirements, architecture, data, security, cost, schedule, dependencies, risks, metrics, and gates; recommendation; approver; decision date; and affected-document updates.

## 8. Register Baseline

```text
Register: 01-Decision-Log.md
Version: Draft R3
Decision Records: D-001 through D-033
Approved/Recorded Decisions: D-028 through D-033 (see records)
Web-First: Approved with conditions (G0-02)
MVP: Approved with conditions (G0-02)
Technology/Deployment: Not decided
Gate-0: Approved with conditions (2026-12-31)
Gate-1: Approved with conditions (2027-01-01) — self-review; C-001 open
Gate-2: Approved with conditions (2027-01-01) — self-review; C-001 open
Implementation: Not authorized
```

---

**End of Document — GOV-DEC-001 / Draft R3**
