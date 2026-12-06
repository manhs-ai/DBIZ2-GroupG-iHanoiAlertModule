# Activity Diagram: AD-UC-09 Auto-route report to the agency

> Generated from one flow model together with [SD-UC-09](../use-case/SD-UC-09.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-09` |
| Use case | `UC-09 Auto-route report to the agency` |
| Feature | `F-02 AI Classification & Smart Routing` (W0 Table 2) |
| Priority | Must (W4 R1; W1 initial Must; FR-02-03) |
| Primary actor | System (routing engine); no human actor |
| Owner | Owner B (Nguyễn Tương Như) |
| Lanes | iHanoi Alert Module · Responsible agency (external system) |
| Inputs | Context Diagram v3 (entity HPC & Government Agencies) · Use Case Diagram v3 (UC-08 to UC-09 [confidence > 0.9], UC-09 to UC-04) · Sequence v3: SQ-11, SQ-12 · Architecture/ADR: ADR-001 · W0 Table 1 (UC-09), Table 4 (Government Agency & Routing Directory, EIF) · W1 row FR-02-03 (FR-02-03-BE, FR-02-03-INT), calls FR-03-01 · W4 |
| Trigger | UC-08 found a score above 0.90 and calls UC-09 |
| Preconditions | The report is Submitted and carries a valid category |
| Success end state | The agency acknowledges the delivery ID once, the report becomes Routed with an audit event and UC-04 runs when the alert is approved |
| Failure end state(s) | No agency, rejection or four failed attempts leave the report Submitted in a queue and never claim Routed |
| FRs covered | `FR-02-03`, `FR-04-03` · system requirement SYS-09 |
| Business rules applied | BR-01: the threshold 0.9 is decided in UC-08 (AD-UC-08, decision d1); this diagram starts after that decision |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner B (Nguyễn Tương Như) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["iHanoi Alert Module"]
    start(( ))
    a1["Look up the agency by category and geographic service area"]
    d2{"no active agency for the category and area?"}
    a3["Queue UC-17 review with reason no agency match"]
    e4(["Outcome: In review queue, Submitted"])
    a5["Deliver the report with a delivery ID"]
    d6{"no acknowledgement and fewer than 4 attempts were made?"}
    a7["Resend with the same delivery ID after 1, 5 or 15 min"]
    d8{"Agency answer?"}
    a10["Queue UC-17 review with the rejection reason"]
    e11(["Outcome: In review queue, Submitted"])
    a12["Move the item to the HPC operator queue"]
    d13{"late acknowledgement with the same delivery ID arrives?"}
    a15["Apply Routed once with its audit event"]
    e16(["Outcome: Operator queue, Routed only if acknowledged"])
    a18["Set Routed and write the audit event in one transaction"]
    d19{"public_alert_approved is true?"}
    a20["Call UC-04 geofenced alert"]
    e21(["Outcome: Report Routed and audited"])
  end
  subgraph L1["Responsible agency (external system)"]
    a9["Rejection with reason"]
    a14["Late acknowledgement"]
    a17["Acknowledgement"]
  end
  start --> a1
  a1 --> d2
  d2 -->|"no active agency for the category and area"| a3
  a3 --> e4
  d2 -->|"otherwise"| a5
  a5 --> d6
  d6 -->|"no acknowledgement and fewer than 4 attempts were made"| a7
  a7 -->|"next attempt"| d6
  d6 -->|"acknowledged or attempts used"| d8
  d8 -->|"agency explicitly rejects the delivery"| a9
  a9 --> a10
  a10 --> e11
  d8 -->|"no acknowledgement after 4 attempts"| a12
  a12 --> d13
  d13 -->|"late acknowledgement with the same delivery ID arrives"| a14
  a14 --> a15
  a15 --> e16
  d13 -->|"otherwise"| e16
  d8 -->|"agency acknowledges with delivery ID, receiver ID and time"| a17
  a17 --> a18
  a18 --> d19
  d19 -->|"public_alert_approved is true"| a20
  a20 --> e21
  d19 -->|"otherwise"| e21
  classDef final stroke-width:3px
  class e4,e11,e16,e21 final
```

Main flow (all decisions take their main branch):

1. Look up the agency by category and geographic service area
2. Deliver the report with a delivery ID
3. Acknowledgement
4. Set Routed and write the audit event in one transaction
5. Outcome: Report Routed and audited

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| a1 | action | iHanoi Alert Module | Look up the agency by category and geographic service area | FR-02-03, FR-04-03 |
| d2 | decision | iHanoi Alert Module | no active agency for the category and area? | D-13, AT-04 |
| a3 | action | iHanoi Alert Module | Queue UC-17 review with reason no agency match | FR-02-05 |
| e4 | end | iHanoi Alert Module | Outcome: In review queue, Submitted | SYS-09 |
| a5 | action | iHanoi Alert Module | Deliver the report with a delivery ID | FR-02-03, FR-04-03 |
| d6 | decision | iHanoi Alert Module | no acknowledgement and fewer than 4 attempts were made? | D-12 |
| a7 | action | iHanoi Alert Module | Resend with the same delivery ID after 1, 5 or 15 min | FR-02-03, FR-04-03 |
| d8 | decision | iHanoi Alert Module | Agency answer? | A-09, D-12, AT-06 |
| a9 | action | Responsible agency (external system) | Rejection with reason | FR-02-03, FR-04-03 |
| a10 | action | iHanoi Alert Module | Queue UC-17 review with the rejection reason | FR-02-05 |
| e11 | end | iHanoi Alert Module | Outcome: In review queue, Submitted | SYS-09 |
| a12 | action | iHanoi Alert Module | Move the item to the HPC operator queue | FR-02-03, FR-04-03 |
| d13 | decision | iHanoi Alert Module | late acknowledgement with the same delivery ID arrives? | D-12, AT-07 |
| a14 | action | Responsible agency (external system) | Late acknowledgement | FR-02-03, FR-04-03 |
| a15 | action | iHanoi Alert Module | Apply Routed once with its audit event | FR-04-03 |
| e16 | end | iHanoi Alert Module | Outcome: Operator queue, Routed only if acknowledged | SYS-09 |
| a17 | action | Responsible agency (external system) | Acknowledgement | FR-02-03, FR-04-03 |
| a18 | action | iHanoi Alert Module | Set Routed and write the audit event in one transaction | FR-04-03 |
| d19 | decision | iHanoi Alert Module | public_alert_approved is true? | D-14 |
| a20 | action | iHanoi Alert Module | Call UC-04 geofenced alert | FR-03-01 |
| e21 | end | iHanoi Alert Module | Outcome: Report Routed and audited | SYS-09 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 1 main, 2 alternative and 4 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Exception | no active agency for the category and area | Directory returns no row | In review queue, Submitted | D-13, AT-04 |
| Exception | no acknowledgement and fewer than 4 attempts were made | Retries at 1, 5 and 15 min | continues with the next step | D-12 |
| Exception | agency explicitly rejects the delivery | Reject code received | In review queue, Submitted | A-09 |
| Exception | no acknowledgement after 4 attempts | Four attempts, no answer | Operator queue, Routed only if acknowledged | D-12, AT-06 |
| Main | agency acknowledges with delivery ID, receiver ID and time | Acknowledgement on the first attempt | continues with the next step | D-12 |
| Alternative | late acknowledgement with the same delivery ID arrives | Acknowledgement after escalation | continues with the next step | D-12, AT-07 |
| Alternative | public_alert_approved is true | Approved by HPC before routing | continues with the next step | D-14 |

## 4. Object states used

Report: Submitted to Routed (only after acknowledgement). The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

None. This use case is a system step or an API (see [screen-list](../external-design/screen-list.md), use cases without a screen).

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-12 | Auto route or Hanoi Portal handoff uses an idempotent delivery ID |
| D-13 | Agency and police lookup uses the versioned agency/station directory, category + geographic service area, then the nearest eligible station by distance |
| D-14 | Police receives all missing cases and only ordinary incidents explicitly marked `police_required` by routing policy |
| D-31 | Hanoi Portal acknowledgement means the report entered its manual-classification queue, so it may become Routed |
| A-09 (assumption) | An explicit agency rejection is not retried and goes to the reviewer. D-12 retries only silence. Retrying a rejection would repeat the same answer. |

Acceptance cases from the baseline: AT-04, AT-06, AT-07 (see [design-baseline](../architecture/design-baseline.md) section F).

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 12 actions, 5 decisions, 4 end states, 25 edges |
| Branch minimums | 1 main, 2 alternative, 4 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
