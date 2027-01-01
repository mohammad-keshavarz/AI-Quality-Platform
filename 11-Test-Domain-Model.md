# AI-Driven Software Quality Engineering Platform

# 11 — Test Domain Model

**Document ID:** DOM-005  
**Version:** Draft R1  
**Document Type:** Conceptual Domain Model — Test Design  
**Project Phase:** Phase 2 — Domain and QA Model  
**Status:** DRAFT R1 — UNDER REVIEW  
**Approval Status:** NOT APPROVED (Gate-2 pending)  
**Issue Date:** 2027-01-01  
**Parent Documents:** `00-Master-Plan.md` (Baseline R3); `02-Product-Scope.md` (Baseline R5); `06-MVP-Requirements-Specification.md` (Baseline R1)  
**Related Documents:** `04-Product-Glossary.md`; `08-Source-Evidence-Knowledge-Model.md`; `09-Relationship-Model.md`; `10-Risk-Domain-Model.md`; `01-Decision-Log.md`; `03-Open-Questions.md`

---

## Document Control

### Revision History

| Version | Date | Change Summary | Status |
|---|---|---|---|
| Draft R1 | 2027-01-01 | Initial conceptual test design domain model for Phase 2 | Under review |

### Approval Record

| Role | Name | Decision | Date |
|---|---|---|---|
| Product Owner | Mohammad (acting) | Pending | — |
| Technical Authority | Mohammad (acting) | Pending | — |
| QA Authority | Mohammad (acting) | Pending | — |
| Security Authority | Mohammad (acting) | Pending | — |

No approval is implied by authorship. Gate-2 is NOT PASSED. Condition C-001 remains open.

---

## 1. Purpose and Scope

This document defines the conceptual model for test design in the MVP: Test Scenarios, Test Cases, test artifact revisions, review states, originating-risk provenance, invariants, proposed lifecycle transitions, relationships, and metric eligibility.

It covers test design only. Test execution, execution records, execution results, defect reporting, and application-behavior verification are outside the mandatory MVP (`02` §9.7; Product Scope §6.7; MVP-TRC-007 OUT).

It is a conceptual model, not a database schema, API contract, or finalized enum definition. Detailed design belongs to Domain Design finalization and Architecture (Phase 3).

## 2. Constraints from the Approved Baseline

1. **Test design, not execution:** a generated or approved test artifact is a design artifact. It is never a passing result, executed test, or verified behavior (Product Scope §9.7; AC-015).
2. **Generation inputs:** test scenarios and cases are generated from reviewed knowledge and accepted risks. Candidate risks may be used only for explicitly exploratory drafts (MVP-TST-001; FR-TST-001).
3. **Originating risk status is preserved:** a test draft records whether it came from an accepted risk, a candidate risk, or an exploratory prompt. A candidate-risk-derived test remains provisional until risk, test, and relationship are separately reviewed and accepted (MVP-TST-010; FR-TST-010).
4. **Review states:** test artifacts support draft, approved, rejected, and needs-revision states, with review independence recorded (MVP-TST-007; FR-TST-007).
5. **Two separate dimensions:** test review state and review-independence classification are separate fields (Product Scope §6.5; `09` §5).
6. **Mapping or explanation:** each applicable test artifact links to one or more requirements or records why it is exploratory or unmapped (MVP-TST-005; FR-TST-005).
7. **No mitigation claim:** linking a test to a risk does not show that the risk is mitigated (MVP-TST-006; AC-013).
8. **No sensitive data:** test data guidance describes non-sensitive characteristics only. Actual data provisioning is outside mandatory scope (MVP-TST-009 SHOULD).
9. **Provenance is mandatory:** every test artifact records creating actor, initiation mode, human initiator, generation run where applicable, reviewer, and independence basis (MVP-REV-007; Product Scope §6.5).
10. **Non-human triggers are excluded** from MVP.

---

## 3. Core Concepts and Dimensions

### 3.1 Test Scenario

A high-level verification idea or objective. A scenario states what should be examined and why. It is a candidate artifact until reviewed.

### 3.2 Test Case

A sufficiently structured set of purpose, preconditions, steps, test data guidance, and expected results where applicable (MVP-TST-002; FR-TST-002; Product Scope §9.1). A test case is a candidate artifact until reviewed.

### 3.3 Test Artifact Review State (Canonical — MVP-TST-007)

