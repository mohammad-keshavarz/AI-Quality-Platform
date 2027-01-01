# AI-Driven Software Quality Engineering Platform

# 10 — Risk Domain Model

**Document ID:** DOM-004  
**Version:** Draft R1  
**Document Type:** Conceptual Domain Model — Risk  
**Project Phase:** Phase 2 — Domain and QA Model  
**Status:** DRAFT R1 — UNDER REVIEW  
**Approval Status:** NOT APPROVED (Gate-2 pending)  
**Issue Date:** 2027-01-01  
**Parent Documents:** `00-Master-Plan.md` (Baseline R3); `02-Product-Scope.md` (Baseline R5); `06-MVP-Requirements-Specification.md` (Baseline R1)  
**Related Documents:** `04-Product-Glossary.md`; `08-Source-Evidence-Knowledge-Model.md`; `09-Relationship-Model.md`; `11-Test-Domain-Model.md`; `01-Decision-Log.md`; `03-Open-Questions.md`

---

## Document Control

### Revision History

| Version | Date | Change Summary | Status |
|---|---|---|---|
| Draft R1 | 2027-01-01 | Initial conceptual risk domain model for Phase 2 | Under review |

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

This document defines the conceptual model for quality risks in the MVP: the risk entity, its revision history, the separate dimensions of review/disposition status and treatment path, required attributes, invariants, proposed lifecycle transitions, relationships, and metric eligibility.

It is a conceptual model, not a database schema, API contract, physical storage design, or finalized enum definition. Database constraints, API shapes, and persistence belong to Domain Design finalization and System Architecture (Phase 3).

**Terminology note:** "Risk" in this document means a product application quality risk about the target application. It is not a project risk (`R-001`–`R-020`) in `02-Risk-Register.md`. The two registers must not be merged.

## 2. Constraints from the Approved Baseline

1. **Two separate dimensions:** risk review/disposition status and risk treatment path must use separate fields and separate controlled value sets (Product Scope §6.6, §9.5; FR-RSK-005, FR-RSK-006).
2. **Canonical statuses:** `CANDIDATE`, `ACCEPTED`, `REJECTED`, `DEFERRED`, `NEEDS_CLARIFICATION`, `OUT_OF_SCOPE`. None of these is a treatment path.
3. **Canonical treatment paths:** `TEST_BASED_ANALYSIS`, `DESIGN_OR_PROCESS_CONTROL`, `MONITORING_OR_OPERATIONAL_CONTROL`, `RISK_ACCEPTANCE`. They apply to accepted risks only.
4. **No unapproved scoring:** assessment attributes capture rationale and agreed attributes only. No numeric scoring scale, weighting, or threshold may be invented (FR-RSK-004; OQ-004).
5. **No mitigation claim:** a risk-to-knowledge link, test case existence, treatment-path assignment, or metric value must not be presented as mitigation, reduction, or closure (FR-RSK-007; Product Scope §9.6; AC-013).
6. **Provenance is mandatory:** every material risk artifact preserves creating actor, initiation mode, human initiator, generation run where applicable, reviewer, and review-independence classification (MVP-REV-007; Product Scope §6.5).
7. **Non-human triggers are excluded:** scheduled, event-driven, and externally triggered risk generation are not enabled in MVP.
8. **Residual risk and detailed treatment plans are deferred:** they are COULD (MVP-RSK-007) and are not mandatory MVP behavior.
9. **Version contexts stay separate:** Project/Application Baseline, Source Revision, and Artifact Revision must not collapse into one field (D-002).

---

## 3. Core Dimensions

### 3.1 Risk Review/Disposition Status (Canonical)

| Value | Meaning | Required metadata |
|---|---|---|
| `CANDIDATE` | Proposed by analysis, AI/system, or a user; not yet accepted | Provenance; optional rationale |
| `ACCEPTED` | Reviewed and accepted as an in-scope risk for the stated baseline | Review record; rationale |
| `REJECTED` | Reviewed and rejected | Rationale required |
| `DEFERRED` | Decision intentionally postponed | Reason; revisit condition where known |
| `NEEDS_CLARIFICATION` | Insufficient or conflicting information prevents a decision | Description of missing or conflicting information |
| `OUT_OF_SCOPE` | Explicitly excluded from the current Project/Application Baseline | Rationale required |

