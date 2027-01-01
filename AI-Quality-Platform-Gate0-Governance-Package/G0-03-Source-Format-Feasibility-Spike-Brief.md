# Gate-0 Governance Package — Source Format Feasibility Spike Brief

**Document ID:** PS-SPIKE-001  
**Version:** Final R1 — Authorized and Executed  
**Document Type:** Source Format Feasibility Spike Brief  
**Project Phase:** Phase 0 — Product Foundation  
**Status:** AUTHORIZED AND EXECUTED — 2026-12-31  
**Approval Status:** APPROVED WITH CONDITIONS (outcomes)  
**Issue Date:** 2026-12-31  
**Source Requirements:** `02-Product-Scope.md` §13.1 (AC-027, AC-028, AC-031); `03-Open-Questions.md` OQ-001, OQ-013  
**Authority Record:** `G0-01-Authority-Assignment-Record.md`  
**Results:** `spike/results/spike_results.json`; `spike/G0-03a-Spike-Report.md`; `spike/manifest_freeze.json`

> This was a bounded, non-production feasibility activity. It is not authorization for product implementation, production code, deployment, or live application discovery.

---

## 1. Objective and Exact Question

Evaluate whether representative DOCX and text-based PDF fixtures pass the pre-registered extraction, structure, locator, partial-state, and repeatability rubric for the proposed mandatory MVP source-format baseline.

- Exact question: Do at least three synthetic fixtures per format (straightforward, structured/table, multi-section) plus one partial/unsupported fixture per format pass the pre-registered rubric?
- Format scope: DOCX; text-based PDF (each evaluated independently)
- In-scope extraction capabilities: text completeness, heading and table structure, source locators, partial/unsupported state reporting, repeatability and auditability

## 2. Roles and Authorities

| Role | Name | Approval Scope | Status |
|---|---|---|---|
| Spike Owner | Mohammad (acting) | Executes only the approved activities; records results | RECORDED |
| Operator(s) | Mohammad (acting) | Approved run activities | RECORDED |
| Product Owner / Executive Sponsor | Mohammad (acting) | Purpose, scope, time box, cost/resource ceiling | APPROVED 2026-12-31 |
| Technical Authority | Mohammad (acting) | Technical approach, tools, environment, operational constraints | APPROVED 2026-12-31 |
| QA Authority | Mohammad (acting) | Fixture matrix, expected outputs, locator ground truth, pass/fail rubric | APPROVED 2026-12-31 |
| Security / Privacy Authority | Mohammad (acting) | Not applicable: synthetic, non-sensitive local fixtures; no customer, personal, confidential, or network data | N/A RECORDED |

## 3. Time Box, Resource Limit, and Completion Date

- Time box: one working session on 2026-12-31
- Resource / cost ceiling: local execution only; no external service or paid resource
- Completion date: 2026-12-31

## 4. Environment, Tools, and Data Handling

- Approved test environment: local Linux workstation, isolated temporary Python virtual environment (`/tmp/aiqp_spike_venv`)
- Permitted tools/libraries and versions: Python 3.14.4; python-docx 1.2.0; LibreOffice 26.2.7.3 (PDF rendering of synthetic sources); pdftotext 26.01.0 (poppler)
- Data handling, retention, access, and cleanup rules: synthetic fixtures only; stored under `spike/fixtures`; manifests under `spike/manifests`; results under `spike/results`; retained as spike evidence
- Prohibited activities: product implementation, production code, production deployment, live application discovery, use of customer/personal/confidential data, post-hoc locator sample substitution
- Stop conditions: frozen hash mismatch; unresolved critical failure; need for unapproved data or tools; any expansion into implementation
- Security / Privacy approval applicability: NOT APPLICABLE (synthetic, non-sensitive local files)

## 5. Fixture Inventory and Ground-Truth Manifests

Minimum three authorized representative fixtures per mandatory format plus one partial/unsupported fixture. Hashes are frozen in `spike/manifest_freeze.json`. Manifests are in `spike/manifests/<fixture-id>.json`.

| Fixture ID | Format | Type | Provenance / Authorization | Version / Hash | Ground-Truth Manifest Approved |
|---|---|---|---|---|---|
| DOCX-F1 | DOCX | Text + headings | Synthetic, authored for spike, no sensitive data | Frozen in manifest_freeze.json | YES — 2026-12-31 |
| DOCX-F2 | DOCX | Tables / structured | Synthetic, authored for spike, no sensitive data | Frozen in manifest_freeze.json | YES — 2026-12-31 |
| DOCX-F3 | DOCX | Multi-section (2 pages) | Synthetic, authored for spike, no sensitive data | Frozen in manifest_freeze.json | YES — 2026-12-31 |
| DOCX-PARTIAL | DOCX | Partial/unsupported (embedded image) | Synthetic, authored for spike, no sensitive data | Frozen in manifest_freeze.json | YES — 2026-12-31 |
| PDF-F1 | PDF | Text + headings | Synthetic, authored for spike, no sensitive data | Frozen in manifest_freeze.json | YES — 2026-12-31 |
| PDF-F2 | PDF | Tables / structured | Synthetic, authored for spike, no sensitive data | Frozen in manifest_freeze.json | YES — 2026-12-31 |
| PDF-F3 | PDF | Multi-section (2 pages) | Synthetic, authored for spike, no sensitive data | Frozen in manifest_freeze.json | YES — 2026-12-31 |
| PDF-PARTIAL | PDF | Image-only (no text layer) | Synthetic, authored for spike, no sensitive data | Frozen in manifest_freeze.json | YES — 2026-12-31 |

