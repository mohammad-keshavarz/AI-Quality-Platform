# AI-Driven Software Quality Engineering Platform

# 09 — Relationship Model

**Document ID:** DOM-003  
**Version:** Draft R1  
**Document Type:** Conceptual Relationship Model  
**Project Phase:** Phase 2 — Domain and QA Model  
**Status:** DRAFT R1 — UNDER REVIEW  
**Approval Status:** NOT APPROVED (Gate-2 pending)  
**Issue Date:** 2027-01-01  
**Parent Documents:** `00-Master-Plan.md` (Baseline R3); `02-Product-Scope.md` (Baseline R5); `06-MVP-Requirements-Specification.md` (Baseline R1)  
**Related Documents:** `04-Product-Glossary.md`; `08-Source-Evidence-Knowledge-Model.md`; `01-Decision-Log.md`; `03-Open-Questions.md`

---

## Document Control

### Revision History

| Version | Date | Change Summary | Status |
|---|---|---|---|
| Draft R1 | 2027-01-01 | Initial conceptual relationship model for Phase 2 | Under review |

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

This document defines the conceptual relationship model for traceability between artifacts in the MVP. It covers relationship types, provenance, lifecycle status, review-independence classification, version context, constraints, and metric eligibility rules.

It does not define a database schema, API contract, or final enum names beyond the approved baseline. Detailed lifecycle transitions and physical constraints belong to Domain Design finalization and Architecture.

## 2. Core Rules

1. A relationship is an explicit, typed connection between two identified artifacts.
2. A relationship records type, endpoints, provenance, baseline context, review status, and history.
3. Relationship lifecycle status and review-independence classification are separate fields.
4. Acceptance and independent review must not be inferred from link existence.
5. A link is not proof of correctness, adequacy, execution, verification, risk mitigation, or coverage.
6. Relationships apply to a stated Project/Application Baseline; cross-baseline use must be explicit and is not assumed.
7. Reviewer independence rules apply equally to artifacts and relationships.
8. Scheduled, event-driven, and externally triggered relationship generation are excluded from MVP.

---

## 3. Required Relationship Types

Product Scope §9.2.2 mandates REL-01 through REL-06. Master Plan §10 names equivalent semantic directions; names may be normalized later, but semantics must be preserved.

| Relationship ID | From | To | Meaning | Master Plan semantic direction |
|---|---|---|---|---|
| REL-01 | Evidence Item | Source Revision | Evidence originates from or is located within a specific source revision | Origin link (not a claim-support relation) |
| REL-02 | Knowledge Artifact | Evidence Item | Evidence supports the knowledge artifact/claim | `EVIDENCE_SUPPORTS_CLAIM` |
| REL-03 | Risk | Requirement / Business Rule / Feature | The risk is associated with relevant software knowledge | `RISK_AFFECTS` |
| REL-04 | Test Scenario / Test Case | Requirement | The test is intended to address a requirement | `TEST_VERIFIES_REQUIREMENT` |
| REL-05 | Test Scenario / Test Case | Risk | The test is intended to examine a risk | `TEST_ADDRESSES_RISK` |
| REL-06 | Test Case | Test Scenario | The case instantiates or supports a scenario | Proposed `TEST_CASE_INSTANTIATES_SCENARIO` (normalization open) |

Additional semantic types from Master Plan §10 (`CLAIM_DERIVED_FROM`, `REQUIREMENT_REFINES`, `FEATURE_REALIZES_REQUIREMENT`, `EXECUTION_RUNS_TEST`, `RESULT_RECORDS_EXECUTION`, `EVIDENCE_SUPPORTS_RESULT`) are outside mandatory MVP relationship requirements. `EXECUTION_*` and `RESULT_*` are outside MVP because execution is excluded. The others may be considered in Domain Design or later releases; they are not added to MVP scope by this document.

`REL-07 Artifact → Artifact Version` is removed. Version context is represented by baseline, source-revision, and artifact-revision attributes, not by an artifact-to-version relationship.

---

## 4. Relationship Entity (Conceptual Attributes)