### 3.2 Risk Treatment Path (Canonical)

| Value | Meaning |
|---|---|
| `TEST_BASED_ANALYSIS` | Risk is to be examined through test design, and in a later execution-capable release potentially through test execution. Does not mean the risk is mitigated. |
| `DESIGN_OR_PROCESS_CONTROL` | Risk is to be addressed through a design, process, or preventive control. |
| `MONITORING_OR_OPERATIONAL_CONTROL` | Risk is to be managed through monitoring or operational controls. |
| `RISK_ACCEPTANCE` | The authorized decision-maker accepts the exposure without claiming reduction. Distinct from status `ACCEPTED`. |

**Do not confuse `ACCEPTED` (status) with `RISK_ACCEPTANCE` (treatment path).** The first means the risk entered the in-scope risk register. The second means the chosen response is to accept the exposure.

### 3.3 Assignment Rule

- A treatment path may be assigned only after a risk reaches `ACCEPTED` status.
- Every accepted risk must have exactly one treatment path and a recorded rationale before it appears in treatment-dependent reports or metrics.
- A non-accepted risk has no active treatment path.
- If a risk later leaves `ACCEPTED` status, the active treatment path is cleared and the earlier decision is kept in history.

---

## 4. Conceptual Entities

Attributes are labeled **Required** or **Optional/Proposed**. Final mandatory fields and types are subject to Domain Design and Architecture.

### 4.1 Risk (Stable Identity)

| Attribute | Requirement | Description |
|---|---|---|
| risk_id | Required | Stable risk identifier across revisions |
| project_id / baseline_ref | Required | Project and Project/Application Baseline context |
| title | Required | Short reviewable name |
| event_or_condition | Required | Potential event or condition (FR-RSK-002) |
| quality_consequence | Required | Possible quality consequence (FR-RSK-002) |
| in_scope_flag | Required | Explicit in-scope/out-of-scope determination for the stated baseline |
| assessment_attributes | Optional/Proposed | Agreed qualitative or structured assessment attributes; no unapproved numeric scale (OQ-004) |
| disposition_status | Required | One of the six canonical statuses (§3.1) |
| disposition_rationale | Required for `ACCEPTED`, `REJECTED`, `OUT_OF_SCOPE`; required reason for `DEFERRED`; SHOULD generally | Why the status was chosen |
| revisit_condition | Optional | For `DEFERRED` where known (MVP-RSK-005) |
| clarification_needed | Optional | For `NEEDS_CLARIFICATION`: what is missing or conflicting |
| treatment_path | Required when `ACCEPTED`; forbidden otherwise | Exactly one canonical treatment path (§3.2) |
| treatment_rationale | Required when `ACCEPTED` | Why this treatment path was chosen (FR-RSK-006) |
| related_artifact_refs | Optional | Knowledge artifacts and evidence linked via REL-03 (FR-RSK-003) |
| current_revision_id | Required | Current Risk Revision |
| provenance | Required | Fields per `08` §5 and Product Scope §6.5 |
| created_at / updated_at | Required | Audit metadata |

### 4.2 Risk Revision

A material change to a risk (description, consequence, status, treatment path, rationale, assessment attributes) creates a new Risk Revision under the same stable `risk_id`. Revision attributes follow the Artifact Revision concept in `08` §4.7: `risk_revision_id`, `risk_id`, `revision_number`, `change_summary`, `changed_by_actor`, `change_initiation`, `created_at`, `previous_revision_id`, and optional `supersedes_reason`. Earlier revisions and their review records are retained.

### 4.3 Source of Candidate Risks

Candidate risks may be proposed from reviewed requirements, business rules, optional features, and available evidence (MVP-RSK-001; FR-RSK-001). A candidate risk does not require an evidence link to exist, but any link it has must follow `09` §6 for review and independence. A candidate risk is never presented as an accepted or validated claim.

---

## 5. Invariants and Business Rules

