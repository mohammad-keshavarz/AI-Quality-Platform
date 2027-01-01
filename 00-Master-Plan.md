# AI-Driven Software Quality Engineering Platform

# 00 — Master Plan

**Document ID:** MAD-001  
**Version:** Draft R3  
**Document Type:** Project Master Plan  
**Project Phase:** Phase 0 — Product Foundation  
**Status:** APPROVED WITH CONDITIONS — BASELINE R3  
**Approval Status:** APPROVED WITH CONDITIONS  
**Issue Date:** 2026-12-30  
**Supersedes:** Draft R2  
**Related Documents:** `01-Product-Charter.md`; `02-Product-Scope.md`; planned root-level `01-Decision-Log.md`, `02-Risk-Register.md`, and `03-Open-Questions.md`

---

## Document Control

### Revision History

| Version | Date | Change Summary | Status |
|---|---|---|---|
| Draft R1 | 2026-12-29 | Initial master planning baseline | Superseded |
| Draft R2 | 2026-12-30 | Incorporated review corrections CP-001 through CP-006; aligned scope hierarchy, MVP journey, evidence and traceability concepts, coverage terminology, and risk treatment semantics | Superseded by Draft R3 |
| Draft R3 | 2026-12-30 | Aligned the canonical classification taxonomy with Product Charter Draft R3 and Product Scope Draft R5; separated human review status from evidence source-link checks and application-behavior verification; clarified the authority of Master Plan Section 9 | Approved with conditions (G0-02) |

### Document Status Definitions

- **DRAFT:** Authored but not approved.
- **UNDER REVIEW:** Submitted for structured review; not an approved baseline.
- **APPROVED:** Formally accepted by the authorized approver.
- **APPROVED WITH CONDITIONS:** Accepted subject to documented conditions, owners, and due points.
- **SUPERSEDED:** Replaced by a later controlled revision.
- **ARCHIVED:** Retained for history and no longer active.

### Approval Record

| Role | Name | Decision | Date |
|---|---|---|---|
| Product Owner | Mohammad (acting) | APPROVED WITH CONDITIONS | 2026-12-31 |
| Technical Authority / CTO | Mohammad (acting) | APPROVED WITH CONDITIONS | 2026-12-31 |
| QA Authority | Mohammad (acting) | APPROVED WITH CONDITIONS | 2026-12-31 |
| Security Authority | Mohammad (acting) | APPROVED WITH CONDITIONS | 2026-12-31 |

No approval is implied by authorship or revision of this document.

---

# 1. Purpose and Authority

## 1.1 Purpose

This Master Plan defines the strategic direction, governance model, scope hierarchy, project lifecycle, decision controls, and planning baseline for the AI-Driven Software Quality Engineering Platform.

It is the high-level coordinating document for product definition, requirements engineering, domain design, architecture, AI governance, implementation planning, verification, and release governance.

## 1.2 Authority and Limits

This document establishes planning direction only. It does not:

- Approve the final product scope or MVP.
- Select a technology stack or deployment topology.
- Approve a detailed system or agent architecture.
- Authorize production code, infrastructure deployment, or application discovery.
- Establish a delivery schedule, budget, or staffing commitment.
- Guarantee the correctness or completeness of AI outputs.

Those matters require their own analysis, decision records, and approvals.

## 1.3 Governing Rule

When this Master Plan conflicts with an approved lower-level artifact, the conflict must be recorded and resolved through change control. Until the Master Plan is approved, this document and related drafts are planning proposals rather than binding project baselines.

---

# 2. Executive Summary

## 2.1 Product Definition

The project aims to design and develop an AI-driven Software Quality Engineering Platform that transforms authorized software information into structured, evidence-linked, reviewable, and actionable quality knowledge.

The long-term product vision spans software discovery, requirements and business understanding, knowledge management, risk analysis, test engineering, controlled execution, evidence collection, result analysis, traceability, and continuous quality improvement.

The defining product proposition is not simply automated test generation. It is the ability to maintain explicit, reviewable relationships between information sources, evidence items, knowledge claims, requirements, business rules, risks, test artifacts, execution records, and verification outcomes.

## 2.2 Central Product Thesis

Every material quality claim or decision should be traceable, where applicable, to its origin, supporting evidence, related software knowledge, relevant requirement or risk, verification method, and available verification result.

The platform must distinguish information origin, claim basis, human validation status, knowledge state, and evidence source-link check status. These are separate dimensions and must not be collapsed into one status field. A source-link match does not establish the truth of a source or verify application behavior.

## 2.3 Product Positioning

**Category:** AI-Driven Software Quality Engineering.  
**Product form:** Web-first software platform.  
**Strategic position:** An evidence-driven quality engineering environment connecting software understanding, risk analysis, test design, and (in later releases) controlled verification through a unified traceability model.

The platform is intended to augment QA and software engineering professionals, not to remove human accountability for consequential quality decisions.

## 2.4 Strategic Value

The platform seeks to reduce the gap between understanding software and demonstrating what has actually been tested or verified. It should help teams answer:

1. What information is available about this application and version?
2. Which sources and evidence support each material knowledge claim?
3. Which requirements, business rules, features, and dependencies have been identified?
4. Which claims are inferred, unreviewed, conflicting, or unknown?
5. Which quality risks arise from the known requirements and behavior?
6. Which approved test artifacts are intended to address those requirements and risks?
7. Which requirements and risks have no suitable test relationship?
8. When execution is supported, what was run and what evidence was recorded?
9. What can and cannot reasonably be concluded from the available verification evidence?

