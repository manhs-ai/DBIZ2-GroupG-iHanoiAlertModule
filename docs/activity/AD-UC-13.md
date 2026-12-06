# Activity Diagram: AD-UC-13 LGSP cross-verification

> Generated from one flow model together with [SD-UC-13](../use-case/SD-UC-13.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-13` |
| Use case | `UC-13 LGSP cross-verification` |
| Feature | `F-02 AI Classification & Smart Routing` (W0 Table 2) |
| Priority | Could (W4 R3; W1 initial Should; FR-02-04). Drawn early on purpose |
| Primary actor | Government Data & Integration Systems (LGSP) (ACT-O3) |
| Owner | Owner B (Nguyễn Tương Như) |
| Lanes | iHanoi Alert Module · LGSP (ACT-O3) |
| Inputs | Context Diagram v3 (LGSP, Flow-07 integrated data and sync, Flow-08 cross-verification queries) · Use Case Diagram v3 (UC-08 to UC-13 [confidence ≤ 0.9], UC-13 to UC-17) · Sequence v3: SQ-13, SQ-14, SQ-15 · Architecture/ADR: ADR-004 · W1 row FR-02-04 (references FR-02-03, FR-02-05) · W4 |
| Trigger | UC-08 asks for a cross-check of a category with score 0.90 or lower |
| Preconditions | The report has a category. LGSP cross-check is a Could enhancement |
| Success end state | LGSP evidence confirms the category with provenance and snapshot age |
| Failure end state(s) | Not deployed, stale snapshot, timeout or contradicting evidence returns unconfirmed and UC-17 handles the report |
| FRs covered | `FR-02-04` · system requirement SYS-13 |
| Business rules applied | BR-02: scores of 0.9 or below take the manual path (FR-02-03, FR-02-05) |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner B (Nguyễn Tương Như) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["iHanoi Alert Module"]
    start(( ))
    d1{"cross-check is not deployed in this release?"}
    a2["Return unconfirmed reason not deployed and hand the report to UC-17"]
    e3(["Outcome: Unconfirmed, review queue"])
    a4["Query the local snapshot for evidence of the category, limit 5 s"]
    d5{"Snapshot result?"}
    a6["Return unconfirmed with snapshot age and hand the report to UC-17"]
    e7(["Outcome: Unconfirmed, review queue"])
    a8["Return unconfirmed reason timeout and hand the report to UC-17"]
    e9(["Outcome: Unconfirmed, review queue"])
    a11["Return unconfirmed with evidence and hand the report to UC-17"]
    e12(["Outcome: Unconfirmed, review queue"])
    e14(["Outcome: Confirmed, returned to UC-08"])
  end
  subgraph L1["LGSP (ACT-O3)"]
    a10["Evidence that does not support the category"]
    a13["Confirmed with source, version and snapshot age"]
  end
  start --> d1
  d1 -->|"cross-check is not deployed in this release"| a2
  a2 --> e3
  d1 -->|"otherwise"| a4
  a4 --> d5
  d5 -->|"snapshot is missing or older than 26 h"| a6
  a6 --> e7
  d5 -->|"no answer within 5 s or lookup error"| a8
  a8 --> e9
  d5 -->|"evidence contradicts or does not support the category"| a10
  a10 --> a11
  a11 --> e12
  d5 -->|"evidence supports the category"| a13
  a13 --> e14
  classDef final stroke-width:3px
  class e3,e7,e9,e12,e14 final
```

Main flow (all decisions take their main branch):

1. Query the local snapshot for evidence of the category, limit 5 s
2. Confirmed with source, version and snapshot age
3. Outcome: Confirmed, returned to UC-08

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| d1 | decision | iHanoi Alert Module | cross-check is not deployed in this release? | D-10, AT-03 |
| a2 | action | iHanoi Alert Module | Return unconfirmed reason not deployed and hand the report to UC-17 | FR-02-05 |
| e3 | end | iHanoi Alert Module | Outcome: Unconfirmed, review queue | SYS-13 |
| a4 | action | iHanoi Alert Module | Query the local snapshot for evidence of the category, limit 5 s | FR-02-04 |
| d5 | decision | iHanoi Alert Module | Snapshot result? | D-10, AT-17, D-29 |
| a6 | action | iHanoi Alert Module | Return unconfirmed with snapshot age and hand the report to UC-17 | FR-02-05 |
| e7 | end | iHanoi Alert Module | Outcome: Unconfirmed, review queue | SYS-13 |
| a8 | action | iHanoi Alert Module | Return unconfirmed reason timeout and hand the report to UC-17 | FR-02-05 |
| e9 | end | iHanoi Alert Module | Outcome: Unconfirmed, review queue | SYS-13 |
| a10 | action | LGSP (ACT-O3) | Evidence that does not support the category | FR-02-04 |
| a11 | action | iHanoi Alert Module | Return unconfirmed with evidence and hand the report to UC-17 | FR-02-05 |
| e12 | end | iHanoi Alert Module | Outcome: Unconfirmed, review queue | SYS-13 |
| a13 | action | LGSP (ACT-O3) | Confirmed with source, version and snapshot age | FR-02-04 |
| e14 | end | iHanoi Alert Module | Outcome: Confirmed, returned to UC-08 | SYS-13 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 1 main, 1 alternative and 3 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Exception | cross-check is not deployed in this release | Could scope not shipped | Unconfirmed, review queue | D-10, AT-03 |
| Exception | snapshot is missing or older than 26 h | Snapshot age 26 h passes, 26 h 1 min fails | Unconfirmed, review queue | D-10, AT-17 |
| Exception | no answer within 5 s or lookup error | Timeout at 5.1 s | Unconfirmed, review queue | D-29 |
| Alternative | evidence contradicts or does not support the category | Snapshot has another category | Unconfirmed, review queue | D-10 |
| Main | evidence supports the category | Snapshot of 25 h with matching category | Confirmed, returned to UC-08 | D-10 |

## 4. Object states used

Report: Submitted (unchanged). The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

None. This use case is a system step or an API (see [screen-list](../external-design/screen-list.md), use cases without a screen).

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-10 | LGSP cross-check is a Could enhancement |
| D-29 | LGSP daily sync is asynchronous |

Acceptance cases from the baseline: AT-03, AT-17 (see [design-baseline](../architecture/design-baseline.md) section F).

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 7 actions, 2 decisions, 5 end states, 15 edges |
| Branch minimums | 1 main, 1 alternative, 3 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
