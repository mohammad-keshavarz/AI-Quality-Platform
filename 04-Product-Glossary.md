# AI-Driven Software Quality Engineering Platform

# 04 — Product Glossary

**Document ID:** DOM-001  
**Version:** Draft R1  
**Document Type:** Product and Domain Glossary  
**Project Phase:** Phase 2 — Domain and QA Model  
**Status:** DRAFT R1 — UNDER REVIEW  
**Approval Status:** NOT APPROVED (Gate-2 pending)  
**Issue Date:** 2027-01-01  
**Parent Documents:** `00-Master-Plan.md` (Baseline R3); `01-Product-Charter.md` (Baseline R3); `02-Product-Scope.md` (Baseline R5); `06-MVP-Requirements-Specification.md` (Baseline R1)  
**Related Documents:** `08-Source-Evidence-Knowledge-Model.md`; `09-Relationship-Model.md`; `AI-Quality-Platform-Gate0-Governance-Package/G0-04-Gate-0-Decision-Record.md`

---

## Document Control

### Revision History

| Version | Date | Change Summary | Status |
|---|---|---|---|
| Draft R1 | 2027-01-01 | Initial glossary for Phase 2, aligned to Master Plan §9 canonical values and Product Scope Draft R5 | Under review |

### Approval Record

| Role | Name | Decision | Date |
|---|---|---|---|
| Product Owner | Mohammad (acting) | Pending | — |
| Technical Authority | Mohammad (acting) | Pending | — |
| QA Authority | Mohammad (acting) | Pending | — |
| Security Authority | Mohammad (acting) | Pending | — |

No approval is implied by authorship. Gate-2 (Domain and QA Model Approval) is NOT PASSED. Condition C-001 (independent human review) remains open and must close before implementation authorization (Gate-5).

---

## 1. Purpose and Rules

1. This glossary gives one meaning for each product and domain term used in Phase 1 and Phase 2 documents.
2. Master Plan Baseline R3 §9 is the canonical authority for controlled values. This glossary repeats them for convenience only. If this glossary and the approved baseline differ, the baseline wins and the glossary must be corrected through change control (C-005).
3. Terms describe concepts. They do not finalize database schemas, API contracts, cardinalities, or enum names beyond the approved canonical values.
4. Unknown or conflicting information is recorded as a gap or issue, not as a verified claim.
5. A term being defined here does not advance an open question to DECIDED. Open taxonomy and modeling questions remain open (OQ-003, OQ-004, OQ-005, OQ-011).

---

## 2. Product and Governance Terms

| Term | Definition | Notes / Authority |
|---|---|---|
| Product | The AI-Driven Software Quality Engineering Platform. | Working name; commercial name undecided. |
| Long-Term Product Vision | The complete long-term capability space the product may address. | Not a delivery commitment. |
| Release Scope | Capabilities approved for a named release. | Requires release-specific approval. |
| MVP Mandatory Scope | The smallest approved set of capabilities required to validate the central value hypothesis. | Approved baseline: Product Scope Baseline R5. |
| Optional Experiment | A time-boxed investigation that does not affect MVP acceptance. | Requires an experiment brief and explicit authorization. |
| Explicit Exclusion | A capability not included in the release. | Reconsider only through scope change. |
| Gate | A formal decision point that authorizes progression. | Gates G0–G8; Master Plan §19. |
| Gate Decision State | One of NOT READY, UNDER REVIEW, APPROVED, APPROVED WITH CONDITIONS, BLOCKED, REJECTED, DEFERRED. | Master Plan §19.2. |
| Baseline | A controlled, approved reference version of a document or context. | Includes document baseline, Project/Application Baseline, and revision contexts. |
| Condition | A documented requirement attached to an approval, with owner, due point, and closure evidence. | Open conditions: C-001, C-002, C-004, C-005; C-003 in progress. |
| Decision | A recorded choice in the Decision Log, with status, approver, date, and rationale. | Decision Log `01-Decision-Log.md`. |
| Open Question | An unresolved question tracked in `03-Open-Questions.md`; it is not a decision. | Owner assigned: Mohammad (acting). |

