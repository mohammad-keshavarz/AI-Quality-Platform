# OQ-010 and OQ-011 — Options and Draft Decision

**Document ID:** GOV-OQ-DRAFT-001  
**Version:** Draft R1  
**Document Type:** Options Analysis and Draft Decision (for approval)  
**Status:** DRAFT — NOT APPROVED — OQ-010 AND OQ-011 REMAIN OPEN  
**Issue Date:** 2027-01-01  
**Prepared By:** AI assistant (for the acting authority)  
**Related Documents:** `03-Open-Questions.md`; `01-Decision-Log.md`; `12-System-Architecture.md` (ARC-001); `13-Architecture-Decision-Records.md` (ADR-001); `AI-Quality-Platform-Phase3-Architecture-Review-R1/Gate3-Readiness-Record.md`

---

## 1. Purpose and Limit

This draft gives options and a recommendation for two open questions that block Gate-3:

- **OQ-010** — deployment model and data governance (also security and provider constraints).
- **OQ-011** — MVP user roles and independent permissions.

This document does not decide anything. Question status stays `OPEN` in `03-Open-Questions.md` until Mohammad (acting) approves a decision and it is recorded in `01-Decision-Log.md`. No numeric value (retention days, session minutes, cost) is fixed by this draft; such values need OQ-007/OQ-008 or a separate security decision.

---

## 2. OQ-010 — Deployment Model and Data Governance

### 2.1 Options

| Option | Description | Strengths | Weaknesses |
|---|---|---|---|
| A. Single-tenant managed cloud | One deployment instance per customer/organization, run by the vendor in a cloud region | Lower operating effort; easy pilot start; region choice | Customer must accept cloud; less control for customer |
| B. Customer-hosted single-tenant | Installed in the customer's own environment (on-premises or private cloud) | Strong data control; may satisfy security review | Higher install and support cost; slower pilot start |
| C. Hybrid | App in vendor cloud, model or storage in customer environment | Balance of cost and control | More design and operational complexity |
| D. Multi-tenant SaaS | Many customers in shared deployment with tenant isolation | Lowest cost per customer | Hardest isolation and data-residency proof; enterprise-scale commitment conflicts with NFR-SCA-001 |

### 2.2 Proposed Recommendation (Options A or B)

- **MVP deployment shape:** single-tenant instance per customer/organization. Do not build multi-tenant SaaS in the MVP (NFR-SCA-001; no enterprise-scale commitment).
- **First pilot target:** managed cloud single-tenant (Option A) unless the pilot customer requires customer-hosted (Option B). The final choice depends on pilot customer requirements (OQ-016), which are not known yet.
- **Isolation boundary:** project scope inside one organization; each project is an isolation boundary. No cross-organization access in the MVP.
- **Data residency:** the customer selects the deployment region where the chosen cloud supports it; the region is recorded in the deployment record.
- **Encryption:** in transit for all client and service traffic; at rest on the data stores. The exact mechanism is a Phase 5 operational design detail.
- **Retention and deletion:** keep project data while the project exists. Reversible archive is a state flag and does not delete data (D-006). Permanent deletion, retention periods, and backup/recovery guarantees remain outside the MVP until a separate data-governance decision; reports must say so.
- **External model provider:** no external model call is enabled by default. Before any external call, record the provider, data-processing terms, training-use terms, region, and the data sent (SEC-11). This part belongs to OQ-012 and Gate-4.
- **Backup and recovery:** required before pilot, but the mechanism and schedule are Phase 5 operational design decisions.

### 2.3 What the Approval Would Record

| Field | Proposed value |
|---|---|
| Deployment option for MVP | Single-tenant (cloud first; customer-hosted allowed if the customer requires it) |
| Multi-tenant SaaS | Not in MVP |
| Isolation | Organization boundary and project boundary |
| External model calls | Disabled by default; requires separate approval |
| Retention/deletion | No permanent deletion or retention guarantee in MVP (consistent with D-006) |
| Revisit trigger | Pilot customer requires another model; data-protection review requires another region |

---

## 3. OQ-011 — MVP User Roles and Independent Permissions

### 3.1 Mapping of Scope Roles to Permissions

`02-Product-Scope.md` §4 defines USR-01 to USR-05. This draft maps them to permissions.

