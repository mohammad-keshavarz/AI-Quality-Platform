# AI-Driven Software Quality Engineering Platform

## 02 — Product Scope

**Document ID:** PS-001  
**Version:** Draft R5  
**Document Type:** Product Scope Definition  
**Project Phase:** Phase 0 — Product Foundation  
**Status:** APPROVED WITH CONDITIONS — BASELINE R5  
**Approval Status:** APPROVED WITH CONDITIONS  
**Issue Date:** 2026-12-30  
**Parent Documents:** `00-Master-Plan.md`; `01-Product-Charter.md`  
**Related Documents:** `CP-001-006-Resolution-Register.md`; `AI-Quality-Platform-Product-Scope-Review-R1/02-Product-Scope-Review-R1.md`; `AI-Quality-Platform-Product-Scope-Review-R2/02-Product-Scope-Review-R2.md`; `AI-Quality-Platform-Product-Scope-Review-R3/02-Product-Scope-Review-R3.md`; planned root-level documents `03-Open-Questions.md`, `04-Product-Glossary.md`, and `05-Product-Evaluation-Framework.md`

---

### Document Control

#### Revision History

| Version | Date | Change Summary | Status |
|---|---|---|---|
| Draft R1 | 2026-12-30 | Initial product scope breakdown based on Master Plan R2 and Product Charter R2 | Superseded by Draft R2 |
| Draft R2 | 2026-12-30 | Resolved or assigned all 11 R1 review findings; clarified coverage inventories, version contexts, source formats, risk disposition, authenticated identity, review independence, archival/deletion, risk-status propagation, knowledge gaps, discovery authorization, and feature inventory scope | Superseded by Draft R3 |
| Draft R3 | 2026-12-30 | Corrected the risk disposition/treatment taxonomy; made independent review requirements explicit for risks, test cases, and traceability relationships; aligned document references with the reported flat-root repository; normalized Markdown heading hierarchy | Superseded by Draft R4 |
| Draft R4 | 2026-12-30 | Closed the R3 review findings at document level: added creator/initiator/reviewer provenance and a consistent independence rule; defined a separately authorized DOCX/PDF feasibility spike with a pre-registered pass/fail rubric; expanded requirement inventory reporting to show self-reviewed, independently reviewed, and undetermined dispositions | Superseded by Draft R5 |
| Draft R5 | 2026-12-30 | Resolved R4 findings: added undetermined relationship-independence state; separated human review from source-link checks and behavior verification; aligned classification taxonomy with Master Plan Draft R3 and Product Charter Draft R3; restricted MVP generation to explicitly user-initiated runs; made locator checks reproducible through pre-registered manifests | Approved with conditions (G0-02) |

#### Approval Record

| Role | Name | Decision | Date |
|---|---|---|---|
| Product Owner | Mohammad (acting) | APPROVED WITH CONDITIONS | 2026-12-31 |
| QA Authority | Mohammad (acting) | APPROVED WITH CONDITIONS | 2026-12-31 |
| Technical Authority | Mohammad (acting) | APPROVED WITH CONDITIONS | 2026-12-31 |
| Security Authority | Mohammad (acting) | APPROVED WITH CONDITIONS | 2026-12-31 |

No approval is implied by authorship or document completion.

---

## 1. Purpose

### 1.1 Purpose of This Document

This document translates the product direction and Charter into a structured definition of product scope. It establishes:

- The boundary between the long-term product vision and the initial MVP.
- The mandatory end-to-end MVP journey.
- The capability and feature breakdown required to support that journey.
- The intended inputs, outputs, users, and workflow boundaries.
- The features explicitly excluded from MVP acceptance.
- Product-level acceptance criteria and scope governance.
- Dependencies, assumptions, and decisions that remain open.

This document is a product scope baseline candidate. It is not a detailed functional requirements specification, UX design, data schema, API contract, technical architecture, delivery schedule, or authorization to implement.

### 1.2 Authority

The scope defined here remains proposed until formally reviewed and approved. Where this document conflicts with the approved Master Plan or Product Charter, the discrepancy must be recorded and resolved through change control. While the parent documents remain drafts, this document is also a draft and creates no binding delivery commitment.

---

## 2. Scope Definition Principles

All scope decisions must follow these rules:

1. Long-term product capability does not automatically belong to the MVP.
2. MVP acceptance is based on one bounded and demonstrable user journey, not on the number of features delivered.
3. Only explicitly listed mandatory capabilities are part of the proposed MVP acceptance boundary.
4. Optional experiments must not become hidden MVP dependencies.
5. A generated artifact is not considered reviewed, approved, executed, or verified unless its state and supporting records say so.
6. The existence of a traceability relationship does not prove that the relationship is correct or that a risk has been mitigated.
7. Coverage metrics must use explicit populations, eligibility rules, and denominators.
8. Application discovery and tool use must remain within explicitly authorized boundaries.
9. Technology, deployment, and architecture choices remain open unless separately decided.
10. Scope changes must be assessed for product value, complexity, cost, risk, and impact on the MVP validation hypothesis.

### 2.1 Scope Levels

| Scope Level | Definition | Approval Rule |
|---|---|---|
| Long-Term Product Vision | Full strategic capability space | Describes direction; not a delivery commitment |
| Release Scope | Capabilities assigned to a named release | Requires release-specific approval |
| MVP Mandatory Scope | Minimum capabilities required to validate the product hypothesis | Requires formal MVP approval |
| Optional Experiment | Time-boxed investigation that does not affect MVP acceptance | Requires an experiment brief and explicit authorization |
| Explicit Exclusion | Capability not included in the release | Requires scope change to reconsider |

---

## 3. Product Scope Statement

The product is intended to provide a web-first, AI-assisted environment for turning authorized software information into structured, source-linked knowledge and connecting that knowledge to quality risks and reviewable test design artifacts.

The initial MVP is limited to a document-led knowledge-to-test-design workflow. Its mandatory source-format baseline is DOCX and text-based PDF, subject to a pre-implementation feasibility check using representative fixtures. Markdown and UTF-8 plain text are optional formats. It will not be accepted on the basis of autonomous test execution, unrestricted application discovery, or claims of complete software understanding.

The scope uses three distinct version contexts: (1) Project/Application Baseline, identifying the target application release/build or analysis context; (2) Source Revision, identifying a particular uploaded revision of a source; and (3) Artifact Revision, identifying a revision of a requirement, rule, risk, or test artifact. These contexts must not be collapsed into one generic version field.

The MVP must demonstrate that a QA professional can use the platform to:

- Create a project and identify the target application and version.
- Provide supported documentation and, optionally, an API specification.
- Inspect extracted source material and evidence references.
- Review and validate extracted requirements and business rules.
- Review candidate quality risks.
- Generate and review test scenarios and test cases.
- Trace approved test design artifacts to applicable requirements and risks.
- Identify unlinked, unsupported, or unresolved items.
- Produce a report that distinguishes designed coverage from executed verification.

---

## 4. Target Users and MVP Roles

The following roles describe MVP workflow responsibilities. They do not imply that individual project participants have been assigned.

| Role ID | Role | MVP Responsibility |
|---|---|---|
| USR-01 | QA Engineer | Creates project content, reviews extracted knowledge, and drafts test artifacts |
| USR-02 | QA Lead / Reviewer | Reviews and approves or rejects knowledge and test artifacts |
| USR-03 | Business Analyst | Reviews requirement and business-rule interpretation where applicable |
| USR-04 | Project Administrator | Manages project membership and basic access settings |
| USR-05 | Read-only Stakeholder | Views approved reports and project status where authorized |

### 4.1 Role and Permission Boundary

The MVP must authenticate users, manage a controlled session, and support enough role separation to prevent an unreviewed AI-generated artifact from being presented as approved. The identity provider, authentication mechanism, detailed session controls, and enterprise permission models remain technology-neutral decisions for Security Requirements and System Architecture.

---

## 5. Mandatory MVP User Journey

### 5.1 Journey Overview

The mandatory MVP journey is:

**Project Setup → Source Ingestion → Evidence Extraction → Knowledge Drafting → Human Validation → Risk Identification → Test Design → Traceability Review → Reporting**

The journey is document-led. An API specification may enrich the project when available, but it is not required for every project. Live application discovery is not a mandatory prerequisite.

### 5.2 Journey Steps

| Step | User Activity | Platform Responsibility | Expected Result |
|---|---|---|---|
| J-01 | Create project | Create isolated project workspace and record metadata | Project exists with stable identifier |
| J-02 | Identify application and version | Store target application name, version/build context, and environment description where known | Project context is explicit |
| J-03 | Upload supported sources | Accept supported files and register source metadata | Source inventory is created |
| J-04 | Process sources | Extract supported text and structure; report processing errors | Processed source content is available for review |
| J-05 | Identify evidence | Associate extracted passages or structured locations with their source | Evidence items can be located in the original source |
| J-06 | Generate knowledge drafts | Propose requirements and business rules; feature identification may be added as optional enrichment | Draft knowledge artifacts are created |
| J-07 | Review knowledge | Allow a qualified user to accept, correct, reject, or mark items unresolved | Validation state is recorded |
| J-08 | Identify risks | Propose candidate quality risks, record review status, and assign a reviewable treatment path to accepted risks | Risk register distinguishes candidate/accepted risks and their treatment paths |
| J-09 | Design tests | Generate scenarios and cases from reviewed requirements and accepted risks; exploratory drafts from candidate risks retain candidate provenance | Draft test artifacts preserve their source-risk status |
| J-10 | Review test design | Allow an authenticated, authorized reviewer to modify, approve, reject, or defer artifacts and record whether review was independent or self-review | Review decision and independence are recorded |
| J-11 | Inspect traceability | Display accepted and provisional links, the full requirement inventory disposition, and unresolved knowledge gaps | Traceability gaps and excluded populations are visible |
| J-12 | Produce report | Summarize scope, sources, knowledge, risks, test design, and limitations | Reviewable project report is available |

### 5.3 Journey Completion Boundary

The mandatory journey is complete when the platform can produce a reviewable report from at least one supported source set and the report clearly distinguishes:

- Source records from evidence items.
- Extracted or inferred knowledge from reviewed knowledge.
- Candidate risks from accepted risks.
- Draft test cases from approved test cases.
- Test design traceability from execution coverage.
- Knowledge claims from separately recorded knowledge gaps, conflicts, rejections, and superseded artifacts.
- Independent review from self-review.
- Project/application baseline from source and artifact revisions.

Execution of test cases is outside the mandatory completion boundary for the MVP.

---

## 6. MVP Capability and Feature Breakdown

Priority definitions:

- **MUST:** Required for MVP acceptance.
- **SHOULD:** Desirable for the MVP, but may be deferred through an explicit scope decision without invalidating the central validation journey.
- **COULD:** Candidate for a later release or separately approved experiment.
- **OUT:** Explicitly outside MVP scope.

### 6.1 Project Foundation

| Feature ID | Feature | Priority | Scope Description |
|---|---|---|---|
| MVP-PRO-001 | Project creation | MUST | Create and identify a project with a stable project ID |
| MVP-PRO-002 | Application context and baseline | MUST | Record application identity and a Project/Application Baseline identifier. Version/build may be unknown, but unknown values must be explicit and must not be inferred. |
| MVP-PRO-003 | Project status | MUST | Show basic project and processing status |
| MVP-PRO-004 | Basic membership and review roles | MUST | Distinguish contributors and authorized reviewers at a minimum |
| MVP-PRO-005 | Reversible project archival | SHOULD | Support a reversible archived state without implying data deletion or changing retention obligations |
| MVP-PRO-006 | Permanent project deletion | OUT | Excluded from MVP until retention, backup, audit, and AI-provider data handling policies are approved |

### 6.2 Source Ingestion and Processing