---

## 3. Version Context Terms

| Term | Definition | Notes |
|---|---|---|
| Project/Application Baseline | The target application release, build, deployment/environment context, or named analysis baseline to which project knowledge applies. | Unknown values must be recorded explicitly. Must not be collapsed with source or artifact revision. |
| Source Revision | A particular, identifiable revision of a Source from which evidence was extracted. | A later upload creates a new source revision; earlier revisions are not overwritten. |
| Artifact Revision | A revision of a knowledge or test artifact under a stable artifact identity. | Material edits create a new revision and preserve history. |

---

## 4. Source, Evidence, and Classification Terms

| Term | Definition | Notes |
|---|---|---|
| Source | An identifiable information container or origin from which information may be obtained. | Examples: requirements document, API specification, user statement. |
| Evidence Item | A specific, addressable piece of information or recorded observation associated with a source revision. | Must refer to a source revision and preserve a locator where available. |
| Locator | A source-specific position reference such as page, section, heading, paragraph, table context, or equivalent structured location. | Locator reproducibility is required where feasible. |
| Information Origin | Where information came from. Independent dimension. | Values below. |
| Claim Basis | How a claim is supported. Independent dimension. | Values below. |
| Validation Status | The human review state of a knowledge artifact. Independent dimension. | Values below; no generic `VERIFIED`. |
| Knowledge State | The current state of the knowledge claim or gap. Independent dimension. | Values below. |
| Evidence Source-Link Check Status | Result of checking whether an evidence locator resolves to the identified source revision and whether the stored excerpt matches under the approved comparison rule. | Values below. `MATCHED` validates linkage only. |
| Confidence | Optional model score or confidence value. | Must not be treated as proof, validation, or calibrated probability. |
| Provenance | The recorded origin and history of an artifact or action: producing actor, initiation mode, human initiator, generation run, reviewer, and review-independence basis. | Required for material artifacts. |

### 4.1 Canonical Controlled Values (Reference — Master Plan §9)

| Dimension | Values |
|---|---|
| Information Origin | `DOCUMENT`, `APPLICATION_OBSERVATION`, `USER_PROVIDED`, `EXECUTION_RECORD`, `SYSTEM_DERIVED` |
| Claim Basis | `DIRECTLY_DOCUMENTED`, `DIRECTLY_OBSERVED`, `USER_ASSERTED`, `INFERRED`, `MIXED_BASIS` |
| Validation Status | `UNREVIEWED`, `REVIEWED`, `REJECTED`, `NEEDS_UPDATE` |
| Knowledge State | `ACTIVE`, `UNKNOWN`, `CONFLICTED`, `SUPERSEDED`, `RESOLVED` |
| Evidence Source-Link Check Status | `NOT_CHECKED`, `MATCHED`, `MISMATCHED`, `INDETERMINATE` |

These dimensions are separate. They must not be collapsed into one status field.

---

## 5. Knowledge and Review Terms

