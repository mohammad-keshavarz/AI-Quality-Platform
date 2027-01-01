# AI-Driven Software Quality Engineering Platform

## 02 — Product Scope

**Document ID:** PS-001  
**Version:** Draft R3  
**Document Type:** Product Scope Definition  
**Project Phase:** Phase 0 — Product Foundation  
**Status:** DRAFT R3 — UNDER REVIEW  
**Approval Status:** NOT APPROVED  
**Issue Date:** 2026-12-30  
**Parent Documents:** `00-Master-Plan.md`; `01-Product-Charter.md`  
**Related Documents:** `CP-001-006-Resolution-Register.md`; `AI-Quality-Platform-Product-Scope-Review-R1/02-Product-Scope-Review-R1.md`; `AI-Quality-Platform-Product-Scope-Review-R2/02-Product-Scope-Review-R2.md`; planned root-level documents `03-Open-Questions.md`, `04-Product-Glossary.md`, and `05-Product-Evaluation-Framework.md`

---

### Document Control

#### Revision History

| Version | Date | Change Summary | Status |
|---|---|---|---|
| Draft R1 | 2026-12-30 | Initial product scope breakdown based on Master Plan R2 and Product Charter R2 | Superseded by Draft R2 |
| Draft R2 | 2026-12-30 | Resolved or assigned all 11 R1 review findings; clarified coverage inventories, version contexts, source formats, risk disposition, authenticated identity, review independence, archival/deletion, risk-status propagation, knowledge gaps, discovery authorization, and feature inventory scope | Superseded by Draft R3 |
| Draft R3 | 2026-12-30 | Corrected the risk disposition/treatment taxonomy; made independent review requirements explicit for risks, test cases, and traceability relationships; aligned document references with the reported flat-root repository; normalized Markdown heading hierarchy | Under review |

#### Approval Record

| Role | Name | Decision | Date |
|---|---|---|---|
| Product Owner | Not assigned | Pending | — |
| QA Authority | Not assigned | Pending | — |
| Technical Authority | Not assigned | Pending | — |
| Security Authority | Not assigned | Pending | — |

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

### 6.4 Knowledge Construction

| Feature ID | Feature | Priority | Scope Description |
|---|---|---|---|
| MVP-KNO-001 | Requirement extraction | MUST | Generate structured requirement drafts from supported source content |
| MVP-KNO-002 | Business rule extraction | MUST | Generate business rule drafts and distinguish them from requirements where the available information supports the distinction |
| MVP-KNO-003 | Feature identification | SHOULD | Identify candidate product features and associate them with supporting knowledge; this is optional enrichment and is not required for core MVP acceptance |
| MVP-KNO-004 | Knowledge artifact identifiers | MUST | Assign stable IDs to requirements, rules, and other supported knowledge artifacts |
| MVP-KNO-005 | Evidence linkage | MUST | Link source-derived knowledge claims to one or more supporting evidence items where applicable |
| MVP-KNO-006 | Information origin and claim-basis classification | MUST | Record information origin separately from claim basis, consistent with the parent classification model; do not combine either dimension with validation status |
| MVP-KNO-007 | Knowledge validation status | MUST | Distinguish `UNREVIEWED`, `REVIEWED`, `VERIFIED`, `REJECTED`, and `NEEDS_UPDATE`; review actions such as needs-clarification must not be conflated with information-origin values |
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
| MVP-REV-006 | Review independence and self-review labeling | MUST | Record creator and reviewer identities, whether they are the same person, and whether the action is self-review or independent review; never label self-review as independent review |

**MVP review policy:** The default acceptance path requires a human reviewer identity distinct from the artifact creator for an artifact to be labelled `INDEPENDENTLY_REVIEWED`. A single-user pilot may explicitly enable self-review as a documented limitation. Such artifacts must be labelled `SELF_REVIEWED`, must not be described as independently reviewed, and must not count toward acceptance metrics that require independent reviewer acceptance or toward the primary traceability numerator until independently reviewed. The project configuration and report must make this limitation visible.