| Attribute | Requirement | Description |
|---|---|---|
| relationship_id | Required | Stable relationship identifier |
| relationship_type | Required | One of the approved types (REL-01–REL-06); final names subject to Domain Design normalization |
| from_artifact_id / from_artifact_type | Required | Source endpoint |
| to_artifact_id / to_artifact_type | Required | Target endpoint |
| project_id / baseline_ref | Required | Reporting context |
| proposing_actor_type | Required | `HUMAN`, `AI_SYSTEM`, or `EXTERNAL_SYSTEM` |
| proposing_actor_id | Required | Stable identifier of proposer/creator |
| initiator_type | Required | `HUMAN` or `UNKNOWN` for MVP |
| initiated_by_user_id | Required for MVP generation requests | Authenticated human initiator |
| generation_run_id | Required when AI/system generated | Run/task reference and model/workflow version where available |
| proposed_at | Required | Proposal time |
| lifecycle_status | Required | `PROPOSED`, `ACCEPTED`, `REJECTED`, `SUPERSEDED` |
| lifecycle_status_reason | Optional | Reason for rejection/supersession |
| evidence_or_rationale | Optional | Supporting evidence or rationale for the relationship |
| review_id | Required when reviewed | Reference to Review Record |
| reviewed_by_user_id | Required when reviewed | Authenticated reviewer |
| review_time | Required when reviewed | Timestamp |
| review_independence_classification | Required when reviewed | `UNREVIEWED`, `SELF_REVIEWED`, `INDEPENDENTLY_REVIEWED`, `INDEPENDENCE_UNDETERMINED` |
| review_independence_basis | Required when reviewed | Basis per glossary §5.2 |
| superseded_by_relationship_id | Optional | Replacement relationship when superseded |
| created_at / updated_at | Required | Audit metadata |

Relationship acceptance does not approve either linked artifact. Artifact review does not accept a relationship.

---

## 5. Two Independent Dimensions

### 5.1 Lifecycle Status

| Value | Meaning |
|---|---|
| `PROPOSED` | Relationship suggested, not decided |
| `ACCEPTED` | Relationship accepted for use under the recorded review |
| `REJECTED` | Relationship rejected with rationale |
| `SUPERSEDED` | Replaced by a later relationship while kept for history |

### 5.2 Review-Independence Classification

| Value | Meaning |
|---|---|
| `UNREVIEWED` | No designated review completed |
| `SELF_REVIEWED` | Reviewer overlaps proposer/creator or human initiator |
| `INDEPENDENTLY_REVIEWED` | Reviewer is an authenticated, authorized human distinct from every applicable human proposer/creator and human initiator |
| `INDEPENDENCE_UNDETERMINED` | Required provenance is missing or ambiguous |

Important:
- A relationship with lifecycle status `ACCEPTED` may still be `SELF_REVIEWED` or `INDEPENDENCE_UNDETERMINED`. It is visible but excluded from metrics requiring independent review.
- `ACCEPTED` does not mean `INDEPENDENTLY_REVIEWED`.
- Link existence does not imply either `ACCEPTED` or `INDEPENDENTLY_REVIEWED`.

---

## 6. Acceptance and Independence Rule

A relationship counts as accepted after independent review for a primary traceability metric only when:

1. An authenticated, authorized human reviewer accepts the relationship.
2. The reviewer is distinct from every applicable human proposer/creator and identifiable human initiator.
3. For AI/system-generated relationships, the AI/system producer is recorded with `generation_run_id`, the authenticated human initiator is recorded in `initiated_by_user_id`, and the reviewer is a different user.
4. Non-human-triggered relationship generation is not used in MVP.
5. If any required MVP initiator identity or other provenance is unknown or incomplete, classify independence as `INDEPENDENCE_UNDETERMINED` and exclude the relationship from primary metrics requiring independent review.
6. The relationship applies to the same reporting Project/Application Baseline as the linked artifacts.

A later release that enables non-human triggers must additionally record workflow owner, trigger definition/revision, workflow configuration revision, material configuration authors, and latest material configuration change actor/time before such relationships can qualify for independent review.

---

## 7. Proposed Lifecycle Transitions (Subject to Domain Design)