## 2.5 Product Scope Hierarchy

For consistency, all project artifacts must distinguish four scope levels:

1. **Long-Term Product Vision:** The complete strategic capability space the product may eventually address.
2. **Release Scope:** Capabilities approved for a specific release after product and technical review.
3. **MVP Mandatory Scope:** The smallest approved set of capabilities required to validate the product's central value hypothesis.
4. **Optional Experiment / Explicit Exclusion:** A time-boxed experiment that does not affect MVP acceptance, or a capability explicitly excluded from a release.

A capability in the long-term vision is not automatically part of the MVP. A proposed release capability is not committed until formally approved.

## 2.6 MVP Direction

The proposed MVP will validate a bounded, document-led journey:

**Project and application version → supported information ingestion → source-linked extraction → human validation → initial risk identification → test scenario and test case design → requirement/risk traceability → design traceability reporting.**

An OpenAPI specification may be supplied as an optional input. Authorized application URL discovery may be evaluated as an optional, controlled experiment. Full UI/API test execution is not a mandatory MVP acceptance capability.

## 2.7 Current Baseline

- Product direction: Evidence-Driven Software Quality Engineering.
- Primary interface direction: Web-first.
- Long-term vision: End-to-end quality engineering support.
- MVP: Proposed, not approved.
- Technology stack: Not selected.
- Deployment model: Not selected.
- Detailed architecture: Not approved.
- Implementation: Not authorized.
- Gate-0: Approved with conditions (2026-12-31).

---

# 3. Product Identity and Vision

## 3.1 Working Name

AI-Driven Software Quality Engineering Platform. Commercial name is not decided.

## 3.2 Vision

Establish an intelligent, evidence-driven environment that helps organizations understand, verify, measure, and continuously improve software quality.

## 3.3 Mission

Transform available and authorized software information into structured knowledge, connect that knowledge to meaningful quality risks and testing activities, and provide traceable support for quality engineering decisions.

## 3.4 Product Principles

| ID | Principle | Required Interpretation |
|---|---|---|
| PP-01 | Evidence before assertion | Important claims should reference their supporting sources or evidence where applicable. |
| PP-02 | Traceability by design | Relationships among artifacts are explicit, typed, reviewable, and version-aware. |
| PP-03 | Separate facts from inference | Observations, documentation, user assertions, and model inferences remain distinguishable. |
| PP-04 | Human governance | Approval authority remains with authorized people for defined consequential decisions. |
| PP-05 | Least privilege | Users, services, and agents receive only the permissions required for their approved tasks. |
| PP-06 | Controlled autonomy | Automated actions operate within explicit scope, policy, budget, and stop conditions. |
| PP-07 | Measurable quality | Product and AI quality are evaluated using defined datasets, rubrics, and baselines. |
| PP-08 | Version awareness | Knowledge and relationships are associated with the relevant application and artifact versions. |
| PP-09 | Uncertainty transparency | Unknowns, conflicts, limitations, and unsupported areas are visible. |
| PP-10 | Technology neutrality | Technology choices follow requirements and documented evaluation, not preference alone. |
| PP-11 | Auditability | Material decisions, reviews, changes, and permitted tool actions are recorded. |
| PP-12 | Incremental delivery | Capabilities are introduced through controlled releases and acceptance gates. |

---

# 4. Problem Statement and Strategic Objectives

## 4.1 Problem Statement

Software teams often work with fragmented documentation, incomplete application understanding, manual requirement analysis, disconnected testing artifacts, inconsistent traceability, and limited visibility into what has actually been verified.

These conditions increase analysis effort, create opportunities for missed scenarios, weaken continuity across software versions, and make it difficult to substantiate quality assessments.

## 4.2 Strategic Objectives

| ID | Objective | Intended Outcome |
|---|---|---|
| OBJ-01 | Improve software understanding | Structured, version-aware application knowledge |
| OBJ-02 | Improve requirements intelligence | Reviewable requirements and business rule catalogues |
| OBJ-03 | Establish source and evidence management | Claims connected to identifiable information |
| OBJ-04 | Improve risk identification | Explicit, reviewable quality risk records |
| OBJ-05 | Improve test engineering | Useful test scenarios and cases connected to requirements and risks |
| OBJ-06 | Establish traceability | Explicit relationships across the quality lifecycle |
| OBJ-07 | Improve test design visibility | Identified unlinked requirements and risks |
| OBJ-08 | Support controlled verification | Auditable execution and evidence in later releases |
| OBJ-09 | Maintain knowledge across versions | Change-aware project knowledge |
| OBJ-10 | Measure AI reliability | Evaluation of output validity, evidence quality, policy compliance, and cost |

## 4.3 Success Is Not Equivalent to Automation Volume

The number of generated test cases, agent actions, discovered pages, or automated steps is not a sufficient measure of product value. The product must demonstrate useful, reviewed, and traceable outcomes and must report limitations honestly.

---

# 5. Product Capabilities

The following capability domains define the long-term product space. Their inclusion here does not place them automatically in MVP scope.