| Value | Meaning |
|---|---|
| `DRAFT` | Generated or authored; not yet decided |
| `APPROVED` | Reviewed and approved for its stated purpose |
| `REJECTED` | Reviewed and rejected |
| `NEEDS_REVISION` | Reviewed; changes are required before a new decision |

Approval is a review state. It is not execution, passing, verification, or proof of adequacy. Final transition rules are subject to Domain Design and OQ-005.

### 3.4 Originating Risk Status (Proposed Values)

The value records where a test draft came from. Final enum names are subject to Domain Design.

| Proposed value | Meaning |
|---|---|
| `REVIEWED_KNOWLEDGE` | Derived from reviewed requirements, rules, or other reviewed knowledge |
| `ACCEPTED_RISK` | Derived from an accepted risk (eligible origin for risk-based traceability) |
| `CANDIDATE_RISK` | Derived from a candidate risk; explicitly exploratory and provisional |
| `EXPLORATORY_PROMPT` | Derived from an exploratory prompt; provisional and unmapped unless later linked |

This field is preserved through generation, review, and revision. A reviewer decision does not silently convert a candidate-risk-derived test into an accepted-risk test. Re-derivation from the accepted risk creates the required provenance.

### 3.5 Review-Independence Classification (Separate Dimension)

`UNREVIEWED`, `SELF_REVIEWED`, `INDEPENDENTLY_REVIEWED`, `INDEPENDENCE_UNDETERMINED`, with basis values per `04` §5.1–5.2 and Product Scope §6.5. A test may be `APPROVED` and `SELF_REVIEWED`, or `APPROVED` and `INDEPENDENCE_UNDETERMINED`. Such tests stay visible but are excluded from metrics that require independent review.

---

## 4. Conceptual Entities

Attributes are labeled **Required** or **Optional/Proposed**. Final mandatory fields and types are subject to Domain Design and Architecture.

### 4.1 Test Scenario

| Attribute | Requirement | Description |
|---|---|---|
| scenario_id | Required | Stable scenario identifier across revisions |
| project_id / baseline_ref | Required | Project and Project/Application Baseline context |
| title | Required | Short reviewable name |
| objective | Required | What the scenario is intended to examine |
| origin_classification | Required | Proposed originating source value (§3.4) |
| originating_risk_ref | Required when risk-based | Reference to the risk that motivated the scenario |
| derived_from_refs | Optional | Reviewed knowledge or evidence references that motivated the scenario |
| duplicate_candidate_flag | Optional | Advisory flag that a potentially redundant scenario exists (MVP-TST-008 SHOULD) |
| review_state | Required | One of `DRAFT`, `APPROVED`, `REJECTED`, `NEEDS_REVISION` |
| current_revision_id | Required | Current scenario revision |
| provenance | Required | Fields per `08` §5 and Product Scope §6.5 |
| created_at / updated_at | Required | Audit metadata |

### 4.2 Test Case

| Attribute | Requirement | Description |
|---|---|---|
| case_id | Required | Stable case identifier across revisions |
| project_id / baseline_ref | Required | Project and Project/Application Baseline context |
| scenario_ref | Proposed: optional in MVP, 0..1 | Scenario the case instantiates or supports (REL-06); cardinality open (TST-OPEN-02) |
| title | Required | Short reviewable name |
| purpose | Required | What the case is intended to establish or examine (FR-TST-002) |
| preconditions | Required where applicable; explicit "none" otherwise | Required starting state |
| steps | Required | Ordered actions plus the expected observable result per step where applicable |
| test_data_guidance | Required where applicable | Non-sensitive data characteristics only (MVP-TST-009; FR-TST-009; IN-TST-10) |
| expected_results | Required where applicable | Expected outcome or postcondition |
| condition_types | Optional/Proposed | Suggested positive and negative test conditions where supported (MVP-TST-003; FR-TST-003) |
| techniques | Optional/Proposed | Suggested technique labels, for example boundary value, equivalence partitioning, decision table, state transition (MVP-TST-004 SHOULD; FR-TST-004; final enum TST-OPEN-03) |
| requirement_refs | Required or explicit exploratory/unmapped rationale | Requirements addressed via REL-04, or the recorded reason the case is exploratory/unmapped (MVP-TST-005) |
| origin_classification | Required | Preserved from draft through approval (§3.4) |
| originating_risk_ref | Required when risk-based | Risk addressed via REL-05, where applicable |
| duplicate_candidate_flag | Optional | Advisory only; never auto-merges or deletes a case (MVP-TST-008; FR-TST-008) |
| review_state | Required | One of `DRAFT`, `APPROVED`, `REJECTED`, `NEEDS_REVISION` |
| current_revision_id | Required | Current case revision |
| provenance | Required | Fields per `08` §5 and Product Scope §6.5 |
| created_at / updated_at | Required | Audit metadata |

