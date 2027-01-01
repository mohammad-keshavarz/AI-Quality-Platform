# AI-Driven Software Quality Engineering Platform

# 02 — Risk Register

**Document ID:** GOV-RSK-001  
**Version:** Draft R1  
**Document Type:** Authoritative Project Risk Register  
**Project Phase:** Phase 0 — Product Foundation  
**Status:** DRAFT R1 — UNDER REVIEW  
**Approval Status:** NOT APPROVED  
**Issue Date:** 2026-12-30  
**Register Owner:** Not assigned  
**Source Baseline:** Master Plan Draft R3; Product Charter Draft R3; Product Scope Draft R5  

---

## 1. Purpose

This register consolidates project and product-delivery risks identified in the current planning baseline. It is the authoritative location for tracking exposure, ownership, response actions, residual exposure, and closure evidence.

The 20 initial risks below originate from Master Plan Draft R3, Section 21. Their initial status is `OPEN`. The source documents explicitly state that likelihood, impact, owner, mitigation, contingency, and residual risk have not yet been assessed in the authoritative register.

## 2. Boundary: Project Risks vs Product QA Risks

This register tracks risks to product discovery, planning, design, delivery, security, operations, evaluation, and adoption.

It is not the same as the product's future Risk Intelligence domain. Product/application quality risks discovered within customer projects are governed by the risk artifact taxonomy and workflow described in Product Scope Draft R5, including risk disposition and treatment paths. Do not mix project risk IDs `R-xxx` in this register with customer/application risk artifact IDs that will be defined during Domain Design.

## 3. Assessment Policy

### 3.1 Current Assessment State

No numerical likelihood, impact, or overall score is assigned in this initial register. The Master Plan explicitly leaves the risk scoring model open; Product Scope PS-Q-04 also asks which risk model and scoring approach should be adopted.

Therefore, for every initial risk:

- **Likelihood:** NOT ASSESSED.
- **Impact:** NOT ASSESSED.
- **Risk score / band:** NOT ASSESSED.
- **Risk owner:** NOT ASSIGNED.
- **Residual risk:** NOT ASSESSED.
- **Status:** OPEN.

Proposed controls below are planning recommendations derived from the current product constraints. They are not approved mitigation plans until an owner, action, due point, evidence, and authority are recorded.

### 3.2 Proposed Assessment Method (Not Yet Approved)

During risk-model design, the project should choose and approve a consistent likelihood/impact scale, define score calculation and thresholds, specify escalation rules, and decide whether qualitative overrides are needed. Do not populate scores until this method is approved.

### 3.3 Status Semantics

`OPEN` is the current source status for all 20 initial risks. Proposed future lifecycle statuses (for example, under analysis, mitigation planned, mitigation in progress, accepted, closed, or reopened) require governance approval before being used as controlled values.

## 4. Initial Risk Summary

| Risk ID | Risk | Category | Source Initial Status | Assessment |
|---|---|---|---|---|
| R-001 | Scope expansion beyond a demonstrable MVP | Product / Delivery | OPEN | Not assessed |
| R-002 | AI-generated unsupported or incorrect claims | AI / Quality | OPEN | Not assessed |
| R-003 | Incomplete application discovery | Product / Technical | OPEN | Not assessed |
| R-004 | Incorrect requirement/business rule extraction | Product / Quality | OPEN | Not assessed |
| R-005 | Unauthorized discovery or tool actions | Security | OPEN | Not assessed |
| R-006 | Sensitive data exposure | Security / Privacy | OPEN | Not assessed |
| R-007 | Excessive AI and infrastructure cost | Financial / Operational | OPEN | Not assessed |
| R-008 | Vendor lock-in | Strategic / Architecture | OPEN | Not assessed |
| R-009 | Misleading traceability or coverage claims | Quality / Governance | OPEN | Not assessed |
| R-010 | Excessive architectural complexity | Architecture | OPEN | Not assessed |
| R-011 | Unreliable future test execution | Technical / Quality | OPEN | Not assessed |
| R-012 | Incorrect defect candidate classification | AI / Quality | OPEN | Not assessed |
| R-013 | Insufficient evaluation data | AI / Validation | OPEN | Not assessed |
| R-014 | Cross-project context or data contamination | Data / Security | OPEN | Not assessed |
| R-015 | Uncontrolled permissions | Security / Governance | OPEN | Not assessed |
| R-016 | External model/service dependency | Operational / Strategic | OPEN | Not assessed |
| R-017 | Uncontrolled knowledge version changes | Data / Governance | OPEN | Not assessed |
| R-018 | Low reviewer efficiency or adoption | Product / UX | OPEN | Not assessed |
| R-019 | Weak automation recommendations | Product / QA | OPEN | Not assessed |
| R-020 | Test environment side effects | Operational / Security | OPEN | Not assessed |