Traceability relationships have their own proposer and review record. A relationship may be counted as independently reviewed and accepted for a primary traceability metric only when an authenticated, authorized human reviewer accepts it and is distinct from the recorded relationship proposer. Relationship lifecycle status and review-independence classification are separate attributes: status values remain `PROPOSED`, `ACCEPTED`, `REJECTED`, and `SUPERSEDED`; the independence classification is `UNREVIEWED`, `SELF_REVIEWED`, or `INDEPENDENTLY_REVIEWED`. Where a relationship is generated by an AI/system actor, the system actor and any identifiable initiating user must be recorded; acceptance must be performed by an authorized human reviewer, and that reviewer must not be the same as the identifiable human initiator. Relationship acceptance is separate from review of either linked artifact. A single-user pilot may use provisional or self-reviewed relationships, but they must be labelled accordingly and excluded from metrics requiring independent relationship review.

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
| MVP-TRC-005 | Relationship review status and independence | MUST | Distinguish lifecycle status (`PROPOSED`, `ACCEPTED`, `REJECTED`, `SUPERSEDED`) from review-independence classification (`UNREVIEWED`, `SELF_REVIEWED`, `INDEPENDENTLY_REVIEWED`); acceptance and independent review must not be inferred from link existence |
| MVP-TRC-006 | Design traceability and inventory metrics | MUST | Calculate Test Design Traceability Rate and separately report full requirement inventory disposition and Requirement Inventory Review Completeness |
| MVP-TRC-007 | Execution coverage metrics | OUT | Not part of mandatory MVP because test execution is excluded |
| MVP-TRC-008 | Verification outcome metrics | OUT | Not part of mandatory MVP because execution and verification outcome workflows are excluded |

### 6.9 Reporting and Export

| Feature ID | Feature | Priority | Scope Description |
|---|---|---|---|
| MVP-RPT-001 | Project knowledge report | MUST | Summarize sources, extracted knowledge, validation state, knowledge gaps, and limitations |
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
| MVP-AIG-003 | AI generation provenance | MUST | Preserve enough information to identify that an artifact was AI-generated and associate it with the relevant project context |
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

#### 9.1.1 Independent Classification Dimensions

The MVP must preserve the separate classification dimensions defined by the parent Master Plan:

**Information Origin** identifies where information came from. Proposed values are `DOCUMENT`, `APPLICATION_OBSERVATION`, `USER_PROVIDED`, `EXECUTION_RECORD`, and `SYSTEM_DERIVED`.

**Claim Basis** identifies how a claim is supported. Proposed values are `DIRECTLY_DOCUMENTED`, `DIRECTLY_OBSERVED`, `USER_ASSERTED`, `INFERRED`, and `MIXED_BASIS`.

**Validation Status** identifies whether and how the artifact was reviewed or verified. Proposed values are `UNREVIEWED`, `REVIEWED`, `VERIFIED`, `REJECTED`, and `NEEDS_UPDATE`.

**Knowledge State / Gap Handling** identifies whether a knowledge artifact remains active, conflicted, or superseded. In the MVP, unknown information must be represented as a separate Knowledge Gap/Open Question record, not as a verified claim. A gap may have its own lifecycle, including open and resolved states. Conflict must remain visible and must not be silently resolved by selecting one source.

Any model confidence or score is a separate optional attribute. It must not be treated as evidence, validation, or a calibrated probability unless calibration has been demonstrated for the relevant task and dataset.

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

**Relationship proposal and independent acceptance rule:** Each relationship must record its proposer/originator, proposal time, review status, reviewer identity, review time, and applicable baseline context. A relationship counts as accepted after independent review for a primary traceability metric only when an authorized human reviewer, distinct from the recorded proposer, accepts it. Store relationship lifecycle status (`PROPOSED`, `ACCEPTED`, `REJECTED`, or `SUPERSEDED`) separately from review-independence classification (`UNREVIEWED`, `SELF_REVIEWED`, or `INDEPENDENTLY_REVIEWED`). For AI/system-generated relationships, record the AI/system actor and any identifiable initiating user; an authorized human must perform acceptance, and the human reviewer must be distinct from the identifiable initiating user. A relationship's acceptance does not approve either linked artifact; each artifact must independently meet its own review requirement. Self-reviewed or provisional relationships remain visible but are excluded from metrics requiring independent relationship review.