| Term | Definition | Notes |
|---|---|---|
| Knowledge Artifact / Claim | A structured representation of a claim or domain object, such as a requirement, business rule, feature, process, module, interface, dependency, assumption, or risk. | Stable ID; revision history; classification dimensions. |
| Requirement | A proposed or reviewed statement of required behavior or constraint extracted from sources or supplied by a user. | Exact taxonomy is open (OQ-003). |
| Business Rule | A statement of a policy, condition, or constraint that governs business behavior. | Distinguished from requirements where the source supports the distinction. |
| Feature | A candidate product capability identified from knowledge. | Optional enrichment; non-gating (MVP-KNO-003 is SHOULD). |
| Knowledge Gap | A separately identifiable unknown, missing item, or unresolved question linked to the baseline and related artifacts. | Not itself a verified claim about software. |
| Conflict | Two or more relevant sources or claims disagree and the conflict is unresolved. | Must remain visible; must not be silently resolved by choosing one source. |
| Ambiguity | Source content that supports more than one interpretation. | Flagged for review. |
| Review Record | A record of a human review action: reviewer identity, action, timestamp, rationale where required, independence classification and basis. | Material decisions and changes are recorded. |
| Review-Independence Classification | Whether a review was unreviewed, self-reviewed, independently reviewed, or undetermined. | Values below. Separate from validation status and relationship lifecycle status. |
| Self-Review | Review by a reviewer who is the creator, the human initiator, or otherwise not distinct under the independence rule. | Labelled `SELF_REVIEWED`; excluded from metrics requiring independent review. |
| Independent Review | Review by an authenticated, authorized human reviewer distinct from every applicable human creator/proposer and human initiator. | Labelled `INDEPENDENTLY_REVIEWED`. |
| Independence Undetermined | Review recorded but provenance is unknown or incomplete, so independence cannot be established. | Labelled `INDEPENDENCE_UNDETERMINED`; excluded from metrics requiring independent review. |
| Human Initiator | The authenticated human who explicitly initiated a generation request. | Required for MVP generation requests. |
| AI/System Producer | The AI or system component that produced an artifact. | Recorded separately from the human initiator. |
| Generation Run | A recorded AI/system generation run or task reference. | Recorded where an AI/system run produced the artifact. |
| Application-Behavior Verification | Evidence that the target application behaves in a required way. | Outside mandatory MVP; requires execution records and supporting result evidence. |

### 5.1 Review Independence Values (Reference — Product Scope §6.5)

| Value | Meaning |
|---|---|
| `UNREVIEWED` | No designated review completed. |
| `SELF_REVIEWED` | Review by an overlapping actor or initiator. |
| `INDEPENDENTLY_REVIEWED` | Review by an authorized human distinct from all applicable human producers and initiators. |
| `INDEPENDENCE_UNDETERMINED` | Required provenance is missing or ambiguous. |

### 5.2 Independence Basis Values (Proposed — Final Enum Subject to Domain Design)

`DISTINCT_FROM_HUMAN_CREATOR_AND_INITIATOR`, `DISTINCT_FROM_HUMAN_INITIATOR`, `AUTHORIZED_REVIEW_OF_KNOWN_SYSTEM_TRIGGER`, `SELF_REVIEW`, `UNDETERMINED_PROVENANCE`.

---

## 6. Risk Terms

| Term | Definition | Notes |
|---|---|---|
| Risk | A potential condition or event and its possible quality consequence, with review status and treatment-path classification. | Product application risk, not project risk `R-xxx` in `02-Risk-Register.md`. |
| Risk Review/Disposition Status | The decision state of a risk. | Values: `CANDIDATE`, `ACCEPTED`, `REJECTED`, `DEFERRED`, `NEEDS_CLARIFICATION`, `OUT_OF_SCOPE`. |
| Risk Treatment Path | The chosen response for an accepted risk. | Values: `TEST_BASED_ANALYSIS`, `DESIGN_OR_PROCESS_CONTROL`, `MONITORING_OR_OPERATIONAL_CONTROL`, `RISK_ACCEPTANCE`. |
| Accepted Risk | A risk with status `ACCEPTED` for the stated baseline. | Must have exactly one treatment path with rationale. |
| Residual Risk | Remaining risk after treatment and available evidence. | Detailed residual-risk workflow is COULD/deferred for MVP. |
| Risk Mitigation | Reduction of risk through effective treatment and evidence. | Must not be claimed from a test link, test case existence, or a metric. |
| Risk-to-Test Traceability Rate | Percentage of eligible accepted risks assigned to `TEST_BASED_ANALYSIS` that have at least one independently approved test case and accepted independently reviewed relationship. | Design linkage only; not mitigation. Product Scope §9.6. |

