# Activity diagram index

> Lesson 4 · 17 activity diagrams, one per use case, rebuilt on 28/11/2026. Each AD and its sequence diagram ([SD-UC-xx](../use-case/use-case-diagram.md#sequence-index)) are generated from one flow model, so their guards are identical. Every diagram is a Mermaid `flowchart` with one subgraph per lane and is render-checked by `tools/verify_design_docs.py`. The old open-question tables are closed: the answers are the decisions D-01…D-32 in [design-baseline](../architecture/design-baseline.md), the labelled assumptions in [assumptions](../project/assumptions.md) and the rules in [system-logic](../architecture/system-logic.md).

## 1. Index

| AD | Use case | Feature | Priority (W4) | Lanes | Decision nodes | Main / alt / exception guards |
|---|---|---|---|---|---|---|
| [AD-UC-01](AD-UC-01.md) | UC-01 Submit incident report | F-01 | Must | Citizens (ACT-E1) · iHanoi Alert Module | 9 | 2 / 3 / 7 |
| [AD-UC-02](AD-UC-02.md) | UC-02 Duplicate detection | F-02 | Should | iHanoi Alert Module | 3 | 1 / 3 / 1 |
| [AD-UC-03](AD-UC-03.md) | UC-03 Track report status | F-01 | Should | Citizens (ACT-E1) · iHanoi Alert Module | 3 | 1 / 2 / 3 |
| [AD-UC-04](AD-UC-04.md) | UC-04 Geofenced alert | F-03 | Should | iHanoi Alert Module | 6 | 2 / 2 / 4 |
| [AD-UC-05](AD-UC-05.md) | UC-05 Report missing person, pet or asset | F-01 | Must | Citizens (ACT-E1) · iHanoi Alert Module | 6 | 1 / 1 / 5 |
| [AD-UC-06](AD-UC-06.md) | UC-06 Update case status | F-01 | Should | Police (ACT-P2) and HPC staff (ACT-G2) · iHanoi Alert Module | 4 | 2 / 2 / 4 |
| [AD-UC-07](AD-UC-07.md) | UC-07 AI classification and confidence scoring | F-02 | Must | iHanoi Alert Module | 3 | 1 / 1 / 3 |
| [AD-UC-08](AD-UC-08.md) | UC-08 Smart routing to the responsible agency | F-02 | Must | iHanoi Alert Module · Hanoi Portal (external system) | 7 | 3 / 3 / 7 |
| [AD-UC-09](AD-UC-09.md) | UC-09 Auto-route report to the agency | F-02 | Must | iHanoi Alert Module · Responsible agency (external system) | 5 | 1 / 2 / 4 |
| [AD-UC-10](AD-UC-10.md) | UC-10 Notify the nearest police station | F-03 | Must | iHanoi Alert Module · Police (ACT-P2) | 6 | 1 / 3 / 3 |
| [AD-UC-11](AD-UC-11.md) | UC-11 Sighting assistance | F-01 | Could | Citizens (ACT-E1) · iHanoi Alert Module | 3 | 1 / 1 / 4 |
| [AD-UC-12](AD-UC-12.md) | UC-12 Generate reports and analytics (deferred) | F-04 | Won't | HPC and Government Agencies (ACT-G2) · iHanoi Alert Module | 2 | 2 / 2 / 3 |
| [AD-UC-13](AD-UC-13.md) | UC-13 LGSP cross-verification | F-02 | Could | iHanoi Alert Module · LGSP (ACT-O3) | 1 | 1 / 1 / 3 |
| [AD-UC-14](AD-UC-14.md) | UC-14 SLA dashboard | F-04 | Could | HPC and Government Agencies (ACT-G2) · iHanoi Alert Module | 3 | 1 / 2 / 3 |
| [AD-UC-15](AD-UC-15.md) | UC-15 Audit trail (record and view) | F-04 | Must | iHanoi Alert Module · HPC and Government Agencies (ACT-G2) | 4 | 3 / 2 / 3 |
| [AD-UC-16](AD-UC-16.md) | UC-16 Manage integration and API access | F-05 | Must | Technology Partners (ACT-P1) · iHanoi Alert Module | 2 | 2 / 1 / 5 |
| [AD-UC-17](AD-UC-17.md) | UC-17 Human verification of a category | F-02 | Must | iHanoi Alert Module · HPC and Government Agencies (ACT-G2) | 4 | 3 / 1 / 6 |

Totals: 71 decision nodes; 28 main, 32 alternative and 68 exception guards. Every diagram has at least one alternative and one exception guard.

## 2. Conventions applied in every diagram

| # | Convention | Where decided |
|---|---|---|
| C1 | Actor codes follow the CVCA: Citizens ACT-E1, HPC & Government Agencies ACT-G2, Police ACT-P2, LGSP ACT-O3, Technology Partners ACT-P1 | [w0-scope.md](../function-list/w0-scope.md) §6 |
| C2 | Lane names are the register names with the code: "Citizens (ACT-E1)", "HPC and Government Agencies (ACT-G2)", "Police (ACT-P2)", "Technology Partners (ACT-P1)", "LGSP (ACT-O3)", plus "iHanoi Alert Module" for every internal component and the two external systems "Hanoi Portal (external system)" and "Responsible agency (external system)" | [architecture §3](../architecture/architecture.md) |
| C3 | A new report is saved as **Submitted**. Routing sets **Routed** only after the receiver acknowledges, on both paths. A report waiting in a queue stays Submitted | FR-01-02, ST-04, D-12 |
| C4 | A likely duplicate returns the existing ID and creates no record. There is no confirm or cancel step | FR-02-01, D-08 |
| C5 | Classification (UC-07) runs once per report: UC-01 queues UC-08, UC-08 calls UC-07 | Use Case Diagram |
| C6 | UC-08 owns the routing decision. UC-09 is the auto-route branch and starts UC-04. UC-13 and UC-17 return a result to UC-08 | Use Case Diagram |
| C7 | Every state transition is written with its audit event in one transaction (UC-15 record flow) | ST-03, FR-04-03 |
| C8 | The police receive a notification in UC-10 only; UC-05 queues it | FR-03-02 |
| C9 | The push provider is part of the Notification Service (CMP-07) | FR-03-01-INT |
| C10 | LGSP data is a daily snapshot, used only when the Could scope ships | D-10, D-29 |
| C11 | The 0.90 threshold is decided once, in UC-08; exactly 0.90 is manual | D-09 |
| C12 | Guards are written once and used word for word in the SD (`alt`, `else`, `opt`, `loop`, `break`) and on the AD edges | verifier check |

## 3. Call map

| Diagram | Calls | Called by |
|---|---|---|
| AD-UC-01 | UC-02 (duplicate check), UC-08 (queued routing) | Citizen |
| AD-UC-05 | UC-10 (queued police notice) | Citizen |
| AD-UC-06 | UC-15 record flow (in the transaction) | Officer |
| AD-UC-08 | UC-07, UC-09, UC-13, UC-17, UC-15 | UC-01, UC-17 |
| AD-UC-09 | UC-04, UC-15, UC-17 | UC-08 |
| AD-UC-13 | UC-17 | UC-08 |
| AD-UC-17 | UC-08, UC-15 | UC-07, UC-08, UC-09, UC-13 |
| AD-UC-02, 03, 04, 07, 10, 11, 12, 14, 15, 16 | none or only as shown above | Actor or a caller above |

## 4. State table

| Object | State | Set by | Notes |
|---|---|---|---|
| Incident Report | Submitted | AD-UC-01 | Also while the report waits in a review or operator queue |
| Incident Report | Routed | AD-UC-08, AD-UC-09 | Only after receiver acknowledgement (ST-04) |
| Incident Report | In Progress | AD-UC-06 | Officer starts work (D-05) |
| Incident Report / Case | Resolved | AD-UC-06 | FR-01-04 |
| Missing Case | Submitted, then In Progress when police acknowledges | AD-UC-05, AD-UC-10, AD-UC-06 | D-05 |
| Handed to Police | event, not a status | AD-UC-10 | Audited as an event (D-05) |
| Sighting | Linked to Case | AD-UC-11 | Private to the case |
| Analytics Report | Generated | AD-UC-12 | Deferred in Release 1 |
| Audit entry | Recorded | AD-UC-15 | Same transaction as the change |

## 5. Decisions applied per diagram

| AD | Decisions and assumptions |
|---|---|
| AD-UC-01 | D-06, D-07, D-08, D-21, D-22, A-02, A-04 |
| AD-UC-02 | D-08, A-01, A-03, A-04 |
| AD-UC-03 | D-17, D-24, D-22, A-02 |
| AD-UC-04 | D-14, D-15, D-25, D-12 |
| AD-UC-05 | D-05, D-06, D-07, D-13, D-21, A-02, A-04 |
| AD-UC-06 | D-04, D-05, D-17, D-19, D-22, A-10 |
| AD-UC-07 | D-09 |
| AD-UC-08 | D-09, D-10, D-11, D-12, D-13, D-31 |
| AD-UC-09 | D-12, D-13, D-14, D-31, A-09 |
| AD-UC-10 | D-13, D-14, D-26, D-12 |
| AD-UC-11 | D-06, D-16, D-27, D-22, A-04 |
| AD-UC-12 | D-01, D-28, A-07, A-02 |
| AD-UC-13 | D-10, D-29 |
| AD-UC-14 | D-18, D-19, A-06, A-07, A-02 |
| AD-UC-15 | D-17, D-19, A-08, A-07 |
| AD-UC-16 | D-21, D-22, A-23 |
| AD-UC-17 | D-03, D-11, D-30, D-22, A-05, A-02 |

## 6. Edits still needed in the source drawings

These drawings are not in this repository; the edits record how the current files differ from them.

| Drawing | Edit |
|---|---|
| Use Case Diagram | Add the line UC-01 to UC-08; relabel ACT-G1 to ACT-G2 (HPC) and ACT-G2 to ACT-O3 (LGSP); mark UC-12 as out of release |
| Context Diagram | Add Hanoi Portal and Flow-11; rename "Police (UC-P2)" to "Police" with code ACT-P2 |
| Sequence Diagram v3 | Initial status Submitted at SQ-07; drop the confirm/cancel choice at SQ-06; show SQ-17 to SQ-19 in parallel with SQ-08 to SQ-16 |
| Workbook | Add the answers of design-baseline to W5; "Handed to Police" is an event, not a fifth status (D-05) |