## 5. Detailed Risk Records

### R-001 — Scope Expansion Beyond a Demonstrable MVP

- **Category:** Product / Delivery
- **Initial status:** OPEN
- **Risk statement:** The product scope may expand beyond the bounded document-led knowledge-to-test-design journey before the central value hypothesis is validated.
- **Potential causes:** Long-term capability vision being treated as an MVP commitment; optional discovery, test execution, integrations, or automation becoming hidden dependencies; unapproved feature requests.
- **Potential consequences:** Increased complexity, delayed validation, higher cost, unclear acceptance, and reduced ability to demonstrate a focused product outcome.
- **Proposed preventive controls:** Enforce the scope hierarchy (long-term vision, release scope, MVP mandatory scope, optional experiment, exclusion); require change impact analysis; keep optional experiments non-gating; link each mandatory feature to MVP acceptance criteria.
- **Proposed contingency:** De-scope nonessential features through a documented change decision and restore the minimum validation journey.
- **Review horizon:** Product Scope approval and each scope-change review.
- **Owner / due date:** Not assigned.

### R-002 — AI-Generated Unsupported or Incorrect Claims

- **Category:** AI / Quality
- **Initial status:** OPEN
- **Risk statement:** AI may generate claims, requirements, business rules, risks, or test artifacts that are unsupported, inaccurate, incomplete, or overconfident.
- **Potential causes:** Ambiguous or incomplete source material; extraction errors; model limitations; weak source attribution; hallucination; context loss.
- **Potential consequences:** Incorrect product understanding, invalid test design, false traceability, user distrust, and poor quality decisions.
- **Proposed preventive controls:** Require source/evidence references where applicable; separate documented, observed, user-provided, and inferred claims; represent unknowns and conflicts explicitly; validate structured outputs; require human review for material artifacts; evaluate against curated fixtures and rubrics; never equate model confidence with verification.
- **Proposed contingency:** Mark affected artifacts `NEEDS_UPDATE` or rejected as applicable, withdraw dependent relationships/metrics, preserve provenance, and rerun evaluation after correction.
- **Review horizon:** Domain Design, AI/Workflow Design, and MVP evaluation.
- **Owner / due date:** Not assigned.

### R-003 — Incomplete Application Discovery

- **Category:** Product / Technical
- **Initial status:** OPEN
- **Risk statement:** Any future application discovery capability may observe only part of the target system and create an incomplete or misleading picture of application behavior or structure.
- **Potential causes:** Authentication boundaries, inaccessible routes, role-specific behavior, network restrictions, dynamic content, undisclosed backend components, or discovery limits.
- **Potential consequences:** Missing features or dependencies, false completeness claims, missed quality risks, and incorrect test priorities.
- **Proposed preventive controls:** Keep application discovery optional and non-gating for MVP; document scope and authorization; label observations and limitations; do not infer inaccessible architecture as verified fact; maintain an explicit discovery limitations report.
- **Proposed contingency:** Restrict conclusions to observed/documented evidence, request additional authorized sources, and mark unknown areas as Knowledge Gaps.
- **Review horizon:** Product discovery and any future authorized application-discovery experiment.
- **Owner / due date:** Not assigned.

### R-004 — Incorrect Requirement or Business Rule Extraction