| Capability ID | Domain | Long-Term Description |
|---|---|---|
| C01 | Project Management | Projects, application versions, environments, users, roles, and history |
| C02 | Information Ingestion | Supported documents, specifications, assets, and permitted information sources |
| C03 | Software Discovery | Controlled inspection of authorized application behavior and interfaces |
| C04 | Business Intelligence | Requirements, business rules, use cases, processes, and exceptions |
| C05 | Architecture Intelligence | Documented or observed components, interfaces, and dependencies |
| C06 | API Intelligence | API specification and permitted API behavior analysis |
| C07 | Knowledge and Evidence Management | Sources, evidence items, knowledge claims, relationships, review, and versioning |
| C08 | Risk Intelligence | Risk identification, analysis, treatment, acceptance, and residual risk |
| C09 | Test Engineering | Strategy, scenarios, test cases, data, review, and approval |
| C10 | Test Management and Execution | Runs, controlled UI/API execution, state, retry, and cancellation |
| C11 | Result Intelligence | Outcome analysis, evidence, and defect candidates |
| C12 | Coverage and Traceability | Design, execution, and verification relationship reporting |
| C13 | Automation Intelligence | Automation suitability, prioritization, and maintenance recommendations |
| C14 | AI Orchestration and Evaluation | Model routing, task workflows, tool policies, evaluation, and recovery |
| C15 | Reporting | Knowledge, risk, traceability, execution, and quality reports |
| C16 | Security and Governance | Identity, authorization, isolation, secrets, audit, retention, and policy |
| C17 | Integration Management | Approved connections to development, test, issue, CI/CD, and monitoring systems |

---

# 6. Scope Baseline

## 6.1 Long-Term Product Vision Scope

The long-term vision may include all capability domains listed in Section 5, including application discovery, architecture intelligence, test execution, result intelligence, automation intelligence, and enterprise integrations.

## 6.2 Proposed MVP Mandatory Scope

The proposed MVP is limited to the following validation journey:

1. Create a project and identify the target application and version or evaluation baseline.
2. Ingest supported requirements and business documentation.
3. Optionally ingest an OpenAPI specification where available.
4. Extract candidate requirements, business rules, and relevant features.
5. Attach pinpoint source references or evidence items to extracted claims where the source permits it.
6. Distinguish documented, observed, user-supplied, and inferred claims.
7. Allow an authorized reviewer to accept, correct, reject, or defer extracted artifacts.
8. Identify candidate quality risks and connect them to relevant reviewed requirements or rules.
9. Generate test scenarios and test cases from reviewed knowledge and accepted risks.
10. Allow human review and approval of test artifacts.
11. Create typed relationships between requirements, risks, evidence, and test artifacts.
12. Report design traceability, missing links, unsupported claims, and unresolved review items.
13. Export or present structured project outputs and an audit history appropriate to the MVP.

## 6.3 Optional, Non-Gating MVP Experiment

Limited application URL discovery may be evaluated as an experiment only when:

- The application owner has explicitly authorized the activity.
- The target domains, environment, paths, and permitted actions are defined.
- Network access is restricted to the approved scope.
- Read-only behavior is the default.
- Rate and concurrency limits are defined.
- Redirect and destination checks prevent access outside the approved boundary.
- Credentials are protected and not exposed to model prompts or logs unnecessarily.
- The activity can be stopped immediately and is auditable.

The experiment must not become a mandatory MVP acceptance condition unless a formal scope change is approved.

## 6.4 Optional Input

An OpenAPI/Swagger specification is an optional input for the MVP. If absent, the platform must disclose that API-specific analysis is unavailable rather than infer undocumented endpoints.

## 6.5 Explicit MVP Exclusions

Unless separately approved through change control, the MVP excludes:

- Mandatory UI or API test execution.
- Full autonomous end-to-end testing.
- Unrestricted crawling or network exploration.
- Production environment testing.
- Destructive testing.
- Production data modification.
- Automatic defect creation, closure, or remediation.
- Full architecture reconstruction.
- Advanced automation framework generation.
- Enterprise-scale integration ecosystem.
- Native desktop application.
- A committed multi-agent implementation.

## 6.6 Release Scope Control

A capability moves into an approved release only after its user value, acceptance criteria, dependencies, security effects, operational cost, and delivery feasibility have been reviewed and recorded.

---

# 7. MVP Validation Hypothesis and Acceptance Boundary

## 7.1 Central Hypothesis

Given a bounded set of authorized requirements and business information for a target application, the platform can produce a useful, human-reviewable knowledge model and a set of risk-informed test artifacts whose important relationships are supported by traceable source evidence.

## 7.2 Mandatory Demonstration

The MVP demonstration must show at least one complete example of:

- A source document and a pinpoint reference to relevant content.
- An extracted knowledge artifact with an explicit basis and validation status.
- A human review action and its history.
- A quality risk linked to relevant reviewed knowledge.
- An approved test scenario or case linked to a requirement and/or risk.
- A report that distinguishes linked, unlinked, unreviewed, conflicting, and excluded items.

## 7.3 What the MVP Must Not Claim

The MVP must not claim:

- Complete understanding of the target application.
- Complete requirements coverage.
- Execution or verification of tests that were not run.
- Risk mitigation merely because a test case was designed.
- Verified correctness merely because an AI output passed schema validation.
- Backend or architecture knowledge that was not supported by accessible sources or observations.

## 7.4 Pilot Comparison

Where feasible, pilot outcomes should be compared with a documented baseline workflow. The comparison method, application selection, participant roles, sample size, reviewer rubric, and success thresholds must be approved before interpreting results.

---

# 8. Core Domain Concepts and Information Model Direction

This section establishes conceptual boundaries only. Detailed entities, attributes, cardinalities, schemas, and API contracts belong in Domain Design and Architecture.

## 8.1 Source

