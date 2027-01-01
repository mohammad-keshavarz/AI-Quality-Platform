# 02-Product-Scope — Change Log R5

**Document ID:** PS-CHG-005  
**Baseline:** Draft R4 → Draft R5  
**Date:** 2026-12-30  
**Status:** Recorded; pending formal approval

## Changes

| Change ID | Related Finding | Change Applied | Affected Areas |
|---|---|---|---|
| CHG-R5-001 | R4-F-001 | Added `INDEPENDENCE_UNDETERMINED` to the relationship feature contract and added explicit acceptance coverage | §6.8, §9.2.2, §13, §17 |
| CHG-R5-002 | R4-F-002 | Removed generic `VERIFIED` from MVP knowledge validation; separated evidence source-link checking from human review and application-behavior verification | §6.3, §6.4, §9.1.1, §13 |
| CHG-R5-003 | R4-F-003 | Aligned Scope taxonomy with Master Plan Draft R3 §9 and Charter Draft R3 §12; established Master Plan as canonical value source | §9.1.1, parent documents |
| CHG-R5-004 | R4-F-004 | Restricted MVP generation to authenticated human-initiated requests; excluded scheduled/event-driven/external triggers; specified provenance requirements before future enablement | §6.5, §9.2.2, §13, §17 |
| CHG-R5-005 | R4-F-005 | Required pre-registered critical locator list and exact or reproducible non-critical locator selection; prohibited post-hoc sampling | §13.1.2–§13.1.3, §13 |

## Revision Control

Draft R4 remains historical and must not be overwritten. Draft R5 is a proposed replacement pending integrated review and approval. No implementation or feasibility spike is authorized by this change log.
