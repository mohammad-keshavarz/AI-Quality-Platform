# AI-Driven Software Quality Engineering Platform

# 08 — Source, Evidence, and Knowledge Model

**Document ID:** DOM-002  
**Version:** Draft R1  
**Document Type:** Conceptual Domain Model  
**Project Phase:** Phase 2 — Domain and QA Model  
**Status:** DRAFT R1 — UNDER REVIEW  
**Approval Status:** NOT APPROVED (Gate-2 pending)  
**Issue Date:** 2027-01-01  
**Parent Documents:** `00-Master-Plan.md` (Baseline R3); `02-Product-Scope.md` (Baseline R5); `06-MVP-Requirements-Specification.md` (Baseline R1)  
**Related Documents:** `04-Product-Glossary.md`; `09-Relationship-Model.md`; `01-Decision-Log.md`; `03-Open-Questions.md`

---

## Document Control

### Revision History

| Version | Date | Change Summary | Status |
|---|---|---|---|
| Draft R1 | 2027-01-01 | Initial conceptual source/evidence/knowledge model for Phase 2 | Under review |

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

This document defines the conceptual model for Sources, Evidence Items, Knowledge Artifacts/Claims, Knowledge Gaps, revision contexts, and Review Records for the MVP.

It is a conceptual model, not a database schema, API contract, physical storage design, or finalized enum definition. Detailed attributes, cardinalities, lifecycle transitions, and persistence belong to Domain Design finalization and System Architecture (Phase 3).

## 2. Constraints from the Approved Baseline

1. **Version contexts are separate:** Project/Application Baseline, Source Revision, and Artifact Revision must not collapse into one version field (D-002).
2. **Classification dimensions are separate:** Information Origin, Claim Basis, Validation Status, Knowledge State, and Evidence Source-Link Check Status must not be combined (Master Plan §9; Scope §9.1.1).
3. **No generic VERIFIED:** MVP Validation Status is `UNREVIEWED`, `REVIEWED`, `REJECTED`, `NEEDS_UPDATE` only.
4. **`MATCHED` is narrow:** it confirms locator/source-revision/excerpt correspondence only. It does not prove source truth, claim correctness, or application behavior.
5. **Unknowns are gaps:** unknown information is a Knowledge Gap/Issue record, not a verified claim.
6. **Conflicts stay visible:** conflict must not be silently resolved by selecting one source.
7. **Application-behavior verification is out of MVP:** it requires execution records and result evidence from a later approved capability.
8. **Provenance is mandatory:** material artifacts preserve creating actor, initiation mode, human initiator, generation run, reviewer, and independence classification.
9. **Non-human triggers are excluded:** scheduled, event-driven, and externally triggered generation are not enabled in MVP.
10. **Permanent deletion is out of MVP:** reversible archive is SHOULD; permanent deletion (MVP-PRO-006) is OUT.

---

## 3. Model Overview

```text
Project
  └─ Project/Application Baseline (one or more named baselines per project)
       ├─ Source (document / specification / user statement)
       │    └─ Source Revision (immutable uploaded revision; hash/locator scheme)
       │         └─ Evidence Item (pinpointed excerpt or structured location)
       │              └─ (REL-02: evidence supports claim)
       ├─ Knowledge Artifact / Claim (requirement, business rule, feature, ...)
       │    ├─ Artifact Revision (history under stable artifact identity)
       │    ├─ Classification: Information Origin, Claim Basis, Validation Status, Knowledge State
       │    └─ Knowledge Gap / Issue (GAP, CONFLICT, AMBIGUITY, UNSUPPORTED_CLAIM — proposed)
       └─ Review Record (reviewer, action, timestamp, independence classification and basis)
```

Risk, Test Scenario, Test Case, and Traceability Relationship are defined in the domain model and the Relationship Model (`09`). This document focuses on the source-to-knowledge chain and its review metadata.

---

## 4. Conceptual Entities

Attributes are labeled **Required** or **Optional/Proposed**. Final mandatory fields and types are subject to Domain Design and Architecture.

### 4.1 Project