A **Source** is an identifiable information container or origin from which information may be obtained. Examples include a requirements document, business process document, API specification, application page, user-provided statement, log, or execution record.

A source should have, where applicable: unique identifier, source type, title or locator, owner or origin, version, acquisition time, access classification, and availability state.

## 8.2 Evidence Item

An **Evidence Item** is a specific, addressable piece of information or recorded observation associated with a source. Examples include a document excerpt with page/section coordinates, an API schema fragment, an application observation event, a screenshot, a relevant log excerpt, or an execution artifact.

An evidence item should identify its source, locator or capture context, acquisition time, relevant application/version context, integrity metadata where appropriate, and handling restrictions.

A source is not itself necessarily sufficient evidence for every claim made about its contents. Evidence should be pinpointed as precisely as practical.

## 8.3 Knowledge Artifact / Claim

A **Knowledge Artifact** is a structured representation of a claim or domain object, such as a requirement, business rule, feature, process, module, interface, dependency, assumption, or risk.

Where applicable, a claim records its content, scope, application version, origin/basis, supporting evidence references, validation state, owner/reviewer, and change history.

## 8.4 Traceability Relationship

A **Traceability Relationship** is an explicit, typed connection between two identified artifacts. It must not be treated as validated merely because a link exists.

A relationship should record:

- Unique relationship identifier.
- Source and target artifact identifiers.
- Relationship type.
- Origin (user-created, system-derived, or AI-proposed).
- Supporting evidence or rationale, where applicable.
- Review/validation status.
- Relevant project and application version context.
- Creation and change history.

## 8.5 Test Artifacts

A test scenario describes a condition, flow, or behavior to be evaluated. A test case specifies sufficiently concrete preconditions, inputs, steps or actions, and expected results to support review and, where applicable, execution.

A generated test artifact is a candidate until it has passed the required review and approval process.

## 8.6 Execution and Result Artifacts

An execution record identifies an actual test run or verification activity. A result artifact records the outcome and references the test definition, run context, environment, time, and available supporting evidence.

An unexecuted test case must never be represented as an execution result.

---

# 9. Classification Model — Separate Dimensions

The earlier single-list classification has been replaced. The following dimensions are independent and must not be collapsed into one status field. **This Section 9 is the canonical controlled-value definition for the project.** Product Charter Section 12 summarizes the same values; Product Scope Section 9.1.1 applies them to the MVP. Any change to a shared controlled value requires coordinated change control across the three documents.

## 9.1 Information Origin

| Value | Meaning |
|---|---|
| DOCUMENT | Information originated in a document or specification |
| APPLICATION_OBSERVATION | Information was directly observed in an authorized application interaction |
| USER_PROVIDED | Information was explicitly supplied by a user or authorized stakeholder |
| EXECUTION_RECORD | Information originated from a recorded test or verification execution |
| SYSTEM_DERIVED | Information was produced by a deterministic system process |

## 9.2 Claim Basis

| Value | Meaning |
|---|---|
| DIRECTLY_DOCUMENTED | The claim is directly supported by cited document content |
| DIRECTLY_OBSERVED | The claim describes a recorded observation |
| USER_ASSERTED | The claim reflects an explicit user assertion not independently verified |
| INFERRED | The claim is a reasoned conclusion derived from one or more inputs |
| MIXED_BASIS | The claim depends on more than one basis type |

## 9.3 Validation Status

| Value | Meaning |
|---|---|
| UNREVIEWED | No designated review has been completed |
| REVIEWED | A reviewer examined the artifact; this does not automatically mean it was independently verified |
| REJECTED | The artifact was rejected under a recorded review or validation decision |
| NEEDS_UPDATE | The artifact may no longer be valid or requires re-evaluation |

## 9.4 Knowledge State

| Value | Meaning |
|---|---|
| ACTIVE | Current and usable within its defined scope |
| UNKNOWN | The relevant information is not currently known or established |
| CONFLICTED | Two or more relevant sources or claims conflict and the conflict is unresolved |
| SUPERSEDED | Replaced by a later artifact or version |
| RESOLVED | A previously unknown or conflicting matter has been resolved and the resolution recorded |

UNKNOWN and CONFLICTED may be represented as explicit knowledge records or issue states, depending on the detailed domain model.

## 9.5 Evidence Source-Link Check Status

Evidence source-link checking is separate from the knowledge-artifact Validation Status. Its controlled values are:

| Value | Meaning |
|---|---|
| NOT_CHECKED | No source-link check has been completed |
| MATCHED | The locator resolves to the identified source revision and the recorded excerpt corresponds to the source content under the approved comparison/normalization rule |
| MISMATCHED | The locator resolves but the source revision, location, or excerpt does not correspond to the recorded evidence |
| INDETERMINATE | The source is unavailable, the locator cannot be resolved, or evidence is insufficient to determine correspondence |

`MATCHED` verifies only source revision/locator/excerpt correspondence. It does not prove that the source is true, that a knowledge claim is correct, or that application behavior has been verified. A check record should retain the source revision, locator, comparison method/rule, checker identity or process, timestamp, and result.

## 9.6 Confidence

A model confidence or score, if retained, is a separate optional attribute. It must not be treated as proof, validation, source-link verification, or a calibrated probability unless calibration has been demonstrated for the relevant task and dataset.

---

# 10. Traceability Relationship Direction

The following relationship types are proposed for Domain Design. Exact names may be normalized later, but their semantics must be preserved.

