# AI-Driven Software Quality Engineering Platform

# 03 — Open Questions Register

**Document ID:** GOV-OQ-001  
**Version:** Draft R2  
**Document Type:** Authoritative Open Questions Register  
**Project Phase:** Phase 0 — Product Foundation  
**Status:** UPDATED — 2026-12-31  
**Approval Status:** N/A — REGISTER (NOT A BASELINE DOCUMENT)  
**Issue Date:** 2026-12-30  
**Register Owner:** Mohammad (acting)  
**Source Baseline:** Master Plan Draft R3; Product Charter Draft R3; Product Scope Draft R5  

---

## 1. Purpose

This register consolidates open questions and unresolved decisions that affect product validation, scope, requirements, domain design, security, architecture, evaluation, and future commercialization.

It is the single authoritative register for open questions. Other documents should reference the IDs in this register rather than maintain competing copies of the same question lists.

## 2. Rules

1. An open question is not a decision. No answer is assumed until a decision is recorded in `01-Decision-Log.md`.
2. Keep the question open until the answer, rationale, evidence, owner, and decision authority are recorded.
3. If an answer results in a material decision, create or update a Decision Log entry and reference its ID here.
4. If a question is resolved by evidence rather than a policy decision, retain the evidence/report reference.
5. Do not invent owners or due dates. Until assignments are made, use `NOT ASSIGNED` and phase-based decision horizon.
6. Question priority is not numerically ranked in the source documents. The initial register therefore records decision horizon rather than inventing a priority score.
7. Some questions are deliberately deferred to Requirements, Domain, Architecture, Evaluation, or Product Discovery; they do not all block Gate-0.

## 3. Status Model

| Status | Meaning |
|---|---|
| OPEN | No supported answer or decision is recorded. |
| UNDER INVESTIGATION | An owner and investigation activity have been assigned and started. |
| READY FOR DECISION | Evidence/options are prepared for an authorized decision-maker. |
| DECIDED | Answer or decision is recorded and linked to evidence/Decision Log. |
| DEFERRED | Intentionally postponed with a revisit trigger. |
| SUPERSEDED | Replaced by another question or decision; preserve history. |

All questions begin as `OPEN` unless the project later records an investigation or decision.

## 4. Open Questions Summary

| Question ID | Topic | Status | Decision Horizon | Source Mapping |
|---|---|---|---|---|
| OQ-001 | DOCX and text-based PDF feasibility | DECIDED — REAL-WORLD VALIDATION IS C-002 | Before implementation authorization | PS-Q-01 |
| OQ-002 | OpenAPI version/format support | OPEN | Requirements / technical evaluation | PS-Q-02 |
| OQ-003 | Requirement taxonomy | OPEN | Domain Design | PS-Q-03 |
| OQ-004 | Risk model and scoring approach | OPEN | QA Domain Design | PS-Q-04; Master Plan §21 |
| OQ-005 | Detailed review states and transitions | OPEN | Domain Design | PS-Q-05 |
| OQ-006 | Required export format | OPEN | Product Discovery / pilot | PS-Q-06 |
| OQ-007 | Evaluation dataset, reviewer rubric, and baseline workflow | OPEN | Evaluation Framework / pilot | PS-Q-07; Charter §15 |
| OQ-008 | Numerical product acceptance thresholds | OPEN | After baseline measurement | PS-Q-08 |
| OQ-009 | Value and boundary of application URL/local network discovery | OPEN | Security review / future pilot | PS-Q-09; Master Plan §23 |
| OQ-010 | Deployment, data retention/residency, and model-provider constraints | OPEN | Architecture / data governance | PS-Q-10; Master Plan §23; Charter §16 |
| OQ-011 | MVP user roles and independent permissions | OPEN | Requirements / Security Design | PS-Q-11 |
| OQ-012 | AI model and workflow architecture | OPEN | AI Architecture | PS-Q-12; Master Plan §18 |
| OQ-013 | Named authorities for the source-format feasibility spike | DECIDED (D-028) | Before feasibility spike | PS-Q-13 |
| OQ-014 | Initial target customer segment | OPEN | Product Discovery / before commercial positioning | Master Plan §23; Charter §5 |
| OQ-015 | Economic buyer and budget owner | OPEN | Product Discovery / commercial validation | Master Plan §23; Charter §5 |
| OQ-016 | Representative pilot application type and selection | OPEN | Pilot planning / MVP validation | Master Plan §23; Charter §§5, 19 |
| OQ-017 | Commercial model and purchasing assumptions | OPEN | Product Discovery / commercialization | Master Plan §23; Charter §21 |
| OQ-018 | Customer reviewer availability and qualification | OPEN | Pilot planning / evaluation setup | Charter §§5–6, 19; Scope DEP-03 |

