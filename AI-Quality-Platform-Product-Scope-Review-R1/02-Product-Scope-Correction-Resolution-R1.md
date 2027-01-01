# Product Scope Correction Resolution Register — R1 to R2

**Document ID:** PS-RES-001  
**Source Review:** `02-Product-Scope-Review-R1.md`  
**Correction Plan:** `02-Product-Scope-Correction-Plan-R1.md`  
**Target Document:** `02-Product-Scope.md` — Draft R2  
**Status:** DOCUMENT-LEVEL CORRECTIONS APPLIED — VERIFICATION PENDING  
**Date:** 2026-12-30

---

## 1. Purpose

This register records how the 11 findings from Product Scope Review R1 were addressed in Draft R2. `APPLIED — VERIFICATION PENDING` means the wording and scope requirements have been incorporated; it does not claim that technical tests, pilot evidence, or formal approvals have occurred.

## 2. Resolution Matrix

| Finding | Severity | Correction | Draft R2 Location | Resolution Status |
|---|---|---|---|---|
| PS-F-001 Coverage can overstate completeness | BLOCKER | Added Requirement Inventory Review Completeness and full population counts; separated it from Test Design Traceability Rate | §§6.8, 8, 9.3–9.4, 13 | APPLIED — VERIFY METRIC REPRODUCIBILITY |
| PS-F-002 Version context ambiguous | BLOCKER | Separated Project/Application Baseline, Source Revision, and Artifact Revision; removed REL-07 | §§3, 6.1–6.2, 6.4, 8–9, 13, 20 | APPLIED — DOMAIN VALIDATION PENDING |
| PS-F-003 Source formats unbounded | BLOCKER | Named DOCX and text-based PDF as proposed mandatory formats; Markdown/TXT optional; image-only/scanned PDF and OCR excluded; added fixture feasibility gate | §§3, 6.2, 7.1–7.2, 13.1, 14, 17, 20 | APPLIED — TECHNICAL FEASIBILITY EVIDENCE OPEN |
| PS-F-004 Risk test eligibility undefined | HIGH | Defined risk review status separately from treatment path; only accepted in-scope `TEST_BASED_ANALYSIS` risks enter denominator | §§6.6, 9.4.1–9.4.2, 13 | APPLIED — QA DOMAIN VALIDATION PENDING |
| PS-F-005 Authentication absent | HIGH | Added mandatory technology-neutral authenticated identity and session management | §§4.1, 6.11, 7.1, 12, 13 | APPLIED — SECURITY DESIGN PENDING |
| PS-F-006 Self-approval unclear | HIGH | Added self-review/independent-review distinction; self-review is labelled and excluded from metrics requiring independent review | §§6.5, 6.8, 9.3, 9.6, 13 | APPLIED — POLICY APPROVAL PENDING |
| PS-F-007 Archive/delete bundled | HIGH | Separated reversible archive from permanent deletion; deletion is outside MVP pending data governance | §§6.1, 12, 13, 20 | APPLIED — DATA GOVERNANCE PENDING |
| PS-F-008 Risk status not propagated | HIGH | Required provenance propagation; candidate-risk tests remain provisional and excluded from accepted risk coverage | §§5.2, 6.7, 6.8, 8, 9.4.2, 13 | APPLIED — DOMAIN/WORKFLOW VALIDATION PENDING |
| PS-F-009 UNKNOWN misuse | MEDIUM | Added Knowledge Gap as a separate record; unknowns are not asserted as verified software claims | §§5.3, 6.4, 8–9, 13, 17 | APPLIED — DOMAIN GLOSSARY VALIDATION PENDING |
| PS-F-010 Discovery authorization artifact missing | MEDIUM | Added mandatory Discovery Authorization Record and minimum content; no experiment without current approval | §§6.11, 7.2, 10, 13, 17 | APPLIED — SECURITY REVIEW PENDING |
| PS-F-011 Feature inventory priority mismatch | MEDIUM | Kept feature identification as SHOULD and added optional, non-gating Feature Inventory output | §§5.2, 6.4, 6.9, 8, 13 | APPLIED |

## 3. P0 and P1 Correction Status

All three P0 findings and five P1 findings have corresponding scope-level corrections in Draft R2.

The following evidence-dependent activities remain open and must not be represented as completed:

- DOCX and text-based PDF feasibility results and representative fixture evaluation.
- Domain validation of version contexts and relationship semantics.
- QA approval of risk assessment and treatment-path rules.
- Security design for authenticated identity, session lifecycle, and discovery authorization.
- Formal approval of self-review and independent-review policy.
- Data governance decisions for retention and deletion.
- Workflow validation for candidate-risk provenance propagation.

## 4. P2 Findings

The three P2 findings were addressed at the scope-definition level:

- Unknown information is represented as a Knowledge Gap/Open Question rather than a verified claim.
- Optional discovery requires a current, scope-specific authorization record.
- Feature inventory is consistently optional and non-gating.

Detailed domain semantics and technical controls remain assigned to later Domain Design and Security Design activities.

## 5. Verification Checklist

| Check | Expected Result | Status |
|---|---|---|
| Full requirement inventory breakdown exists | Counts and disposition states accompany traceability percentage | DOCUMENT CHECK PASSED — CALCULATION TEST PENDING |
| Version contexts separated | Application baseline, source revision, artifact revision are distinct | DOCUMENT CHECK PASSED — DOMAIN REVIEW PENDING |
| REL-07 removed | No ambiguous Artifact → Artifact Version relation remains | DOCUMENT CHECK PASSED |
| Mandatory source formats named | DOCX and text-based PDF listed explicitly | DOCUMENT CHECK PASSED — FIXTURE TEST PENDING |
| Risk treatment paths defined | Test-based eligibility is reproducible | DOCUMENT CHECK PASSED — QA REVIEW PENDING |
| Identity/session capability required | User actions can be attributed to authenticated identities | DOCUMENT CHECK PASSED — SECURITY DESIGN PENDING |
| Self-review labelled | Self-review is not called independent review | DOCUMENT CHECK PASSED — POLICY APPROVAL PENDING |
| Archive/delete separated | No permanent deletion guarantee in MVP | DOCUMENT CHECK PASSED |
| Risk provenance propagated | Candidate risk tests remain provisional | DOCUMENT CHECK PASSED — WORKFLOW TEST PENDING |
| Knowledge gaps separated | Unknowns are not treated as verified claims | DOCUMENT CHECK PASSED — DOMAIN REVIEW PENDING |
| Discovery Authorization Record required | No optional discovery without current approval | DOCUMENT CHECK PASSED — SECURITY REVIEW PENDING |
| Feature inventory aligned | SHOULD output is non-gating | DOCUMENT CHECK PASSED |

## 6. Final Correction Status

**Document Revision:** Draft R2  
**Finding Count:** 11  
**Scope-Level Corrections Applied:** 11  
**Evidence-Dependent Verification:** OPEN  
**Formal Product Scope Approval:** NOT APPROVED  
**Implementation Authorization:** NOT AUTHORIZED

---

**End of Document — PS-RES-001 / R1**