| Relationship | Meaning |
|---|---|
| EVIDENCE_SUPPORTS_CLAIM | Evidence supports a knowledge claim |
| CLAIM_DERIVED_FROM | A claim was derived from another claim or set of information |
| REQUIREMENT_REFINES | A requirement refines or decomposes another requirement |
| FEATURE_REALIZES_REQUIREMENT | A feature is associated with implementing a requirement |
| RISK_AFFECTS | A risk affects a requirement, feature, process, or component |
| TEST_VERIFIES_REQUIREMENT | A test is designed to verify a requirement |
| TEST_ADDRESSES_RISK | A test is intended to provide information about or address a risk |
| EXECUTION_RUNS_TEST | An execution record represents a run of a defined test |
| RESULT_RECORDS_EXECUTION | A result records the outcome of an execution |
| EVIDENCE_SUPPORTS_RESULT | Evidence supports an execution result or its interpretation |

The relationship model must support origin, evidence/rationale, review status, version context, and history.

A link is not proof of adequacy. In particular:

- A test linked to a requirement may still be inadequate.
- A test linked to a risk does not mean the risk is mitigated.
- A test case that has not run provides no execution evidence.
- A passed execution only supports a verification conclusion within the test's defined scope and conditions.

---

# 11. Coverage, Traceability, and Quality Measurement

The term **coverage** must always be qualified by what is being measured, its denominator, time/context, and validation rules.

## 11.1 Test Design Traceability Rate

For an agreed scope and baseline:

**Numerator:** Number of validated, in-scope, testable requirements with at least one approved test case connected through an accepted/validated `TEST_VERIFIES_REQUIREMENT` relationship.

**Denominator:** Total validated, in-scope, testable requirements in that baseline.

**Rate:** Numerator ÷ Denominator × 100.

This measures the presence of approved test design relationships. It does not establish that the tests were executed or that the requirements passed verification.

The report must disclose excluded, unknown, conflicted, non-testable, and unreviewed requirements separately. If the denominator is zero or undefined, the rate must be reported as not applicable rather than 100%.

## 11.2 Risk-to-Test Traceability Rate

**Numerator:** Number of accepted in-scope risks with at least one approved test artifact connected through an accepted/validated `TEST_ADDRESSES_RISK` relationship.

**Denominator:** Total accepted in-scope risks considered addressable by testing under the agreed method.

This measures test design linkage only. It is not a risk mitigation rate and does not establish residual risk reduction.

## 11.3 Execution Coverage

Execution coverage is a later-release metric. Its definition must specify a test cycle or reporting window.

A proposed measure is the percentage of eligible in-scope requirements with at least one linked test execution record in the selected cycle. The report must distinguish completed, failed, blocked, skipped, cancelled, and inconclusive runs. An execution record alone does not mean successful verification.

## 11.4 Verification Outcome

Verification outcome summarizes the results of applicable completed verification activities against explicit acceptance criteria. The method must define how multiple tests, conflicting results, blocked tests, and inconclusive results affect the requirement-level conclusion.

At minimum, report:

- PASS — defined verification criteria satisfied by the required evidence.
- FAIL — evidence demonstrates one or more criteria were not satisfied.
- BLOCKED — verification could not be completed because of a blocking condition.
- INCONCLUSIVE — evidence is insufficient or ambiguous.
- NOT_RUN — no applicable execution has been recorded.

## 11.5 Coverage Reporting Rules

Reports must state the metric name, formula, scope, denominator, baseline/version, reporting period, inclusion/exclusion rules, relationship validation requirement, and data timestamp.

No coverage percentage alone may be presented as proof that an application is defect-free or fully tested.

---

# 12. Risk Management Semantics

Risk identification, test traceability, risk treatment, and residual risk are separate concepts.

1. **Risk Identification:** Record a potential event or condition, its cause, consequence, context, and evidence or rationale.
2. **Risk Assessment:** Evaluate likelihood, impact, exposure, and uncertainty using an approved method.
3. **Risk-to-Test Traceability:** Link an accepted risk to tests intended to investigate or evaluate it.
4. **Test Design Approval:** Review whether the proposed tests are appropriate for the stated risk.
5. **Execution:** Run the relevant tests where execution is supported and authorized.
6. **Verification Outcome:** Interpret results against defined criteria.
7. **Risk Treatment:** Record mitigation, avoidance, transfer, or acceptance actions, with responsible owner and status.
8. **Residual Risk Assessment:** Reassess remaining risk after treatment and available evidence.
9. **Risk Closure or Acceptance:** Close or accept only under an authorized, documented decision.

A risk must not be marked mitigated, reduced, or closed merely because a test case exists or a traceability link has been created.

---

# 13. Inputs and Outputs

## 13.1 Proposed MVP Inputs

| Input | Classification | MVP Treatment |
|---|---|---|
| Requirements/business documents | Core input | Supported formats must be defined and validated |
| Application and version context | Core metadata | Required to scope the project knowledge |
| OpenAPI/Swagger specification | Optional input | Analyze when supplied; do not infer missing API detail |
| Existing test assets | Optional input | Consider for comparison or reuse when supported |
| Application URL | Conditional | Only for an explicitly authorized, bounded experiment |
| Credentials | Conditional sensitive input | Not required for document-led MVP; separate secret-handling policy required if introduced |
| Database access | Excluded from MVP baseline | No database connection unless separately approved |
| Logs/monitoring | Optional/future | Require data classification and access approval |

## 13.2 Proposed MVP Outputs