| ID | Rule |
|---|---|
| IN-RSK-01 | A Risk is a product application quality risk; it is distinct from project risks `R-001`–`R-020` and is not stored in the same register. |
| IN-RSK-02 | `disposition_status` and `treatment_path` are separate fields with the canonical values in §3. Use of a status value as a treatment path, or the reverse, is invalid (AC-023). |
| IN-RSK-03 | Only a risk in `ACCEPTED` status may have an active treatment path. Every accepted risk has exactly one canonical treatment path and a recorded rationale before it enters any treatment-dependent report or metric. |
| IN-RSK-04 | A risk in `CANDIDATE`, `REJECTED`, `DEFERRED`, `NEEDS_CLARIFICATION`, or `OUT_OF_SCOPE` has no active treatment path. If a risk leaves `ACCEPTED`, the active path is cleared and the history is retained. |
| IN-RSK-05 | Status `ACCEPTED` requires a Review Record with reviewer identity, action, timestamp, and review-independence classification and basis. |
| IN-RSK-06 | A risk-to-knowledge link, a test case linked to the risk, a treatment path, or a metric value must never be presented as mitigation, reduction, or closure (FR-RSK-007; AC-013). |
| IN-RSK-07 | Assessment uses rationale and agreed attributes only. No numeric scoring scale, weight, or threshold is applied until it is approved through QA decision (OQ-004). Model confidence, where stored, is not a risk score. |
| IN-RSK-08 | `REJECTED` and `OUT_OF_SCOPE` require rationale; `DEFERRED` requires a reason and a revisit condition where known; `NEEDS_CLARIFICATION` records the missing or conflicting information. |
| IN-RSK-09 | Material changes create a new Risk Revision; earlier revisions and review records are retained (MVP-REV-005; D-002). |
| IN-RSK-10 | Every risk and revision records provenance: creating actor, initiation mode, authenticated human initiator, generation run where AI/system generated, reviewer, and independence basis (MVP-REV-007; Product Scope §6.5). |
| IN-RSK-11 | A risk applies to the stated Project/Application Baseline. Unknown baseline values are recorded explicitly and not inferred. In-scope determination is explicit. |
| IN-RSK-12 | Conflicts or unknown information about a risk remain visible until a recorded resolution exists; they are not silently resolved. |
| IN-RSK-13 | Detailed mitigation plans, control implementation, residual-risk reassessment, and formal risk closure are deferred (MVP-RSK-007 COULD). No residual-risk value is required or claimed in MVP. |
| IN-RSK-14 | Treatment-path assignment records intent only. MVP does not track treatment implementation, completion, or effectiveness. |
| IN-RSK-15 | Permanent deletion is out of MVP (MVP-PRO-006 OUT); risk records and review history are never silently overwritten. |

---

## 6. Proposed Lifecycle Transitions (Subject to Domain Design)

| From | Allowed To | Notes |
|---|---|---|
| CANDIDATE | ACCEPTED | Requires review record; treatment path and rationale then assigned |
| CANDIDATE | REJECTED | Rationale required |
| CANDIDATE | DEFERRED | Reason; revisit condition where known |
| CANDIDATE | NEEDS_CLARIFICATION | Missing or conflicting information recorded |
| CANDIDATE | OUT_OF_SCOPE | Rationale required |
| NEEDS_CLARIFICATION | CANDIDATE, ACCEPTED, REJECTED, DEFERRED, OUT_OF_SCOPE | After information is available |
| DEFERRED | CANDIDATE, ACCEPTED, REJECTED, OUT_OF_SCOPE | On revisit |
| ACCEPTED | Re-decision (to `REJECTED`, `DEFERRED`, `OUT_OF_SCOPE`, or supersession by a new risk) | Final rule and allowed paths pending OQ-005; prior decision retained |
| Any state | New Risk Revision | Material edits create a revision; status history is preserved |

No transition deletes history. Review records are retained.

---

## 7. Relationships and Cardinalities (Proposed)

