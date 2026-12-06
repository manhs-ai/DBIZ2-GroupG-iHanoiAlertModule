# Project brief — iHanoi Alert Module

> Lessons 1–2. Reconstructed from the uploaded diagrams and the cost workbook; no original brief document was provided. Where the sources are silent the team's choice is stated plainly and listed in [assumptions](assumptions.md).

## Client
- **Hanoi People's Committee (HPC)** and the specialised departments and agencies under it, including Police, operating the **iHanoi** citizen application. The team reads HPC as Hanoi People's Committee; the sources only write "HPC" (A-11).
- Related parties: Hanoi People's Council (authorises HPC), Hanoi Portal, LGSP (government data and integration platform), technology partners (e.g. Viettel), Hanoi citizens. See [cvca.md](../context/cvca.md).

## Problem
Today a citizen's complaint goes through iHanoi and is **classified manually**. The CVCA "before" state records the symptoms: *unclear route*, *slow response*, *passive response*. Citizens get little feedback, and missing-person, pet and asset cases have no dedicated flow.

## Goal
Build the **iHanoi Alert Module**, a crowdsourcing alert module integrated into iHanoi (not a rebuild of iHanoi or Hanoi Portal) that:
1. lets citizens submit incident reports (description, photo/video, GPS) and missing person/pet/asset cases, and track their status;
2. detects duplicates, classifies each report with AI and a confidence score, and routes it to the responsible agency: automatically above 0.9, otherwise via LGSP cross-check and human verification;
3. sends geofenced alerts to nearby citizens and notifies the nearest police station;
4. gives HPC an audit trail and SLA dashboard, and gives technology partners authenticated API access.

Scope boundaries and deferrals are in [w0-scope.md](../function-list/w0-scope.md).

## CVCA — value chain (before and after)

Both states of the Customer Value Chain Analysis are embedded here so the brief reads on its own. The flow register (F01 to F17) and the stakeholder requirements are in [CVCA](../context/cvca.md); the two diagrams below are the same source text as in that file.

### Before: manual classification

```mermaid
flowchart LR
  subgraph GOV["Governance zone"]
    G1["G1 Hanoi People's Council"]
    G2["G2 HPC"]
  end
  subgraph OPS["Operation zone"]
    O1["O1 Specialised departments under HPC, incl. Police"]
    O2["O2 Hanoi Portal"]
    O3["O3 LGSP"]
    O4["O4 iHanoi, ALERT SYSTEM module"]
  end
  subgraph PAR["Partner zone"]
    P1["P1 Technological corporations"]
  end
  subgraph USR["End users"]
    E1["E1 Hanoi citizens"]
  end
  E1 -->|"F12 submit complaint"| O4
  O4 -->|"B1 manual classification"| O1
  O1 -->|"F15 response"| O4
  O4 -->|"B2 passive feedback"| E1
  G2 -->|"F03 direct"| O1
  O1 -->|"F04 report"| G2
  G1 -->|"F01 authorise"| G2
  G2 -->|"F02 report"| G1
  G2 -.->|"F05 MONEY budget allocation"| O1
  G2 -.->|"F06 MONEY partner expense"| P1
  E1 -.->|"F17 MONEY tax, outside the module"| G2
  linkStyle 0,1,2,3,4,5,6,7 stroke:#1769AA,stroke-width:2px
  linkStyle 8,9,10 stroke:#B42318,stroke-width:3px,color:#B42318
```

### After: Alert Module in iHanoi

```mermaid
flowchart LR
  subgraph GOV["Governance zone"]
    G1["G1 Hanoi People's Council"]
    G2["G2 HPC"]
  end
  subgraph OPS["Operation zone"]
    O1["O1 Specialised departments under HPC, incl. Police"]
    O2["O2 Hanoi Portal"]
    O3["O3 LGSP"]
    O4["O4 iHanoi, ALERT SYSTEM module"]
  end
  subgraph PAR["Partner zone"]
    P1["P1 Technological corporations"]
  end
  subgraph USR["End users"]
    E1["E1 Hanoi citizens"]
  end
  G1 -->|"F01 authorise"| G2
  G2 -->|"F02 report"| G1
  G2 -->|"F03 direct"| O1
  O1 -->|"F04 report"| G2
  G2 -.->|"F05 MONEY budget allocation"| O1
  G2 -.->|"F06 MONEY partner expense"| P1
  P1 -->|"F07 build"| O4
  P1 -->|"F08 build"| O1
  O3 <-->|"F09 integrated data"| O4
  O3 <-->|"F10 integrated data"| O1
  O2 <-->|"F11 map and route"| O1
  E1 -->|"F12 submit complaint"| O4
  O4 -->|"F13 classify and auto route when score above 0.9"| O1
  O4 -->|"F14 manual route when score 0.9 or below"| O2
  O1 -->|"F15 case response"| O4
  O4 -->|"F16 response and alert"| E1
  E1 -.->|"F17 MONEY tax, outside the module"| G2
  linkStyle 0,1,2,3,6,7,8,9,10,11,12,13,14,15 stroke:#1769AA,stroke-width:2px
  linkStyle 4,5,16 stroke:#B42318,stroke-width:3px,color:#B42318
```