- Project and application context record.
- Source inventory.
- Pinpoint evidence references.
- Candidate and reviewed requirements.
- Candidate and reviewed business rules.
- Feature records where supported.
- Conflict and uncertainty records.
- Candidate and accepted quality risks.
- Test scenarios and test cases.
- Requirement-to-test design traceability report.
- Risk-to-test traceability report.
- Unlinked/orphan artifact report.
- Review history and structured export.

Execution reports, execution coverage, and verification outcomes are not mandatory MVP outputs unless an execution experiment is separately approved and clearly marked.

---

# 14. Security, Discovery, and Data Governance

## 14.1 General Security Principles

- Least privilege and default-deny access.
- Explicit authorization for target access and tool use.
- Project and customer data isolation appropriate to the deployment model.
- Secure secret storage and redaction.
- Auditability of material actions.
- Data minimization and defined retention/deletion rules.
- No unapproved transfer of customer data to external services.

## 14.2 Discovery Authorization

Before any application discovery activity, the project must record:

- Authorizing party and evidence of authorization.
- Target application and environment.
- Approved domains, hosts, paths, and network ranges where relevant.
- Permitted interaction types and prohibited actions.
- Rate and concurrency limits.
- Authentication method and credential handling rules.
- Redirect and destination restrictions.
- Data collection and retention boundaries.
- Stop conditions and contact/escalation path.
- Audit and reporting requirements.

A URL supplied by a user is not, by itself, sufficient proof of authorization for every resource or action reachable from that URL.

Production discovery and state-changing operations are disabled by default. Security requirements and technical controls must be designed before implementation of discovery tooling.

## 14.3 Data Governance Decisions

The following remain open and must be resolved before architecture approval where relevant:

- SaaS, single-tenant cloud, on-premises, or hybrid deployment.
- Tenant and project isolation boundaries.
- Data residency and regional constraints.
- Data retention, export, and deletion.
- Encryption in transit and at rest.
- Model provider data handling and training-use terms.
- Evidence storage and integrity requirements.
- Backup, restore, and disaster recovery.
- Customer-managed keys or private models, if required.

---

# 15. AI and Automation Governance

## 15.1 AI Capability Does Not Require Multi-Agent Architecture

The product may use conventional services, model-assisted workflows, tool-using agents, or multi-agent orchestration. The architecture must choose the simplest approach that meets reliability, governance, maintainability, and cost requirements.

A multi-agent framework is not a pre-approved architectural requirement.

## 15.2 AI Output Controls

- Validate structured output against explicit schemas.
- Preserve source and evidence references.
- Distinguish candidate outputs from reviewed/approved artifacts.
- Record model and workflow version where necessary for reproducibility.
- Evaluate task quality against datasets and rubrics.
- Detect and expose uncertainty, conflicts, and unsupported claims.
- Apply policy checks before tool access or external actions.
- Do not interpret schema validity as factual correctness.

## 15.3 Human Authority

AI may propose requirements, rules, risks, relationships, and tests. The required human approval level depends on the artifact's risk and intended use. No model output independently authorizes production changes, destructive testing, or unrestricted discovery.

---

# 16. Product Quality and Evaluation Framework

The evaluation framework must be designed before MVP success is claimed.

## 16.1 Evaluation Dimensions

- Requirement extraction quality.
- Business rule extraction quality.
- Source attribution and evidence pinpointing accuracy.
- Claim basis classification accuracy.
- Conflict and ambiguity detection quality.
- Risk identification usefulness.
- Test case validity and reviewer acceptance.
- Traceability relationship correctness.
- Duplicate and unsupported artifact rate.
- Policy and tool-use compliance.
- Reproducibility and version regression.
- Operational latency and cost.

## 16.2 Evaluation Method

Before setting numeric targets, define:

1. Representative evaluation dataset and its permissions.
2. Reference annotations or explicit reviewer rubrics.
3. Reviewer qualifications and conflict handling.
4. Sampling rules and minimum evaluation size.
5. Baseline manual workflow and measurement method.
6. Scoring rules, including partial and uncertain results.
7. Regression test set and version comparison method.
8. Cost and latency collection procedure.
9. Reporting format and limitations.

## 16.3 Metric Governance

Reviewer acceptance rate must define what counts as a material correction. Accuracy measures must define the unit of analysis and reference standard. Numeric acceptance thresholds remain unset until the baseline and evaluation method are approved.

---

# 17. User Roles and Stakeholders

Proposed roles include:

- Product Owner.
- Executive Sponsor.
- QA Engineer.
- QA Lead / QA Manager.
- Automation Engineer.
- Business Analyst.
- Software Architect.
- Developer.
- Security Reviewer.
- Administrator.
- AI System Operator.
- Auditor.

The primary user hypothesis is the QA Engineer; the primary reviewer hypothesis is the QA Lead. The potential economic buyer may be a QA Manager, Head of Quality Engineering, or Engineering Management. These hypotheses require customer discovery and are not validated market facts.

Actual individuals, decision authorities, and approval delegations have not been assigned.

---

# 18. Architecture Direction and Technology Status

## 18.1 Architecture Direction

- Web-first product experience.
- API-oriented service boundaries where justified.
- Modular domain design.
- Structured data and explicit traceability relationships.
- Controlled tool and integration layer.
- Human review and governance workflows.
- Version-aware project knowledge.

## 18.2 Technology Status