- **Category:** Product / Quality
- **Initial status:** OPEN
- **Risk statement:** The platform may incorrectly extract, split, merge, classify, or interpret requirements and business rules.
- **Potential causes:** Poor source quality, ambiguous wording, document layout complexity, conflicting revisions, tables, conditional rules, or model errors.
- **Potential consequences:** Invalid knowledge base, missing test conditions, incorrect risk analysis, and misleading coverage reports.
- **Proposed preventive controls:** Preserve source revision and precise locators; distinguish extraction from human validation; define requirement taxonomy during Domain Design; represent ambiguity and conflict; use representative fixtures and reviewer rubrics.
- **Proposed contingency:** Reject or correct affected artifacts, retain source links and audit history, and regenerate dependent test artifacts only after revalidation.
- **Review horizon:** Requirements/Domain Design and source-format feasibility spike.
- **Owner / due date:** Not assigned.

### R-005 — Unauthorized Discovery or Tool Actions

- **Category:** Security
- **Initial status:** OPEN
- **Risk statement:** A user, integration, or AI-controlled workflow may access or act on targets outside explicit authorization.
- **Potential causes:** Treating a supplied URL as blanket authorization; overly broad tool permissions; unrestricted redirects or destinations; missing scope checks; uncontrolled agent actions.
- **Potential consequences:** Unauthorized access, policy violations, service disruption, data exposure, or legal and reputational consequences.
- **Proposed preventive controls:** Default deny and least privilege; require a current scope-specific Discovery Authorization Record; define target hosts/paths/environments; restrict redirects and network destinations; use read-only defaults; set rate/concurrency limits; protect credentials; audit actions; provide immediate stop controls.
- **Proposed contingency:** Stop activity, revoke affected credentials/tokens, preserve audit evidence, notify the designated security authority, and follow the incident process once established.
- **Review horizon:** Security Requirements and before any discovery or tool-enabled execution design.
- **Owner / due date:** Not assigned.

### R-006 — Sensitive Data Exposure

- **Category:** Security / Privacy
- **Initial status:** OPEN
- **Risk statement:** Customer documents, credentials, personal data, source material, evidence, or derived knowledge may be exposed to unauthorized users or external services.
- **Potential causes:** Weak isolation, insecure credential handling, excessive retention, logging of secrets, unapproved external model transfer, or insufficient access controls.
- **Potential consequences:** Confidentiality breach, privacy incident, contractual or regulatory exposure, and loss of customer trust.
- **Proposed preventive controls:** Data minimization; project/customer isolation; secure credential storage and redaction; explicit external-provider data policy; access control; retention/deletion policy; audit logging; encryption requirements to be defined in Security Architecture.
- **Proposed contingency:** Restrict access, contain affected data flows, preserve evidence, invoke incident response, and notify authorized stakeholders under the eventual policy.
- **Review horizon:** Security and Data Governance before architecture approval.
- **Owner / due date:** Not assigned.

### R-007 — Excessive AI and Infrastructure Cost

- **Category:** Financial / Operational
- **Initial status:** OPEN
- **Risk statement:** Model usage, document processing, storage, orchestration, and infrastructure may cost more than the value delivered by the MVP or target workflow.
- **Potential causes:** Repeated analysis, oversized context, inefficient model routing, unbounded retries, duplicate processing, or underestimated storage/compute.
- **Potential consequences:** Unsustainable operating cost, poor unit economics, constrained customer adoption, or forced redesign.
- **Proposed preventive controls:** Measure cost per evaluation task and project; establish budgets/quotas; record token and processing consumption; cache only where safe; compare model/workflow options; define retry and timeout limits during architecture.
- **Proposed contingency:** Reduce scope, switch to a cost-appropriate model/workflow, limit expensive optional capabilities, and revisit pricing or deployment assumptions.
- **Review horizon:** AI Architecture and Evaluation Framework.
- **Owner / due date:** Not assigned.

### R-008 — Vendor Lock-In

- **Category:** Strategic / Architecture
- **Initial status:** OPEN
- **Risk statement:** Dependence on a single AI provider, document-processing library, infrastructure service, or integration platform may make migration or cost control difficult.
- **Potential causes:** Provider-specific contracts, proprietary data formats, tightly coupled SDKs, or lack of portability evaluation.
- **Potential consequences:** High switching costs, reduced negotiation leverage, service discontinuity, or architecture constraints.
- **Proposed preventive controls:** Keep provider choices open until evaluated; define internal interfaces where justified; retain portable source/evidence records; assess exportability and migration cost in ADRs; avoid premature abstraction that adds unnecessary complexity.
- **Proposed contingency:** Plan a migration or fallback only when a dependency is selected and its business criticality is known.
- **Review horizon:** Architecture and procurement/vendor evaluation.
- **Owner / due date:** Not assigned.