The previous `REL-07 Artifact → Artifact Version` relationship is removed. Version context is represented through explicit baseline, source-revision, and artifact-revision attributes/associations, with detailed modeling deferred to Domain Design.

A relationship may be proposed, accepted, rejected, or superseded. The exact lifecycle and allowed transitions must be validated during Domain Design. Link existence alone never establishes correctness or coverage.

### 9.3 Test Design Traceability Rate

This metric measures design linkage only; it does not measure test execution or prove that a requirement has been verified.

**Formula:**

`(Number of eligible, validated, in-scope testable requirements with at least one approved test case connected by an accepted relationship / Total number of eligible, validated, in-scope testable requirements) × 100`

A requirement counts in the denominator only when its disposition is accepted through independent review, it is classified as in-scope and testable, and it applies to the reporting Project/Application Baseline.

A requirement counts in the numerator only when all of the following conditions are met:

- The requirement is accepted through independent review by an authenticated, authorized human reviewer distinct from its creator.
- The linked test case is approved through independent review by an authenticated, authorized human reviewer distinct from its creator.
- The requirement-to-test relationship has lifecycle status `ACCEPTED` and review-independence classification `INDEPENDENTLY_REVIEWED`, based on acceptance by an authenticated, authorized human reviewer distinct from the relationship proposer, under Section 9.2.2.
- The requirement, test case, and relationship apply to the reporting Project/Application Baseline.
- Each artifact revision and review record used in the calculation is identifiable and reproducible.

Self-reviewed, provisionally linked, rejected, conflicted, or otherwise unaccepted items remain visible in the full inventory but are excluded from the primary numerator and from any denominator requiring independent acceptance. Reports must show these excluded populations separately.

The denominator includes only requirements that are in scope, classified as testable, and accepted through independent review for the reporting context. Self-reviewed requirements remain visible in the full inventory but are not treated as independently validated members of the primary metric population. The metric must be accompanied by the complete requirement inventory breakdown below. It must never be shown alone as an overall completeness measure.

### 9.4 Requirement Inventory Review Completeness and Population Breakdown

**Requirement Inventory Review Completeness** measures the proportion of all identified requirement artifacts that have received a recorded disposition. It measures review progress, not correctness or test coverage.

**Formula:**

`(Number of identified requirement artifacts with a recorded terminal disposition and required rationale/reviewer metadata / Total number of identified requirement artifacts in the reporting baseline) × 100`

A terminal disposition may include: accepted as in-scope/testable, accepted as non-testable with rationale, rejected with rationale, duplicate, superseded, or out-of-scope with rationale. Unreviewed, unresolved, or conflicted items do not count as disposition-complete.

Every report must show, at minimum:

- Total identified requirement artifacts.
- Accepted in-scope testable requirements.
- Accepted non-testable requirements and rationale.
- Rejected requirements and rationale.
- Duplicate and superseded requirements.
- Out-of-scope requirements and rationale.
- Unreviewed requirements.
- Conflicted or unresolved requirements.
- The exact baseline, filters, and denominator used for each metric.

The two percentages must remain separate. A high Test Design Traceability Rate with low Requirement Inventory Review Completeness must be visibly reported as limited/incomplete inventory review, not as broad requirement coverage. If a denominator is zero or undefined, report `Not Applicable` rather than 0% or 100%.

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

A risk is eligible for the Risk-to-Test Traceability Rate only when it is `ACCEPTED` through independent review, is in scope for the reporting Project/Application Baseline, and has the `TEST_BASED_ANALYSIS` treatment path. Self-reviewed risk decisions are displayed separately and are excluded from the primary metric population until independently reviewed. A risk assigned to another treatment path is not eligible for the Risk-to-Test denominator. The risk scoring scale and thresholds remain subject to QA Domain Design and must not be invented by this Product Scope.
### 9.6 Risk-to-Test Traceability Rate

