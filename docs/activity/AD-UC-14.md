# Activity Diagram: AD-UC-14 SLA dashboard

> Generated from one flow model together with [SD-UC-14](../use-case/SD-UC-14.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-14` |
| Use case | `UC-14 SLA dashboard` |
| Feature | `F-04 Oversight & Analytics` (W0 Table 2) |
| Priority | Could (W4 R3; W1 initial Should; FR-04-02). Drawn early on purpose |
| Primary actor | HPC & Government Agencies (ACT-G2), authorised staff |
| Owner | Owner D (Phạm Khánh Linh) |
| Lanes | HPC and Government Agencies (ACT-G2) · iHanoi Alert Module |
| Inputs | Context Diagram v3 (HPC & Government Agencies, Flow-01 SLA dashboard data) · Use Case Diagram v3 (HPC & Government Agencies to UC-14) · Sequence: none exists for UC-14 · Architecture/ADR: none · W1 rows FR-04-02, FR-05-02 · W4 |
| Trigger | An authorised HPC user opens the SLA dashboard |
| Preconditions | The role is HPC_OPERATOR or HPC_AUDITOR. Thresholds are versioned configuration |
| Success end state | Routing and resolution durations are shown against 2 h and 24 h with breach labels |
| Failure end state(s) | Missing threshold shows threshold unavailable and never a breach; source failure shows Retry |
| FRs covered | `FR-04-02` · system requirement SYS-14 |
| Business rules applied | BR-05 role-based access (FR-05-02); times are compared with SLA thresholds, strictly greater is a breach (A-06) |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner D (Phạm Khánh Linh) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["HPC and Government Agencies (ACT-G2)"]
    start(( ))
    a1["Open the dashboard and choose the filters"]
  end
  subgraph L1["iHanoi Alert Module"]
    a2["GET /sla with bearer token and filters"]
    a3["Forward with active role and scope"]
    d4{"role is not HPC_OPERATOR or HPC_AUDITOR?"}
    a5["403 with no data"]
    e6(["Outcome: Denied, no data"])
    a7["Read creation, routing and resolution times"]
    d8{"Data result?"}
    a9["503 retryable"]
    e10(["Outcome: Retry offered"])
    a11["200 with an empty result"]
    e12(["Outcome: Empty state shown"])
    a13["200 with durations and threshold unavailable"]
    e14(["Outcome: Durations shown without breach"])
    a15["Compute elapsed times against 2 h and 24 h"]
    d16{"elapsed time is greater than the threshold?"}
    a17["Add the breach label to that row"]
    a18["200 with durations and breach labels"]
    e19(["Outcome: Dashboard shown"])
  end
  start --> a1
  a1 --> a2
  a2 --> a3
  a3 --> d4
  d4 -->|"role is not HPC_OPERATOR or HPC_AUDITOR"| a5
  a5 --> e6
  d4 -->|"otherwise"| a7
  a7 --> d8
  d8 -->|"source unavailable or no answer within 10 s"| a9
  a9 --> e10
  d8 -->|"no records match the filters"| a11
  a11 --> e12
  d8 -->|"SLA threshold configuration is missing"| a13
  a13 --> e14
  d8 -->|"records and thresholds present"| a15
  a15 --> d16
  d16 -->|"elapsed time is greater than the threshold"| a17
  a17 --> a18
  d16 -->|"otherwise"| a18
  a18 --> e19
  classDef final stroke-width:3px
  class e6,e10,e12,e14,e19 final
```

Main flow (all decisions take their main branch):

1. Open the dashboard and choose the filters
2. GET /sla with bearer token and filters
3. Forward with active role and scope
4. Read creation, routing and resolution times
5. Compute elapsed times against 2 h and 24 h
6. 200 with durations and breach labels
7. Outcome: Dashboard shown

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| a1 | action | HPC and Government Agencies (ACT-G2) | Open the dashboard and choose the filters | FR-04-02 |
| a2 | action | iHanoi Alert Module | GET /sla with bearer token and filters | FR-04-02 |
| a3 | action | iHanoi Alert Module | Forward with active role and scope | FR-04-02 |
| d4 | decision | iHanoi Alert Module | role is not HPC_OPERATOR or HPC_AUDITOR? | A-07 |
| a5 | action | iHanoi Alert Module | 403 with no data | FR-04-02 |
| e6 | end | iHanoi Alert Module | Outcome: Denied, no data | SYS-14 |
| a7 | action | iHanoi Alert Module | Read creation, routing and resolution times | FR-04-02 |
| d8 | decision | iHanoi Alert Module | Data result? | A-02, D-18, AT-14 |
| a9 | action | iHanoi Alert Module | 503 retryable | FR-04-02 |
| e10 | end | iHanoi Alert Module | Outcome: Retry offered | SYS-14 |
| a11 | action | iHanoi Alert Module | 200 with an empty result | FR-04-02 |
| e12 | end | iHanoi Alert Module | Outcome: Empty state shown | SYS-14 |
| a13 | action | iHanoi Alert Module | 200 with durations and threshold unavailable | FR-04-02 |
| e14 | end | iHanoi Alert Module | Outcome: Durations shown without breach | SYS-14 |
| a15 | action | iHanoi Alert Module | Compute elapsed times against 2 h and 24 h | FR-04-02 |
| d16 | decision | iHanoi Alert Module | elapsed time is greater than the threshold? | D-18, A-06 |
| a17 | action | iHanoi Alert Module | Add the breach label to that row | FR-04-02 |
| a18 | action | iHanoi Alert Module | 200 with durations and breach labels | FR-04-02 |
| e19 | end | iHanoi Alert Module | Outcome: Dashboard shown | SYS-14 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 1 main, 2 alternative and 3 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Exception | role is not HPC_OPERATOR or HPC_AUDITOR | Police role | Denied, no data | A-07 |
| Exception | source unavailable or no answer within 10 s | 503 or 10 s timeout | Retry offered | A-02 |
| Alternative | no records match the filters | Zero rows | Empty state shown | D-18 |
| Exception | SLA threshold configuration is missing | No threshold row | Durations shown without breach | D-18, AT-14 |
| Main | records and thresholds present | Routing 1.9 h, resolution 23.5 h | continues with the next step | D-18 |
| Alternative | elapsed time is greater than the threshold | Routing 2.1 h breaches, exactly 2.0 h does not | continues with the next step | D-18, A-06 |

## 4. Object states used

Report data: read only. The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

| Screen | What the user sees | Guard |
| :---- | :---- | :---- |
| [S-F04-01](../external-design/screens/screen-spec-S-F04-01.md) | Blocked message, no figures | role is not HPC_OPERATOR or HPC_AUDITOR |
| [S-F04-01](../external-design/screens/screen-spec-S-F04-01.md) | Error banner with Retry | source unavailable or no answer within 10 s |
| [S-F04-01](../external-design/screens/screen-spec-S-F04-01.md) | Empty state | no records match the filters |
| [S-F04-01](../external-design/screens/screen-spec-S-F04-01.md) | Label: threshold unavailable, no breach shown | SLA threshold configuration is missing |
| [S-F04-01](../external-design/screens/screen-spec-S-F04-01.md) | Breach label with text and icon | elapsed time is greater than the threshold |

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-18 | Routing SLA is 2 h from successful report creation to acknowledged route |
| D-19 | Every create, status change, handoff, reviewer decision and access-denial security event records event ID, case ID, actor/role, action, old/new state where relevant, timestamp with timezone, correlation ID, source and reason |
| A-06 (assumption) | An SLA breach means elapsed time strictly greater than the threshold. D-18 states the target as within 2 h and 24 h, so exactly 2.0 h is still on time. |
| A-07 (assumption) | HPC_OPERATOR and HPC_AUDITOR are the roles for UC-12, UC-14 and UC-15. D-19 already names these two for the audit screen. Reusing them adds no new role. |
| A-02 (assumption) | Client request timeout is 10 s for app-to-gateway calls. Longest single wait the baseline already accepts (AI timeout 10 s in D-09). Beyond it the app shows Retry instead of a spinner. |

Acceptance cases from the baseline: AT-14 (see [design-baseline](../architecture/design-baseline.md) section F).

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 11 actions, 3 decisions, 5 end states, 21 edges |
| Branch minimums | 1 main, 2 alternative, 3 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