### 4.3 Test Artifact Revision

A material change to a scenario or case creates a new revision under the same stable identifier. Revision attributes follow the Artifact Revision concept in `08` §4.7. Earlier revisions and their review records are retained.

## 5. Invariants and Business Rules

| ID | Rule |
|---|---|
| IN-TST-01 | Test Scenario and Test Case are design artifacts. Approval does not mean execution, passing, or application-behavior verification (AC-015). |
| IN-TST-02 | The MVP stores no execution records, execution results, or `PASS`/`FAIL`/`BLOCKED`/`INCONCLUSIVE`/`NOT_RUN` outcomes for test artifacts, and reports no execution coverage (MVP-TRC-007 OUT; Product Scope §9.7). |
| IN-TST-03 | Scenarios and cases are generated from reviewed knowledge and accepted risks. A candidate risk may be used only for an explicitly exploratory draft (MVP-TST-001). |
| IN-TST-04 | Every test artifact preserves its originating risk status from draft through review and revision. A candidate-risk-derived test remains provisional and is not presented as accepted risk coverage (MVP-TST-010). |
| IN-TST-05 | Test review states are `DRAFT`, `APPROVED`, `REJECTED`, and `NEEDS_REVISION`. Final transition rules are pending OQ-005. |
| IN-TST-06 | Test review state and review-independence classification are separate fields. Self-reviewed or independence-undetermined tests stay visible and are excluded from metrics requiring independent review. |
| IN-TST-07 | Each applicable test artifact links to at least one requirement (`REL-04`) or records why it is exploratory or unmapped. An unmapped test without a recorded reason is invalid. |
| IN-TST-08 | A test-to-risk link (`REL-05`) never implies mitigation, reduction, or closure of the risk (MVP-TST-006; FR-TST-006; AC-013). |
| IN-TST-09 | A test case includes purpose, preconditions, steps, test data guidance, and expected results where applicable (FR-TST-002). |
| IN-TST-10 | Test data guidance describes non-sensitive characteristics only. The MVP does not store or provision real test data, and must not require sensitive data (MVP-TST-009). |
| IN-TST-11 | Duplicate-candidate detection is advisory. It never automatically merges, deletes, or rejects a test artifact, and no similarity threshold is invented (MVP-TST-008 SHOULD). |
| IN-TST-12 | Material edits create a new test artifact revision; earlier revisions and review records are retained. |
| IN-TST-13 | Every test artifact records provenance: producing actor, initiation mode, authenticated human initiator, generation run where AI/system generated, reviewer, and independence basis (MVP-REV-007). |
| IN-TST-14 | Test artifacts apply to the stated Project/Application Baseline. Metric counting requires the test, the linked requirement or risk, and the relationship to apply to the same baseline. |
| IN-TST-15 | Candidate-risk-derived tests, rejected tests, and tests not approved through independent review remain visible in the inventory and reports, and are excluded from primary metric numerators and denominators requiring independent review. |

---

## 6. Proposed Lifecycle Transitions (Subject to Domain Design)

| From | Allowed To | Notes |
|---|---|---|
| DRAFT | APPROVED | Requires review record; independence classification recorded separately |
| DRAFT | REJECTED | Reason recorded where required |
| DRAFT | NEEDS_REVISION | Reviewer feedback recorded |
| NEEDS_REVISION | DRAFT | After changes, a new revision is created |
| NEEDS_REVISION | APPROVED, REJECTED | After changes or re-review |
| APPROVED | NEEDS_REVISION, REJECTED | Re-decision rules pending OQ-005; prior review retained |
| Any state | New revision | Material edits create a new revision; history retained |

No transition deletes history. Review records are retained.

---

## 7. Relationships and Cardinalities (Proposed)

| Relationship | Proposed Cardinality | Notes |
|---|---|---|
| Project/Application Baseline → Test Scenario | 1 to 0..* | Baseline context |
| Project/Application Baseline → Test Case | 1 to 0..* | Baseline context |
| Test Scenario → Test Case | 1 to 0..* | Via REL-06 where used; case-to-scenario cardinality open (TST-OPEN-02) |
| Test Scenario / Test Case ↔ Requirement | * to * via REL-04 | Test intended to address a requirement |
| Test Scenario / Test Case ↔ Risk | * to * via REL-05 | Test intended to examine a risk |
| Test Case → Test Scenario | 0..1 proposed in MVP | REL-06 |
| Test artifact → Test artifact revision | 1 to 1..* | Stable identity with revisions |
| Test artifact / Relationship → Review Record | 1 to 0..* | Review history |

