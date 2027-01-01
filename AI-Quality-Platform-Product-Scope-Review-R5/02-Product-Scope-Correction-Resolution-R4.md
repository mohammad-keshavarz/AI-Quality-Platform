# 02-Product-Scope — Correction Resolution R4

**Document ID:** PS-CR-004  
**Reviewed Version:** Draft R4  
**Corrected Version:** Draft R5  
**Date:** 2026-12-30  
**Status:** Document-level corrections applied; re-review pending

| Finding | Required Resolution | Draft R5 Resolution | Document-Level Status |
|---|---|---|---|
| R4-F-001 | Include `INDEPENDENCE_UNDETERMINED` in relationship feature contract and metric controls | Added the fourth state to `MVP-TRC-005`; explicit exclusion from independent-review metrics; added AC-029 | APPLIED |
| R4-F-002 | Separate human review, source evidence checks, and behavior verification | Removed generic `VERIFIED` from MVP validation enum; introduced `Evidence Source-Link Check Status`; reserved behavior verification for later execution-capable releases; added AC-006, AC-015, AC-032 | APPLIED |
| R4-F-003 | Align taxonomy across Master Plan, Charter, and Scope | Issued Master Plan Draft R3 and Product Charter Draft R3 with a shared model; Master Plan §9 is canonical; Charter §12 and Scope §9.1.1 mirror/apply it | APPLIED |
| R4-F-004 | Capture human owner/configuration provenance for non-human triggers or exclude them from MVP | Scheduled, event-driven, and external triggers are excluded from MVP; future enablement requires workflow owner, trigger revision, material configuration authors, and latest material change; added AC-030 | APPLIED FOR MVP BOUNDARY; FUTURE-RELEASE DESIGN DEFERRED |
| R4-F-005 | Make source-locator sampling reproducible | Pre-register exhaustive critical locators and exact/deterministic non-critical sample; freeze selection before run; prohibit post-hoc substitution; add AC-031 | APPLIED |

## Limitations

These resolutions establish document-level scope rules only. They do not prove that authentication, review-independence enforcement, source-link checks, extraction, or locator reproducibility have been implemented or technically validated. The DOCX/PDF feasibility spike remains separately unauthorized until its own brief is approved.
