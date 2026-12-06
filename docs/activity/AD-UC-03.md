# Activity Diagram: AD-UC-03 Track report status

> Generated from one flow model together with [SD-UC-03](../use-case/SD-UC-03.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-03` |
| Use case | `UC-03 Track report status` |
| Feature | `F-01 Incident & Case Reporting` (W0 Table 2) |
| Priority | Should (W4 R2; W1 initial Must; FR-01-02) |
| Primary actor | Citizens & Community Users (ACT-E1) |
| Owner | Owner A (Lê Minh Anh) |
| Lanes | Citizens (ACT-E1) · iHanoi Alert Module |
| Inputs | Context Diagram v3 (ENT-CIT, Flow-04 "case status") · Use Case Diagram v3 (Citizens to UC-03) · Sequence: none exists for UC-03 · Architecture/ADR: none · W1 rows FR-01-02, FR-05-02 |
| Trigger | A citizen opens My reports or one report |
| Preconditions | The citizen holds a valid iHanoi session |
| Success end state | The citizen sees only their own reports and the current status among Submitted, Routed, In Progress, Resolved |
| Failure end state(s) | A missing or foreign ID returns the same not-available message ; A service failure shows Retry and no stale data |
| FRs covered | `FR-01-02` · system requirement SYS-03 |
| Business rules applied | none with a BR ID in W1. Owner-only access (D-04, D-22) |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Minh Anh |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["Citizens (ACT-E1)"]
    start(( ))
    a1["Open My reports or one report ID"]
    a10["Show the retry banner and no stale status"]
    a15["Show the empty state and the next action"]
    a20["Show the case-kind badge next to the status"]
    a21["Show the status steps of the chosen report"]
  end
  subgraph L1["iHanoi Alert Module"]
    a2["GET /alerts or GET /alerts/{id} with bearer token"]
    d3{"bearer token missing, invalid or expired?"}
    a4["401 with no case data"]
    e5(["Outcome: Rejected, no data"])
    a6["Forward with citizen identity and correlation ID"]
    a7["Read the reports owned by this citizen"]
    d8{"Read result?"}
    a9["503 retryable"]
    e11(["Outcome: Retry offered, nothing shown as current"])
    a12["Same not-available response for both cases"]
    e13(["Outcome: Not available, no private data"])
    a14["200 with an empty list"]
    e16(["Outcome: Empty list shown"])
    a17["Status and timeline of each report"]
    a18["200 with status and timeline"]
    d19{"a listed item is a missing case?"}
    e22(["Outcome: Own reports shown with current status"])
  end
  start --> a1
  a1 --> a2
  a2 --> d3
  d3 -->|"bearer token missing, invalid or expired"| a4
  a4 --> e5
  d3 -->|"otherwise"| a6
  a6 --> a7
  a7 --> d8
  d8 -->|"backend or database unavailable or no answer within 10 s"| a9
  a9 --> a10
  a10 --> e11
  d8 -->|"ID unknown or owned by another citizen"| a12
  a12 --> e13
  d8 -->|"citizen owns no report"| a14
  a14 --> a15
  a15 --> e16
  d8 -->|"citizen owns one or more reports"| a17
  a17 --> a18
  a18 --> d19
  d19 -->|"a listed item is a missing case"| a20
  a20 --> a21
  d19 -->|"otherwise"| a21
  a21 --> e22
  classDef final stroke-width:3px
  class e5,e11,e13,e16,e22 final
```

Main flow (all decisions take their main branch):

1. Open My reports or one report ID
2. GET /alerts or GET /alerts/{id} with bearer token
3. Forward with citizen identity and correlation ID
4. Read the reports owned by this citizen
5. Status and timeline of each report
6. 200 with status and timeline
7. Show the status steps of the chosen report
8. Outcome: Own reports shown with current status

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| a1 | action | Citizens (ACT-E1) | Open My reports or one report ID | FR-01-02 |
| a2 | action | iHanoi Alert Module | GET /alerts or GET /alerts/{id} with bearer token | FR-01-02 |
| d3 | decision | iHanoi Alert Module | bearer token missing, invalid or expired? | D-22 |
| a4 | action | iHanoi Alert Module | 401 with no case data | FR-01-02 |
| e5 | end | iHanoi Alert Module | Outcome: Rejected, no data | SYS-03 |
| a6 | action | iHanoi Alert Module | Forward with citizen identity and correlation ID | FR-01-02 |
| a7 | action | iHanoi Alert Module | Read the reports owned by this citizen | FR-01-02 |
| d8 | decision | iHanoi Alert Module | Read result? | A-02, D-17, D-24 |
| a9 | action | iHanoi Alert Module | 503 retryable | FR-01-02 |
| a10 | action | Citizens (ACT-E1) | Show the retry banner and no stale status | FR-01-02 |
| e11 | end | iHanoi Alert Module | Outcome: Retry offered, nothing shown as current | SYS-03 |
| a12 | action | iHanoi Alert Module | Same not-available response for both cases | FR-01-02 |
| e13 | end | iHanoi Alert Module | Outcome: Not available, no private data | SYS-03 |
| a14 | action | iHanoi Alert Module | 200 with an empty list | FR-01-02 |
| a15 | action | Citizens (ACT-E1) | Show the empty state and the next action | FR-01-02 |
| e16 | end | iHanoi Alert Module | Outcome: Empty list shown | SYS-03 |
| a17 | action | iHanoi Alert Module | Status and timeline of each report | FR-01-02 |
| a18 | action | iHanoi Alert Module | 200 with status and timeline | FR-01-02 |
| d19 | decision | iHanoi Alert Module | a listed item is a missing case? | D-24 |
| a20 | action | Citizens (ACT-E1) | Show the case-kind badge next to the status | FR-01-02 |
| a21 | action | Citizens (ACT-E1) | Show the status steps of the chosen report | FR-01-02 |
| e22 | end | iHanoi Alert Module | Outcome: Own reports shown with current status | SYS-03 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 1 main, 2 alternative and 3 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Exception | bearer token missing, invalid or expired | Token expired | Rejected, no data | D-22 |
| Exception | backend or database unavailable or no answer within 10 s | 503 or 10 s timeout | Retry offered, nothing shown as current | A-02 |
| Exception | ID unknown or owned by another citizen | A-9999 or another citizen's A-1001 | Not available, no private data | D-17 |
| Alternative | citizen owns no report | Zero rows | Empty list shown | D-24 |
| Main | citizen owns one or more reports | Reports in all four statuses | continues with the next step | D-24 |
| Alternative | a listed item is a missing case | M-101 in the list | continues with the next step | D-24 |

## 4. Object states used

Report: read only. The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

| Screen | What the user sees | Guard |
| :---- | :---- | :---- |
| [S-F01-02](../external-design/screens/screen-spec-S-F01-02.md) | Blocked message, sign in again | bearer token missing, invalid or expired |
| [S-F01-02](../external-design/screens/screen-spec-S-F01-02.md) | Error banner with Retry, skeleton replaced | backend or database unavailable or no answer within 10 s |
| [S-F01-03](../external-design/screens/screen-spec-S-F01-03.md) | Blocked message: This report is not available | ID unknown or owned by another citizen |
| [S-F01-02](../external-design/screens/screen-spec-S-F01-02.md) | Empty state with the Report an incident button | citizen owns no report |
| [S-F01-02](../external-design/screens/screen-spec-S-F01-02.md) | List with status chips, missing cases carry a case-kind badge | citizen owns one or more reports |

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-17 | Status transitions follow ST-01 in system-logic |
| D-24 | The citizen's “My reports” list also contains their own missing cases with a visible case-kind badge |
| D-22 | Authentication failure returns 401, insufficient scope 403, stale version 409, invalid input 422, rate limit 429 and transient upstream failure 503 |
| A-02 (assumption) | Client request timeout is 10 s for app-to-gateway calls. Longest single wait the baseline already accepts (AI timeout 10 s in D-09). Beyond it the app shows Retry instead of a spinner. |

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 14 actions, 3 decisions, 5 end states, 24 edges |
| Branch minimums | 1 main, 2 alternative, 3 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