| Attribute | Requirement | Description |
|---|---|---|
| project_id | Required | Stable project identifier (MVP-PRO-001) |
| name | Required | Project name or identifier |
| target_application_identity | Required | Target application identity (MVP-PRO-002) |
| application_baseline_ref | Required | Reference to the Project/Application Baseline |
| status | Required | Basic project and processing status (MVP-PRO-003) |
| archive_state | Optional | Reversible archived state, if MVP-PRO-005 is included |
| created_at / created_by | Required | Creation time and authenticated creator |

### 4.2 Project/Application Baseline

| Attribute | Requirement | Description |
|---|---|---|
| baseline_id | Required | Stable baseline identifier |
| project_id | Required | Owning project |
| application_version_or_build | Required with explicit unknown | Release/build context or explicit `UNKNOWN`; must not be inferred |
| environment_context | Optional | Named environment or analysis context where known |
| label | Required | Human-readable baseline name |
| notes | Optional | Scope and assumptions |

### 4.3 Source

| Attribute | Requirement | Description |
|---|---|---|
| source_id | Required | Stable source identifier |
| project_id | Required | Owning project |
| source_type | Required | Document, specification, user-provided statement, etc. |
| title_or_filename | Required | Human-readable title or file name |
| media_type | Required | MIME/media type or controlled format label |
| origin_owner | Optional | Owner or origin where known |
| access_classification | Optional | Handling restriction where applicable |
| availability_state | Required | Available, unavailable, archived |
| created_at / created_by | Required | Creation metadata |

### 4.4 Source Revision

| Attribute | Requirement | Description |
|---|---|---|
| source_revision_id | Required | Stable revision identifier |
| source_id | Required | Owning source |
| application_baseline_ref | Optional (where known) | Baseline context |
| revision_label | Required | Revision number/label or upload sequence |
| uploaded_at | Required | Upload/registration time |
| content_integrity | Required | Cryptographic hash or equivalent stable integrity reference where feasible (MVP-EVD-006 is SHOULD for evidence integrity; fixture hashes are used in the spike) |
| processing_state | Required | Success, partial, unsupported, encrypted, missing text layer, failure (distinct values) |
| format | Required | DOCX, text-based PDF, or an approved optional format |
| locator_scheme | Required | How locators resolve for this format (page/section/paragraph/table) |
| extracted_content_ref | Optional | Reference to stored extracted content/structure |

A later upload creates a new Source Revision. Earlier revisions must not be silently overwritten (MVP-SRC-007).

### 4.5 Evidence Item

| Attribute | Requirement | Description |
|---|---|---|
| evidence_id | Required | Stable evidence identifier |
| source_revision_id | Required | Originating source revision (REL-01) |
| locator | Required where available | Page/section/heading/paragraph/table or structured location |
| excerpt_or_location | Required | Recorded excerpt, structured fragment, or observation |
| acquisition_time | Required | When the evidence was captured |
| information_origin | Required | Canonical Information Origin value |
| baseline_context | Optional (where known) | Application baseline context |
| source_link_check_status | Required | `NOT_CHECKED`, `MATCHED`, `MISMATCHED`, `INDETERMINATE` |
| source_link_check_record | Required when checked | Source revision, locator, comparison rule/method, checker identity/process, timestamp, result |
| handling_restriction | Optional | Access/handling restriction where applicable |
| integrity_metadata | Optional | Integrity metadata where available |
| provenance | Required | Document-extracted, user-supplied, observed, or execution-derived as applicable |

### 4.6 Knowledge Artifact / Claim

| Attribute | Requirement | Description |
|---|---|---|
| artifact_id | Required | Stable artifact identity across revisions |
| artifact_type | Required | Proposed types: `REQUIREMENT`, `BUSINESS_RULE`, `FEATURE`, other types pending OQ-003 |
| project_id / baseline_ref | Required | Project and application baseline context |
| content | Required | The claim or structured object content |
| scope_note | Optional | Scope or applicability note |
| information_origin | Required | Canonical Information Origin value |
| claim_basis | Required | Canonical Claim Basis value |
| validation_status | Required | `UNREVIEWED`, `REVIEWED`, `REJECTED`, `NEEDS_UPDATE` |
| knowledge_state | Required | `ACTIVE`, `UNKNOWN`, `CONFLICTED`, `SUPERSEDED`, `RESOLVED` |
| supporting_evidence_refs | Required where applicable | Evidence items supporting the claim (REL-02); empty only when flagged as unsupported |
| current_revision_id | Required | Current Artifact Revision |
| owner / reviewer_ref | Optional | Assigned owner or latest reviewer where applicable |
| created_at / created_by | Required | Provenance fields per §5 |