## 5. Detailed Question Records

### OQ-001 — DOCX and Text-Based PDF Feasibility

- **Question:** Do representative DOCX and text-based PDF fixtures pass the pre-registered extraction, structure, locator, partial-state, and repeatability rubric under a separately authorized spike?
- **Why it matters:** These are the proposed mandatory source formats for the document-led MVP. A format must not be treated as validated or mandatory for implementation unless its own outcome is `PASS` or `PASS_WITH_APPROVED_LIMITATIONS`.
- **Required evidence:** Approved spike brief; named authorities; at least three authorized representative fixtures per format; frozen fixture/locator manifest; expected outputs and ground truth; per-fixture and per-locator results; per-format outcome; signed go/no-go.
- **Decision horizon:** Before implementation authorization; spike authorization itself must occur separately and earlier.
- **Owner / authority:** Mohammad (acting) — Product, Technical, QA, Security/Privacy.
- **Status:** DECIDED — synthetic spike completed 2026-12-31 (DOCX `PASS`; PDF `PASS_WITH_APPROVED_LIMITATIONS`). Real-world fixture validation remains condition C-002. See D-030 and the spike report.
- **Source:** Product Scope PS-Q-01, PS-D-015, §13.1, §14.1; `spike/G0-03a-Spike-Report.md`.

### OQ-002 — OpenAPI Version and Format Support

- **Question:** Which OpenAPI versions and specification formats, if any, should be supported in the initial product or a later release?
- **Why it matters:** API specification analysis is an optional input/enrichment path; exact supported versions and limitations affect requirements and test design.
- **Required evidence:** Target-user needs, representative authorized specifications, technical feasibility, and format/version compatibility analysis.
- **Decision horizon:** Requirements and technical evaluation.
- **Owner / authority:** Mohammad (acting); Product and Technical authority.
- **Status:** OPEN.
- **Source:** Product Scope PS-Q-02.

### OQ-003 — Approved Requirement Taxonomy

- **Question:** What requirement types, subtypes, identifiers, and classification rules should the product use?
- **Why it matters:** Extraction, traceability, coverage, and reporting require consistent requirement semantics.
- **Required evidence:** Business/QA domain review, representative requirements, and a glossary/taxonomy proposal.
- **Decision horizon:** Domain Design.
- **Owner / authority:** Mohammad (acting); Product/Business Analysis and QA authority.
- **Status:** OPEN.
- **Source:** Product Scope PS-Q-03.

### OQ-004 — Risk Model and Scoring Approach

- **Question:** Which risk model, scoring dimensions, scales, thresholds, and escalation rules should be adopted?
- **Why it matters:** Risk prioritization must be consistent and defensible. The current Product Scope deliberately does not invent a scoring scale.
- **Required evidence:** QA domain requirements, candidate scoring models, evaluation examples, and agreement on treatment of uncertainty and accepted risk.
- **Decision horizon:** QA Domain Design.
- **Owner / authority:** Mohammad (acting); QA authority.
- **Status:** OPEN.
- **Source:** Product Scope PS-Q-04; Master Plan §21.

### OQ-005 — Detailed Review States and Transitions

- **Question:** Beyond the scope-level minimum, which states, transitions, permissions, rejection reasons, re-review rules, and audit requirements are allowed for knowledge, risk, test, and relationship artifacts?
- **Why it matters:** Review workflow, independence calculations, and approval reporting depend on precise state transitions.
- **Required evidence:** Domain model, workflow diagrams, role/permission requirements, and QA/security review.
- **Decision horizon:** Domain Design.
- **Owner / authority:** Mohammad (acting); QA, Product, and Security authorities as applicable.
- **Status:** OPEN.
- **Source:** Product Scope PS-Q-05.

### OQ-006 — Required Export Format

- **Question:** Which report/export formats are required by pilot users and the first target customer?
- **Why it matters:** Practical handoff, review workflow, and user adoption may depend on export compatibility.
- **Required evidence:** Customer/pilot interviews, existing workflow inventory, and prototype evaluation.
- **Decision horizon:** Product Discovery / pilot planning.
- **Owner / authority:** Mohammad (acting); Product Owner.
- **Status:** OPEN.
- **Source:** Product Scope PS-Q-06.

### OQ-007 — Evaluation Dataset, Reviewer Rubric, and Baseline Workflow

