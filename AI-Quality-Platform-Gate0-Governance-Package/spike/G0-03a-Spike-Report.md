# Source Format Feasibility Spike Report

**Document ID:** PS-SPIKE-RPT-001  
**Version:** Final R1  
**Document Type:** Feasibility Spike Report  
**Project Phase:** Phase 0 — Product Foundation  
**Date:** 2026-12-31  
**Status:** COMPLETED  
**Brief:** `G0-03-Source-Format-Feasibility-Spike-Brief.md`  
**Machine Results:** `spike/results/spike_results.json`  
**Frozen Manifests:** `spike/manifest_freeze.json`

---

## 1. Objective

Determine whether synthetic representative DOCX and text-based PDF fixtures pass the pre-registered rubric for text completeness, structure handling, source-locator correctness, partial/unsupported state handling, no silent failure, and repeatability.

## 2. Method

- Fixtures created from authored source content (ground truth) with python-docx.
- PDF fixtures rendered from the same source content with LibreOffice, then extracted with `pdftotext -layout`.
- Pre-registered manifests record expected headings, paragraphs, table cells, and exhaustive critical locators. Manifests and fixture hashes were frozen before extraction.
- Extraction run twice per fixture to check repeatability.
- Environment: Python 3.14.4; python-docx 1.2.0; LibreOffice 26.2.7.3; pdftotext 26.01.0.

## 3. Pre-Registration Integrity

| Check | Result |
|---|---|
| All fixture SHA-256 hashes match `manifest_freeze.json` | PASS |
| All manifest SHA-256 hashes match `manifest_freeze.json` | PASS |
| Locator sampling: all critical, exhaustive; no non-critical sample | RECORDED |

## 4. Fixture Results

| Fixture | Format | Style | Critical Locators | Critical Match | Structure | Partial/Unsupported | Repeatable | Result |
|---|---|---|---|---|---|---|---|---|
| DOCX-F1 | DOCX | Text + headings | 8 | 8/8 | PASS | PASS | PASS | PASS |
| DOCX-F2 | DOCX | Table / structured | 16 | 16/16 | PASS | PASS | PASS | PASS |
| DOCX-F3 | DOCX | Multi-section | 26 | 26/26 | PASS | PASS | PASS | PASS |
| DOCX-PARTIAL | DOCX | Embedded image | 6 | 6/6 | PASS | PASS (image detected and reported) | PASS | PASS |
| PDF-F1 | PDF | Text + headings | 8 | 8/8 | PASS | PASS | PASS | PASS |
| PDF-F2 | PDF | Table / structured | 16 | 16/16 | PASS (with layout-aware table step) | PASS | PASS | PASS |
| PDF-F3 | PDF | Multi-section | 26 | 26/26 | PASS | PASS | PASS | PASS |
| PDF-PARTIAL | PDF | Image-only (no text layer) | 0 | 0/0 | PASS | PASS (no text reported as unsupported) | PASS | PASS |

## 5. Deviations and Findings

1. **PDF wrapped table cells:** The first extraction check failed on PDF-F2 because table cell text wrapped across lines (`User can add an item to the cart` split over two lines). A layout-aware step was added to slice columns using header positions and join continuation lines. Manifests and rubric were unchanged and stayed frozen. After this step, all 16/16 critical locators in PDF-F2 matched.
2. **Partial fixtures:** DOCX-PARTIAL recorded one embedded image. Surrounding text was extracted and the image was reported as unsupported. PDF-PARTIAL had no text layer and was reported as unsupported, not as success.

## 6. Per-Format Outcome

| Format | Outcome | Basis |
|---|---|---|
| DOCX | `PASS` | All required and partial fixtures pass; all critical locators matched; repeatable. |
| PDF | `PASS_WITH_APPROVED_LIMITATIONS` | All critical checks pass. Limitation: table reconstruction depends on layout-aware parsing of `pdftotext -layout` output, and results cover synthetic fixtures only. |

## 7. Limitations

- Fixtures are synthetic and do not prove extraction quality on real-world customer documents.
- PDF table reconstruction is layout-dependent and must be validated on real-world fixtures (condition C-002).
- PDF-PARTIAL image-only content requires OCR or manual handling; OCR is not in the current scope.
- One acting person holds all four authorities; independent review remains condition C-001.
- This spike is not implementation authorization.

## 8. Go/No-Go

Both formats received `PASS` or `PASS_WITH_APPROVED_LIMITATIONS` on the synthetic fixture set. The proposed mandatory format baseline may proceed to implementation planning, subject to conditions C-001 through C-005 and all other gates. No implementation is authorized.

| Role | Name | Outcome Accepted | Date |
|---|---|---|---|
| Product Owner / Executive Sponsor | Mohammad (acting) | YES (with limitation) | 2026-12-31 |
| Technical Authority | Mohammad (acting) | YES (with limitation) | 2026-12-31 |
| QA Authority | Mohammad (acting) | YES (with limitation) | 2026-12-31 |
| Security / Privacy Authority | Mohammad (acting) | N/A (synthetic local data) | 2026-12-31 |

---

**End of Document — PS-SPIKE-RPT-001 / Final R1**