| Feature ID | Feature | Priority | Scope Description |
|---|---|---|---|
| MVP-SRC-001 | Supported document upload | MUST | Accept DOCX (`.docx`) and text-based PDF (`.pdf` with an extractable text layer) as the proposed mandatory source-format baseline, subject to the feasibility gate in Section 7.1 |
| MVP-SRC-002 | Source registration | MUST | Store source ID, filename/title, media type, project, source revision, application-baseline context where known, upload time, and processing state |
| MVP-SRC-003 | Text and structure extraction | MUST | Extract supported text and basic document structure and preserve source locators such as page, heading, paragraph, or table context where feasible |
| MVP-SRC-004 | Processing status and errors | MUST | Report success, partial extraction, unsupported format, encrypted/protected input, missing PDF text layer, and processing failure distinctly |
| MVP-SRC-005 | Optional OpenAPI ingestion | SHOULD | Accept an agreed OpenAPI format as an optional source; supported specification versions remain an open technical/product decision |
| MVP-SRC-006 | Existing test asset ingestion | COULD | Import existing test cases for comparison or reuse; not a prerequisite for MVP |
| MVP-SRC-007 | Source revision registration | MUST | Preserve each uploaded source revision as a distinct revision; later uploads must not silently overwrite evidence context tied to an earlier revision |
| MVP-SRC-008 | Optional text/Markdown ingestion | SHOULD | Support UTF-8 plain text (`.txt`) and Markdown (`.md`) only if included in the approved implementation increment after feasibility testing |

**Initial source-format boundary:** DOCX and text-based PDF are the proposed mandatory formats. Markdown and UTF-8 plain text are optional. Scanned/image-only PDFs, password-protected or encrypted files that cannot be lawfully and safely processed, and other unlisted formats are unsupported for mandatory MVP acceptance. OCR is not required for MVP. The product must return an explicit unsupported/needs-conversion result rather than silently treating unextracted content as absent.

### 6.3 Evidence Management

| Feature ID | Feature | Priority | Scope Description |
|---|---|---|---|
| MVP-EVD-001 | Evidence item creation | MUST | Create identifiable evidence items from extracted source passages or structured locations |
| MVP-EVD-002 | Source locator | MUST | Preserve a locator such as page/section/paragraph or an equivalent structured location where available |
| MVP-EVD-003 | Evidence-to-source link | MUST | Every source-derived evidence item must refer to its originating source |
| MVP-EVD-004 | Evidence preview | MUST | Allow users to inspect the relevant excerpt or location in context |
| MVP-EVD-005 | Evidence provenance | MUST | Record whether evidence was extracted from a document, supplied by a user, observed, or derived from execution when applicable |
| MVP-EVD-006 | Evidence integrity metadata | SHOULD | Record suitable integrity/version metadata to help detect source changes; technical mechanism remains open |
| MVP-EVD-007 | Evidence source-link check | MUST | Record whether an evidence locator resolves to the identified source revision and whether the stored excerpt matches the source content under approved normalization rules; this check validates linkage only, not the truth of the source or the application behavior |

### 6.4 Knowledge Construction

| Feature ID | Feature | Priority | Scope Description |
|---|---|---|---|
| MVP-KNO-001 | Requirement extraction | MUST | Generate structured requirement drafts from supported source content |
| MVP-KNO-002 | Business rule extraction | MUST | Generate business rule drafts and distinguish them from requirements where the available information supports the distinction |
| MVP-KNO-003 | Feature identification | SHOULD | Identify candidate product features and associate them with supporting knowledge; this is optional enrichment and is not required for core MVP acceptance |
| MVP-KNO-004 | Knowledge artifact identifiers | MUST | Assign stable IDs to requirements, rules, and other supported knowledge artifacts |
| MVP-KNO-005 | Evidence linkage | MUST | Link source-derived knowledge claims to one or more supporting evidence items where applicable |
| MVP-KNO-006 | Information origin and claim-basis classification | MUST | Record information origin separately from claim basis, consistent with the parent classification model; do not combine either dimension with validation status |
| MVP-KNO-007 | Knowledge review status | MUST | Distinguish `UNREVIEWED`, `REVIEWED`, `REJECTED`, and `NEEDS_UPDATE`; source-link checking is recorded separately using the Evidence Source-Link Check Status in Section 9.1.1; no MVP knowledge status may imply application-behavior verification |
| MVP-KNO-008 | Conflict and ambiguity flagging | MUST | Surface conflicting or ambiguous source interpretations for review rather than silently selecting one |
| MVP-KNO-009 | Knowledge editing | MUST | Permit authorized users to correct and annotate extracted artifacts |
| MVP-KNO-010 | Knowledge Gap records | MUST | Represent unknown or missing information as a separately identifiable gap/question linked to the relevant project/application baseline and, where applicable, related artifacts; do not present absence of information as a verified claim |
| MVP-KNO-011 | Artifact revision history | MUST | Preserve a stable artifact identity with distinct revisions and a history of material changes; artifact revision is separate from application baseline and source revision |

### 6.5 Human Review and Validation

| Feature ID | Feature | Priority | Scope Description |
|---|---|---|---|
| MVP-REV-001 | Review queue | MUST | Provide a view of artifacts awaiting review |
| MVP-REV-002 | Review actions | MUST | Support approve, reject, correct, and needs-clarification actions as applicable |
| MVP-REV-003 | Reviewer identity and timestamp | MUST | Record the authenticated identity, action, and timestamp for each review decision |
| MVP-REV-004 | Review rationale | SHOULD | Capture a reason or comment for material rejection or correction |
| MVP-REV-005 | Change history | MUST | Preserve material changes and review state transitions |
| MVP-REV-006 | Review independence and self-review labeling | MUST | Record producing actor, human initiator where applicable, reviewer identity, provenance completeness, and whether review is self-reviewed, independently reviewed, or undetermined; never label self-review or indeterminate provenance as independent review |
| MVP-REV-007 | Creation and generation provenance | MUST | For every material knowledge, risk, scenario, test, and traceability artifact, record the creating actor, explicitly human initiation mode, authenticated human initiator, generation/task run reference where generated by AI/system, and the review-independence basis |
| MVP-REV-008 | Non-human-triggered generation | OUT | Scheduled, event-driven, and externally triggered generation are excluded from MVP; a later release must capture `workflow_owner_user_id`, trigger definition/revision, workflow configuration revision, material configuration author IDs, and the identity/time of the latest material configuration change before enabling these triggers |

**MVP review and independence policy:** Review state and review-independence classification are separate attributes. A material artifact must preserve the following provenance fields, using the applicable fields for its creation mode:

- `created_by_actor_type`: `HUMAN`, `AI_SYSTEM`, or `EXTERNAL_SYSTEM`.
- `created_by_actor_id`: stable identifier for the person, AI/system component, or external producer that created the artifact.
- `initiator_type`: `HUMAN` or `UNKNOWN` for mandatory MVP workflows.
- `initiated_by_user_id`: required for every MVP generation request; it identifies the authenticated human who explicitly initiated the request. An asynchronous worker executing that request does not change the initiation mode.
- `initiating_actor_id`: not required for a non-human trigger in MVP because scheduled, event-driven, and externally triggered generation are explicitly outside the MVP boundary. Such triggers require a later approved scope increment.
- `generation_run_id`: required when an AI/system generation run produced the artifact; preserve the workflow/task reference and relevant model/workflow version where available.
- `reviewed_by_user_id`, review action, timestamp, and rationale where required.
- `review_independence_classification` and `review_independence_basis`.

The proposed `review_independence_classification` values are `UNREVIEWED`, `SELF_REVIEWED`, `INDEPENDENTLY_REVIEWED`, and `INDEPENDENCE_UNDETERMINED`. The `review_independence_basis` must record the applicable basis, using controlled values or an equivalently validated structured representation: `DISTINCT_FROM_HUMAN_CREATOR_AND_INITIATOR`, `DISTINCT_FROM_HUMAN_INITIATOR`, `AUTHORIZED_REVIEW_OF_KNOWN_SYSTEM_TRIGGER`, `SELF_REVIEW`, or `UNDETERMINED_PROVENANCE`. The final enum and validation constraints are subject to Domain Design, but the semantic distinction is mandatory.

An artifact may be classified as `INDEPENDENTLY_REVIEWED` only when an authenticated, authorized human reviewer has reviewed it and the provenance supports all applicable checks below:

1. **Human-created artifact:** the reviewer is distinct from the human creator and from any separately recorded human initiator.
2. **AI/system-generated artifact with a human initiator:** the AI/system producer remains recorded through `created_by_actor_type` and `created_by_actor_id`; the initiating human is recorded in `initiated_by_user_id`; and the reviewer is distinct from that initiating user. The AI/system actor must not be used to make the same initiating user appear independent.
3. **Non-human-triggered generation:** scheduled, event-driven, and externally triggered generation are outside mandatory MVP scope. They must not be enabled through configuration or hidden operational behavior in the MVP. If introduced in a later release, provenance must include `workflow_owner_user_id`, `trigger_definition_id`, `trigger_definition_revision`, `workflow_configuration_revision`, `material_configuration_author_user_ids`, and `last_material_configuration_change_at` / `last_material_configuration_change_by_user_id`. An independent reviewer must be distinct from the workflow owner and all material configuration authors/change actors; an overlap is `SELF_REVIEWED`, and missing/ambiguous identities are `INDEPENDENCE_UNDETERMINED`.
4. **Unknown or incomplete provenance:** where the initiator is `UNKNOWN`, a required identity is missing, or the system cannot establish the applicable independence comparison, the review may be recorded but its classification must be `INDEPENDENCE_UNDETERMINED`. It must not be counted in metrics requiring independent review until the provenance is resolved and the review status is reassessed.

For a human-created artifact, the human creator is normally also the initiator; if a separate human initiator exists, both identities must be checked. A human who initiates AI generation may perform a self-review if the project permits it, but that action must be labelled `SELF_REVIEWED` and must not qualify as independent review. An authorized different reviewer may independently review the same artifact after the required provenance is recorded.

Apply this rule consistently to requirements, business rules, risks, test scenarios, test cases, and any artifact used in a primary traceability metric. Relationship records retain their own proposer/producer, initiator, and reviewer provenance under Section 9.2.2. Review of a relationship does not approve either linked artifact, and artifact review does not accept a relationship. Self-reviewed and indeterminate records remain visible but are excluded from metrics requiring independent review.

### 6.6 Risk Intelligence

| Feature ID | Feature | Priority | Scope Description |
|---|---|---|---|
| MVP-RSK-001 | Candidate risk identification | MUST | Propose quality risks based on reviewed requirements, rules, optional features, and available evidence |
| MVP-RSK-002 | Risk description | MUST | Describe the potential event/condition and its possible quality consequence in reviewable language |
| MVP-RSK-003 | Risk-to-knowledge linkage | MUST | Link a candidate or accepted risk to relevant requirements, rules, features, or evidence |
| MVP-RSK-004 | Risk assessment fields | MUST | Capture rationale and agreed assessment attributes; numerical scoring method and scale require separate QA approval |
| MVP-RSK-005 | Risk review/disposition status | MUST | Distinguish candidate, accepted, rejected, deferred, needs-clarification, and out-of-scope risks |
| MVP-RSK-006 | Risk treatment-path classification | MUST | For accepted risks, record a reviewed treatment path and rationale so test-based eligibility is reproducible |
| MVP-RSK-007 | Detailed risk treatment and residual risk | COULD | Detailed mitigation plans, control implementation, residual-risk reassessment, and formal risk closure may be deferred; risk linkage alone must never imply mitigation |

**Risk review status and treatment path are separate dimensions.** The complete risk review/disposition states are `CANDIDATE`, `ACCEPTED`, `REJECTED`, `DEFERRED`, `NEEDS_CLARIFICATION`, and `OUT_OF_SCOPE`. Only a risk in `ACCEPTED` status may receive a treatment path, and every accepted risk must have exactly one reviewed treatment path before it is included in treatment-dependent reporting or metrics. The only treatment-path values are `TEST_BASED_ANALYSIS`, `DESIGN_OR_PROCESS_CONTROL`, `MONITORING_OR_OPERATIONAL_CONTROL`, and `RISK_ACCEPTANCE`. A non-accepted risk has no treatment path assigned. `DEFERRED`, `REJECTED`, `NEEDS_CLARIFICATION`, and `OUT_OF_SCOPE` are never treatment paths. A risk is eligible for the Risk-to-Test Traceability Rate only if it is accepted through independent review, is in scope for the reporting baseline, and has the `TEST_BASED_ANALYSIS` treatment path. The scoring scale remains a QA Domain Design decision.