| Relationship | Proposed Cardinality | Notes |
|---|---|---|
| Project/Application Baseline → Risk | 1 to 0..* | Each risk applies to one reporting baseline |
| Risk → Risk Revision | 1 to 1..* | Stable identity with revisions |
| Risk ↔ Requirement / Business Rule / Feature | * to * via REL-03 | Risk-to-knowledge linkage (Product Scope §9.2.2) |
| Risk ↔ Evidence Item | * to * | Permitted by FR-RSK-003 and MVP-RSK-003; REL-03 endpoint normalization is open (RSK-OPEN-01) |
| Risk ↔ Test Scenario / Test Case | * to * via REL-05 | Test intended to examine the risk; never implies mitigation |
| Risk → Review Record | 1 to 0..* | Review history |

## 8. Provenance and Review Rules

- The provenance fields in `08` §5 apply to every risk and Risk Revision.
- A risk created by AI/system generation records the producing actor and `generation_run_id`; the authenticated human initiator is recorded in `initiated_by_user_id`.
- A reviewer who is the creator or the human initiator is classified `SELF_REVIEWED`. Missing or incomplete provenance is classified `INDEPENDENCE_UNDETERMINED`. Self-reviewed and undetermined risks stay visible and are excluded from metrics requiring independent review.
- Review of a risk does not review its linked knowledge artifacts, tests, or relationships. Each artifact and each relationship has its own review record (`09` §4).

---

## 9. Metric Eligibility (Summary — Product Scope §9.6 Is Authoritative)

A risk is eligible for the **Risk-to-Test Traceability Rate** only when:

1. It is `ACCEPTED` through independent review under the creator/initiator/reviewer rule (Product Scope §6.5).
2. It is in scope for the reporting Project/Application Baseline.
3. It has exactly one `TEST_BASED_ANALYSIS` treatment path with recorded rationale.
4. At least one linked test case is approved through independent review, the risk-to-test relationship (`REL-05`) is `ACCEPTED` and `INDEPENDENTLY_REVIEWED`, all artifacts apply to the same baseline, and the test case retains provenance that it addresses the accepted risk.

A risk counts at most once in the numerator. Candidate, rejected, deferred, needs-clarification, out-of-scope risks, and risks on other treatment paths are reported separately and excluded from the denominator with counts and reasons. Candidate-risk-derived tests are provisional and do not count. A zero or undefined denominator is reported as `Not Applicable`.

The metric measures design linkage only. It does not measure mitigation, execution, or risk reduction.

---

## 10. Out of Scope / Deferred

- Numeric risk scoring model, scales, weights, and thresholds (OQ-004).
- Final state machine and re-decision rules (OQ-005).
- Detailed treatment plans, control implementation, residual-risk workflow, formal closure (MVP-RSK-007 COULD).
- Risk from application observation or execution records (outside MVP data origins).
- Automatic risk mitigation, automatic closure, automatic deletion, non-human triggers.
- Physical schema, indexes, API contracts (Architecture / Detailed Design).

## 11. Open Issues

| ID | Issue | Related |
|---|---|---|
| RSK-OPEN-01 | REL-03 target endpoints: Product Scope §9.2.2 lists Requirement/Business Rule/Feature, while MVP-RSK-003 and FR-RSK-003 also allow evidence links. Normalize endpoint set in Domain Design. | `09` §3; `02` §9.2.2 |
| RSK-OPEN-02 | Risk assessment attributes and any future scoring scale | OQ-004 |
| RSK-OPEN-03 | Allowed transitions out of `ACCEPTED` and re-decision rules | OQ-005 |
| RSK-OPEN-04 | Whether REL-03/REL-05 bind to Risk Revision or stable risk identity | `09` REL-OPEN-03 |
| RSK-OPEN-05 | Structure of qualitative assessment attributes (for example likelihood/impact labels) before any QA approval | OQ-004 |

## 12. Status

```text
Document: Risk Domain Model (Draft R1)
Phase 2: IN PROGRESS UNDER GATE-1 CONDITIONS
Gate-2: NOT PASSED — PENDING REVIEW
Independent Human Review: NOT COMPLETED (C-001 OPEN)
Implementation Authorization: NOT AUTHORIZED (Gate-5 required)
```

---

**End of Document — DOM-004 / Draft R1**