This metric measures whether accepted, in-scope risks assigned to test-based analysis have at least one independently reviewed and accepted test-design relationship. It measures traceability of test design only. It does not measure test execution, treatment effectiveness, risk reduction, or mitigation.

**Denominator:** The number of risks that are all of the following:

- `ACCEPTED` through independent review by an authenticated, authorized human reviewer distinct from the risk creator.
- In scope for the reporting Project/Application Baseline.
- Assigned exactly one `TEST_BASED_ANALYSIS` treatment path with recorded rationale.

**Numerator:** The subset of denominator risks for which at least one linked test case satisfies every condition below:

- The test case is approved through independent review by an authenticated, authorized human reviewer distinct from the test-case creator.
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
| AC-006 | Knowledge artifacts distinguish information origin, claim basis, validation status, and lifecycle state; unknown information is represented as a Knowledge Gap rather than a verified claim | Schema/UI inspection and test evidence |
| AC-007 | A reviewer can correct, approve, reject, or mark an artifact unresolved; creator/reviewer identity and self-review versus independent-review status are recorded | Workflow demonstration and audit record |
| AC-008 | Candidate risks can be linked to relevant knowledge; accepted risks have an explicit treatment path and rationale | Risk register and relationship evidence |
| AC-009 | The platform can generate structured test scenarios and test cases from selected reviewed knowledge and preserves originating risk status | Sample artifacts and review results |
| AC-010 | Requirements and test cases counted in primary traceability metrics are independently reviewed; relationships have lifecycle status `ACCEPTED` and independence classification `INDEPENDENTLY_REVIEWED`, with an authorized human reviewer distinct from the proposer | Traceability matrix, creator/proposer identities, reviewer identities, timestamps, and accepted relationship records |
| AC-011 | Unlinked and unresolved requirements/risks/knowledge gaps are visible in reports | Gap and inventory report |
| AC-012 | Test Design Traceability Rate uses an explicit eligible population and denominator and is accompanied by full requirement inventory counts | Metric definition and reproducible calculation |
| AC-013 | Risk-to-Test Traceability is limited to independently accepted, in-scope risks assigned exactly one `TEST_BASED_ANALYSIS` path; linked test cases and risk-to-test relationships must also satisfy independent review; the metric is not represented as risk mitigation | Report wording, risk disposition, treatment path, artifact review records, relationship review records and independence classifications, and reproducible metric calculation |
| AC-014 | Reports clearly distinguish draft, self-reviewed, independently reviewed, approved, rejected, conflicted, unresolved, and superseded artifacts as applicable | Report samples and state checks |
| AC-015 | The product does not claim that test cases were executed or requirements verified when no execution occurred | Negative-claim review and report inspection |
| AC-016 | Project and reviewer access boundaries work according to the approved MVP security model and actions are attributable to authenticated identities | Authentication/access-control test evidence and audit records |
| AC-017 | Known limitations, unsupported inputs, and unresolved conflicts are visible | Limitation report and sample cases |
| AC-018 | Pilot results are compared with an agreed baseline and evaluation rubric | Pilot evaluation report |
| AC-019 | If optional feature identification is included, candidate features are evidence-linked and reported as optional enrichment; absence of a feature inventory does not fail core MVP acceptance | Feature inventory sample or explicit scope-deferment record |
| AC-020 | Project archival, if implemented, is reversible and does not imply permanent deletion or retention guarantees | Archive/restore demonstration and data-handling statement |
| AC-021 | Self-reviewed artifacts and self-reviewed/provisional relationships are visibly labelled and excluded from metrics requiring independent review until independently reviewed/accepted | Report sample and metric test |
| AC-022 | Any optional discovery experiment has a current approved Discovery Authorization Record before execution | Authorization record and experiment audit trail |
| AC-023 | Risk disposition states and treatment paths are stored separately; only `ACCEPTED` risks have exactly one permitted treatment path, and non-accepted risks have no treatment path | Risk records, controlled-value validation, and report checks |

### 13.1 Source Format Feasibility Evidence

