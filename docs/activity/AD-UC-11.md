# Activity Diagram: AD-UC-11 Sighting assistance

> Generated from one flow model together with [SD-UC-11](../use-case/SD-UC-11.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-11` |
| Use case | `UC-11 Sighting assistance` |
| Feature | `F-01 Incident & Case Reporting` |
| Priority | Could (W4 R3; W1 initial Could; FR-01-05). Drawn although optional by the guide |
| Primary actor | Citizens & Community Users (ACT-E1) |
| Owner | Owner A (Lê Minh Anh) |
| Lanes | Citizens (ACT-E1) · iHanoi Alert Module |
| Inputs | Context Diagram v3 (entity Citizens & Community Users, Flow-03) · Use Case Diagram v3 (Citizens to UC-11; UC-05 to UC-11) · Sequence: none identified for UC-11 · Architecture/ADR: none · W0 Table 1 (UC-11), Table 4 (Citizen Account Directory EIF, Missing Person / Pet / Asset Case ILF) · W1 rows FR-01-05 (FE, BE), FR-05-02 · W4 |
| Trigger | A citizen taps I saw them on an alert of an approved, active missing case |
| Preconditions | The citizen is signed in. The case is Submitted or In Progress and approved for a redacted public notice |
| Success end state | A private sighting is linked to the case; the reporter is not exposed to other citizens |
| Failure end state(s) | Closed, unknown or unapproved case, duplicate key, or a case closed during entry creates no sighting |
| FRs covered | `FR-01-05` · system requirement SYS-11 |
| Business rules applied | BR-08: sightings attach only to an active case (FR-01-05); BR-05 role-based access |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner A (Lê Minh Anh) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["Citizens (ACT-E1)"]
    start(( ))
    a1["Enter a sighting with description and pin for the case"]
    a3["Show the field error and keep the form"]
  end
  subgraph L1["iHanoi Alert Module"]
    d2{"description empty after trim or over 500 characters, or pin missing?"}
    e4(["Outcome: No request sent"])
    a5["POST /missing-cases/{id}/sightings with idempotency key and expected case version"]
    d6{"bearer token missing, invalid or expired?"}
    a7["401 with no case data"]
    e8(["Outcome: Rejected"])
    a9["Forward with scope and correlation ID"]
    a10["Check the case status, approval and the idempotency key"]
    d11{"Case and key check?"}
    a12["404 with the same message for every reason"]
    e13(["Outcome: No sighting created"])
    a14["200 with the existing sighting receipt"]
    e15(["Outcome: Existing receipt returned"])
    a16["409, no sighting stored"]
    e17(["Outcome: Conflict, no sighting"])
    a18["Link the private sighting to the case"]
    a19["201 with the sighting receipt"]
    e20(["Outcome: Private sighting stored, reporter hidden from other citizens"])
  end
  start --> a1
  a1 --> d2
  d2 -->|"description empty after trim or over 500 characters, or pin missing"| a3
  a3 --> e4
  d2 -->|"otherwise"| a5
  a5 --> d6
  d6 -->|"bearer token missing, invalid or expired"| a7
  a7 --> e8
  d6 -->|"otherwise"| a9
  a9 --> a10
  a10 --> d11
  d11 -->|"case is Resolved, unknown or not approved for public notice"| a12
  a12 --> e13
  d11 -->|"same idempotency key already stored"| a14
  a14 --> e15
  d11 -->|"case version changed since the form opened"| a16
  a16 --> e17
  d11 -->|"case is Submitted or In Progress, key is new, version is current"| a18
  a18 --> a19
  a19 --> e20
  classDef final stroke-width:3px
  class e4,e8,e13,e15,e17,e20 final
```

Main flow (all decisions take their main branch):

1. Enter a sighting with description and pin for the case
2. POST /missing-cases/{id}/sightings with idempotency key and expected case version
3. Forward with scope and correlation ID
4. Check the case status, approval and the idempotency key
5. Link the private sighting to the case
6. 201 with the sighting receipt
7. Outcome: Private sighting stored, reporter hidden from other citizens

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| a1 | action | Citizens (ACT-E1) | Enter a sighting with description and pin for the case | FR-01-05 |
| d2 | decision | iHanoi Alert Module | description empty after trim or over 500 characters, or pin missing? | D-06 |
| a3 | action | Citizens (ACT-E1) | Show the field error and keep the form | FR-01-05 |
| e4 | end | iHanoi Alert Module | Outcome: No request sent | SYS-11 |
| a5 | action | iHanoi Alert Module | POST /missing-cases/{id}/sightings with idempotency key and expected case version | FR-01-05 |
| d6 | decision | iHanoi Alert Module | bearer token missing, invalid or expired? | D-22 |
| a7 | action | iHanoi Alert Module | 401 with no case data | FR-01-05 |
| e8 | end | iHanoi Alert Module | Outcome: Rejected | SYS-11 |
| a9 | action | iHanoi Alert Module | Forward with scope and correlation ID | FR-01-05 |
| a10 | action | iHanoi Alert Module | Check the case status, approval and the idempotency key | FR-01-05 |
| d11 | decision | iHanoi Alert Module | Case and key check? | A-04, D-27, AT-16 |
| a12 | action | iHanoi Alert Module | 404 with the same message for every reason | FR-01-05 |
| e13 | end | iHanoi Alert Module | Outcome: No sighting created | SYS-11 |
| a14 | action | iHanoi Alert Module | 200 with the existing sighting receipt | FR-01-05 |
| e15 | end | iHanoi Alert Module | Outcome: Existing receipt returned | SYS-11 |
| a16 | action | iHanoi Alert Module | 409, no sighting stored | FR-01-05 |
| e17 | end | iHanoi Alert Module | Outcome: Conflict, no sighting | SYS-11 |
| a18 | action | iHanoi Alert Module | Link the private sighting to the case | FR-01-05 |
| a19 | action | iHanoi Alert Module | 201 with the sighting receipt | FR-01-05 |
| e20 | end | iHanoi Alert Module | Outcome: Private sighting stored, reporter hidden from other citizens | SYS-11 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 1 main, 1 alternative and 4 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Exception | description empty after trim or over 500 characters, or pin missing | Description of 0 or 501 characters | No request sent | D-06 |
| Exception | bearer token missing, invalid or expired | Expired token | Rejected | D-22 |
| Exception | case is Resolved, unknown or not approved for public notice | Resolved case, or an invented ID | No sighting created | D-27 |
| Alternative | same idempotency key already stored | Replay within 24 h | Existing receipt returned | A-04 |
| Exception | case version changed since the form opened | Case resolved while the citizen types | Conflict, no sighting | D-27, AT-16 |
| Main | case is Submitted or In Progress, key is new, version is current | Active case, new key | Private sighting stored, reporter hidden from other citizens | D-27 |

## 4. Object states used

Case: unchanged. Sighting: created or none. The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

| Screen | What the user sees | Guard |
| :---- | :---- | :---- |
| [S-F01-05](../external-design/screens/screen-spec-S-F01-05.md) | Field error under the field that failed | description empty after trim or over 500 characters, or pin missing |
| [S-F01-05](../external-design/screens/screen-spec-S-F01-05.md) | Blocked message, sign in again | bearer token missing, invalid or expired |
| [S-F01-05](../external-design/screens/screen-spec-S-F01-05.md) | Blocked message: This case is not available | case is Resolved, unknown or not approved for public notice |
| [S-F01-05](../external-design/screens/screen-spec-S-F01-05.md) | Same receipt as the first send | same idempotency key already stored |
| [S-F01-05](../external-design/screens/screen-spec-S-F01-05.md) | Banner: This case was closed, nothing was sent | case version changed since the form opened |

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-06 | Incident requires description 1–1,000 characters after trim and a location pin |
| D-16 | Missing cases do **not** automatically produce a public alert in Release 1 |
| D-27 | For missing cases, `active` means Submitted or In Progress; Resolved rejects new sightings |
| D-22 | Authentication failure returns 401, insufficient scope 403, stale version 409, invalid input 422, rate limit 429 and transient upstream failure 503 |
| A-04 (assumption) | Idempotency keys are kept for 24 h. Equal to the duplicate window of D-08, so key replay and similarity matching cover the same period. |

Acceptance cases from the baseline: AT-16 (see [design-baseline](../architecture/design-baseline.md) section F).

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 11 actions, 3 decisions, 6 end states, 21 edges |
| Branch minimums | 1 main, 1 alternative, 4 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