### 6.7 Test Engineering

| Feature ID | Feature | Priority | Scope Description |
|---|---|---|---|
| MVP-TST-001 | Test scenario generation | MUST | Generate test scenarios from reviewed knowledge and accepted risks; candidate risks may be used only for explicitly exploratory drafts |
| MVP-TST-002 | Test case generation | MUST | Generate structured test cases with purpose, preconditions, steps, test data guidance, and expected results where applicable |
| MVP-TST-003 | Positive and negative coverage suggestions | MUST | Suggest relevant positive and negative test conditions when supported by the requirement |
| MVP-TST-004 | Boundary and decision-based techniques | SHOULD | Suggest boundary value, equivalence partitioning, decision table, or state transition techniques when appropriate |
| MVP-TST-005 | Test-to-requirement link | MUST | Link each applicable test artifact to one or more requirements or explain why it is exploratory/unmapped |
| MVP-TST-006 | Test-to-risk link | MUST | Link tests to relevant risks where applicable, without implying the risk has been mitigated |
| MVP-TST-007 | Test artifact review | MUST | Support draft, approved, rejected, and needs-revision states, with review independence recorded |
| MVP-TST-008 | Duplicate candidate detection | SHOULD | Identify potentially redundant test artifacts for reviewer consideration |
| MVP-TST-009 | Test data recommendations | SHOULD | Suggest non-sensitive test data characteristics; actual data provisioning is outside mandatory scope |
| MVP-TST-010 | Risk-status provenance propagation | MUST | Preserve whether a test draft originated from an accepted risk, candidate risk, or exploratory prompt; candidate-risk-derived tests remain provisional and do not count as accepted risk coverage until the risk, test, and relationship are separately reviewed and accepted |

### 6.8 Traceability and Coverage Reporting

| Feature ID | Feature | Priority | Scope Description |
|---|---|---|---|
| MVP-TRC-001 | Typed traceability relationships | MUST | Store explicit relationship type, source artifact, target artifact, provenance, applicable baseline context, and review status |
| MVP-TRC-002 | Requirement-to-test design traceability | MUST | Show which eligible, in-scope, testable requirements accepted through independent review have at least one independently approved linked test case through a relationship that is accepted after independent review by an authorized human reviewer distinct from its proposer |
| MVP-TRC-003 | Risk-to-test traceability | MUST | Show which accepted, independently reviewed, in-scope risks classified for test-based analysis have an independently approved linked test case through a relationship accepted after independent review by an authorized human reviewer distinct from its proposer |
| MVP-TRC-004 | Orphan and unlinked item reporting | MUST | Identify applicable requirements, risks, knowledge gaps, or tests without expected relationships |
| MVP-TRC-005 | Relationship review status and independence | MUST | Distinguish lifecycle status (`PROPOSED`, `ACCEPTED`, `REJECTED`, `SUPERSEDED`) from review-independence classification (`UNREVIEWED`, `SELF_REVIEWED`, `INDEPENDENTLY_REVIEWED`, `INDEPENDENCE_UNDETERMINED`); unknown/incomplete provenance remains visible and is excluded from metrics requiring independent review; acceptance and independent review must not be inferred from link existence |
| MVP-TRC-006 | Design traceability and inventory metrics | MUST | Calculate Test Design Traceability Rate and separately report full requirement inventory disposition and Requirement Inventory Review Completeness |
| MVP-TRC-007 | Execution coverage metrics | OUT | Not part of mandatory MVP because test execution is excluded |
| MVP-TRC-008 | Verification outcome metrics | OUT | Not part of mandatory MVP because execution and verification outcome workflows are excluded |

### 6.9 Reporting and Export

| Feature ID | Feature | Priority | Scope Description |
|---|---|---|---|
| MVP-RPT-001 | Project knowledge report | MUST | Summarize sources, extracted knowledge, human validation state, evidence source-link check status, knowledge gaps, and limitations |
| MVP-RPT-002 | Risk report | MUST | Summarize candidate and accepted risks, treatment paths, rationale, and relationships |
| MVP-RPT-003 | Test design report | MUST | Present scenarios, cases, approval/self-review states, originating risk status, and linked requirements/risks |
| MVP-RPT-004 | Traceability and inventory report | MUST | Show design traceability rates, full requirement inventory counts by disposition, unlinked artifacts, and denominator definitions |
| MVP-RPT-005 | Export | SHOULD | Provide at least one agreed machine-readable or human-readable export format; exact formats remain open |
| MVP-RPT-006 | Execution report | OUT | Deferred until controlled execution exists |
| MVP-RPT-007 | Feature inventory | SHOULD | Provide a candidate feature inventory only when optional feature identification is enabled; it is not a mandatory MVP output or acceptance gate |

### 6.10 AI Quality and Governance

| Feature ID | Feature | Priority | Scope Description |
|---|---|---|---|
| MVP-AIG-001 | Structured output validation | MUST | Validate generated artifacts against agreed schemas and required fields |
| MVP-AIG-002 | Unsupported claim handling | MUST | Flag missing source support, ambiguity, conflicts, and model uncertainty where applicable |
| MVP-AIG-003 | AI generation provenance | MUST | Preserve the AI/system producing actor, generation run/task reference, model/workflow version where available, initiation mode, identifiable human initiator where applicable, and relevant project/baseline context; support the review-independence rule in Section 6.5 |
| MVP-AIG-004 | Evaluation logging | SHOULD | Record evaluation outcomes for agreed test cases and review samples |
| MVP-AIG-005 | Agent orchestration | OUT | No requirement to use a multi-agent architecture; implementation approach remains open |

### 6.11 Security and Project Governance

| Feature ID | Feature | Priority | Scope Description |
|---|---|---|---|
| MVP-SEC-001 | Project-level access boundary | MUST | Prevent unauthorized access to project content under the approved MVP access model |
| MVP-SEC-002 | Reviewer authorization | MUST | Restrict approval actions to authenticated, authorized reviewers |
| MVP-SEC-003 | Audit trail for material actions | MUST | Record material content, approval, identity, and access-control events within the agreed MVP scope |
| MVP-SEC-004 | Secret handling | MUST | Do not expose credentials in ordinary reports, prompts, or evidence previews; actual application credential integration is not required for the document-led MVP |
| MVP-SEC-005 | Authorized discovery policy | OUT for mandatory MVP | Required before any live application discovery experiment; see Section 10 |
| MVP-SEC-006 | Enterprise SSO and advanced RBAC | COULD | Defer pending target customer and deployment decisions |
| MVP-SEC-007 | Authenticated identity and session management | MUST | Establish an authenticated user identity and controlled session lifecycle for project access, review decisions, and audit attribution; identity provider and implementation mechanism remain architecture decisions |


---

## 7. Input Scope

### 7.1 Mandatory Inputs

| Input ID | Input | Minimum Purpose |
|---|---|---|
| IN-MVP-01 | Project name or identifier | Establish project workspace |
| IN-MVP-02 | Target application identity | Establish what software is being analyzed |
| IN-MVP-03 | Application baseline context, if known | Identify target release/build or analysis context; unknown values must be explicit |
| IN-MVP-04 | At least one DOCX or text-based PDF source document | Provide source material for the mandatory document-led journey |
| IN-MVP-05 | Authenticated user identity | Attribute project access, contribution, review, and audit actions |
| IN-MVP-06 | Authorized reviewer | Validate material extracted knowledge and test artifacts |

**Mandatory source formats:** DOCX (`.docx`) and text-based PDF (`.pdf` with an extractable text layer). Image-only/scanned PDFs and encrypted/protected inputs that cannot be processed are unsupported for mandatory MVP acceptance; OCR is not required. Markdown (`.md`) and UTF-8 plain text (`.txt`) are optional formats only if included after feasibility testing.

**Format feasibility gate:** Before implementation authorization, test at least three representative, authorized fixtures for each mandatory format, covering (a) straightforward text/heading structure, (b) tables or structured content, and (c) longer multi-section documents. Record extraction success, locator quality, known limitations, and unsupported cases. The chosen formats are the proposed scope baseline; the technical feasibility gate remains open until evidence is recorded.

### 7.2 Optional Inputs

| Input ID | Input | Intended Use | MVP Status |
|---|---|---|---|
| IN-OPT-01 | OpenAPI specification | Enrich API and interface knowledge | Optional; SHOULD; exact versions remain open |
| IN-OPT-02 | Existing test cases | Compare, reuse, or identify gaps | Optional; COULD |
| IN-OPT-03 | Existing business process diagrams | Enrich process understanding | Optional; subject to format support |
| IN-OPT-04 | Existing defect reports | Provide historical risk context | Optional; later evaluation |
| IN-OPT-05 | Test data definitions | Support test data recommendations | Optional |
| IN-OPT-06 | Application URL | Controlled live discovery experiment | Optional; non-gating; requires a current Discovery Authorization Record |
| IN-OPT-07 | Markdown or UTF-8 plain text documents | Lightweight source ingestion | Optional; SHOULD, subject to feasibility test |

### 7.3 Inputs Not Assumed

The MVP must not assume that it has access to:

- Source code repositories.
- Production databases.
- Internal network services.
- Production credentials.
- Monitoring or observability platforms.
- Private APIs not supplied by an authorized user.
- Complete architecture documentation.

Absence of these inputs must not be represented as evidence that the corresponding software elements do not exist.

---

## 8. Output Scope

The mandatory MVP should produce the following reviewable outputs:

| Output ID | Output | Priority | Minimum Content |
|---|---|---|---|
| OUT-MVP-01 | Project source inventory | MUST | Source IDs, source revisions, types, application-baseline context, and processing status |
| OUT-MVP-02 | Evidence inventory | MUST | Evidence IDs, source-revision references, locators, provenance, and applicable baseline context |
| OUT-MVP-03 | Requirements catalog | MUST | Identified requirements, classification, source links, revisions, and review status |
| OUT-MVP-04 | Business rules catalog | MUST | Identified rules, evidence links, revisions, and review status |
| OUT-MVP-05 | Knowledge issues and gaps report | MUST | Ambiguities, conflicts, unsupported claims, unknowns/knowledge gaps, and unresolved questions |
| OUT-MVP-06 | Risk register | MUST | Candidate/accepted risks, review status, treatment path, rationale, and knowledge links |
| OUT-MVP-07 | Test scenario catalog | MUST | Scenarios, objectives, requirement/risk links, source risk status, and review state |
| OUT-MVP-08 | Test case catalog | MUST | Preconditions, steps, expected results, data guidance, provenance, links, and review state |
| OUT-MVP-09 | Traceability matrix | MUST | Accepted design relationships, provisional links, missing/unreviewed links, and version context |
| OUT-MVP-10 | MVP summary report | MUST | Sources, knowledge, risks, test design, traceability, inventory completeness, and limitations |
| OUT-MVP-11 | Feature inventory | SHOULD | Candidate feature inventory only when optional feature identification is enabled; non-gating |

The MVP does not produce an execution report unless a separate execution experiment is approved and clearly marked as outside the mandatory acceptance scope. No output may imply that a test was executed or a requirement verified without an execution record and verification evidence.

## 9. Core Relationship and Metric Scope

### 9.1 Required Conceptual Entities

The MVP domain model must distinguish at least:

- **Project/Application Baseline:** The named application release/build or analysis context to which project knowledge applies; unknown release/build details must be explicit.
- **Source:** The original information container or origin, such as a document or supplied API specification.
- **Source Revision:** A particular, identifiable revision of a Source from which evidence was extracted.
- **Artifact Revision:** A revision of a knowledge or test artifact under a stable artifact identity.
- **Evidence Item:** A specific excerpt, structured location, observation, or other supporting record associated with a source revision or event.
- **Knowledge Artifact / Claim:** A structured assertion such as a requirement, business rule, feature, or dependency.
- **Knowledge Gap:** A separately identifiable unknown, missing item, or unresolved question. A gap is not itself a verified claim about the software.
- **Risk:** A potential condition or event and its quality consequence, with review status and treatment-path classification.
- **Test Scenario:** A high-level verification idea or objective.
- **Test Case:** A sufficiently structured set of preconditions, steps, data guidance, and expected results.
- **Traceability Relationship:** A typed and reviewable link between two artifacts.
- **Review Record:** A record of a human review action, authenticated identity, decision, and independence status.

These are conceptual entities, not a finalized database schema. Detailed attributes, cardinalities, lifecycle states, and persistence design belong to Domain Design and System Architecture.

#### 9.1.1 Canonical Classification Dimensions and MVP Application

The canonical controlled-value definitions are maintained in **Master Plan Draft R3, Section 9**. The Product Charter Draft R3, Section 12, summarizes the same model. This Product Scope applies those values to the MVP. The value sets below must remain aligned across all three documents; any future change requires coordinated change control.

The dimensions are independent and must not be collapsed into a single status field.

**Information Origin** identifies where information came from. The MVP values are `DOCUMENT`, `APPLICATION_OBSERVATION`, `USER_PROVIDED`, `EXECUTION_RECORD`, and `SYSTEM_DERIVED`.

**Claim Basis** identifies how a claim is supported. The MVP values are `DIRECTLY_DOCUMENTED`, `DIRECTLY_OBSERVED`, `USER_ASSERTED`, `INFERRED`, and `MIXED_BASIS`.

**Validation Status** identifies the human review/validation lifecycle of a knowledge artifact. The MVP values are `UNREVIEWED`, `REVIEWED`, `REJECTED`, and `NEEDS_UPDATE`. `REVIEWED` means a designated reviewer examined the artifact and recorded a review action; it does not automatically mean accepted, factually correct, source-checked, or behaviorally verified. The MVP does not use a generic `VERIFIED` validation status.

**Evidence Source-Link Check Status** is a separate field attached to an Evidence Item or its source-link check record. Its values are `NOT_CHECKED`, `MATCHED`, `MISMATCHED`, and `INDETERMINATE`:

- `NOT_CHECKED`: no source-link check has been completed.
- `MATCHED`: the locator resolves to the identified source revision and the stored excerpt corresponds to the source content under the approved comparison/normalization rule.
- `MISMATCHED`: the locator resolves but the located content or source revision does not match the recorded evidence.
- `INDETERMINATE`: the source revision is unavailable, the locator cannot be resolved, or available information is insufficient to decide.

`MATCHED` validates only the evidence-to-source linkage and excerpt correspondence. It does not prove that the source itself is true, that an extracted claim is correct, or that the target application behaves as documented. A source-link check must record the source revision, locator, check method/rule, time, checker identity or process, and result. For a material evidence item, a mismatch must be surfaced and must not be silently treated as matched.

**Application-Behavior Verification** is outside the mandatory MVP because test execution is outside the MVP. It requires a later approved execution capability, a defined verification method, an execution record, and supporting result evidence. Neither `REVIEWED` nor `MATCHED` may be presented as proof of application-behavior verification.

**Knowledge State / Gap Handling** uses the canonical values `ACTIVE`, `UNKNOWN`, `CONFLICTED`, `SUPERSEDED`, and `RESOLVED`. In the MVP, unknown information must be represented as a separate Knowledge Gap/Open Question record, not as a claim with a verification status. Conflict must remain visible and must not be silently resolved by selecting one source.

Any model confidence or score is a separate optional attribute. It must not be treated as evidence, source-link validation, human review, or a calibrated probability unless calibration has been demonstrated for the relevant task and dataset.

### 9.2 Version Context and Required Relationship Types

#### 9.2.1 Separate Version Contexts

The MVP must distinguish three concepts:

1. **Project/Application Baseline:** The target application release, build, deployment/environment context, or named analysis baseline. If the exact release/build is unknown, the project must say so explicitly. Reports must not compare artifacts across unspecified baselines as though they were equivalent.
2. **Source Revision:** A particular uploaded/registered revision of a source file or specification. A later upload creates a distinct source revision; evidence remains bound to the revision from which it was extracted. Earlier source revisions must not be silently overwritten.
3. **Artifact Revision:** A revision of a knowledge or test artifact under a stable artifact identity. Material edits create a new artifact revision and preserve revision history.

These contexts are metadata/context associations, not a generic `Artifact → Artifact Version` traceability relationship. Evidence must retain its source-revision reference and relevant application-baseline context where known. Knowledge artifacts and test artifacts must retain their own revision history and applicable baseline context.

#### 9.2.2 Required Relationship Types

At minimum, the MVP must support the following relationship intentions:

| Relationship ID | From | To | Meaning |
|---|---|---|---|
| REL-01 | Evidence Item | Source Revision | Evidence originates from or is located within a specific source revision |
| REL-02 | Knowledge Artifact | Evidence Item | Evidence supports the knowledge artifact/claim |
| REL-03 | Risk | Requirement / Business Rule / Feature | The risk is associated with relevant software knowledge |
| REL-04 | Test Scenario / Test Case | Requirement | The test is intended to address a requirement |
| REL-05 | Test Scenario / Test Case | Risk | The test is intended to examine a risk |
| REL-06 | Test Case | Test Scenario | The case instantiates or supports a scenario |

**Relationship proposal and independent acceptance rule:** Each relationship must record its producing/proposing actor, initiation mode, identifiable human initiator where applicable, proposal time, review status, reviewer identity, review time, and applicable baseline context. Use the same provenance fields and `review_independence_classification` values defined in Section 6.5. A relationship counts as accepted after independent review for a primary traceability metric only when an authorized human reviewer accepts it and is distinct from every applicable human creator/proposer and identifiable human initiator. For AI/system-generated relationships in the MVP, record the AI/system actor and `generation_run_id`, record the authenticated human initiator in `initiated_by_user_id`, and require the reviewer to be a different user for independent review. Scheduled, event-driven, and externally triggered relationship generation are outside MVP scope. If any required MVP initiator identity or other provenance is unknown/incomplete, classify independence as `INDEPENDENCE_UNDETERMINED` and exclude the relationship from metrics requiring independent review. A later release that enables non-human triggers must additionally record `workflow_owner_user_id`, `trigger_definition_id`, `trigger_definition_revision`, `workflow_configuration_revision`, `material_configuration_author_user_ids`, and `last_material_configuration_change_at` / `last_material_configuration_change_by_user_id` before such relationships can qualify for independent review. The reviewer must be distinct from those human contributors; overlap is self-review and incomplete provenance is undetermined. Store relationship lifecycle status (`PROPOSED`, `ACCEPTED`, `REJECTED`, or `SUPERSEDED`) separately from review-independence classification (`UNREVIEWED`, `SELF_REVIEWED`, `INDEPENDENTLY_REVIEWED`, or `INDEPENDENCE_UNDETERMINED`). A relationship's acceptance does not approve either linked artifact; each artifact must independently meet its own review requirement. Self-reviewed, undetermined, or provisional relationships remain visible but are excluded from metrics requiring independent relationship review.

The previous `REL-07 Artifact → Artifact Version` relationship is removed. Version context is represented through explicit baseline, source-revision, and artifact-revision attributes/associations, with detailed modeling deferred to Domain Design.

A relationship may be proposed, accepted, rejected, or superseded. The exact lifecycle and allowed transitions must be validated during Domain Design. Link existence alone never establishes correctness or coverage.

### 9.3 Test Design Traceability Rate

This metric measures design linkage only; it does not measure test execution or prove that a requirement has been verified.

**Formula:**

`(Number of eligible, validated, in-scope testable requirements with at least one approved test case connected by an accepted relationship / Total number of eligible, validated, in-scope testable requirements) × 100`

A requirement counts in the denominator only when its disposition is accepted through independent review, it is classified as in-scope and testable, and it applies to the reporting Project/Application Baseline.

A requirement counts in the numerator only when all of the following conditions are met:

- The requirement is accepted through independent review under the creator/initiator/reviewer provenance rule in Section 6.5; where AI/system generated, the human initiator is recorded and the reviewer must be distinct from that initiator.
- The linked test case is approved through independent review under the creator/initiator/reviewer provenance rule in Section 6.5; where AI/system generated, the human initiator is recorded and the reviewer must be distinct from that initiator.
- The requirement-to-test relationship has lifecycle status `ACCEPTED` and review-independence classification `INDEPENDENTLY_REVIEWED`, based on acceptance by an authenticated, authorized human reviewer distinct from the relationship proposer, under Section 9.2.2.
- The requirement, test case, and relationship apply to the reporting Project/Application Baseline.
- Each artifact revision and review record used in the calculation is identifiable and reproducible.

Self-reviewed, provisionally linked, rejected, conflicted, or otherwise unaccepted items remain visible in the full inventory but are excluded from the primary numerator and from any denominator requiring independent acceptance. Reports must show these excluded populations separately.

The denominator includes only requirements that are in scope, classified as testable, and accepted through independent review for the reporting context. Self-reviewed requirements remain visible in the full inventory but are not treated as independently validated members of the primary metric population. The metric must be accompanied by the complete requirement inventory breakdown below. It must never be shown alone as an overall completeness measure.

### 9.4 Requirement Inventory Review Completeness and Population Breakdown

**Requirement Inventory Review Completeness** measures the proportion of all identified requirement artifacts that have a recorded terminal disposition with the required decision metadata. It measures inventory review progress, not correctness, independent validation, or test coverage.

**Formula:**

`(Number of identified requirement artifacts with a recorded terminal disposition, authenticated reviewer, decision timestamp, and required rationale where applicable / Total number of identified requirement artifacts in the reporting baseline) × 100`

A terminal disposition may include: accepted as in-scope/testable, accepted as non-testable with rationale, rejected with rationale, duplicate, superseded, or out-of-scope with rationale. Unreviewed, unresolved, or conflicted items do not count as disposition-complete. A disposition may count as review-progress complete even when it is self-reviewed or its review-independence classification is undetermined, but those categories must be explicitly separated and must never be presented as independently reviewed.

**Mandatory review-independence breakdown:** Every requirement inventory report must show counts for:

- Independently reviewed terminal dispositions (`INDEPENDENTLY_REVIEWED`).
- Self-reviewed terminal dispositions (`SELF_REVIEWED`).
- Terminal dispositions whose independence is undetermined (`INDEPENDENCE_UNDETERMINED`).
- Unreviewed requirements.
- Unresolved or conflicted requirements.
- Any other non-terminal state, with its defined category and count.

For the terminal-disposition population, the report must also show the share of terminal dispositions in each review-independence category:

- **Independent Review Share:** `Independently reviewed terminal dispositions / Total terminal dispositions × 100`.
- **Self-Review Share:** `Self-reviewed terminal dispositions / Total terminal dispositions × 100`.
- **Independence Undetermined Share:** `Terminal dispositions with undetermined independence / Total terminal dispositions × 100`.

These shares describe the composition of recorded terminal dispositions; they are not substitutes for Requirement Inventory Review Completeness. If there are no terminal dispositions, these shares must be reported as `Not Applicable`.

The full inventory report must also include, at minimum:

- Total identified requirement artifacts.
- Accepted in-scope testable requirements.
- Accepted non-testable requirements and rationale.
- Rejected requirements and rationale.
- Duplicate and superseded requirements.
- Out-of-scope requirements and rationale.
- Unreviewed requirements.
- Conflicted or unresolved requirements.
- Independently reviewed, self-reviewed, and independence-undetermined disposition counts.
- The exact baseline, filters, population, numerator, and denominator used for every reported metric.

Requirement Inventory Review Completeness must be displayed alongside the independence breakdown. It must not be labelled or interpreted as independent-review completeness. A high Test Design Traceability Rate with low inventory completeness or a low Independent Review Share must be visibly reported as limited/incomplete inventory review or reviewer independence, not as broad requirement coverage. If a denominator is zero or undefined, report `Not Applicable` rather than 0% or 100%.