### R-009 — Misleading Traceability or Coverage Claims

- **Category:** Quality / Governance
- **Initial status:** OPEN
- **Risk statement:** Reports may overstate requirement coverage, independent review, risk treatment, execution, or verification based on incomplete or merely present relationships.
- **Potential causes:** Incorrect denominator; counting self-reviewed or undetermined relationships as independent; equating a test link with risk mitigation; conflating design and execution; treating a matched source locator as truth.
- **Potential consequences:** False management confidence, poor prioritization, audit failure, and incorrect release decisions.
- **Proposed preventive controls:** Use explicit populations and eligibility rules; separate Test Design Traceability, Risk-to-Test Traceability, Execution Coverage, and Verification Outcome; separate risk treatment from linkage; exclude self-review/undetermined provenance where independent review is required; clearly state limitations.
- **Proposed contingency:** Correct affected reports, withdraw unsupported claims, recalculate metrics from auditable records, and review decisions made using the erroneous report.
- **Review horizon:** QA Domain Design, reporting design, and all metric reviews.
- **Owner / due date:** Not assigned.

### R-010 — Excessive Architectural Complexity

- **Category:** Architecture
- **Initial status:** OPEN
- **Risk statement:** Architecture may become unnecessarily complex before requirements and workload needs are understood.
- **Potential causes:** Premature microservices, mandatory multi-agent orchestration, multiple stores/tools without need, or premature deployment variants.
- **Potential consequences:** Higher development and operational cost, difficult debugging, slower delivery, and increased failure modes.
- **Proposed preventive controls:** Requirements-first architecture; compare conventional workflows, model-assisted services, tool-using agents, and multi-agent options; select the simplest design meeting validated needs; record ADRs.
- **Proposed contingency:** Simplify boundaries and retire unnecessary components through controlled architecture change.
- **Review horizon:** System and AI/Workflow Architecture.
- **Owner / due date:** Not assigned.

### R-011 — Unreliable Future Test Execution

- **Category:** Technical / Quality
- **Initial status:** OPEN
- **Risk statement:** Future UI/API execution may produce flaky, incomplete, or misattributed results.
- **Potential causes:** Environment instability, timing issues, test data conflicts, browser/driver differences, network variability, retry masking, or poor evidence capture.
- **Potential consequences:** False failures/passes, low trust, wasted QA effort, and incorrect defect reports.
- **Proposed preventive controls:** Keep full execution outside mandatory MVP; define execution provenance, environment identity, deterministic data, timeout/retry policies, and evidence requirements before a later release; distinguish blocked/inconclusive results from pass/fail.
- **Proposed contingency:** Quarantine unreliable tests, classify environment issues separately, and rerun only under controlled criteria.
- **Review horizon:** Later Test Execution Architecture and Quality Strategy.
- **Owner / due date:** Not assigned.

### R-012 — Incorrect Defect Candidate Classification

- **Category:** AI / Quality
- **Initial status:** OPEN
- **Risk statement:** The platform may incorrectly classify a test result or observation as a defect candidate, or fail to identify a genuine candidate.
- **Potential causes:** Incomplete expected behavior, environment failures, ambiguous requirements, incorrect comparison logic, or insufficient evidence.
- **Potential consequences:** False bug reports, missed issues, wasted triage effort, or inappropriate downstream actions.
- **Proposed preventive controls:** Keep defect classification outside the mandatory MVP unless separately approved; require source requirements, execution records, actual/expected evidence, uncertainty, and human triage; do not auto-submit or auto-close defects by default.
- **Proposed contingency:** Reclassify as inconclusive/environmental/needs-analysis where appropriate and preserve reviewer decision history.
- **Review horizon:** Future Result Intelligence and execution design.
- **Owner / due date:** Not assigned.

### R-013 — Insufficient Evaluation Data