- **Question:** What authorized dataset, reference annotations, reviewer qualifications, sampling approach, scoring rubric, and manual baseline workflow will be used to evaluate the MVP?
- **Why it matters:** Product success and AI quality cannot be measured credibly without representative data, known references, and a baseline.
- **Required evidence:** Authorized document/application set or synthetic evaluation set; reference labels/rubric; qualified reviewers; repeatable baseline task definition.
- **Decision horizon:** Evaluation Framework and pilot setup.
- **Owner / authority:** Mohammad (acting); QA and Product authorities.
- **Status:** OPEN.
- **Source:** Product Scope PS-Q-07; Master Plan assumptions A-006/A-007; Charter §15.

### OQ-008 — Numerical Acceptance Thresholds

- **Question:** Which numerical thresholds are appropriate for extraction quality, evidence linking, reviewer acceptance, traceability, processing performance, and cost?
- **Why it matters:** Thresholds must be based on baseline measurements and approved rubrics, not arbitrary targets.
- **Required evidence:** Completion of OQ-007, baseline results, sampling analysis, and evaluation methodology.
- **Decision horizon:** After baseline measurement and before pilot acceptance criteria are frozen.
- **Owner / authority:** Mohammad (acting); Product and QA authorities.
- **Status:** OPEN.
- **Source:** Product Scope PS-Q-08; Master Plan §16; Charter §15.

### OQ-009 — Application URL and Local Network Discovery

- **Question:** Is application URL discovery valuable enough for a separate experiment or future release, and should any approved use include local-network targets?
- **Why it matters:** Discovery is optional and non-gating for MVP. Network reach, authorization, security controls, and user value must be demonstrated before scope expansion.
- **Required evidence:** Customer need, explicit target/environment authorization, security threat analysis, bounded experiment brief, and stop conditions.
- **Decision horizon:** Security Review / future pilot or release planning.
- **Owner / authority:** Mohammad (acting); Product and Security authorities.
- **Status:** OPEN. No discovery is authorized by this question record.
- **Source:** Product Scope PS-Q-09; Master Plan §§14, 23; Charter §16.

### OQ-010 — Deployment, Data Governance, and Model-Provider Constraints

- **Question:** What deployment model is required by the first target customer, and what data residency, tenant isolation, encryption, retention, deletion, backup, recovery, private-model, and external-provider constraints apply?
- **Why it matters:** These choices materially influence system/data architecture, security controls, infrastructure, operating cost, and vendor choices.
- **Required evidence:** Customer discovery, data classification, legal/security/privacy assessment as applicable, and options analysis.
- **Decision horizon:** Before architecture approval where applicable.
- **Owner / authority:** Mohammad (acting); Product, Technical, Security/Privacy, and customer authority as applicable.
- **Status:** OPEN.
- **Source:** Product Scope PS-Q-10; Master Plan §23; Charter §§16, 19.

### OQ-011 — MVP User Roles and Independent Permissions

- **Question:** Which MVP user roles require independent permissions, and which actions require separation of duties or elevated approval?
- **Why it matters:** Authenticated identity and session handling are mandatory, but exact role/permission boundaries remain to be designed.
- **Required evidence:** User journey and responsibility mapping, threat model, review-independence rules, and access-control requirements.
- **Decision horizon:** Requirements and Security Design.
- **Owner / authority:** Mohammad (acting); Product and Security authorities.
- **Status:** OPEN.
- **Source:** Product Scope PS-Q-11; Charter §§6, 16–18.

### OQ-012 — AI Model and Workflow Architecture

- **Question:** Which model strategy and workflow architecture best meet quality, cost, control, maintainability, and security needs? Are conventional service workflows, model-assisted workflows, tool-using agents, or multi-agent orchestration justified?
- **Why it matters:** The Master Plan does not mandate a multi-agent design and leaves model/provider/framework choices open.
- **Required evidence:** Requirements, representative task evaluation, model/provider comparison, security review, operational analysis, and cost measurements.
- **Decision horizon:** AI Architecture.
- **Owner / authority:** Mohammad (acting); Technical and AI/ML authority.
- **Status:** OPEN.
- **Source:** Product Scope PS-Q-12; Master Plan §§18–19; Charter §17.

### OQ-013 — Named Authorities for Source-Format Feasibility Spike

- **Question:** Who are the named Product, Technical, QA, and where applicable Security/Privacy authorities who can approve the source-format feasibility spike brief and outcomes?
- **Why it matters:** The spike requires a separate written authorization and a documented decision route.
- **Required evidence:** Named individuals, delegated authority, approval records, and conflict/independence handling where relevant.
- **Decision horizon:** Before any feasibility spike begins.
- **Owner / authority:** Mohammad (acting) — Repository Owner / Project Sponsor.
- **Status:** DECIDED — authorities recorded in G0-01 (2026-12-31); see D-028.
- **Source:** Product Scope PS-Q-13 and §13.1.1; `G0-01-Authority-Assignment-Record.md`.