| From | Allowed To | Notes |
|---|---|---|
| PROPOSED | ACCEPTED | Requires a review record; independence classification recorded separately |
| PROPOSED | REJECTED | Reason recorded |
| PROPOSED | SUPERSEDED | Replaced by a newer proposal; reason recorded |
| ACCEPTED | SUPERSEDED | A later accepted relationship replaces it; previous kept in history |
| REJECTED | SUPERSEDED | Kept for history; new proposal may be created |
| ACCEPTED | REJECTED | Proposed only if a formal review process permits re-decision; final transitions pending OQ-005 |

No transition deletes history. Review records are retained.

---

## 8. Version and Baseline Rules

- Every relationship records the reporting Project/Application Baseline and references identifiable artifact revisions.
- A relationship must not be used to compare artifacts across unspecified baselines as if equivalent.
- When a linked artifact gets a new Artifact Revision, the existing relationship must not silently claim to cover the new revision; Domain Design must define whether relationships bind to a specific revision, a stable artifact identity, or both. This is recorded as an open issue.
- Source Revision context remains attached to Evidence Items; a relationship does not replace source-revision metadata.

---

## 9. Metric Eligibility Rules (Summary — Product Scope §§9.3–9.6 Is Authoritative)

### 9.1 Test Design Traceability Rate

A requirement counts in the numerator only when:
- the requirement is accepted through independent review;
- the linked test case is approved through independent review;
- the requirement-to-test relationship (`REL-04`) has lifecycle status `ACCEPTED` and classification `INDEPENDENTLY_REVIEWED`;
- the requirement, test case, and relationship apply to the reporting baseline;
- artifact revisions and review records are identifiable and reproducible.

Self-reviewed, provisional, rejected, conflicted, or unaccepted items stay visible in the full inventory and are excluded from primary numerator and denominator.

### 9.2 Risk-to-Test Traceability Rate

A risk counts only when:
- the risk is `ACCEPTED` through independent review;
- the risk is in scope for the reporting baseline;
- the risk has exactly one `TEST_BASED_ANALYSIS` treatment path with rationale;
- at least one linked test case is independently approved and the risk-to-test relationship (`REL-05`) is `ACCEPTED` and `INDEPENDENTLY_REVIEWED`;
- the test case retains provenance that it addresses the accepted risk.

A risk is counted at most once in the numerator. The metric does not measure mitigation, execution, or risk reduction.

### 9.3 Zero and Undefined Denominators

If a denominator is zero or undefined, report `Not Applicable`, not 0% or 100%. Reports must state baseline, filters, population counts, and review records used.

---

## 10. Non-Claims

| Statement | Required Interpretation |
|---|---|
| A link exists | Does not prove correctness or adequacy |
| Test linked to requirement | Test may still be inadequate; not executed; not verified |
| Test linked to risk | Does not mean the risk is mitigated |
| Risk-to-Test rate is high | Design linkage only; no mitigation or residual-risk claim |
| Requirement has a test | Does not prove execution or passing result |
| Evidence supports a claim | Does not prove the source is true |
| `MATCHED` evidence check | Linkage only; not source truth or application behavior |
| Coverage percentage | Must be qualified; never proof the application is defect-free |

---

## 11. Open Issues

| ID | Issue | Related |
|---|---|---|
| REL-OPEN-01 | Final normalized relationship type names and enum constraints | Domain Design; Master Plan §10 |
| REL-OPEN-02 | Exact lifecycle transitions and re-decision rules | OQ-005 |
| REL-OPEN-03 | Whether relationships bind to Artifact Revision or stable artifact identity | Domain Design |
| REL-OPEN-04 | Storage/history model for superseded relationship chains | Architecture |

---

## 12. Status

```text
Document: Relationship Model (Draft R1)
Phase 2: IN PROGRESS UNDER GATE-1 CONDITIONS
Gate-2: NOT PASSED — PENDING REVIEW
Independent Human Review: NOT COMPLETED (C-001 OPEN)
Implementation Authorization: NOT AUTHORIZED (Gate-5 required)
```

---

**End of Document — DOM-003 / Draft R1**