Legend: solid blue arrows are **information** flows; dashed red arrows with the word MONEY are **money** flows, so the two kinds stay distinguishable without colour. Flow IDs F01 to F17 match the register in [cvca.md](../context/cvca.md) section 2 (the before diagram adds B1 and B2). The register writes "Operation" where the drawing has several operation parties; those flows are drawn to O1 (specialised departments and Police), the operation party the same register names in its routing rows.

**Routing note (confidence).** A score above 0.9 is classified and auto-routed to the specialised departments and agencies under HPC, including Police (F13). A score of 0.9 or below is cross-checked with LGSP (F09), flagged for human verification when LGSP does not confirm, and then routed through Hanoi Portal (F14). The team policy value 0.90 and the exact boundary rule (exactly 0.90 is manual) are fixed in [D-09](../architecture/design-baseline.md).

The money flows describe the wider value chain and are outside module functionality (W0 Table 3). Duplicate handling and human review are system rules in [architecture](../architecture/architecture.md) and the [use case index](../use-case/use-case-diagram.md).

## Constraints and targets (from the workbook)
| Item | Value |
|---|---|
| Build team capacity (DBIZ3) | 4 people × 12 weeks × 5 productive h = **240 person-hours** |
| Committed scope (Must) | 137.4 p-h · 40,220,000 VND |
| Expected scope (Must + Should) | 196.8 p-h · 57,640,000 VND |
| Ceiling (+ Could) | 237.4 p-h · 69,020,000 VND |
| Base business case | NPV 39.2 M VND, IRR 24.9%, payback 2.7 years (see [w6-cash-flow.md](../function-list/w6-cash-flow.md)); Must-only has a higher NPV (46.7 M) and shorter payback (2.1 years) |

## Team and roles
| Member | Role |
|---|---|
| Lê Minh Anh | Owner A: F-01 Incident & Case Reporting |
| Nguyễn Tương Như | Owner B: F-02 AI Classification & Smart Routing |
| Trần Khánh Ngọc | Owner C: F-03 Alerts & Notifications |
| Phạm Khánh Linh | Owner D: F-04 Oversight & Analytics |
| Vân Thuỷ | Owner E: F-05 Platform Integration & Access |
| Vũ Thu Phương | Cost estimation, cash flow, NPV, IRR, payback, break-even, financial cross-check, contribution consolidation |

Owners are responsible for their feature's functions, costs and priorities. (The workbook lists six members. Capacity planning uses four builders, 4 × 12 × 5 = 240 h, as W4 does; the other members own estimation and consolidation.)

## Milestones
No calendar dates are given for the project; the sequence below follows the course lessons and the workbook.

| Step | Lesson | Output |
|---|---|---|
| 1 | L1–L2 | This brief |
| 2 | L3 | CVCA, context diagram |
| 3 | L4 | Use case diagram, sequence diagrams, architecture and ADRs |
| 4 | L5 (Session 7) | W0 scope → W1 function list → W2 cost → W3 cross-review → W4 priorities → W5 handover (tag `fl-v1.0`) |
| 5 | L6 (Session 8) | Cash flow, NPV, IRR, payback for three scenarios |
| 6 | DBIZ3 | 12-week build, Must items first, integrations first |

External sources in the workbook were accessed on 2026-10-10 and 2026-10-11.

## Decisions on the historical questions
The seven historical workbook questions are resolved for this submission in [W5 §4](../function-list/w5-handover.md#4-decision-register-for-the-former-workbook-questions) and the [team design baseline](../architecture/design-baseline.md). The submission chooses a versioned 0.90 routing policy, daily LGSP snapshot only when that Could enhancement ships, and an HPC reviewer role with two screens in Release 1. Financial volume and hosting prices remain explicit business-case scenarios.

## Key risks
- **Capacity headroom:** the Release 1 plan is 206.8 person-hours (Must and Should plus five screens), leaving 33.2 of 240 ([design-baseline §E](../architecture/design-baseline.md)). The workbook ceiling of 237.4 person-hours (plus 10.0 for the screens) is not the release commitment. The OC-01/02 adapters add 42.8 person-hours (20.4 if HPC supplies the two clients), so headroom is 12.8 hours or -9.6 hours ([W7](../function-list/w7-deferred-scope-and-adapter-estimate.md)).
- **Estimate variance:** bottom-up and function-point estimates differ by −39.5% (tolerance ±30%).
- **Cash-flow inputs are unverified** (volume, time saved, running cost); base NPV drops to about 16.0M VND with the bottom-up running cost, and break-even volume is about 1,483 reports a year.
- **Historical design gaps:** the workbook and the first activity diagrams recorded gaps in F-02 and F-05. The [design baseline](../architecture/design-baseline.md) and [assumptions](assumptions.md) give one decision for each.