| Area | Status |
|---|---|
| Backend language/framework | Not decided |
| Frontend framework | Not decided |
| Primary database | Not decided |
| Search/vector technology | Not decided |
| AI model/provider strategy | Not decided |
| Agent framework | Not decided; multi-agent not mandated |
| Workflow engine | Not decided |
| Document processing | Not decided |
| Browser/discovery technology | Not decided |
| Test execution engine | Not decided; not mandatory for MVP |
| Deployment model | Not decided |
| Local execution runner | Not decided |
| Observability stack | Not decided |

Technology decisions require requirements, option comparison, security review, operational analysis, and an Architecture Decision Record (ADR).

---

# 19. Project Lifecycle and Deliverables

| Phase | Name | Main Deliverables |
|---|---|---|
| P0 | Product Foundation | Master Plan, Product Charter, Product Scope draft, open questions, decision and risk registers, Gate-0 review |
| P1 | Requirements and MVP Definition | Epics, functional/non-functional requirements, MVP acceptance criteria, prioritized backlog |
| P2 | Domain and QA Model | Glossary, source/evidence/knowledge model, relationship model, risk and test domain model |
| P3 | System Architecture | Context, container/component views, data architecture, security architecture, ADRs |
| P4 | AI and Workflow Design | AI use-case design, task workflows, evaluation plan, model/tool policies, agent decisions if justified |
| P5 | Detailed Design | UX flows, API contracts, schemas, operational design, implementation-ready backlog |
| P6 | Implementation | Approved product increments and technical documentation |
| P7 | Verification and Validation | Functional, security, performance, reliability, AI evaluation and traceability results |
| P8 | Pilot and Release | Pilot report, release decision, operating procedures, support readiness |
| P9 | Continuous Improvement | Change-impact analysis, improvement backlog, product evolution |

## 19.1 Phase Gate Sequence

- G0 — Product Foundation Approval.
- G1 — Requirements and MVP Approval.
- G2 — Domain and QA Model Approval.
- G3 — System Architecture Approval.
- G4 — AI/Workflow Architecture Approval.
- G5 — Implementation Authorization.
- G6 — Implementation Completion Acceptance.
- G7 — Verification and Validation Acceptance.
- G8 — Release Authorization.

Completion of a document or phase does not automatically pass its gate. Each gate requires documented criteria, findings disposition, approver, decision, and conditions.

## 19.2 Gate Decision States

NOT READY; UNDER REVIEW; APPROVED; APPROVED WITH CONDITIONS; BLOCKED; REJECTED; DEFERRED.

---

# 20. Governance, Decisions, and Change Control

## 20.1 Decision Record

Every material decision should record ID, title, context, problem, options, evaluation criteria, selected option, rationale, consequences, dependencies, risks, approver, date, and revisit conditions.

## 20.2 Change Request

A material change must identify affected scope, requirements, architecture, data, security, cost, schedule, dependencies, evaluation, and acceptance criteria. Approved changes must update all affected controlled documents.

## 20.3 Authoritative Registers

The project should maintain one authoritative register for each of the following:

- Decision Log.
- Risk Register.
- Open Questions Register.
- Dependency Register.
- Review Findings Register.
- Change Log.
- Phase Gate Register.

Other documents should reference register IDs rather than maintain competing copies of the same records.

## 20.4 Review Severity

- BLOCKER — prevents approval or dependent activity unless formally resolved or exception-approved.
- HIGH — significant impact requiring resolution before the affected design or baseline approval.
- MEDIUM — must be assigned and resolved at the appropriate phase.
- LOW — minor clarification or editorial improvement.

---

# 21. Initial Risk Register Summary

| ID | Risk | Initial Status |
|---|---|---|
| R-001 | Scope expansion beyond a demonstrable MVP | Open |
| R-002 | AI-generated unsupported or incorrect claims | Open |
| R-003 | Incomplete application discovery | Open |
| R-004 | Incorrect requirement/business rule extraction | Open |
| R-005 | Unauthorized discovery or tool actions | Open |
| R-006 | Sensitive data exposure | Open |
| R-007 | Excessive AI and infrastructure cost | Open |
| R-008 | Vendor lock-in | Open |
| R-009 | Misleading traceability or coverage claims | Open |
| R-010 | Excessive architectural complexity | Open |
| R-011 | Unreliable future test execution | Open |
| R-012 | Incorrect defect candidate classification | Open |
| R-013 | Insufficient evaluation data | Open |
| R-014 | Cross-project context or data contamination | Open |
| R-015 | Uncontrolled permissions | Open |
| R-016 | External model/service dependency | Open |
| R-017 | Uncontrolled knowledge version changes | Open |
| R-018 | Low reviewer efficiency or adoption | Open |
| R-019 | Weak automation recommendations | Open |
| R-020 | Test environment side effects | Open |

Likelihood, impact, risk owner, mitigation, contingency, and residual risk must be defined in the authoritative Risk Register.

---

# 22. Assumptions and Constraints

## 22.1 Assumptions

| ID | Assumption | Status |
|---|---|---|
| A-001 | Web-first is an appropriate primary product direction | Agreed direction; formal approval pending |
| A-002 | Authorized software information can be obtained for a pilot | Unverified |
| A-003 | QA professionals will review material AI outputs | Proposed; validate in discovery |
| A-004 | A document-led MVP can demonstrate the central value | Proposed hypothesis |
| A-005 | AI assistance can improve relevant workflow efficiency | To validate |
| A-006 | A representative pilot application can be selected | Unverified |
| A-007 | Evaluation datasets or rubrics can be created | To validate |
| A-008 | The product will evolve incrementally | Proposed governance direction |

## 22.2 Constraints

