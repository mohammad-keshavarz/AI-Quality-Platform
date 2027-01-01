# Product Scope Correction Plan — Draft R1

**Document ID:** PS-CP-001  
**Source Review:** PS-REV-001 — Product Scope Review R1  
**Target Document:** `02-Product-Scope.md`  
**Target Revision:** Draft R2  
**Status:** PROPOSED — NOT APPROVED  
**Date:** 2026-12-30

## 1. Objective

Resolve the findings recorded against Product Scope Draft R1 while preserving the approved strategic direction and the document-led MVP validation journey.

## 2. Correction Backlog

| ID | Priority | Required Change | Expected Result |
|---|---|---|---|
| PS-CP-001 | P0 | Report full requirement inventory populations alongside Test Design Traceability Rate | Coverage cannot be misread as completeness |
| PS-CP-002 | P0 | Separate application baseline, source revision, and artifact revision; remove or precisely redefine REL-07 | Version semantics are unambiguous |
| PS-CP-003 | P0 | Select minimum supported source format(s) and representative fixtures | Mandatory ingestion scope is bounded and testable |
| PS-CP-004 | P1 | Define risk dispositions and test-based eligibility | Risk-to-Test denominator is reproducible |
| PS-CP-005 | P1 | Add technology-neutral authenticated identity/session capability | Project access, review, and audit can be attributed |
| PS-CP-006 | P1 | Define self-approval and independent review labeling | Human review claims are accurate |
| PS-CP-007 | P1 | Separate project archive from deletion and retention | No unsupported deletion promise |
| PS-CP-008 | P1 | Carry risk acceptance state into generated test artifacts and relationships | Provisional tests do not count as accepted risk coverage |
| PS-CP-009 | P2 | Decide how unknowns are represented in the domain model | Knowledge gaps do not masquerade as verified claims |
| PS-CP-010 | P2 | Add a scope-specific Discovery Authorization Record | Optional discovery is explicitly authorized and time-bounded |
| PS-CP-011 | P2 | Align feature identification with output and acceptance scope | No ambiguity about feature inventory being mandatory |

## 3. Recommended Execution Order

1. Resolve PS-CP-001 and PS-CP-002 because they affect reporting and the conceptual data model.
2. Resolve PS-CP-003 because the mandatory source input must be testable.
3. Resolve PS-CP-004 and PS-CP-008 to make risk-driven test design and metrics consistent.
4. Resolve PS-CP-005, PS-CP-006, and PS-CP-007 to make review and project governance implementable without choosing a technology stack.
5. Resolve PS-CP-009, PS-CP-010, and PS-CP-011 or explicitly assign them to later design/security work before approval.
6. Update the Product Scope to Draft R2 and perform a verification review against the parent documents.

## 4. Approval Conditions

Product Scope Draft R2 may be submitted for approval only when:

- All P0 corrections are completed and verified.
- All P1 corrections are completed or formally accepted with owner, rationale, and due phase.
- P2 items are resolved or assigned to named later deliverables without changing mandatory MVP acceptance.
- Cross-document consistency is checked against Master Plan R2 and Product Charter R2.
- No unresolved finding can cause misleading coverage, ambiguous version context, or an unbounded mandatory MVP input.

## 5. Current Status

- Product Scope Draft R1: Reviewed.
- Findings: 11 open.
- Correction Plan: Established.
- Product Scope Draft R2: Not yet issued.
- Product Scope Approval: Not approved.
- Implementation Authorization: Not authorized.

---

**End of Document — PS-CP-001 / Draft R1**