| Role | Scope role | Create project / upload / initiate generation | Correct drafts | Approve / reject knowledge, risks, tests | Accept relationships | Manage project membership | View approved reports |
|---|---|---|---|---|---|---|---|
| Contributor (QA Engineer) | USR-01 | Yes | Yes (own drafts) | No | Propose only | No | Yes, own project |
| Reviewer (QA Lead) | USR-02 | Yes | Yes | Yes | Yes | No | Yes, own project |
| Business Analyst | USR-03 | No | Yes (knowledge only) | Knowledge and business rules only | Propose only | No | Yes, own project |
| Project Administrator | USR-04 | No | No | No | No | Yes | Yes, own project |
| Read-only Stakeholder | USR-05 | No | No | No | No | No | Yes, approved reports only |

### 3.2 Rules

| ID | Rule |
|---|---|
| R-01 | Every action requires an authenticated user with a project membership. |
| R-02 | Approve, reject, and relationship acceptance require the Reviewer role (or Business Analyst for knowledge items only). |
| R-03 | A user can hold more than one role, but a user cannot make a review count as independent if that user is the generation initiator, the producer, or the proposer (D-005; FR-REV-006). The system records the result as `SELF_REVIEWED` or `INDEPENDENCE_UNDETERMINED`. |
| R-04 | The Project Administrator manages membership and access settings, and cannot approve content. |
| R-05 | The Read-only Stakeholder sees approved reports and project status only. |
| R-06 | The system shows self-review clearly in reports and excludes it from metrics that require independent review (D-016, D-017). |
| R-07 | `Auditor` is a read-only label for the Read-only Stakeholder (USR-05) in ARC-001. If a separate audit role is needed, that is a separate decision. |
| R-08 | Session lifetime and re-authentication rules are set in Phase 5 Security Design; no numeric value is fixed here. |

### 3.3 Options Considered

| Option | Description | Assessment |
|---|---|---|
| A. Two roles only (Contributor, Reviewer) | Simplest to build | Does not match Scope §4 roles; admin and stakeholder duties unclear |
| B. Five roles as in Scope §4 (recommended) | Matches approved scope role table; Administrator keeps membership only; Reviewer does approvals | Slightly more permission work; fits the approved scope |
| C. Five roles plus a separate Auditor role | Adds read-only audit-only access | Needs scope change (C-005); not required for MVP |

### 3.4 What the Approval Would Record

| Field | Proposed value |
|---|---|
| Role set for MVP | Five roles: USR-01 to USR-05 as mapped in §3.1 |
| Approver role | Reviewer (USR-02); Business Analyst (USR-03) for knowledge only |
| Administrator | Membership only; no approval rights |
| Multiple roles per user | Allowed; independence still computed by identity |
| Self-review handling | Recorded as `SELF_REVIEWED`; excluded from independent-review metrics |

---

## 4. Approval Block (Required Before Recording)

This block stays empty until Mohammad (acting) approves explicitly.

| Field | Value |
|---|---|
| OQ-010 answer | `<A / B / A with B allowed / defer — choose>` |
| OQ-011 answer | `<B / A / C / defer — choose>` |
| Approved By | Mohammad (acting Product Owner, Technical Authority, QA Authority, Security Authority) |
| Decision Date | `<YYYY-MM-DD>` |
| Self-review qualification | Acting-authority decision; C-001 remains open |
| Notes / changes to this draft | `<text>` |

On approval, the following updates are needed:
1. `03-Open-Questions.md`: OQ-010 and OQ-011 status to `DECIDED`, with the answer and decision reference.
2. `01-Decision-Log.md`: add decision entries (next free ID after D-033).
3. `12-System-Architecture.md`: update ARC-OPEN-01 and ARC-OPEN-02, and §9 deployment/identity rows.
4. `13-Architecture-Decision-Records.md`: update ADR-007 and ADR-010 status.
5. `AI-Quality-Platform-Phase3-Architecture-Review-R1/Gate3-Readiness-Record.md`: update G3-C05 and G3-C06.

---

## 5. Status

```text
Document: OQ-010 and OQ-011 Options and Draft Decision (GOV-OQ-DRAFT-001, Draft R1)
Status: DRAFT — NOT APPROVED
OQ-010: OPEN
OQ-011: OPEN
Gate-3: NOT PASSED — UNDER REVIEW
Condition C-001: OPEN
Implementation Authorization: NOT AUTHORIZED (Gate-5 required)
```

---

**End of Document — GOV-OQ-DRAFT-001 / Draft R1**
