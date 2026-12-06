# Use case diagram

> Lesson 4 · Historical source name: `iHanoi_Alert_Use_Case_Diagram_v3.drawio`. The [editable reconstructed diagram](iHanoi_Alert_Use_Case_reconstructed.drawio) follows the current 17-use-case, five-actor contract and harmonised actor IDs. The historical original was unavailable.

## Who wants what

| Actor | Use cases |
|---|---|
| ACT-E1 Citizens | UC-01 Submit report, UC-03 Track status, UC-04 Geofenced alert, UC-05 Report missing person/pet/asset, UC-11 Sighting assistance |
| ACT-P2 Police | UC-06 Update case status, UC-10 Auto-notify nearest police station |
| ACT-G2 HPC & Government Agencies | UC-06 Update case status, UC-12 Reports & analytics, UC-14 SLA dashboard, UC-15 Audit trail, UC-17 Human verification |
| ACT-O3 LGSP | UC-13 LGSP cross-verification |
| ACT-P1 Technology Partners | UC-16 Manage integration & API access |

UC-02, UC-07, UC-08 and UC-09 have no external actor: they run inside the system and are reached from other use cases.

## Relations between use cases

| From | To | Condition |
|---|---|---|
| UC-01 Submit report | UC-07 AI classification | always |
| UC-01 | UC-02 Duplicate detection | always |
| UC-08 Smart routing | UC-07 | uses the score |
| UC-08 | UC-09 Auto-route | `[confidence > 0.9]` |
| UC-08 | UC-13 LGSP cross-verification | `[confidence ≤ 0.9]` |
| UC-13 | UC-17 Human verification | if not confirmed |
| UC-17 | UC-08 | back to routing after review |
| UC-09 | UC-04 Geofenced alert | after auto-route |
| UC-05 Missing person | UC-10 Auto-notify police | always |
| UC-05 | UC-11 Sighting assistance | while the case is active |

```mermaid
flowchart TD
  UC01[UC-01 Submit report] --> UC07[UC-07 Classify + score]
  UC01 --> UC02[UC-02 Duplicate check]
  UC08[UC-08 Smart routing] --> UC07
  UC08 -- "> 0.9" --> UC09[UC-09 Auto-route]
  UC08 -- "<= 0.9" --> UC13[UC-13 LGSP cross-check]
  UC13 --> UC17[UC-17 Human verification]
  UC17 --> UC08
  UC09 --> UC04[UC-04 Geofenced alert]
  UC05[UC-05 Missing person] --> UC10[UC-10 Notify police]
  UC05 --> UC11[UC-11 Sightings]
```

## Use cases → features → functions

| UC | Feature | Functions | Priority after W4 |
|---|---|---|---|
| UC-01 | F-01 | FR-01-01 | Must |
| UC-02 | F-02 | FR-02-01 | Should |
| UC-03 | F-01 | FR-01-02 | Should |
| UC-04 | F-03 | FR-03-01 | Should |
| UC-05 | F-01 | FR-01-03 | Must |
| UC-06 | F-01 | FR-01-04 | Should |
| UC-07 | F-02 | FR-02-02 | Must |
| UC-08, UC-09 | F-02 | FR-02-03 | Must |
| UC-10 | F-03 | FR-03-02 | Must |
| UC-11 | F-01 | FR-01-05 | Could |
| UC-12 | F-04 | FR-04-01 | Won't |
| UC-13 | F-02 | FR-02-04 | Could |
| UC-14 | F-04 | FR-04-02 | Could |
| UC-15 | F-04 | FR-04-03 | Must |
| UC-16 | F-05 | FR-05-01, FR-05-02 | Must |
| UC-17 | F-02 | FR-02-05 | Must |

