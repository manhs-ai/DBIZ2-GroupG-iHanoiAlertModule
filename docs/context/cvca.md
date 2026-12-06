# CVCA — Customer Value Chain Analysis

> Lesson 3 · Historical source name: `iHanoi_Alert_CVCA_v3.drawio` (pages "CVCA BEFORE" and "CVCA AFTER"). The original file was unavailable. [Editable reconstructed diagram](iHanoi_Alert_CVCA_reconstructed.drawio) is generated from the current Mermaid and W1 traces by `tools/generate_drawio.py`; both flows are also embedded in the [project brief](../project/project-brief.md).
> In the diagram, **blue arrows = information flows** and **red arrows = money flows**.

## 1. Stakeholders

| ID | Stakeholder | Zone | Role for the Alert Module |
|---|---|---|---|
| G1 | Hanoi People's Council | Governance | Authorises HPC |
| G2 | HPC | Governance | Directs operations, allocates budget, pays partners |
| O1 | Specialised departments under HPC (incl. Police) | Operation | Receive routed reports, act on them, report back |
| O2 | Hanoi Portal | Operation | Receives manually routed reports |
| O3 | LGSP | Operation | Source of integrated government data |
| O4 | iHanoi | Operation | Host platform; the Alert Module is its "ALERT SYSTEM" |
| P1 | Technological corporations | Partner | Build the platform |
| E1 | Hanoi citizens | End users | Submit complaints, receive responses and alerts |

## 2. Flows (after state)

### After state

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

### Before state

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

Legend: solid blue arrows are **information** flows; dashed red arrows with the word MONEY are **money** flows, so the two kinds stay distinguishable without colour. Flow IDs F01 to F17 match the register in the table below (the before diagram adds B1 and B2). The register writes "Operation" where the drawing has several operation parties; those flows are drawn to O1 (specialised departments and Police), the operation party the same register names in its routing rows.

**Routing note (confidence).** A score above 0.9 is classified and auto-routed to the specialised departments and agencies under HPC, including Police (F13). A score of 0.9 or below is cross-checked with LGSP (F09), flagged for human verification when LGSP does not confirm, and then routed through Hanoi Portal (F14). The team policy value 0.90 and the exact boundary rule (exactly 0.90 is manual) are fixed in [D-09](../architecture/design-baseline.md).

| Flow | Type | From → To | Label in the source register | Drawn as |
|---|---|---|---|---|
| F01 | Info | G1 → G2 | authorize | G1 → G2 |
| F02 | Info | G2 → G1 | report | G2 → G1 |
| F03 | Info | G2 → Operation (O1…) | direct | G2 → O1 |
| F04 | Info | Operation → G2 | report | O1 → G2 |
| F05 | **Money** | G2 → Operation | Budget allocation | G2 ⇢ O1 |
| F06 | **Money** | G2 → P1 | Expense | G2 ⇢ P1 |
| F07, F08 | Info | P1 → O4 and Operation | Build | P1 → O4 and P1 → O1 |
| F09, F10 | Info | O3 ↔ operation / O4 | sync data; integrated data | O3 ↔ O4 and O3 ↔ O1 |
| F11 | Info | O1 ↔ O2 | map & route | O1 ↔ O2 (both directions) |
| F12 | Info | E1 → O4 | Submit complaint | E1 → O4 |
| F13, F14 | Info | O4 → O1 | * submit; * classify & auto route | O4 → O1 above 0.9 (F13) and O4 → O2 at 0.9 or below (F14, see the note) |
| F15 | Info | Operation → O4 | response | O1 → O4 |
| F16 | Info | O4 → E1 | Response & alert | O4 → E1 |
| F17 | **Money** | E1 → HPC | Tax (outside module scope) | E1 ⇢ G2 |

\* Note on the diagram: confidence > 0.9 → auto-routed to specialised departments and agencies under HPC (incl. Police). Confidence 0.9 or below → cross-checked with LGSP, flagged for human verification, then routed via Hanoi Portal.

## 3. Before vs after

| Aspect | Before | After |
|---|---|---|
| Citizen input | "Submit complaint & manual classify" | "Submit complaint" |
| Routing | "unclear route", "slow response" | "classify & auto route", "map & route" |
| Citizen feedback | "Passive response" | "Response & alert" |
| Platform | iHanoi only | iHanoi + **ALERT SYSTEM** (AI classification, confidence-based routing, LGSP cross-check) |
| Money | Budget, expense, tax | Unchanged: the module adds no new money flow |

## 4. Problems

| ID | Problem (before state) | Who feels it |
|---|---|---|
| P-1 | Complaints are classified by hand | O4/O1 staff |
| P-2 | Unclear route to the responsible agency | E1, O1 |
| P-3 | Slow response | E1 |
| P-4 | Passive response: citizens receive little feedback or alert | E1 |
| P-5 | Missing-person/pet/asset cases have no dedicated flow (inferred from UC-05 and UC-10) | E1, Police |

## 5. Stakeholder requirements

Derived from the problems and flows; each is realised by the functions in [w1-function-list.md](../function-list/w1-function-list.md).

| ID | Stakeholder | Requirement | Addresses | Functions |
|---|---|---|---|---|
| SR-01 | E1 | Report an incident with description, media and GPS | P-2, P-3 | FR-01-01 |
| SR-02 | E1 | See the status of my report | P-4 | FR-01-02 |
| SR-03 | E1 | Report a missing person, pet or asset; help find them | P-5 | FR-01-03, FR-01-05 |
| SR-04 | E1 | Be alerted to relevant incidents near me | P-4 | FR-03-01 |
| SR-05 | O1 | Receive each report at the right agency without manual triage | P-1, P-2 | FR-02-02, FR-02-03 |
| SR-06 | O1 / HPC | Avoid duplicate reports | P-1 | FR-02-01 |
| SR-07 | O1 | Uncertain cases get verified before routing | P-2 | FR-02-04, FR-02-05 |
| SR-08 | Police | Be notified automatically about cases needing them; update case status | P-5 | FR-03-02, FR-01-04 |
| SR-09 | G2 / HPC | Oversee SLA performance and audit every state change | P-3 | FR-04-02, FR-04-03; FR-04-01 deferred |
| SR-10 | P1 / O3 | Connect through authenticated APIs and synced data | – | FR-05-01, FR-05-02, FR-05-03 |

## 6. Out of scope (see W0 Table 3)
Tax and other financial flows; the rest of the iHanoi platform; manual classification (replaced).

## 7. Open points
- Actor codes: the CVCA codes are the master (G2 = HPC, O3 = LGSP). Every current file, including the reconstructed `.drawio`, uses the register in [w0-scope.md](../function-list/w0-scope.md) §6. The unavailable historical drawing used ACT-G1 for HPC and ACT-G2 for LGSP; that clash is recorded in the [revision log](../project/revision-log.md).
- The CVCA has no separate stakeholder for the human reviewers who handle low-confidence reports. They are HPC staff (G2) holding the HPC_REVIEWER role ([D-03](../architecture/design-baseline.md)).