- **Category:** AI / Validation
- **Initial status:** OPEN
- **Risk statement:** Available datasets, fixture coverage, reference annotations, or reviewer rubrics may be insufficient to demonstrate product and AI quality.
- **Potential causes:** No representative pilot application, limited document variety, missing ground truth, few reviewers, or biased samples.
- **Potential consequences:** Unsupported success claims, unstable metrics, inability to compare revisions, or poor generalization.
- **Proposed preventive controls:** Build an authorized representative fixture set; define reference outputs/rubrics; record source provenance; include difficult and unsupported cases; define reviewer qualifications and sampling before evaluation.
- **Proposed contingency:** Limit claims, collect additional authorized data, or mark evaluation inconclusive rather than lowering criteria post hoc.
- **Review horizon:** Evaluation Framework and pilot planning.
- **Owner / due date:** Not assigned.

### R-014 — Cross-Project Context or Data Contamination

- **Category:** Data / Security
- **Initial status:** OPEN
- **Risk statement:** Information, evidence, prompts, retrieval results, or project context from one customer/project may affect another project.
- **Potential causes:** Incorrect tenant/project scoping, shared caches or retrieval indexes, reused context, insufficient authorization checks, or improper data retention.
- **Potential consequences:** Confidential information disclosure, corrupted analysis, incorrect test artifacts, and loss of trust.
- **Proposed preventive controls:** Define project/customer isolation; scope every query and artifact to project context; enforce access checks at retrieval and tool boundaries; test isolation; record data lineage; avoid cross-project reuse without explicit policy.
- **Proposed contingency:** Contain affected projects, invalidate contaminated outputs, investigate access logs, and rebuild affected knowledge from authorized sources.
- **Review horizon:** Data Architecture and Security Architecture.
- **Owner / due date:** Not assigned.

### R-015 — Uncontrolled Permissions

- **Category:** Security / Governance
- **Initial status:** OPEN
- **Risk statement:** Users or AI/system workflows may receive permissions beyond their approved role or task.
- **Potential causes:** Incomplete role model, default-allow behavior, inherited permissions, weak session handling, or broad tool credentials.
- **Potential consequences:** Unauthorized project access, unauthorized approval, data changes, or discovery beyond scope.
- **Proposed preventive controls:** Least privilege/default deny; authenticated identity and session management; explicit authorization boundaries; separate user, initiator, producer, and reviewer roles; audit access and approvals; define role permissions before implementation.
- **Proposed contingency:** Revoke excessive access, invalidate affected sessions/tokens, inspect audit history, and review impacted artifacts.
- **Review horizon:** Security Requirements and access-control design.
- **Owner / due date:** Not assigned.

### R-016 — External Model or Service Dependency

- **Category:** Operational / Strategic
- **Initial status:** OPEN
- **Risk statement:** Availability, pricing, policy, or behavior changes of external models/services may disrupt product operation or change output quality.
- **Potential causes:** Provider outages, API changes, rate limits, model retirement, pricing changes, or policy restrictions.
- **Potential consequences:** Service interruption, cost changes, inconsistent outputs, and revalidation effort.
- **Proposed preventive controls:** Evaluate provider terms and service limits; record model/workflow versions; define timeouts and error handling; measure regressions after model changes; consider fallback only where justified.
- **Proposed contingency:** Degrade gracefully, pause affected tasks, inform users, and revalidate before resuming critical workflows.
- **Review horizon:** AI Architecture and vendor review.
- **Owner / due date:** Not assigned.

### R-017 — Uncontrolled Knowledge Version Changes

- **Category:** Data / Governance
- **Initial status:** OPEN
- **Risk statement:** Changes to application baselines, source revisions, or artifact revisions may be conflated or applied without traceable impact handling.
- **Potential causes:** One generic version field, silent overwrites, stale source links, or missing change history.
- **Potential consequences:** Invalid traceability, stale tests, loss of provenance, and misleading coverage across releases.
- **Proposed preventive controls:** Preserve separate Project/Application Baseline, Source Revision, and Artifact Revision; retain change history; define supersession and revalidation rules; detect source revision changes that affect evidence locators.
- **Proposed contingency:** Mark affected links/artifacts as needing update, re-review dependent claims, and recalculate metrics for the correct baseline.
- **Review horizon:** Domain and Data Architecture.
- **Owner / due date:** Not assigned.