- No unauthorized access or discovery.
- No default production testing or modification.
- No claim of execution without an execution record.
- No claim of verification based solely on a generated test.
- No risk mitigation claim based solely on a test relationship.
- No technology selection without documented evaluation.
- No implementation before Gate-5 authorization.
- No unsupported completeness or coverage claims.

---

# 23. Open Decisions and Questions

The authoritative question register is `00-governance/03-Open-Questions.md`. Initial high-priority questions include:

- Which initial customer segment should be targeted?
- Who is the economic buyer and budget owner?
- Which application type is suitable for the pilot?
- What deployment options must be supported by the first commercial release?
- What data retention, residency, and model-provider constraints apply?
- Which file formats are mandatory for the MVP?
- What are the evaluation dataset and reviewer criteria?
- What numerical success thresholds are justified by the baseline?
- Is local network discovery required in a future release?
- What commercial model is viable?

No answer is presumed by this Master Plan.

---

# 24. Phase 0 Work Plan and Exit Criteria

## 24.1 Phase 0 Work Plan

| Step | Activity | Deliverable | Status |
|---|---|---|---|
| P0-01 | Establish Master Plan | `00-Master-Plan.md` | Draft R3 — Under Review |
| P0-02 | Establish Product Charter | `01-Product-Charter.md` | Draft R3 — Under Review |
| P0-03 | Define product scope | `02-Product-Scope.md` | Draft R5 — Under Review |
| P0-04 | Consolidate open questions | `03-Open-Questions.md` | Not started |
| P0-05 | Align decision and risk registers | Decision/Risk Registers | Not started |
| P0-06 | Establish glossary and conceptual model plan | Glossary / Domain Plan | Not started |
| P0-07 | Integrated review | Integrated baseline review report | Analytical consistency review completed; formal authority review pending |
| P0-08 | Resolve findings | Correction register | Draft-level corrections applied; formal disposition pending |
| P0-09 | Gate-0 decision | Gate-0 decision record | Recorded — APPROVED WITH CONDITIONS (G0-04) |

## 24.2 Phase 0 Exit Criteria

| ID | Criterion | Current Status |
|---|---|---|
| EC-001 | Product identity and vision documented | Documented; approval pending |
| EC-002 | Business problem and target hypotheses documented | Documented; market validation pending |
| EC-003 | Product scope hierarchy established | Documented |
| EC-004 | MVP validation journey bounded | Proposed; approval pending |
| EC-005 | Source/evidence/knowledge/relationship concepts separated | Conceptually defined; domain review pending |
| EC-006 | Coverage and risk semantics corrected | Documented; QA review pending |
| EC-007 | Discovery authorization boundaries documented | Baseline defined; security review pending |
| EC-008 | Critical assumptions and open questions registered | Partial; register consolidation pending |
| EC-009 | Product and governance documents reviewed | Initial review completed; re-review pending |
| EC-010 | Blocker and required High findings resolved | Not complete |
| EC-011 | Master Plan and Charter formally approved | Approved with conditions (G0-02) |
| EC-012 | Gate-0 decision recorded | Recorded — approved with conditions (G0-04) |

## 24.3 Gate-0 Status

**APPROVED WITH CONDITIONS (recorded 2026-12-31 in `AI-Quality-Platform-Gate0-Governance-Package/G0-04-Gate-0-Decision-Record.md`).** The three baseline documents are approved with conditions C-001 through C-005. Implementation remains not authorized. Required findings not yet closed are carried as conditions.

---

# 25. Immediate Next Steps

1. Review Master Plan Draft R3, Product Charter Draft R3, and Product Scope Draft R5 together.
2. Complete formal approval of Product Scope Draft R5 after integrated review and authorized sign-off.
3. Establish the authoritative Open Questions, Decision, Risk, and Review registers.
4. Obtain Product, QA, Architecture, and Security review of the revised foundations.
5. Record a formal Gate-0 decision only when its exit criteria are met.
6. Proceed to Requirements Engineering only after the relevant approval.

---

# 26. Implementation Authorization

```text
Production Code: NOT AUTHORIZED
Backend Implementation: NOT AUTHORIZED
Frontend Implementation: NOT AUTHORIZED
AI / Agent Implementation: NOT AUTHORIZED
Infrastructure Deployment: NOT AUTHORIZED
Application Discovery: NOT AUTHORIZED BY THIS DOCUMENT
Test Execution: NOT AUTHORIZED BY THIS DOCUMENT
Gate-0: APPROVED WITH CONDITIONS
```

A bounded research or prototype activity, if needed, requires its own written scope, permissions, data handling rules, and authorization.

---

# 27. Final Master Plan Statement

The project will pursue an evidence-driven Software Quality Engineering Platform whose long-term value lies in connecting software information to validated knowledge, quality risks, test design, and verifiable outcomes.

The initial product effort will be deliberately limited to a document-led and human-reviewed MVP journey that can demonstrate knowledge construction and traceability without relying on unrestricted discovery or mandatory autonomous execution.

All subsequent scope, architecture, AI, security, implementation, and release decisions will be governed by explicit requirements, documented evidence, review findings, and formal approval gates.

**Document Status:** APPROVED WITH CONDITIONS — BASELINE R3  
**Approval Status:** APPROVED WITH CONDITIONS  
**Project Phase:** PHASE 0 — PRODUCT FOUNDATION  
**Gate-0:** APPROVED WITH CONDITIONS  
**Implementation Authorization:** NOT AUTHORIZED

---

**End of Document — MAD-001 / Draft R3**
