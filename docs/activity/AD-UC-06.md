# Activity Diagram: AD-UC-06 Update case status

> Generated from one flow model together with [SD-UC-06](../use-case/SD-UC-06.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-06` |
| Use case | `UC-06 Update case status` |
| Feature | `F-01 Incident & Case Reporting` (W0 Table 2) |
| Priority | Should (W4 R2; W1 initial Must; FR-01-04) |
| Primary actor | Police (ACT-P2); HPC & Government Agencies (ACT-G2), authorised staff |
| Owner | Owner A (Lê Minh Anh) |
| Lanes | Police (ACT-P2) and HPC staff (ACT-G2) · iHanoi Alert Module |
| Inputs | Context Diagram v3 (Flow-10 case status updates) · Use Case Diagram v3 (Police and HPC & Government Agencies to UC-06) · Sequence: none traced to UC-06 · Architecture/ADR: none · W1 row FR-01-04 (cross-cutting: FR-05-02, FR-04-03) · W4 |
| Trigger | An authorised officer chooses In Progress or Resolved on S-F01-06 and confirms |
| Preconditions | The officer has an active role. The case is assigned to the officer's station or agency |
| Success end state | The status changes along ST-01 and the audit entry commits in the same transaction |
| Failure end state(s) | Forbidden role, invalid transition, stale version or audit failure leave the status unchanged |
| FRs covered | `FR-01-04`, `FR-04-03` · system requirement SYS-06 |
| Business rules applied | BR-05 role-based access (FR-05-02); BR-04 every status change is audited (FR-04-03); BR-07 only authorised users may mark a case resolved or handed to police |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner A (Lê Minh Anh) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["Police (ACT-P2) and HPC staff (ACT-G2)"]
    start(( ))
    a1["Choose In Progress or Resolved and confirm in the Confirm status change modal"]
  end
  subgraph L1["iHanoi Alert Module"]
    a2["PATCH /cases/{id}/status with expected version and idempotency key"]
    a3["Forward with active role, station scope and correlation ID"]
    d4{"active role lacks permission or the case is outside the officer's scope?"}
    a5["403 with no case detail"]
    e6(["Outcome: Denied, status unchanged"])
    d7{"Requested change?"}
    a8["200 with the current status and no new audit entry"]
    e9(["Outcome: Idempotent, no change"])
    a10["422 with the allowed transitions"]
    e11(["Outcome: Rejected, status unchanged"])
    a12["409 with the current state"]
    e13(["Outcome: Conflict, status unchanged"])
    a14["Write the new status and its audit event in one transaction"]
    d15{"Commit result?"}
    a16["Rollback of status and audit entry"]
    a17["503 retryable"]
    e18(["Outcome: Rolled back, old status remains"])
    a19["Committed"]
    a20["200 with the new status and timestamp"]
    d21{"new status is Resolved?"}
    a22["Close sighting intake for this case"]
    e23(["Outcome: Status updated and audited"])
  end
  start --> a1
  a1 --> a2
  a2 --> a3
  a3 --> d4
  d4 -->|"active role lacks permission or the case is outside the officer's scope"| a5
  a5 --> e6
  d4 -->|"otherwise"| d7
  d7 -->|"requested status equals the current status"| a8
  a8 --> e9
  d7 -->|"transition not allowed by ST-01"| a10
  a10 --> e11
  d7 -->|"expected version older than the stored version"| a12
  a12 --> e13
  d7 -->|"transition allowed and version current"| a14
  a14 --> d15
  d15 -->|"audit write or database fails"| a16
  a16 --> a17
  a17 --> e18
  d15 -->|"committed"| a19
  a19 --> a20
  a20 --> d21
  d21 -->|"new status is Resolved"| a22
  a22 --> e23
  d21 -->|"otherwise"| e23
  classDef final stroke-width:3px
  class e6,e9,e11,e13,e18,e23 final
```

Main flow (all decisions take their main branch):

1. Choose In Progress or Resolved and confirm in the Confirm status change modal
2. PATCH /cases/{id}/status with expected version and idempotency key
3. Forward with active role, station scope and correlation ID
4. Write the new status and its audit event in one transaction
5. Committed
6. 200 with the new status and timestamp
7. Outcome: Status updated and audited

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| a1 | action | Police (ACT-P2) and HPC staff (ACT-G2) | Choose In Progress or Resolved and confirm in the Confirm status change modal | FR-01-04, FR-04-03 |
| a2 | action | iHanoi Alert Module | PATCH /cases/{id}/status with expected version and idempotency key | FR-01-04, FR-04-03 |
| a3 | action | iHanoi Alert Module | Forward with active role, station scope and correlation ID | FR-01-04, FR-04-03 |
| d4 | decision | iHanoi Alert Module | active role lacks permission or the case is outside the officer's scope? | D-04 |
| a5 | action | iHanoi Alert Module | 403 with no case detail | FR-01-04, FR-04-03 |
| e6 | end | iHanoi Alert Module | Outcome: Denied, status unchanged | SYS-06 |
| d7 | decision | iHanoi Alert Module | Requested change? | A-10, D-17, ST-01 |
| a8 | action | iHanoi Alert Module | 200 with the current status and no new audit entry | FR-01-04, FR-04-03 |
| e9 | end | iHanoi Alert Module | Outcome: Idempotent, no change | SYS-06 |
| a10 | action | iHanoi Alert Module | 422 with the allowed transitions | FR-01-04, FR-04-03 |
| e11 | end | iHanoi Alert Module | Outcome: Rejected, status unchanged | SYS-06 |
| a12 | action | iHanoi Alert Module | 409 with the current state | FR-01-04, FR-04-03 |
| e13 | end | iHanoi Alert Module | Outcome: Conflict, status unchanged | SYS-06 |
| a14 | action | iHanoi Alert Module | Write the new status and its audit event in one transaction | FR-01-04, FR-04-03 |
| d15 | decision | iHanoi Alert Module | Commit result? | ST-03, AT-08 |
| a16 | action | iHanoi Alert Module | Rollback of status and audit entry | FR-01-04, FR-04-03 |
| a17 | action | iHanoi Alert Module | 503 retryable | FR-01-04, FR-04-03 |
| e18 | end | iHanoi Alert Module | Outcome: Rolled back, old status remains | SYS-06 |
| a19 | action | iHanoi Alert Module | Committed | FR-01-04, FR-04-03 |
| a20 | action | iHanoi Alert Module | 200 with the new status and timestamp | FR-01-04, FR-04-03 |
| d21 | decision | iHanoi Alert Module | new status is Resolved? | D-27 |
| a22 | action | iHanoi Alert Module | Close sighting intake for this case | FR-01-04, FR-04-03 |
| e23 | end | iHanoi Alert Module | Outcome: Status updated and audited | SYS-06 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 2 main, 2 alternative and 4 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Exception | active role lacks permission or the case is outside the officer's scope | Role Citizen, or a case of another station | Denied, status unchanged | D-04 |
| Alternative | requested status equals the current status | In Progress requested twice | Idempotent, no change | A-10 |
| Exception | transition not allowed by ST-01 | Resolved back to In Progress, or Submitted to Resolved for an incident | Rejected, status unchanged | ST-01, D-17 |
| Exception | expected version older than the stored version | Two officers act at the same time | Conflict, status unchanged | D-17 |
| Main | transition allowed and version current | Routed to In Progress at the current version | continues with the next step | ST-01 |
| Exception | audit write or database fails | Audit store down | Rolled back, old status remains | ST-03, AT-08 |
| Main | committed | Status and audit event stored together | continues with the next step | ST-03 |
| Alternative | new status is Resolved | In Progress to Resolved | continues with the next step | D-27 |

## 4. Object states used

Case: Routed to In Progress, In Progress to Resolved, Submitted to In Progress (missing case). The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

| Screen | What the user sees | Guard |
| :---- | :---- | :---- |
| [S-F01-06](../external-design/screens/screen-spec-S-F01-06.md) | Blocked message: You are not allowed to change this case | active role lacks permission or the case is outside the officer's scope |
| [S-F01-06](../external-design/screens/screen-spec-S-F01-06.md) | Same result, no second toast | requested status equals the current status |
| [S-F01-06](../external-design/screens/screen-spec-S-F01-06.md) | Field error under the status selector | transition not allowed by ST-01 |
| [S-F01-06](../external-design/screens/screen-spec-S-F01-06.md) | Banner: This case changed, reload | expected version older than the stored version |
| [S-F01-06](../external-design/screens/screen-spec-S-F01-06.md) | Banner: Could not update, status unchanged, Retry | audit write or database fails |

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-04 | Police may view and update only cases assigned to their station |
| D-05 | “Handed to Police” is an auditable handoff event, not a fifth status |
| D-17 | Status transitions follow ST-01 in system-logic |
| D-19 | Every create, status change, handoff, reviewer decision and access-denial security event records event ID, case ID, actor/role, action, old/new state where relevant, timestamp with timezone, correlation ID, source and reason |
| D-22 | Authentication failure returns 401, insufficient scope 403, stale version 409, invalid input 422, rate limit 429 and transient upstream failure 503 |
| A-10 (assumption) | Requesting the status a case already has returns the current status and writes no new audit entry. Keeps repeated taps idempotent, as D-21 requires for writes. |
| ST-01 | Status path Submitted, Routed, In Progress, Resolved; invalid transitions are rejected |
| ST-03 | A state change and its audit entry commit in one transaction |
| D-27 | For missing cases, `active` means Submitted or In Progress; Resolved rejects new sightings |

Acceptance cases from the baseline: AT-08 (see [design-baseline](../architecture/design-baseline.md) section F).

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 13 actions, 4 decisions, 6 end states, 25 edges |
| Branch minimums | 2 main, 2 alternative, 4 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