### OQ-014 — Initial Target Customer Segment

- **Question:** Which initial customer segment should be prioritized for discovery and pilot recruitment?
- **Why it matters:** The Charter lists software development companies, digital product organizations, enterprise IT teams, and software service providers as hypotheses; none has been validated as the primary segment.
- **Required evidence:** Interviews, workflow pain-point evidence, pilot availability, procurement constraints, and product-value fit.
- **Decision horizon:** Product Discovery, before commercial positioning is finalized.
- **Owner / authority:** Mohammad (acting); Product Owner / Executive Sponsor.
- **Status:** OPEN.
- **Source:** Master Plan §23; Charter §5.

### OQ-015 — Economic Buyer and Budget Owner

- **Question:** Who is the economic buyer, budget owner, and approval authority for the initial target segment?
- **Why it matters:** QA Engineer and QA Lead are proposed users/reviewers, but they may not control purchasing or budget.
- **Required evidence:** Customer interviews, procurement/buying-process mapping, and budget-owner validation.
- **Decision horizon:** Product Discovery / commercial validation.
- **Owner / authority:** Mohammad (acting); Product Owner / Executive Sponsor.
- **Status:** OPEN.
- **Source:** Master Plan §23; Charter §5.

### OQ-016 — Representative Pilot Application

- **Question:** Which application type and specific authorized application are suitable for the MVP pilot, or should an approved synthetic evaluation set be used first?
- **Why it matters:** The pilot needs representative source information, a target application baseline, authorized access, and a workflow that can be compared with manual QA.
- **Required evidence:** Application profile, available source documents, version/build context, authorization, QA reviewer, and evaluation suitability.
- **Decision horizon:** Pilot planning / MVP validation.
- **Owner / authority:** Mohammad (acting); Product and QA authorities with application owner.
- **Status:** OPEN.
- **Source:** Master Plan §23; Charter §§5, 19; Product Scope §14.

### OQ-017 — Commercial Model

- **Question:** Which commercial model and value metric are viable for the validated customer segment?
- **Why it matters:** The commercial model is explicitly undecided and depends on buyer, usage, deployment, support, and operating cost.
- **Required evidence:** Customer willingness-to-pay interviews, competitor/alternative analysis, usage/cost model, procurement constraints, and pilot outcomes.
- **Decision horizon:** Product Discovery / commercialization; not a prerequisite for the initial document-led product definition unless business sponsorship requires it.
- **Owner / authority:** Mohammad (acting); Executive Sponsor / Product Owner.
- **Status:** OPEN.
- **Source:** Master Plan §23; Charter §§5, 21.

### OQ-018 — Reviewer Availability and Qualification

- **Question:** Can the pilot provide qualified QA reviewers with enough time and domain context to evaluate extracted knowledge, risk candidates, and test artifacts using an agreed rubric?
- **Why it matters:** Human review is central to the MVP workflow and to the evaluation methodology. The Master Plan and Product Scope list reviewer availability as an open dependency.
- **Required evidence:** Named reviewer(s), role/experience criteria, availability commitment, review rubric, and conflict/independence checks.
- **Decision horizon:** Before pilot/evaluation setup.
- **Owner / authority:** Mohammad (acting); QA authority and pilot customer.
- **Status:** OPEN.
- **Source:** Product Scope DEP-03; Charter §§6, 19.

---

## 6. Consolidation and Cross-References

| Source Register / Document | Consolidation Treatment |
|---|---|
| Master Plan §23 | High-level open decisions consolidated into OQ-014 through OQ-017 and linked to detailed questions above. |
| Product Scope PS-Q-01 through PS-Q-13 | Preserved as source mappings for OQ-001 through OQ-013. |
| Product Charter assumptions and open decisions | Reflected in OQ-007, OQ-010, OQ-014 through OQ-018. |
| Master Plan assumptions A-001 through A-008 | Track as assumptions in the Master Plan; convert to an OQ only when an answer/decision is required. |

## 7. Register Baseline

```text
Register: 03-Open-Questions.md
Version: Draft R2
Questions: OQ-001 through OQ-018
Initial Status: All OPEN (see records for updates)
Named Owners: Mohammad (acting) for all open questions (assigned 2027-01-01; condition C-003 in progress)
Numeric Priority: Not assigned; decision horizon recorded instead
Resolved Questions: OQ-001 (synthetic spike; real-world validation is C-002), OQ-013 (D-028)
Decision Log: 01-Decision-Log.md
Risk Register: 02-Risk-Register.md
Gate-0: APPROVED WITH CONDITIONS (2026-12-31)
Implementation: NOT AUTHORIZED
```

---

**End of Document — GOV-OQ-001 / Draft R1**