Before implementation authorization, the DOCX and text-based PDF format baseline must pass a documented feasibility check. The fixture set must include at least three authorized representative fixtures per mandatory format, covering straightforward text/heading structure, tables or structured content, and longer multi-section content. The evaluation record must capture extraction success, source-locator accuracy, partial extraction, unsupported cases, and known limitations. Scanned/image-only PDFs and OCR are not required for MVP acceptance.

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
- DOCX and text-based PDF are established as the proposed mandatory source-format baseline and pass the documented feasibility check using representative fixtures.
- Conceptual domain entities, separate application/source/artifact revision contexts, Knowledge Gap handling, risk dispositions, and relationship semantics are agreed.
- AI output evaluation approach is defined.
- A representative pilot application and authorized source set are identified, or an approved synthetic evaluation set is available. The evaluation set includes representative DOCX and text-based PDF fixtures.
- Development and operational ownership is assigned.
- Architecture and implementation authorization gates have been passed.

### 14.2 Key Dependencies

| Dependency ID | Dependency | Why It Matters | Status |
|---|---|---|---|
| DEP-01 | DOCX/text-based PDF feasibility check and representative fixtures | Confirms the bounded mandatory ingestion baseline | OPEN — FEASIBILITY EVIDENCE REQUIRED |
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

### 17.1 Proposed Scope Decisions Established in Draft R3

The following decisions establish a bounded scope baseline for review. They become binding only when this Product Scope is formally approved.

| Decision ID | Scope Decision | Status / Boundary |
|---|---|---|
| PS-D-001 | Mandatory source formats | DOCX and text-based PDF are the proposed mandatory baseline; feasibility evidence remains an implementation-entry condition. Markdown and UTF-8 text are optional. |
| PS-D-002 | Version context | Project/Application Baseline, Source Revision, and Artifact Revision are separate concepts; REL-07 is removed. |
| PS-D-003 | Risk treatment path | Accepted risks receive a treatment-path classification; only in-scope `TEST_BASED_ANALYSIS` risks enter the Risk-to-Test denominator. |
| PS-D-004 | Authenticated identity | Authenticated identity and session management are mandatory; identity provider and mechanism remain architecture decisions. |
| PS-D-005 | Review independence | Self-review must be labelled separately; only independent review qualifies for metrics that claim independent reviewer acceptance. |
| PS-D-006 | Project lifecycle | Reversible archival is optional; permanent deletion and retention guarantees are outside MVP until data governance is approved. |
| PS-D-007 | Risk-status propagation | Candidate-risk-derived test artifacts remain provisional and do not count as accepted risk coverage until the risk, test, and relationship are reviewed and accepted. |
| PS-D-008 | Unknown information | Unknowns are represented as Knowledge Gap/Open Question records, not as verified software claims. Detailed modeling is deferred to Domain Design. |
| PS-D-009 | Discovery authorization | Every optional discovery experiment requires a current, scope-specific, approved Discovery Authorization Record. |
| PS-D-010 | Feature inventory | Feature identification and Feature Inventory are SHOULD/non-gating optional enrichment, not a core MVP acceptance requirement. |
| PS-D-011 | Risk taxonomy | Risk disposition status and treatment path are separate fields; only accepted risks have exactly one of the four permitted treatment paths. |
| PS-D-012 | Relationship review independence | A relationship counts in primary traceability metrics only after independent acceptance by an authorized human reviewer distinct from its proposer. |
| PS-D-013 | Documentation repository layout | For the current working baseline, project-level documents are referenced relative to the repository root; review artifacts remain in their named review folders. |

### 17.2 Remaining Open Decisions and Questions