---

## 8. Provenance and Review Rules

- The provenance fields in `08` §5 and Product Scope §6.5 apply to every test scenario, test case, and revision.
- AI/system-generated tests record the producing actor and `generation_run_id`; the authenticated human initiator is recorded in `initiated_by_user_id`. A reviewer who initiated that generation is `SELF_REVIEWED`.
- Review of a test artifact does not approve its linked requirement, risk, scenario, or relationship. Each has its own review record (`09` §4).
- Review of a relationship (`REL-04`, `REL-05`, `REL-06`) does not approve either linked artifact.

---

## 9. Metric Eligibility (Summary — Product Scope §§9.3–9.6 Are Authoritative)

### 9.1 Test Design Traceability Rate

A requirement counts only when it is eligible, in scope, testable, and accepted through independent review; the linked test case is approved through independent review; the `REL-04` relationship is `ACCEPTED` and `INDEPENDENTLY_REVIEWED`; all apply to the reporting baseline; and revisions and review records are identifiable and reproducible. Self-reviewed, provisional, rejected, conflicted, or unaccepted items stay visible in the full inventory and are excluded from the primary numerator and denominator.

### 9.2 Risk-to-Test Traceability Rate

A risk counts only when it is `ACCEPTED` through independent review, in scope, has exactly one `TEST_BASED_ANALYSIS` treatment path with rationale, and has at least one linked test case that is approved through independent review through an `ACCEPTED`, `INDEPENDENTLY_REVIEWED` `REL-05` relationship on the same baseline.

### 9.3 Provisional and Unmapped Tests

Candidate-risk-derived tests (`CANDIDATE_RISK`) and exploratory-prompt tests (`EXPLORATORY_PROMPT`) remain provisional. They stay visible in the test inventory and reports, with their origin recorded. They do not count in primary traceability numerators or in the risk-to-test denominator. If a candidate risk is later accepted and assigned `TEST_BASED_ANALYSIS`, the risk decision, test-case approval, and relationship acceptance must each satisfy the applicable independent-review rule before the risk can count.

### 9.4 Zero and Undefined Denominators

If a denominator is zero or undefined, report `Not Applicable`, not 0% or 100%. Reports state baseline, filters, population counts, and review records used.

---

## 10. Out of Scope / Deferred

- Test execution, execution records, result artifacts, verification outcomes, execution coverage (Product Scope §9.7; MVP-TRC-007 OUT).
- Defect candidate classification and defect reporting (later release).
- Test data provisioning and sensitive data handling beyond guidance (MVP-TST-009 SHOULD).
- Automated traceability or automated approval decisions.
- Duplicate-similarity algorithm or threshold (must not be invented; TST-OPEN-04).
- Final state machine (OQ-005), final enum names, API contracts, schema, and persistence (Domain Design finalization / Architecture / Detailed Design).

## 11. Open Issues

| ID | Issue | Related |
|---|---|---|
| TST-OPEN-01 | Final review-state transitions and re-decision rules for test artifacts | OQ-005 |
| TST-OPEN-02 | Test Case ↔ Test Scenario cardinality (0..1 vs 1..1) and whether every case must reference a scenario | Domain Design |
| TST-OPEN-03 | Final enum values for technique labels and positive/negative condition types | `02` §6.7 |
| TST-OPEN-04 | Duplicate-detection rule or threshold, if ever defined; must be QA-approved before use | MVP-TST-008 SHOULD |
| TST-OPEN-05 | Whether REL-04/REL-05/REL-06 bind to test artifact revision or stable identity | `09` REL-OPEN-03 |
| TST-OPEN-06 | Structure of `test_data_guidance` and prohibited-data policy | Security Authority; MVP-TST-009 |

## 12. Status

```text
Document: Test Domain Model (Draft R1)
Phase 2: IN PROGRESS UNDER GATE-1 CONDITIONS
Gate-2: NOT PASSED — PENDING REVIEW
Independent Human Review: NOT COMPLETED (C-001 OPEN)
Implementation Authorization: NOT AUTHORIZED (Gate-5 required)
```

---

**End of Document — DOM-005 / Draft R1**