### 9.5 Risk Disposition and Test-Based Eligibility

Risk review/disposition status and risk treatment path are separate dimensions and must use separate fields and controlled value sets.

**Risk review/disposition status** identifies the decision state of a risk. The complete proposed values are:

- `CANDIDATE` — proposed by analysis or a user but not yet accepted.
- `ACCEPTED` — reviewed and accepted as an in-scope risk for the stated baseline.
- `REJECTED` — reviewed and rejected, with rationale.
- `DEFERRED` — decision intentionally postponed, with reason and revisit condition where known.
- `NEEDS_CLARIFICATION` — insufficient or conflicting information prevents a decision.
- `OUT_OF_SCOPE` — explicitly excluded from the current project/application baseline, with rationale.

**Risk treatment path** records the chosen response for an accepted risk. The only permitted values are:

- `TEST_BASED_ANALYSIS` — the risk is to be examined through test design and, in a later execution-capable release, potentially through test execution. This path does not itself mean that the risk has been mitigated.
- `DESIGN_OR_PROCESS_CONTROL` — the risk is to be addressed through a design, process, or preventive control.
- `MONITORING_OR_OPERATIONAL_CONTROL` — the risk is to be addressed or managed through monitoring or operational controls.
- `RISK_ACCEPTANCE` — the authorized decision-maker accepts the exposure without claiming that it has been reduced. This treatment path is distinct from the `ACCEPTED` review/disposition status, which means the risk has been accepted into the in-scope risk register.

**Assignment rule:** A risk may receive a treatment path only after it reaches `ACCEPTED` status. Every accepted risk must have exactly one treatment path and a recorded rationale before it is included in treatment-dependent reports or metrics. Risks in `CANDIDATE`, `REJECTED`, `DEFERRED`, `NEEDS_CLARIFICATION`, or `OUT_OF_SCOPE` status must have no treatment path assigned. These status values must never be stored or displayed as treatment-path values.

A risk is eligible for the Risk-to-Test Traceability Rate only when it is `ACCEPTED` through independent review under the creator/initiator/reviewer provenance rule in Section 6.5, is in scope for the reporting Project/Application Baseline, and has the `TEST_BASED_ANALYSIS` treatment path. Self-reviewed risk decisions are displayed separately and are excluded from the primary metric population until independently reviewed. A risk assigned to another treatment path is not eligible for the Risk-to-Test denominator. The risk scoring scale and thresholds remain subject to QA Domain Design and must not be invented by this Product Scope.
### 9.6 Risk-to-Test Traceability Rate

This metric measures whether accepted, in-scope risks assigned to test-based analysis have at least one independently reviewed and accepted test-design relationship. It measures traceability of test design only. It does not measure test execution, treatment effectiveness, risk reduction, or mitigation.

**Denominator:** The number of risks that are all of the following:

- `ACCEPTED` through independent review under the creator/initiator/reviewer provenance rule in Section 6.5; where AI/system generated, the human initiator is recorded and the reviewer must be distinct from that initiator.
- In scope for the reporting Project/Application Baseline.
- Assigned exactly one `TEST_BASED_ANALYSIS` treatment path with recorded rationale.

**Numerator:** The subset of denominator risks for which at least one linked test case satisfies every condition below:

- The test case is approved through independent review under the creator/initiator/reviewer provenance rule in Section 6.5; where AI/system generated, the human initiator is recorded and the reviewer must be distinct from that initiator.
- The risk-to-test relationship has lifecycle status `ACCEPTED` and review-independence classification `INDEPENDENTLY_REVIEWED`, based on acceptance by an authenticated, authorized human reviewer distinct from the relationship proposer, in accordance with Section 9.2.2.
- The risk, test case, relationship, and relevant artifact revisions apply to the same reporting Project/Application Baseline.
- The test case retains provenance showing that it addresses the accepted risk and was not merely generated from an unaccepted candidate-risk draft.

**Formula:**

`(Number of eligible risks with at least one independently approved test case and accepted risk-to-test relationship classified as `INDEPENDENTLY_REVIEWED` / Total number of eligible accepted risks assigned to TEST_BASED_ANALYSIS) × 100`

Each risk is counted at most once in the numerator, even if it has multiple qualifying test cases. Candidate, rejected, deferred, needs-clarification, out-of-scope, and risks assigned to non-test treatment paths must be reported separately and excluded from the denominator with their counts and reasons. Candidate-risk-derived exploratory tests remain provisional and do not count in the numerator. If a candidate risk is later accepted and assigned to `TEST_BASED_ANALYSIS`, the risk decision, test-case approval, and relationship acceptance must each satisfy the applicable independent-review rule before the risk can count.

If a denominator is zero or undefined, report `Not Applicable`, not 0% or 100%. The report must provide the exact baseline, filters, population counts, and review records used in the calculation.

A risk must not be marked mitigated, reduced, or closed merely because a linked test case exists or the Risk-to-Test Traceability Rate is high.
### 9.7 Execution Coverage and Verification Outcomes

Execution coverage, pass/fail results, blocked outcomes, and verification conclusions are outside mandatory MVP scope. They must be defined in a later release scope after controlled execution capabilities and result semantics have been designed and approved.

---

## 10. Optional Application Discovery Experiment

### 10.1 Purpose

A limited application URL discovery experiment may be considered to evaluate whether permitted browser observations can enrich the document-led knowledge model. This experiment is not required for MVP acceptance and must not delay the mandatory document-led journey.

### 10.2 Preconditions and Discovery Authorization Record

Before any live application discovery, all of the following must be established:

- Written authorization from the application owner or authorized representative.
- Explicit allowlist of target domains and permitted paths where applicable.
- Named environment and confirmation that it is suitable for the experiment.
- Defined read-only behavior and prohibited actions.
- Defined rate, concurrency, and duration limits.
- Restricted handling of credentials and session information.
- Network destination controls, including redirect and private-network protections as required by the security design.
- Logging, stop conditions, and an identified operator.
- Security review of the proposed experiment.
- A recorded, current, scope-specific **Discovery Authorization Record** approved before execution.

The Discovery Authorization Record must include, at minimum:

- Authorization record ID.
- Application owner/authorizing representative and approval reference.
- Requesting operator and responsible execution owner.
- Target application, exact domains/paths, and environment.
- Allowed actions and explicitly prohibited actions.
- Start time, expiry time, and validity period.
- Rate, concurrency, and duration limits.
- Credential/session handling boundaries.
- Network restrictions and redirect policy reference.
- Stop conditions and emergency stop contact/process.
- Security review reference.
- Approval status, approver identity, and revocation/closure status.

No discovery experiment may start without an approved and current record. Expired, revoked, or scope-mismatched authorization is invalid.

### 10.3 Experiment Boundaries

The experiment must not:

- Bypass authentication or authorization controls.
- Attempt privilege escalation.
- Submit transactions or perform state-changing actions unless separately and explicitly authorized.
- Perform destructive, load, fuzzing, or vulnerability testing.
- Explore unrelated domains or network destinations.
- Treat inaccessible areas as nonexistent.
- Claim complete application discovery from limited observations.

### 10.4 Experiment Result

The experiment may produce a limited observation report describing what was accessed, what was observed, what evidence was captured, what was not accessible, and what limitations remain. Results must be clearly labeled as experimental and must not alter mandatory MVP acceptance results.

---

## 11. Explicit MVP Exclusions

The following are outside the mandatory MVP scope:

| Exclusion ID | Capability | Reason / Boundary |
|---|---|---|
| EX-001 | Full autonomous UI test execution | Requires a separately designed and authorized execution capability |
| EX-002 | Full API test execution | Requires execution, environment, and result semantics not needed to validate MVP hypothesis |
| EX-003 | Unrestricted browser crawling | Security, authorization, and scope risks |
| EX-004 | Production environment testing | Not permitted by default; separate authorization and controls required |
| EX-005 | Destructive or state-changing testing | Requires explicit policy and execution safeguards |
| EX-006 | Database write access | Not required for the document-led MVP |
| EX-007 | Source code analysis | Not assumed as an MVP input |
| EX-008 | Complete architecture reconstruction | Cannot be justified from limited inputs and observations |
| EX-009 | Automatic defect submission or closure | Requires workflow integration and human authority decisions |
| EX-010 | Automatic production changes or remediation | Outside product and operational boundary |
| EX-011 | Advanced automation framework generation | Later capability, dependent on validated test design and execution needs |
| EX-012 | Enterprise integration ecosystem | Prioritization depends on customer discovery |
| EX-013 | Advanced multi-tenancy and enterprise SSO | Depends on target customer and deployment decisions |
| EX-014 | Native desktop application | Web-first direction; no desktop requirement established |
| EX-015 | Mandatory multi-agent architecture | Agent topology is an architectural option, not a product requirement |
| EX-016 | Execution coverage and verification outcome claims | No mandatory execution capability in MVP |

---

## 12. Product Quality and Cross-Cutting Scope

The following quality attributes are in scope as requirements topics, but their detailed targets and design controls must be specified later.

| Quality Area | MVP Scope Expectation | Detailed Definition |
|---|---|---|
| Security | Authenticated identity/session, project boundary, reviewer authorization, protected secrets, auditability | Security Requirements and Architecture |
| Privacy and data handling | Minimize sensitive data; reversible archive may be scoped, but permanent deletion and retention guarantees are excluded until policy is approved | Data Governance Decision and NFRs |
| Reliability | Processing failures and partial extraction are visible; no silent success | NFRs and verification plan |
| Usability | Users can inspect sources, review artifacts, and understand traceability gaps | UX requirements and usability validation |
| Performance | Define acceptable processing and interaction targets after representative workload selection | NFRs and baseline measurement |
| Scalability | No enterprise-scale commitment in MVP; identify constraints and assumptions | Architecture and deployment evaluation |
| Maintainability | Stable identifiers, separate application/source/artifact revision context, and change history | Domain and architecture design |
| Observability | Material processing failures and actions can be diagnosed | Operational design |
| AI quality | Structured validation, source support, uncertainty, and human review | AI Evaluation Framework |
| Accessibility | User-facing requirements to be identified during UX design | UX/NFR specification |

No numeric service-level, performance, availability, or scalability targets are approved by this document.

---

## 13. MVP Acceptance Criteria

The MVP may be considered ready for acceptance evaluation only when the following conditions can be demonstrated in a controlled pilot.