| ID | Question / Decision | Why It Matters | Required By |
|---|---|---|---|
| PS-Q-01 | Do representative DOCX and text-based PDF fixtures pass the agreed extraction and locator-quality feasibility checks? | Confirms mandatory input feasibility | Before implementation authorization |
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
| Product Management | MVP value, scope discipline, user outcomes | RE-REVIEW REQUIRED — DRAFT R3 |
| QA Leadership | Requirements, risk, test design, traceability semantics | RE-REVIEW REQUIRED — DRAFT R3 |
| Business Analysis | Requirement and business rule concepts | RE-REVIEW REQUIRED — DRAFT R3 |
| Data Architecture | Source, evidence, knowledge, relationship concepts | RE-REVIEW REQUIRED — DRAFT R3 |
| Software Architecture | Feasibility and capability boundaries | RE-REVIEW REQUIRED — DRAFT R3 |
| AI/ML Engineering | Extraction, generation, evaluation, uncertainty | RE-REVIEW REQUIRED — DRAFT R3 |
| Security Engineering | Project boundaries, access, optional discovery | RE-REVIEW REQUIRED — DRAFT R3 |
| UX / Frontend | User journey, review tasks, report usability | RE-REVIEW REQUIRED — DRAFT R3 |
| Backend Engineering | Processing, state, audit, relationship operations | RE-REVIEW REQUIRED — DRAFT R3 |
| DevOps / Operations | Runtime, observability, deployment assumptions | RE-REVIEW REQUIRED — DRAFT R3 |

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
Product Scope: DRAFT R3
Long-Term Product Vision: DOCUMENTED
MVP Mandatory Journey: DOCUMENT-LED, KNOWLEDGE-TO-TEST-DESIGN
Mandatory Source Formats: DOCX + TEXT-BASED PDF (FEASIBILITY GATE OPEN)
Optional Source Formats: MARKDOWN + UTF-8 TEXT (SUBJECT TO VALIDATION)
Project/Application Baseline: DISTINCT CONTEXT
Source Revision: DISTINCT CONTEXT
Artifact Revision: DISTINCT CONTEXT
Knowledge Gaps: SEPARATE RECORDS, NOT VERIFIED CLAIMS
Risk Disposition: SIX REVIEW STATES + FOUR ACCEPTED-RISK TREATMENT PATHS
Risk-to-Test Eligibility: INDEPENDENTLY ACCEPTED + IN-SCOPE + EXACTLY ONE TEST_BASED_ANALYSIS PATH + INDEPENDENTLY APPROVED TEST CASE + INDEPENDENTLY ACCEPTED RELATIONSHIP
Authenticated Identity/Session: MUST
Independent Review: REQUIRED SEPARATELY FOR RISK, TEST CASE, AND TRACEABILITY RELATIONSHIP ACCEPTANCE
Self-Review: LABELLED; EXCLUDED FROM METRICS REQUIRING INDEPENDENT REVIEW/ACCEPTANCE
Project Archive: OPTIONAL, REVERSIBLE
Permanent Deletion: OUTSIDE MVP
Application Discovery: OPTIONAL, NON-GATING, AUTHORIZATION RECORD REQUIRED
UI/API Test Execution: OUTSIDE MANDATORY MVP
Execution Coverage: OUTSIDE MANDATORY MVP
Verification Outcome: OUTSIDE MANDATORY MVP
Feature Inventory: OPTIONAL, NON-GATING
Technology Stack: NOT DECIDED
Deployment Model: NOT DECIDED
Acceptance Thresholds: NOT DECIDED
Product Scope Approval: NOT APPROVED
Implementation Authorization: NOT AUTHORIZED
```

## 21. Next Steps

1. Perform a multi-perspective verification review of Product Scope Draft R3 against PS-REV-002 findings.
2. Validate that R2-F-001 through R2-F-004 are closed at document level and that all earlier P0/P1 corrections remain intact.
3. Run the DOCX and text-based PDF feasibility spike with the required representative fixtures before implementation authorization.
4. Align the proposed domain concepts with the Product Glossary and Domain Model.
5. Create or update the central Open Questions Register.
6. Define the Product Evaluation Framework and pilot baseline.
7. Submit Product Scope Draft R3 for formal review and approval only after the R3 verification review is complete.
8. Proceed to detailed Requirements Engineering only after the relevant product scope gate is passed.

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

**Document Status:** DRAFT R3 — UNDER REVIEW  
**MVP Scope Status:** PROPOSED — NOT APPROVED  
**R2 Review Findings:** DOCUMENT-LEVEL CORRECTIONS APPLIED — RE-VERIFICATION PENDING  
**Gate-0:** NOT PASSED  
**Implementation Authorization:** NOT AUTHORIZED

---

**End of Document — PS-001 / Draft R3**