Not tied to any use case: FR-03-03 (Won't) and FR-05-03 (Should).

## Sequence index

One sequence file per use case: 17 UC ↔ 17 SD (1:1). A call to another use case is a named message in the caller; the internal steps live only in the callee's file. Every SD has a matching activity diagram (AD) built from the same flow model, so guards are identical. The original aggregate drawing is kept only as the [legacy file](legacy-orchestration-SQ-01-19.md), which is not part of the design.

| UC | Sequence | Activity | FR | SYS | Screen | W4 |
|---|---|---|---|---|---|---|
| UC-01 Submit incident report | [SD-UC-01](SD-UC-01.md) | [AD-UC-01](../activity/AD-UC-01.md) | FR-01-01, FR-02-01 | SYS-01, SYS-02 | S-F01-01 | Must |
| UC-02 Duplicate detection | [SD-UC-02](SD-UC-02.md) | [AD-UC-02](../activity/AD-UC-02.md) | FR-02-01 | SYS-02 | S-F01-01 | Should |
| UC-03 Track report status | [SD-UC-03](SD-UC-03.md) | [AD-UC-03](../activity/AD-UC-03.md) | FR-01-02 | SYS-03 | S-F01-02, S-F01-03 | Should |
| UC-04 Geofenced alert | [SD-UC-04](SD-UC-04.md) | [AD-UC-04](../activity/AD-UC-04.md) | FR-03-01 | SYS-04 | S-F03-01 | Should |
| UC-05 Report missing person, pet or asset | [SD-UC-05](SD-UC-05.md) | [AD-UC-05](../activity/AD-UC-05.md) | FR-01-03 | SYS-05 | S-F01-04 | Must |
| UC-06 Update case status | [SD-UC-06](SD-UC-06.md) | [AD-UC-06](../activity/AD-UC-06.md) | FR-01-04, FR-04-03 | SYS-06 | S-F01-06 | Should |
| UC-07 AI classification and confidence scoring | [SD-UC-07](SD-UC-07.md) | [AD-UC-07](../activity/AD-UC-07.md) | FR-02-02 | SYS-07 | none | Must |
| UC-08 Smart routing to the responsible agency | [SD-UC-08](SD-UC-08.md) | [AD-UC-08](../activity/AD-UC-08.md) | FR-02-03, FR-02-04, FR-02-05 | SYS-08 | none | Must |
| UC-09 Auto-route report to the agency | [SD-UC-09](SD-UC-09.md) | [AD-UC-09](../activity/AD-UC-09.md) | FR-02-03, FR-04-03 | SYS-09 | none | Must |
| UC-10 Notify the nearest police station | [SD-UC-10](SD-UC-10.md) | [AD-UC-10](../activity/AD-UC-10.md) | FR-03-02 | SYS-10 | S-F03-02 | Must |
| UC-11 Sighting assistance | [SD-UC-11](SD-UC-11.md) | [AD-UC-11](../activity/AD-UC-11.md) | FR-01-05 | SYS-11 | S-F01-05 | Could |
| UC-12 Generate reports and analytics (deferred) | [SD-UC-12](SD-UC-12.md) | [AD-UC-12](../activity/AD-UC-12.md) | FR-04-01 | SYS-12 | none | Won't (deferred) |
| UC-13 LGSP cross-verification | [SD-UC-13](SD-UC-13.md) | [AD-UC-13](../activity/AD-UC-13.md) | FR-02-04 | SYS-13 | none | Could |
| UC-14 SLA dashboard | [SD-UC-14](SD-UC-14.md) | [AD-UC-14](../activity/AD-UC-14.md) | FR-04-02 | SYS-14 | S-F04-01 | Could |
| UC-15 Audit trail (record and view) | [SD-UC-15](SD-UC-15.md) | [AD-UC-15](../activity/AD-UC-15.md) | FR-04-03, FR-05-02 | SYS-15 | S-F04-02 | Must |
| UC-16 Manage integration and API access | [SD-UC-16](SD-UC-16.md) | [AD-UC-16](../activity/AD-UC-16.md) | FR-05-01, FR-05-02 | SYS-16 | none | Must |
| UC-17 Human verification of a category | [SD-UC-17](SD-UC-17.md) | [AD-UC-17](../activity/AD-UC-17.md) | FR-02-05 | SYS-17 | S-F02-01, S-F02-02 | Must |

Whether to merge sequences (for example 17 into 13) is a human decision, proposed with a mapping table in [uc-change-proposals](../project/uc-change-proposals.md) (HD-06). This revision keeps 1:1.

## List of activity diagrams

All 17 use cases have an activity diagram in [activity/](../activity/activity-index.md): one file per use case (AD-UC-01 to AD-UC-17). Each has lanes, decision nodes with guards, a path table (main, alternative, exception) and boundary values. AD-UC-15 covers both recording and viewing audit entries in one flow.

## Issues
The bullets below record issues of the original drawing. The current choices are fixed in [design baseline](../architecture/design-baseline.md); its role, alert and Portal rules supersede the source drawing where they differ.
- The diagram has no actor for UC-04's recipients beyond Citizens, and UC-04 is reached from UC-09 only; the missing-person flow (UC-05 → UC-10) notifies police but has no path to a citizen alert.
- UC-12 is deferred (Won't) but remains in the diagram; mark it as out of release.
- **Actor IDs** in every current file, including the reconstructed `.drawio`, follow the CVCA (HPC = ACT-G2, LGSP = ACT-O3). The historical drawing's ACT-G1/ACT-G2 clash is recorded in [w0-scope.md](../function-list/w0-scope.md) §6 and the [revision log](../project/revision-log.md).
- **Hanoi Portal** (CVCA O2) is a target of manual routing (UC-08 → FR-02-03-INT) but is not drawn as an actor; treat it as an external system, as in [context-diagram.md](../context/context-diagram.md) Flow-11.