| Acceptance ID | Criterion | Evidence Required |
|---|---|---|
| AC-001 | A user can create a project and record target application/application-baseline context, including an explicit unknown state where release/build information is unavailable | Demonstration and project record |
| AC-002 | A user can upload DOCX and text-based PDF sources; both mandatory formats are covered by representative fixture tests | Source samples, fixture matrix, and ingestion results |
| AC-003 | Processing status and failure/partial-extraction/unsupported-input states are distinguishable | Processing records and test results |
| AC-004 | Extracted evidence can be navigated to its originating source revision and source location | Source/evidence inspection demonstration |
| AC-005 | The platform can produce structured requirement and business-rule drafts from the agreed evaluation set | Evaluation report and sample outputs |
| AC-006 | Knowledge artifacts use the canonical information-origin, claim-basis, validation-status, and knowledge-state dimensions; MVP validation status contains no generic `VERIFIED` value; source-link check status is separate and application-behavior verification is out of MVP | Schema/UI inspection and test evidence |
| AC-007 | A reviewer can correct, approve, reject, or mark an artifact unresolved; producing actor, initiation mode, identifiable human initiator where applicable, reviewer identity, and review-independence classification are recorded | Workflow demonstration and audit/provenance record |
| AC-008 | Candidate risks can be linked to relevant knowledge; accepted risks have an explicit treatment path and rationale | Risk register and relationship evidence |
| AC-009 | The platform can generate structured test scenarios and test cases from selected reviewed knowledge and preserves originating risk status | Sample artifacts and review results |
| AC-010 | Requirements and test cases counted in primary traceability metrics satisfy the creator/initiator/reviewer independence rule in Section 6.5; relationships have lifecycle status `ACCEPTED` and classification `INDEPENDENTLY_REVIEWED`, with the authorized reviewer distinct from every applicable human proposer/initiator | Traceability matrix, producer/initiator/proposer identities, generation run references, reviewer identities, timestamps, and accepted relationship records |
| AC-011 | Unlinked and unresolved requirements/risks/knowledge gaps are visible in reports | Gap and inventory report |
| AC-012 | Test Design Traceability Rate uses an explicit eligible population and denominator and is accompanied by full requirement inventory counts | Metric definition and reproducible calculation |
| AC-013 | Risk-to-Test Traceability is limited to independently accepted, in-scope risks assigned exactly one `TEST_BASED_ANALYSIS` path; risk and test artifacts satisfy the creator/initiator/reviewer independence rule, and risk-to-test relationships satisfy the relationship independence rule; the metric is not represented as risk mitigation | Report wording, disposition, treatment path, producer/initiator/reviewer records, relationship review records, independence classifications, and reproducible metric calculation |
| AC-014 | Reports clearly distinguish draft, self-reviewed, independently reviewed, approved, rejected, conflicted, unresolved, and superseded artifacts as applicable | Report samples and state checks |
| AC-015 | The product does not claim that test cases were executed or application behavior/requirements were behaviorally verified when no execution occurred; `MATCHED` evidence source-link status is not presented as behavioral verification | Negative-claim review and report inspection |
| AC-016 | Project and reviewer access boundaries work according to the approved MVP security model and actions are attributable to authenticated identities | Authentication/access-control test evidence and audit records |
| AC-017 | Known limitations, unsupported inputs, and unresolved conflicts are visible | Limitation report and sample cases |
| AC-018 | Pilot results are compared with an agreed baseline and evaluation rubric | Pilot evaluation report |
| AC-019 | If optional feature identification is included, candidate features are evidence-linked and reported as optional enrichment; absence of a feature inventory does not fail core MVP acceptance | Feature inventory sample or explicit scope-deferment record |
| AC-020 | Project archival, if implemented, is reversible and does not imply permanent deletion or retention guarantees | Archive/restore demonstration and data-handling statement |
| AC-021 | Self-reviewed artifacts/relationships and records with `INDEPENDENCE_UNDETERMINED` are visibly distinguished and excluded from metrics requiring independent review until provenance is resolved and a qualifying independent review/acceptance is recorded | Report sample and metric test |
| AC-022 | Any optional discovery experiment has a current approved Discovery Authorization Record before execution | Authorization record and experiment audit trail |
| AC-023 | Risk disposition states and treatment paths are stored separately; only `ACCEPTED` risks have exactly one permitted treatment path, and non-accepted risks have no treatment path | Risk records, controlled-value validation, and report checks |
| AC-024 | Every material AI/system-generated artifact records the producing actor, initiation mode, identifiable human initiator where applicable, and generation run/task reference; a user who initiated generation cannot have their review counted as independent | Provenance record and test showing same-user initiation/review is labelled `SELF_REVIEWED`, while a distinct authorized reviewer may qualify as independent |
| AC-025 | Where MVP human-initiator provenance is unknown or incomplete, review independence is classified `INDEPENDENCE_UNDETERMINED` and excluded from metrics requiring independent review; scheduled, event-driven, and externally triggered generation cannot be enabled in MVP | Workflow tests for missing human initiator and configuration/scope validation proving non-human triggers are unavailable |
| AC-026 | Requirement Inventory Review Completeness reports self-reviewed, independently reviewed, and independence-undetermined terminal dispositions separately, including counts and defined shares | Report example, reconciled population counts, formula tests, and zero-denominator handling |
| AC-027 | Any DOCX/PDF feasibility spike is separately authorized in writing before execution and is not treated as implementation authorization | Approved spike brief with scope, owner, time box, fixtures, tools, data approvals, stop conditions, and named authorities |
| AC-028 | The DOCX/PDF feasibility rubric is approved before execution; each format receives a per-format `PASS`, `PASS_WITH_APPROVED_LIMITATIONS`, `FAIL`, or `INCONCLUSIVE` outcome based on fixture-level evidence, pre-registered locator checks, and critical failure rules | Pre-registered fixture manifest/rubric, per-fixture and per-locator results, per-format outcome, signed go/no-go, and any scope change record |
| AC-029 | Relationship-independence classification supports all four values, including `INDEPENDENCE_UNDETERMINED`; unknown/incomplete provenance remains visible and is excluded from metrics requiring independent review | Controlled-value/schema validation, workflow example, and metric exclusion test |
| AC-030 | MVP AI/system-generated material artifacts are traceable to an authenticated human initiation; scheduled, event-driven, and externally triggered generation are excluded; any later activation requires workflow owner, trigger/workflow revision, material configuration authors, and latest material-change actor/time provenance; an overlapping reviewer is self-review and missing provenance is undetermined | Workflow configuration inspection, provenance record, independence-decision test, and scope/policy test |
| AC-031 | Every DOCX/PDF feasibility fixture has a pre-registered locator check set: critical locators are exhaustive and non-critical locators are exhaustive or selected by an exact frozen list/reproducible rule and seed; no post-hoc sample selection is allowed | QA-approved manifest, manifest hash/version, per-locator result ledger, and reproducibility check |
| AC-032 | Evidence source-link status is separate from knowledge review status; `MATCHED` confirms only locator/source-revision/excerpt correspondence and never implies source truth or application-behavior verification | Data/UI inspection and negative-reporting tests |

### 13.1 Source Format Feasibility Evidence and Pre-Implementation Spike

DOCX and text-based PDF are proposed mandatory source formats, but they must not be treated as implementation-ready commitments until each format passes a separately authorized feasibility spike. The spike is a bounded, non-production feasibility activity; it is not authorization for product implementation, production code development, production deployment, or live application discovery.

#### 13.1.1 Separate Feasibility Spike Authorization

Before the spike begins, a written **Source Format Feasibility Spike Brief** must be approved. At minimum, the brief must state:

- Objective and exact question being evaluated.
- Formats and in-scope extraction capabilities being tested.
- Named owner, operators, and decision authorities.
- Time box, resource/cost limit, and completion date.
- Approved test environment and permitted tools/libraries.
- Fixture inventory, fixture provenance, and authorization to use each fixture.
- Expected extraction output and source-locator ground truth for each fixture.
- Data handling, retention, access, and cleanup rules.
- Prohibited activities and stop conditions.
- Pass/fail rubric and decision route defined below.

The authorization route is separate from implementation authorization:

1. **Product Owner or Executive Sponsor:** approves the purpose, scope, time box, and cost/resource ceiling.
2. **Technical Authority:** approves the temporary technical approach, tools, environment, and operational constraints.
3. **QA Authority:** approves the fixture matrix, expected outputs, locator ground truth, and pass/fail rubric before execution.
4. **Security/Privacy Authority:** must approve where customer, personal, confidential, licensed, external, or network-accessed data/tools are involved; otherwise the brief must document why that approval is not applicable.
5. **Assigned Spike Owner:** executes only the approved activities and records results.

The named individuals and their authority must be recorded before work starts. A general project or implementation approval does not substitute for this spike-specific authorization. The spike may use disposable scripts or temporary tooling only within the approved brief; it must not create production components or silently expand into MVP implementation.

#### 13.1.2 Fixture Matrix

Use at least three authorized representative fixtures per mandatory format. For each format, the fixture set must include:

- A straightforward document with text and heading structure.
- A document containing tables or other agreed structured content.
- A longer multi-section document that exercises navigation and source-location handling.

For each fixture, QA must approve a ground-truth manifest before execution. The manifest must identify the in-scope text/structures expected to be extracted, the complete list of critical expected source locators, and either (a) the complete list of non-critical locators to be checked or (b) a reproducible non-critical sampling rule that records the population, sampling method, sample size/floor, and fixed seed where the method is randomized. The manifest must also list deliberately unsupported content and expected handling. The locator check set and selection rule must be frozen before the extraction run; reviewers may not choose or replace sample items after seeing results. Fixture versions and cryptographic hashes or an equivalent stable integrity reference must be recorded so that results are reproducible.

#### 13.1.3 Pre-Registered Pass/Fail Rubric

Each format is evaluated independently. Before the spike runs, the brief must freeze the expected outputs and classify checks as critical or non-critical. At minimum, every fixture must be assessed for:

1. **Supported text completeness:** all agreed in-scope, machine-readable text segments in the fixture are extracted, or any omission is explicitly identified as partial/unsupported. There must be no unexplained omission of an expected critical segment.
2. **Structure handling:** required heading, paragraph, and table structures are preserved to the level specified in the fixture manifest; unsupported structure is clearly reported rather than silently flattened where that would change meaning.
3. **Source-locator correctness:** every pre-registered critical locator is checked exhaustively. Every non-critical locator is checked if the manifest selected exhaustive checking; otherwise, only the exact pre-registered sample (or sample generated by the frozen method and seed) is used. For every checked locator, record expected location, observed location, expected excerpt or match criterion, observed excerpt/result, source revision, and `MATCHED`, `MISMATCHED`, or `INDETERMINATE` outcome. No post-hoc sample substitution is permitted. Locators must be reproducible by a reviewer against the original fixture.
4. **Partial/unsupported state handling:** encrypted, malformed, image-only, unsupported, or partially extracted content is reported with the correct state and reason where applicable.
5. **No silent failure:** silent truncation, false-success status, misattributed source location, or presentation of missing content as successfully extracted is a critical failure.
6. **Repeatability and auditability:** input fixture identity, tool/version/configuration, run ID, results, errors, and limitations are recorded sufficiently to repeat and audit the result.

A format-level outcome must use one of these controlled values:

- `PASS` — all critical checks pass for all required fixtures; any non-critical differences remain within the pre-approved rubric.
- `PASS_WITH_APPROVED_LIMITATIONS` — all critical checks pass, and each remaining limitation is documented, explicitly excluded or bounded in scope, and accepted in writing by the Product Owner, QA Authority, and Technical Authority before the format is kept in the mandatory baseline.
- `FAIL` — at least one critical check fails, including silent truncation, false-success reporting, materially incorrect source locators, or failure to distinguish partial/unsupported extraction.
- `INCONCLUSIVE` — the fixture set, expected outputs, environment, or recorded evidence is insufficient to make a reproducible decision.

A numerical threshold may be added in the evaluation plan where appropriate, but it must be approved before the spike and cannot override a critical failure. `INCONCLUSIVE` is not a pass. A format with `FAIL` or `INCONCLUSIVE` must not be treated as validated or mandatory for implementation.

#### 13.1.4 Go/No-Go and Scope Consequences

The spike report must provide a result for each format separately, the per-fixture evidence, deviations, limitations, and a signed go/no-go decision. The Product Owner, QA Authority, and Technical Authority accept the result; Security/Privacy approval is also required where applicable to the data or tooling.

- If both DOCX and text-based PDF receive `PASS` or `PASS_WITH_APPROVED_LIMITATIONS`, the proposed mandatory baseline may proceed to implementation planning, subject to all other gates.
- If one format receives `FAIL` or `INCONCLUSIVE`, that format must be removed from or downgraded within the mandatory MVP baseline through formal scope change and re-approval. The other format may proceed only if its own result passes.
- If neither format passes, the source-ingestion scope must be reconsidered and the Product Scope re-approved before implementation authorization.

No feasibility result is assumed by this document. The spike remains `NOT AUTHORIZED` until its separate brief and approvals are recorded.

### 13.2 Acceptance Thresholds

Numerical thresholds for extraction accuracy, reviewer acceptance, traceability quality, processing performance, and cost are not set in this document. They must be established in the Product Evaluation Framework before the pilot acceptance decision.

Passing the functional demonstrations without meeting the approved evaluation thresholds is not sufficient for a successful MVP outcome.

### 13.3 Acceptance Decision

The MVP acceptance decision must record:

- Evaluated product version.
- Pilot project/application baseline context.
- Data and evaluation set used, including source format and fixture coverage.
- Acceptance criteria results.
- Metric values and limitations, including full inventory dispositions.
- Open defects and risks.
- Self-review versus independent-review limitations.
- Accepted deviations, if any.
- Decision authority and approval date.

## 14. MVP Entry Criteria and Dependencies

### 14.1 Entry Criteria

Before MVP implementation is authorized, at minimum:

- Master Plan and Product Charter have approved baselines.
- This Product Scope has been reviewed and approved.
- Mandatory functional requirements and acceptance criteria are defined.
- Critical security and data handling requirements are defined.
- A separately authorized, non-production DOCX/text-based PDF feasibility spike has been completed under Section 13.1; its written brief and approvals are retained, and each format retained as mandatory has a `PASS` or `PASS_WITH_APPROVED_LIMITATIONS` result. The spike authorization is not implementation authorization.
- Conceptual domain entities, separate application/source/artifact revision contexts, Knowledge Gap handling, risk dispositions, and relationship semantics are agreed.
- AI output evaluation approach is defined.
- A representative pilot application and authorized source set are identified, or an approved synthetic evaluation set is available. The evaluation set includes representative DOCX and text-based PDF fixtures.
- Development and operational ownership is assigned.
- Architecture and implementation authorization gates have been passed.

### 14.2 Key Dependencies

| Dependency ID | Dependency | Why It Matters | Status |
|---|---|---|---|
| DEP-01 | Separately authorized DOCX/text-based PDF feasibility spike, pre-registered fixture manifests, pass/fail rubric, and per-format decision | Confirms the bounded mandatory ingestion baseline without authorizing product implementation | OPEN — SPIKE BRIEF AND AUTHORIZATION REQUIRED |
| DEP-02 | Representative source documents | Required for realistic evaluation | OPEN |
| DEP-03 | QA reviewer availability | Required for human validation and evaluation | OPEN |
| DEP-04 | Domain glossary | Required for consistent extraction and artifact semantics | OPEN |
| DEP-05 | Evidence/traceability and version-context conceptual model | Required for reliable relationships, source revisions, artifact revisions, and coverage | PROPOSED IN R3 — DOMAIN VALIDATION REQUIRED |
| DEP-06 | AI evaluation framework | Required to assess output quality | OPEN |
| DEP-07 | Security, authenticated identity/session, review-independence, and data governance decisions | Required for safe access, attributable review, and project data processing | OPEN — SECURITY REQUIREMENTS REQUIRED |
| DEP-08 | Architecture and technology evaluation | Required before implementation design is frozen | OPEN |
| DEP-09 | Baseline workflow measurement | Required to substantiate productivity claims | OPEN |

---

## 15. Assumptions and Constraints

### 15.1 Assumptions

| ID | Assumption | Status |
|---|---|---|
| AS-PS-01 | A document-led journey can demonstrate the central product thesis | TO VALIDATE |
| AS-PS-02 | A representative set of authorized source documents can be obtained | UNVERIFIED |
| AS-PS-03 | A qualified QA reviewer can evaluate generated artifacts | UNVERIFIED |
| AS-PS-04 | OpenAPI input may improve value but is not essential for every MVP project | PROPOSED |
| AS-PS-05 | A web-first interface can support the initial workflows | AGREED DIRECTION |
| AS-PS-06 | MVP can validate value without live application discovery or test execution | TO VALIDATE |
| AS-PS-07 | Numeric evaluation thresholds can be established after baseline and dataset definition | PROPOSED |

### 15.2 Constraints

- No unrestricted discovery or execution.
- No production access by default.
- No assumption of source-code or database access.
- No claims of complete application understanding.
- No claims of test execution without execution records.
- No claims of risk mitigation based solely on test linkage.
- No unreviewed AI output presented as approved knowledge.
- No technology or deployment commitment without separate decision.
- No scope expansion without documented impact analysis and approval.

---

## 16. Scope Change Control

Any request to add, remove, or materially alter an MVP feature must include:

- Change Request ID and requester.
- Business/user problem addressed.
- Proposed feature and intended outcome.
- Which acceptance criterion or product objective it supports.
- Complexity and dependency assessment.
- Security and data impact.
- Evaluation impact.
- Schedule and cost impact, once estimates exist.
- Recommendation and approval decision.

A feature may be added to the long-term vision without being added to the MVP. An optional experiment may not become an acceptance dependency without formal scope approval.

---

## 17. Scope Decisions and Open Questions

### 17.1 Proposed Scope Decisions Established Across Draft R3–R5

The following decisions establish a bounded scope baseline for review. They become binding only when this Product Scope is formally approved.

| Decision ID | Scope Decision | Status / Boundary |
|---|---|---|
| PS-D-001 | Mandatory source formats | DOCX and text-based PDF are the proposed mandatory baseline; feasibility evidence remains an implementation-entry condition. Markdown and UTF-8 text are optional. |
| PS-D-002 | Version context | Project/Application Baseline, Source Revision, and Artifact Revision are separate concepts; REL-07 is removed. |
| PS-D-003 | Risk treatment path | Accepted risks receive a treatment-path classification; only in-scope `TEST_BASED_ANALYSIS` risks enter the Risk-to-Test denominator. |
| PS-D-004 | Authenticated identity | Authenticated identity and session management are mandatory; identity provider and mechanism remain architecture decisions. |
| PS-D-005 | Review independence | Self-review and undetermined provenance must be labelled separately; independent review requires the creator/initiator/reviewer comparison defined in Section 6.5. |
| PS-D-006 | Project lifecycle | Reversible archival is optional; permanent deletion and retention guarantees are outside MVP until data governance is approved. |
| PS-D-007 | Risk-status propagation | Candidate-risk-derived test artifacts remain provisional and do not count as accepted risk coverage until the risk, test, and relationship are reviewed and accepted. |
| PS-D-008 | Unknown information | Unknowns are represented as Knowledge Gap/Open Question records, not as verified software claims. Detailed modeling is deferred to Domain Design. |
| PS-D-009 | Discovery authorization | Every optional discovery experiment requires a current, scope-specific, approved Discovery Authorization Record. |
| PS-D-010 | Feature inventory | Feature identification and Feature Inventory are SHOULD/non-gating optional enrichment, not a core MVP acceptance requirement. |
| PS-D-011 | Risk taxonomy | Risk disposition status and treatment path are separate fields; only accepted risks have exactly one of the four permitted treatment paths. |
| PS-D-012 | Relationship review independence | A relationship counts in primary traceability metrics only after independent acceptance by an authorized human reviewer distinct from its proposer. |
| PS-D-013 | Documentation repository layout | For the current working baseline, project-level documents are referenced relative to the repository root; review artifacts remain in their named review folders. |
| PS-D-014 | Artifact provenance and independent review | Producing actor, initiation mode, identifiable human initiator, generation run, reviewer, and independence basis are recorded separately; unknown provenance cannot qualify as independent review. |
| PS-D-015 | Source-format feasibility spike | DOCX/PDF mandatory-format status depends on a separately authorized, non-production spike, a pre-registered rubric, and a per-format go/no-go decision. |
| PS-D-016 | Requirement inventory independence reporting | Inventory disposition completeness is reported separately from the shares of self-reviewed, independently reviewed, and independence-undetermined dispositions. |
| PS-D-017 | MVP relationship independence states | Relationship review-independence classification includes `INDEPENDENCE_UNDETERMINED`; such records remain visible and are excluded from metrics requiring independent review. |
| PS-D-018 | MVP validation and source-link checks | Knowledge validation status is limited to `UNREVIEWED`, `REVIEWED`, `REJECTED`, and `NEEDS_UPDATE`; evidence source-link checks use a separate four-value status. Application-behavior verification is outside MVP. |
| PS-D-019 | MVP generation trigger boundary | AI/system generation must be explicitly initiated by an authenticated human. Scheduled, event-driven, and externally triggered generation are outside MVP. |
| PS-D-020 | Reproducible locator feasibility sampling | Critical source locators are checked exhaustively; non-critical locator checks are exhaustive or pre-registered with an exact sample or deterministic method/seed before execution. |

### 17.2 Remaining Open Decisions and Questions

| ID | Question / Decision | Why It Matters | Required By |
|---|---|---|---|
| PS-Q-01 | Do representative DOCX and text-based PDF fixtures pass the pre-registered extraction, structure, locator, partial-state, and repeatability rubric under a separately authorized spike? | Confirms mandatory input feasibility | Before implementation authorization |
| PS-Q-02 | Which OpenAPI versions/formats are supported, if any? | Optional API analysis scope | Requirements / technical evaluation |
| PS-Q-03 | What is the approved requirement taxonomy? | Extraction consistency | Domain Design |
| PS-Q-04 | What risk model and scoring approach will be used? | Risk prioritization consistency | QA Domain Design |
| PS-Q-05 | What review states and transitions are permitted beyond the scope-level minimum? | Workflow and auditability | Domain Design |
| PS-Q-06 | Which export format is required for pilot users? | Practical handoff and evaluation | Product Discovery |
| PS-Q-07 | What are the initial evaluation dataset and baseline workflow? | MVP success measurement | Evaluation Framework |
| PS-Q-08 | Which numerical thresholds are appropriate? | Acceptance decision | After baseline |
| PS-Q-09 | Is application URL discovery valuable enough for a separate experiment? | Optional discovery scope | Security Review / Pilot |
| PS-Q-10 | What deployment and data retention model is required by the first target customer? | Architecture and governance | Architecture Phase |
| PS-Q-11 | Which user roles require independent permissions in MVP? | Security and UX | Requirements / Security Design |
| PS-Q-12 | Which AI model and workflow architecture meets quality and cost needs? | AI architecture | AI Architecture |
| PS-Q-13 | Who are the named Product, Technical, QA, and Security/Privacy authorities for approving the source-format feasibility spike? | Establishes an auditable pre-implementation authorization route | Before feasibility spike |

The authoritative open-question register is planned as the root-level file `03-Open-Questions.md` to match the currently reported flat-root repository layout. It has not yet been created. This table is the Product Scope view and must be reconciled with that central register once available.

## 18. Traceability to Parent Documents

| Product Scope Area | Parent Reference |
|---|---|
| Evidence-driven product thesis | Master Plan §2; Product Charter §4 |
| Long-term capability scope | Master Plan §§5–6; Product Charter §9 |
| MVP journey | Master Plan §7; Product Charter §10 |
| Source/evidence/knowledge concepts | Master Plan §§8–10; Product Charter §§11–13 |
| Coverage semantics | Master Plan §11; Product Charter §15 |
| Risk semantics | Master Plan §12; Product Charter §14 |
| Security and discovery boundaries | Master Plan §14; Product Charter §16 |
| AI and human governance | Master Plan §15; Product Charter §17 |
| Success measurement | Master Plan §16; Product Charter §15 |

---

## 19. Review Checklist

The Product Scope must be reviewed from the following perspectives:

| Perspective | Review Focus | Status |
|---|---|---|
| Product Management | MVP value, scope discipline, user outcomes | ANALYTICAL RE-REVIEW COMPLETED — FORMAL AUTHORITY REVIEW PENDING |
| QA Leadership | Requirements, risk, test design, traceability semantics | ANALYTICAL RE-REVIEW COMPLETED — FORMAL AUTHORITY REVIEW PENDING |
| Business Analysis | Requirement and business rule concepts | ANALYTICAL RE-REVIEW COMPLETED — FORMAL AUTHORITY REVIEW PENDING |
| Data Architecture | Source, evidence, knowledge, relationship concepts | ANALYTICAL RE-REVIEW COMPLETED — FORMAL AUTHORITY REVIEW PENDING |
| Software Architecture | Feasibility and capability boundaries | ANALYTICAL RE-REVIEW COMPLETED — FORMAL AUTHORITY REVIEW PENDING |
| AI/ML Engineering | Extraction, generation, evaluation, uncertainty | ANALYTICAL RE-REVIEW COMPLETED — FORMAL AUTHORITY REVIEW PENDING |
| Security Engineering | Project boundaries, access, optional discovery | ANALYTICAL RE-REVIEW COMPLETED — FORMAL AUTHORITY REVIEW PENDING |
| UX / Frontend | User journey, review tasks, report usability | ANALYTICAL RE-REVIEW COMPLETED — FORMAL AUTHORITY REVIEW PENDING |
| Backend Engineering | Processing, state, audit, relationship operations | ANALYTICAL RE-REVIEW COMPLETED — FORMAL AUTHORITY REVIEW PENDING |
| DevOps / Operations | Runtime, observability, deployment assumptions | ANALYTICAL RE-REVIEW COMPLETED — FORMAL AUTHORITY REVIEW PENDING |