Each manifest lists expected headings, paragraphs, table cells, and a complete critical locator list. All locators are classified critical and checked exhaustively; no non-critical sampling was used. Manifests and fixture hashes were frozen before extraction and verified at run time.

## 6. Pre-Registered Pass/Fail Rubric

Freeze expected outputs and classify each check as critical or non-critical before the run. Every fixture is assessed for:

| Check | Requirement | Class | Critical Failure Rule |
|---|---|---|---|
| R-01 Supported text completeness | All agreed in-scope machine-readable text segments extracted, or omission explicitly identified as partial/unsupported | Critical if expected critical segment is omitted | Any unexplained omission of an expected critical segment |
| R-02 Structure handling | Required heading, paragraph, and table structures preserved per manifest; unsupported structure clearly reported | Per manifest | Silent flattening that changes meaning |
| R-03 Source-locator correctness | Every pre-registered critical locator checked exhaustively; non-critical per frozen manifest or frozen sample; record expected/observed location, excerpt/match criterion, source revision, and MATCHED/MISMATCHED/INDETERMINATE | Critical for critical locators | Materially incorrect locator or unreproducible locator |
| R-04 Partial/unsupported state handling | Encrypted, malformed, image-only, unsupported, or partially extracted content reported with correct state and reason | Critical where state is misreported | Missing content presented as successfully extracted |
| R-05 No silent failure | No silent truncation, false-success status, or misattributed source location | Critical | Any silent truncation or false-success reporting |
| R-06 Repeatability and auditability | Fixture identity, tool/version/config, run ID, results, errors, and limitations recorded | Critical | Evidence insufficient to repeat or audit |

Numeric thresholds, if any, must be proposed and approved before execution and cannot override a critical failure. No numeric thresholds were needed for this binary locator rubric.

## 7. Per-Format Outcome and Decision Route

Each format receives exactly one controlled outcome: `PASS`, `PASS_WITH_APPROVED_LIMITATIONS`, `FAIL`, or `INCONCLUSIVE`.

- `PASS`: all critical checks pass for all required fixtures; non-critical differences within the pre-approved rubric.
- `PASS_WITH_APPROVED_LIMITATIONS`: all critical checks pass; each limitation documented, bounded, and accepted in writing by Product Owner, QA Authority, and Technical Authority before the format stays in the mandatory baseline.
- `FAIL`: at least one critical check fails.
- `INCONCLUSIVE`: evidence, fixtures, environment, or expected outputs are insufficient. `INCONCLUSIVE` is not a pass.

Observed outcomes (2026-12-31):
- **DOCX:** `PASS`
- **PDF:** `PASS_WITH_APPROVED_LIMITATIONS`
  - Approved limitation: table cell text can wrap across lines and required a layout-aware column-slicing and continuation-line joining step. The results cover synthetic fixtures only; real-world PDF table layouts are not yet validated (carried to condition C-002).

Go/No-Go consequences:
- Both formats PASS or PASS_WITH_APPROVED_LIMITATIONS: proposed mandatory baseline may proceed to implementation planning, subject to all other gates. **This condition is met for the synthetic fixture set.**
- Implementation remains NOT AUTHORIZED until Gate-5.

## 8. Written Authorization

| Role | Name | Decision | Date | Signature / Reference |
|---|---|---|---|---|
| Product Owner / Executive Sponsor | Mohammad (acting) | APPROVED | 2026-12-31 | Recorded in this brief and G0-02 |
| Technical Authority | Mohammad (acting) | APPROVED | 2026-12-31 | Recorded in this brief and G0-02 |
| QA Authority | Mohammad (acting) | APPROVED | 2026-12-31 | Recorded in this brief and G0-02 |
| Security / Privacy Authority | Mohammad (acting) | N/A | 2026-12-31 | Synthetic non-sensitive local data only |

Outcome acceptance: Product Owner, QA Authority, and Technical Authority accept DOCX `PASS` and PDF `PASS_WITH_APPROVED_LIMITATIONS` (including the limitation above) on 2026-12-31, subject to condition C-002.

## 9. Status

```text
Spike Brief: APPROVED (2026-12-31)
Spike Authorization: AUTHORIZED (2026-12-31)
Spike Execution: EXECUTED (2026-12-31)
Pre-registration Integrity: VERIFIED
DOCX Outcome: PASS
PDF Outcome: PASS_WITH_APPROVED_LIMITATIONS
Gate-0: APPROVED WITH CONDITIONS (see G0-04)
Implementation: NOT AUTHORIZED
```

---

**End of Document — PS-SPIKE-001 / Final R1**