---

## 7. Test and Verification Terms

| Term | Definition | Notes |
|---|---|---|
| Test Scenario | A high-level verification idea or objective. | Candidate until approved. |
| Test Case | A sufficiently structured set of purpose, preconditions, steps, test data guidance, and expected results. | Candidate until approved. |
| Approved Test Case | A test case approved through the required review process with independence recorded. | Approval is not execution. |
| Test Design | The activity and artifacts for planning tests (scenarios and cases) intended to verify requirements or examine risks. | Not execution or verification. |
| Execution Record | A record of an actual test run or verification activity. | Outside mandatory MVP. |
| Result Artifact | Outcome evidence of an execution. | Outside mandatory MVP. |
| Verification Outcome | PASS, FAIL, BLOCKED, INCONCLUSIVE, or NOT_RUN for a defined verification activity. | Outside mandatory MVP; later release metric. |
| Execution Coverage | Percentage of eligible in-scope requirements with at least one linked execution record in a selected cycle. | Outside mandatory MVP. |
| Exploratory Test Draft | A test artifact generated from a candidate risk or exploratory prompt. | Provisional; does not count as accepted risk coverage. |

---

## 8. Traceability and Metric Terms

| Term | Definition | Notes |
|---|---|---|
| Traceability Relationship | An explicit, typed connection between two identified artifacts. | Must record provenance, review status, independence, baseline context, and history. |
| Relationship Lifecycle Status | One of `PROPOSED`, `ACCEPTED`, `REJECTED`, `SUPERSEDED`. | Separate from review-independence classification. |
| Test Design Traceability Rate | Percentage of eligible validated in-scope testable requirements with at least one approved test case connected by an accepted independently reviewed relationship. | Product Scope §9.3; design linkage only. |
| Requirement Inventory Review Completeness | Percentage of identified requirement artifacts with a recorded terminal disposition and required decision metadata. | Product Scope §9.4; review progress, not correctness or coverage. |
| Independent Review Share | Independently reviewed terminal dispositions ÷ total terminal dispositions × 100. | `Not Applicable` when there are no terminal dispositions. |
| Self-Review Share | Self-reviewed terminal dispositions ÷ total terminal dispositions × 100. | Same denominator rule. |
| Independence Undetermined Share | Terminal dispositions with undetermined independence ÷ total terminal dispositions × 100. | Same denominator rule. |
| Not Applicable | Report value when a denominator is zero or undefined. | Never report 0% or 100% for an undefined denominator. |
| Coverage | A metric must state what is measured, its population, denominator, baseline, time context, and validation rules. | The word alone is not a defined metric. |
| Orphan / Unlinked Item | An artifact without an expected traceability relationship. | Reported for requirements, risks, gaps, and tests. |

---

## 9. Terms Not Yet Fully Defined

| Topic | Status | Open Question |
|---|---|---|
| Requirement taxonomy and subtypes | OPEN — proposed types only in this glossary | OQ-003 |
| Risk scoring model, scales, thresholds | OPEN | OQ-004 |
| Detailed review states and transitions | OPEN — glossary defines concepts only | OQ-005 |
| MVP user roles and permission boundaries | OPEN | OQ-011 |
| Supported OpenAPI versions | OPEN | OQ-002 |
| Export format | OPEN | OQ-006 |
| Deployment and data-governance details | OPEN | OQ-010 |

---

## 10. Status

```text
Document: Product Glossary (Draft R1)
Phase 2: IN PROGRESS UNDER GATE-1 CONDITIONS
Gate-2: NOT PASSED — PENDING REVIEW
Independent Human Review: NOT COMPLETED (C-001 OPEN)
Implementation Authorization: NOT AUTHORIZED (Gate-5 required)
```

---

**End of Document — DOM-001 / Draft R1**