### R-018 — Low Reviewer Efficiency or Adoption

- **Category:** Product / UX
- **Initial status:** OPEN
- **Risk statement:** Human review and correction workflows may be too burdensome or poorly integrated into existing QA practices.
- **Potential causes:** High artifact volume, poor evidence presentation, too many review steps, unclear ownership, or weak export/integration support.
- **Potential consequences:** Low adoption, review backlogs, superficial approvals, or abandonment of the platform.
- **Proposed preventive controls:** Validate workflows with QA practitioners; make source evidence easy to inspect; prioritize material/high-impact items; measure review time and correction rate; investigate export requirements in product discovery.
- **Proposed contingency:** Simplify review experience and reduce generated artifact scope based on observed user evidence.
- **Review horizon:** Product Discovery, UX, and pilot validation.
- **Owner / due date:** Not assigned.

### R-019 — Weak Automation Recommendations

- **Category:** Product / QA
- **Initial status:** OPEN
- **Risk statement:** Future automation recommendations may prioritize unstable, low-value, or high-maintenance test cases.
- **Potential causes:** Missing execution history, poor stability evidence, inaccurate cost assumptions, or insufficient knowledge of test environment constraints.
- **Potential consequences:** Low return on automation investment and increased maintenance burden.
- **Proposed preventive controls:** Keep automation intelligence outside the mandatory MVP; require suitability criteria, stability signals, maintenance estimates, and human review before recommendations are actioned.
- **Proposed contingency:** Reassess recommendations against pilot outcomes and withdraw unsupported rankings.
- **Review horizon:** Later Automation Intelligence release planning.
- **Owner / due date:** Not assigned.

### R-020 — Test Environment Side Effects

- **Category:** Operational / Security
- **Initial status:** OPEN
- **Risk statement:** Future test execution or discovery may alter data, trigger external effects, or destabilize a target environment.
- **Potential causes:** Destructive test steps, shared data, production endpoints, asynchronous integrations, or inadequate cleanup.
- **Potential consequences:** Data loss, service disruption, unintended communications/transactions, or customer impact.
- **Proposed preventive controls:** No production testing by default; use approved non-production environments; read-only defaults where possible; isolate test data; define destructive-operation approval, cleanup, rate limits, and stop controls before execution is introduced.
- **Proposed contingency:** Stop the run, invoke environment recovery/incident procedures, preserve logs, and assess side effects with the environment owner.
- **Review horizon:** Before any future test-execution or discovery release.
- **Owner / due date:** Not assigned.

---

## 6. Risk Ownership and Review

### 6.1 Ownership Rules

Each risk must have one accountable owner once the project assigns people to roles. Contributors may be added, but ownership must not be ambiguous. No owner is assigned by this initial register.

### 6.2 Review Cadence

The project must define a review cadence after a project owner is assigned. Until then, review risks at each material scope change, phase gate, architecture decision, source-format feasibility decision, and pilot/validation review.

### 6.3 Required Fields Before Risk Acceptance

At minimum, a risk record should later include:

- Risk ID and title.
- Risk statement and category.
- Cause/event/consequence.
- Current status.
- Approved likelihood and impact values, once the model exists.
- Inherent risk level.
- Accountable owner.
- Preventive and contingency actions.
- Action owners and due points.
- Evidence of implementation/effectiveness.
- Residual risk and acceptance authority, if applicable.
- Review date and change history.

## 7. Risk Register Status Baseline

```text
Register: 02-Risk-Register.md
Version: Draft R1
Initial Risks: R-001 through R-020
Initial Status: All OPEN (source baseline)
Likelihood: NOT ASSESSED
Impact: NOT ASSESSED
Risk Scoring Model: OPEN — Product Scope PS-Q-04
Risk Owners: NOT ASSIGNED
Mitigation Plans: PROPOSED CONTROLS ONLY; NOT APPROVED
Residual Risk: NOT ASSESSED
Product/Application Risk Domain: Separate from this project risk register
```

---

**End of Document — GOV-RSK-001 / Draft R1**