A knowledge artifact is a candidate until reviewed. `REVIEWED` does not mean correct, source-checked, or behaviorally verified.

### 4.7 Artifact Revision

| Attribute | Requirement | Description |
|---|---|---|
| artifact_revision_id | Required | Stable revision identifier |
| artifact_id | Required | Owning artifact |
| revision_number | Required | Sequential or ordered revision label |
| change_summary | Required | What changed and why |
| changed_by_actor | Required | Human or AI/system actor |
| change_initiation | Required | Initiation mode and human initiator where applicable |
| created_at | Required | Revision time |
| previous_revision_id | Optional | Previous revision in history |
| supersedes_reason | Optional | Link to review or change rationale |

Material edits create a new revision and preserve the previous one. Revision history is not overwritten.

### 4.8 Knowledge Gap / Issue

| Attribute | Requirement | Description |
|---|---|---|
| gap_id | Required | Stable gap/issue identifier |
| issue_type | Required (proposed) | `GAP`, `CONFLICT`, `AMBIGUITY`, `UNSUPPORTED_CLAIM` — final enum subject to Domain Design |
| project_id / baseline_ref | Required | Context |
| description | Required | The unknown, conflict, ambiguity, or unsupported claim |
| related_artifact_refs | Optional | Related knowledge artifacts or evidence |
| source_refs | Optional | Conflicting or relevant sources |
| status | Required (proposed) | Proposed: `OPEN`, `UNDER_REVIEW`, `RESOLVED`, `DEFERRED`, `SUPERSEDED`; final states pending OQ-005 |
| resolution_note | Optional | How resolved, if resolved |
| created_at / created_by | Required | Provenance |

A gap is not a verified claim about software. Absence of information must not be presented as evidence that a feature does not exist.

### 4.9 Review Record

| Attribute | Requirement | Description |
|---|---|---|
| review_id | Required | Stable review record identifier |
| target_ref | Required | Artifact, revision, evidence check, or relationship being reviewed |
| reviewer_user_id | Required | Authenticated human reviewer |
| review_action | Required | Approve, reject, correct, needs-clarification, or equivalent defined action |
| review_time | Required | Timestamp |
| rationale | Required for material rejection/correction (SHOULD generally) | Reason or comment |
| review_independence_classification | Required | `UNREVIEWED`, `SELF_REVIEWED`, `INDEPENDENTLY_REVIEWED`, `INDEPENDENCE_UNDETERMINED` |
| review_independence_basis | Required | Basis value per glossary §5.2 |
| provenance_snapshot | Required | Producer/initiator/generation-run context used for the independence decision |
| resulting_state_change | Required | State transition caused by the review |

A review record is retained as history and is not silently rewritten.

---

## 5. Provenance Fields (Mandatory for Material Artifacts)

These fields apply to material knowledge, risk, scenario, test, and traceability artifacts (MVP-REV-007; Scope §6.5):

| Field | Purpose |
|---|---|
| `created_by_actor_type` | `HUMAN`, `AI_SYSTEM`, or `EXTERNAL_SYSTEM` |
| `created_by_actor_id` | Stable identifier of the producer |
| `initiator_type` | `HUMAN` or `UNKNOWN` for MVP |
| `initiated_by_user_id` | Authenticated human initiator; required for MVP generation requests |
| `initiating_actor_id` | Not required in MVP; non-human triggers excluded |
| `generation_run_id` | Required when an AI/system run produced the artifact; includes workflow/task reference and model/workflow version where available |
| `reviewed_by_user_id` | Authenticated reviewer |
| `review_action`, `review_time`, `rationale` | Review decision metadata |
| `review_independence_classification` | Four-value classification |
| `review_independence_basis` | Basis for the classification |

Scheduled, event-driven, and externally triggered generation must not be enabled in MVP (MVP-REV-008). If a later release enables them, additional provenance fields apply (workflow owner, trigger definition/revision, workflow configuration revision, material configuration authors, latest material configuration change actor/time).

---

## 6. Invariants and Business Rules