### 19.1 Review Exit Conditions

- No unresolved blocker in the mandatory MVP definition.
- No contradiction with the approved Master Plan and Product Charter.
- Mandatory and optional features are clearly separated.
- MVP exclusions are explicit.
- Acceptance criteria are testable in principle.
- Coverage and risk semantics are not misleading.
- Security preconditions for optional discovery are explicit.
- Open decisions have IDs and future owners or decision phases.

---

## 20. Current Scope Baseline

```text
Product Scope: DRAFT R5
Canonical Classification Model: MASTER PLAN DRAFT R3 §9; PRODUCT CHARTER DRAFT R3 §12 ALIGNED
Knowledge Validation Status: UNREVIEWED / REVIEWED / REJECTED / NEEDS_UPDATE
Evidence Source-Link Check: NOT_CHECKED / MATCHED / MISMATCHED / INDETERMINATE
Application-Behavior Verification: OUTSIDE MANDATORY MVP
MVP Generation Triggers: AUTHENTICATED HUMAN-INITIATED ONLY
Relationship Independence: UNREVIEWED / SELF_REVIEWED / INDEPENDENTLY_REVIEWED / INDEPENDENCE_UNDETERMINED
Long-Term Product Vision: DOCUMENTED
MVP Mandatory Journey: DOCUMENT-LED, KNOWLEDGE-TO-TEST-DESIGN
Mandatory Source Formats: DOCX + TEXT-BASED PDF (SPIKE PASS / PASS_WITH_APPROVED_LIMITATIONS — 2026-12-31)
Optional Source Formats: MARKDOWN + UTF-8 TEXT (SUBJECT TO VALIDATION)
Project/Application Baseline: DISTINCT CONTEXT
Source Revision: DISTINCT CONTEXT
Artifact Revision: DISTINCT CONTEXT
Knowledge Gaps: SEPARATE RECORDS, NOT VERIFIED CLAIMS
Risk Disposition: SIX REVIEW STATES + FOUR ACCEPTED-RISK TREATMENT PATHS
Risk-to-Test Eligibility: INDEPENDENTLY ACCEPTED + IN-SCOPE + EXACTLY ONE TEST_BASED_ANALYSIS PATH + INDEPENDENTLY APPROVED TEST CASE + INDEPENDENTLY ACCEPTED RELATIONSHIP
Authenticated Identity/Session: MUST
Independent Review: CREATOR/INITIATOR/REVIEWER PROVENANCE REQUIRED FOR KNOWLEDGE, RISK, TEST, AND RELATIONSHIP ARTIFACTS
Self-Review: LABELLED; INDEPENDENCE_UNDETERMINED ALSO EXCLUDED FROM METRICS REQUIRING INDEPENDENT REVIEW/ACCEPTANCE
Project Archive: OPTIONAL, REVERSIBLE
Permanent Deletion: OUTSIDE MVP
Application Discovery: OPTIONAL, NON-GATING, AUTHORIZATION RECORD REQUIRED
UI/API Test Execution: OUTSIDE MANDATORY MVP
Execution Coverage: OUTSIDE MANDATORY MVP
Feature Inventory: OPTIONAL, NON-GATING
Technology Stack: NOT DECIDED
Deployment Model: NOT DECIDED
Acceptance Thresholds: NOT DECIDED
Source Feasibility Spike: AUTHORIZED AND EXECUTED 2026-12-31 (DOCX PASS; PDF PASS_WITH_APPROVED_LIMITATIONS)
Requirement Inventory Reporting: COMPLETENESS + SELF/INDEPENDENT/UNDETERMINED BREAKDOWN
Product Scope Approval: APPROVED WITH CONDITIONS
Implementation Authorization: NOT AUTHORIZED
```

## 21. Next Steps

1. Complete independent human review with separation of duties under condition C-001 before Gate-1.
2. Validate DOCX/PDF table extraction and locators on real-world representative fixtures under condition C-002.
3. Assign owners to remaining open questions at their decision horizons under condition C-003.
4. Complete pilot/customer validation and the Product Evaluation Framework before MVP acceptance under condition C-004.
5. Apply formal change control to any scope change under condition C-005.
6. Begin Phase 1 Requirements Engineering under Gate-0 APPROVED WITH CONDITIONS (2026-12-31).

### 21.1 Draft R2 Change Summary (Historical)

Draft R2 addresses the 11 findings in `AI-Quality-Platform-Product-Scope-Review-R1/02-Product-Scope-Review-R1.md` as follows:

- **PS-F-001:** Added Requirement Inventory Review Completeness and mandatory full-population breakdown alongside Test Design Traceability Rate.
- **PS-F-002:** Separated Project/Application Baseline, Source Revision, and Artifact Revision; removed ambiguous REL-07.
- **PS-F-003:** Named DOCX and text-based PDF as the proposed mandatory source-format baseline and defined optional/unsupported formats plus a feasibility gate.
- **PS-F-004:** Defined risk review status, treatment paths, and reproducible test-based eligibility.
- **PS-F-005:** Added mandatory authenticated identity and session management without selecting a technology.
- **PS-F-006:** Defined independent-review versus self-review labeling and metric consequences.
- **PS-F-007:** Separated reversible archival from permanent deletion; deletion is outside MVP.
- **PS-F-008:** Required candidate/accepted risk provenance to propagate into generated tests and relationships.
- **PS-F-009:** Defined unknown information as a Knowledge Gap/Open Question record, not a verified claim.
- **PS-F-010:** Required a current, scope-specific Discovery Authorization Record for each optional experiment.
- **PS-F-011:** Aligned feature identification with a SHOULD, non-gating Feature Inventory output.

The wording corrections resolved the R1 findings at the product-scope definition level. They did not constitute evidence that a technical feasibility spike, security review, domain validation, or pilot acceptance activity had been completed.

### 21.2 Draft R3 Change Summary

Draft R3 addresses the four findings raised in `AI-Quality-Platform-Product-Scope-Review-R2/02-Product-Scope-Review-R2.md`:

- **R2-F-001 — Risk taxonomy:** Corrected Section 9.5 so the complete six-value risk review/disposition set is separate from the four permitted treatment paths. Only accepted risks may have exactly one treatment path; non-accepted risks have no treatment path. Sections 6.6, 9.5, 9.6, acceptance criteria, decision register, and baseline are aligned.
- **R2-F-002 — Independent relationship review:** Defined separate independent-review requirements for risk acceptance, test-case approval, and relationship acceptance. A relationship must be accepted by an authorized human reviewer distinct from its proposer. Risk-to-Test metric eligibility now requires all three independently reviewed elements to apply to the same reporting baseline.
- **R2-F-003 — Repository path consistency:** Updated parent and related-document references to match the reported flat-root project layout. The planned Open Questions Register is referenced as a future root-level file, not as an existing nested path. Review records remain in their named review folders.
- **R2-F-004 — Markdown heading hierarchy:** Normalized the document to one H1 title, an H2 document subtitle/main sections, and lower-level headings for subsections while retaining section numbering.

R3 closes these findings at the document-definition level only. It does not constitute a completed technical feasibility test, security approval, domain-model validation, user acceptance test, or formal Product Scope approval.

### 21.3 Draft R4 Change Summary

Draft R4 addresses the three findings raised in `AI-Quality-Platform-Product-Scope-Review-R3/02-Product-Scope-Review-R3.md`:

- **R3-F-001 — AI initiator and review independence:** Added separate producer/creator, initiation mode, identifiable human initiator, generation-run, reviewer, and independence-basis metadata. Applied one consistent review-independence rule to requirements, business rules, risks, test scenarios, test cases, and traceability relationships. Added `INDEPENDENCE_UNDETERMINED` for incomplete provenance and excluded such records from metrics requiring independent review. Added acceptance criteria for same-user AI initiation/review and non-human-triggered generation.
- **R3-F-002 — DOCX/PDF feasibility gate:** Defined a bounded, non-production feasibility spike with a separate written authorization route, named approval roles, time box, fixture manifests, permitted tools/data, and stop conditions. Added a pre-registered fixture-level rubric, critical failure rules, four per-format outcome states, and go/no-go consequences. Clarified that spike authorization is not implementation authorization.
- **R3-F-003 — Requirement inventory independence breakdown:** Expanded Requirement Inventory Review Completeness reporting to separate independently reviewed, self-reviewed, and independence-undetermined terminal dispositions, with counts and shares whose denominators are explicit. Clarified that inventory review completeness is not independent-review completeness.

These changes are document-level corrections. No DOCX/PDF feasibility spike has been run or authorized by this document, no implementation has been approved, and no technical, security, or pilot validation is implied.

### 21.4 Draft R5 Change Summary

Draft R5 addresses the five findings raised in `AI-Quality-Platform-Product-Scope-Review-R4/02-Product-Scope-Review-R4.md`:

- **R4-F-001 — Relationship independence enum:** Added `INDEPENDENCE_UNDETERMINED` to the `MVP-TRC-005` feature contract and added AC-029 to require visibility and exclusion from metrics requiring independent review.
- **R4-F-002 — Validation versus verification:** Removed generic `VERIFIED` from the MVP Knowledge Validation Status enum. Added a separate Evidence Source-Link Check Status (`NOT_CHECKED`, `MATCHED`, `MISMATCHED`, `INDETERMINATE`). `MATCHED` confirms only source revision, locator, and excerpt correspondence; it does not establish source truth or application behavior. Application-behavior verification remains outside MVP.
- **R4-F-003 — Cross-document taxonomy alignment:** Made Master Plan Draft R3 Section 9 the canonical controlled-value definition, aligned Product Charter Draft R3 Section 12, and aligned this Product Scope Section 9.1.1 to the same values. The Source-Link Check Status is defined as a separate evidence attribute rather than a replacement for the four knowledge classification dimensions.
- **R4-F-004 — Non-human trigger ownership:** Restricted mandatory MVP AI/system generation to explicit authenticated human initiation. Scheduled, event-driven, and externally triggered generation are excluded from MVP. A later release must record workflow owner, trigger definition/revision, material configuration authors, and identity/time of the latest material configuration change before enabling such triggers.
- **R4-F-005 — Reproducible locator sampling:** Required fixture manifests to pre-register every critical locator and either every non-critical locator or an exact non-critical sample/deterministic selection rule and seed. Critical locators are checked exhaustively; post-hoc sample substitution is prohibited. Added AC-031.

These changes resolve the R4 findings at the document-definition level. They do not mean the DOCX/PDF feasibility spike has been authorized or executed, and they do not constitute implementation approval, behavior-level verification, or formal Product Scope approval.

**Document Status:** APPROVED WITH CONDITIONS — BASELINE R5
**MVP Scope Status:** APPROVED WITH CONDITIONS
**R2 Review Findings:** DOCUMENT-LEVEL CORRECTIONS APPLIED — RE-VERIFIED IN R3 REVIEW RECORD
**R3 Review Findings:** DOCUMENT-LEVEL CORRECTIONS APPLIED — ANALYTICAL RE-REVIEW COMPLETED
**R4 Review Findings:** DOCUMENT-LEVEL CORRECTIONS APPLIED IN DRAFT R5 — ANALYTICAL RE-REVIEW COMPLETED
**Product Scope Approval:** APPROVED WITH CONDITIONS
**Gate-0:** APPROVED WITH CONDITIONS
**Implementation Authorization:** NOT AUTHORIZED

---

**End of Document — PS-001 / Draft R5**
