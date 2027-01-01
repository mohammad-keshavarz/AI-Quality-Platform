# Product Scope Change Log — Draft R2

**Document ID:** PS-CHG-001  
**Target:** `02-Product-Scope.md`  
**Current Revision:** Draft R2  
**Previous Revision:** Draft R1  
**Date:** 2026-12-30  
**Status:** CHANGE RECORDED — PENDING REVIEW

## 1. Change Summary

Draft R2 incorporates the 11 findings from `02-Product-Scope-Review-R1.md` while preserving the document-led MVP and evidence-driven product positioning.

## 2. Material Changes

| Change ID | Area | Change |
|---|---|---|
| CHG-001 | Coverage | Added Requirement Inventory Review Completeness and full inventory disposition reporting alongside Test Design Traceability Rate |
| CHG-002 | Versioning | Separated Project/Application Baseline, Source Revision, and Artifact Revision; removed ambiguous REL-07 |
| CHG-003 | Input formats | Proposed DOCX and text-based PDF as mandatory; Markdown/TXT optional; OCR and scanned PDFs excluded from mandatory MVP |
| CHG-004 | Risk semantics | Added treatment-path classification and explicit test-based eligibility |
| CHG-005 | Identity | Added mandatory authenticated identity and session management without choosing a provider or technology |
| CHG-006 | Review governance | Added self-review versus independent-review labels and reporting/metric consequences |
| CHG-007 | Data lifecycle | Separated reversible project archival from permanent deletion; deletion excluded from MVP |
| CHG-008 | Test provenance | Required candidate/accepted risk status to propagate to generated test artifacts and traceability relationships |
| CHG-009 | Knowledge model | Kept information origin, claim basis, validation status, and knowledge/gap handling as separate dimensions; represented unknown information as Knowledge Gap/Open Question records rather than verified claims |
| CHG-010 | Discovery governance | Added a current, scope-specific Discovery Authorization Record for optional live discovery |
| CHG-011 | Feature inventory | Aligned optional feature identification with a SHOULD, non-gating output |

## 3. Compatibility and Identifier Notes

- Existing feature identifiers are retained where practical.
- New feature identifiers are appended within their capability groups.
- Relationship `REL-07` is removed because it conflated application baseline, source revision, and artifact revision.
- New scope decision IDs `PS-D-001` through `PS-D-010` are proposed and become binding only after formal Product Scope approval.
- Draft R1 must be retained as a historical revision; do not overwrite or delete the only copy of R1.

## 4. Outstanding Verification

The following are not completed by document editing:

- Technical feasibility testing of DOCX and text-based PDF extraction.
- Verification of representative fixture quality and source locator accuracy.
- Domain review of version and relationship semantics.
- Security design for authentication, session management, and optional discovery.
- Formal approval of review-independence policy.
- Data governance approval for retention and deletion.
- Pilot evaluation and baseline measurement.

---

**End of Document — PS-CHG-001 / Draft R2**