| ID | Rule |
|---|---|
| IN-SEK-01 | Each Evidence Item refers to exactly one Source Revision. |
| IN-SEK-02 | Each source-derived Knowledge Artifact with applicable evidence links to at least one Evidence Item; an artifact without support must be flagged as unsupported/gap and must not be presented as documented fact. |
| IN-SEK-03 | Source Revision and Artifact Revision are distinct from Project/Application Baseline and from each other. |
| IN-SEK-04 | Material edits create a new Artifact Revision and preserve earlier revisions and review history. |
| IN-SEK-05 | Information Origin, Claim Basis, Validation Status, Knowledge State, and Evidence Source-Link Check Status are stored as separate fields with canonical values. |
| IN-SEK-06 | No MVP field may use a generic `VERIFIED` validation state. |
| IN-SEK-07 | `MATCHED` records only locator/excerpt/source-revision correspondence; it must never set or imply application-behavior verification. |
| IN-SEK-08 | A mismatch in source-link checking must be surfaced and must not be silently treated as matched. |
| IN-SEK-09 | Unknown or missing information is recorded as a Knowledge Gap/Issue, not as a claim with positive validation status. |
| IN-SEK-10 | Conflicting claims remain visible until a recorded resolution exists; do not silently choose one source. |
| IN-SEK-11 | Review state and review-independence classification are separate; self-review or undetermined provenance is never labelled independent. |
| IN-SEK-12 | A user who initiated generation cannot have their review counted as independent; overlap is `SELF_REVIEWED`; missing provenance is `INDEPENDENCE_UNDETERMINED`. |
| IN-SEK-13 | Review records and provenance are retained as audit history. |
| IN-SEK-14 | Permanent project deletion is excluded from MVP; archival is reversible and does not imply deletion or a retention guarantee. |

---

## 7. Conceptual Relationships and Cardinalities (Proposed)

These are proposed cardinalities for Domain Design and Architecture review. Final cardinalities and database constraints are not set by this document.

| Relationship | Proposed Cardinality | Notes |
|---|---|---|
| Project → Project/Application Baseline | 1 to 1..* | At least one named baseline per project |
| Project → Source | 1 to 0..* | A project may have no source yet |
| Source → Source Revision | 1 to 1..* | Later uploads add revisions |
| Source Revision → Evidence Item | 1 to 0..* | Evidence belongs to one revision |
| Evidence Item ↔ Knowledge Artifact | * to * via REL-02 | Claim support; evidence may support multiple claims |
| Knowledge Artifact → Artifact Revision | 1 to 1..* | Stable identity with revisions |
| Knowledge Artifact → Knowledge Gap/Issue | 0..* | Gaps may reference related artifacts |
| Artifact/Relationship → Review Record | 1 to 0..* | Review history |
| Evidence Item → Source-Link Check record | 1 to 0..* | Multiple checks possible over time; latest result surfaced |

Cross-document relationship types (risk-to-knowledge, test-to-requirement, test-to-risk) are defined in `09-Relationship-Model.md`.

---

## 8. Out of Scope / Deferred

- Physical schema, indexes, storage engine, vector/search design (Architecture).
- Execution records, result artifacts, and behavior verification (outside MVP).
- Automatic conflict resolution, automatic risk mitigation, automatic deletion.
- Final requirement taxonomy (OQ-003), detailed review states (OQ-005), user permission model (OQ-011), and risk scoring (OQ-004).

---

## 9. Open Issues

| ID | Issue | Related |
|---|---|---|
| DOM-OPEN-01 | Final requirement and artifact type taxonomy | OQ-003 |
| DOM-OPEN-02 | Final review states and transitions for knowledge, gaps, and issues | OQ-005 |
| DOM-OPEN-03 | Memory/check record history policy for repeated source-link checks | Domain Design |
| DOM-OPEN-04 | Final enum names and constraints for review-independence basis | Scope §6.5; Domain Design |

---

## 10. Status

```text
Document: Source, Evidence, and Knowledge Model (Draft R1)
Phase 2: IN PROGRESS UNDER GATE-1 CONDITIONS
Gate-2: NOT PASSED — PENDING REVIEW
Independent Human Review: NOT COMPLETED (C-001 OPEN)
Implementation Authorization: NOT AUTHORIZED (Gate-5 required)
```

---

**End of Document — DOM-002 / Draft R1**
