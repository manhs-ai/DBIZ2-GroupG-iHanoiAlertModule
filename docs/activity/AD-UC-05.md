# Activity Diagram: AD-UC-05 Report missing person, pet or asset

> Generated from one flow model together with [SD-UC-05](../use-case/SD-UC-05.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-05` |
| Use case | `UC-05 Report missing person, pet or asset` |
| Feature | `F-01 Incident & Case Reporting` (W0 Table 2) |
| Priority | Must (W4 R1; W1 initial Must; FR-01-03) |
| Primary actor | Citizens & Community Users (ACT-E1) |
| Owner | Owner A (Lê Minh Anh) |
| Lanes | Citizens (ACT-E1) · iHanoi Alert Module |
| Inputs | Context Diagram v3 (Flow-03 missing-case reports) · Use Case Diagram v3 (Citizens to UC-05, UC-05 to UC-10, UC-05 to UC-11) · Sequence: none traced to UC-05 · Architecture/ADR: none · W1 row FR-01-03 (calls FR-03-02, FR-01-05) · W4 |
| Trigger | A citizen taps Report missing person, pet or asset |
| Preconditions | The citizen holds a valid iHanoi session and can describe the case and its last-known location |
| Success end state | A case separate from incident reports exists with status Submitted. The police notice is queued (UC-10) |
| Failure end state(s) | Invalid input, rejected media or storage failure creates no case and keeps the form |
| FRs covered | `FR-01-03` · system requirement SYS-05 |
| Business rules applied | BR-08: a missing-person / pet / asset case is a separate record from an incident report (FR-01-03) |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner A (Lê Minh Anh) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["Citizens (ACT-E1)"]
    start(( ))
    a1["Choose Person, Pet or Asset, enter details and the last-known location"]
    a3["Show the field error and keep the form"]
    a6["Reject the file before upload"]
    a9["Keep the form on the device and show Retry"]
  end
  subgraph L1["iHanoi Alert Module"]
    d2{"kind not chosen, or description empty after trim or over 1,000 characters, or last-known pin missing?"}
    e4(["Outcome: No request sent, form kept"])
    d5{"media unsupported, over the size limit or more than 3 files?"}
    e7(["Outcome: No request sent, form kept"])
    d8{"network lost before the acknowledgement arrives?"}
    e10(["Outcome: Form kept on device"])
    a11["POST /missing-cases with bearer token and idempotency key"]
    d12{"bearer token missing, invalid or expired?"}
    a13["401 with no case data"]
    e14(["Outcome: Rejected, no case"])
    a15["Forward with scope and correlation ID"]
    d16{"idempotency key already used by a stored case?"}
    a17["200 with the original case ID"]
    e18(["Outcome: Original case ID returned"])
    a19["Save the case as Submitted with its creation audit event in one transaction"]
    d20{"Save result?"}
    a21["503 retryable, nothing saved"]
    e22(["Outcome: No case, form kept"])
    a23["New case ID"]
    a24["Queue the UC-10 police notice with an idempotency key"]
    a25["201 with case ID and status Submitted"]
    e26(["Outcome: Case stored as Submitted, police notice queued"])
  end
  start --> a1
  a1 --> d2
  d2 -->|"kind not chosen, or description empty after trim or over 1,000 characters, or last-known pin missing"| a3
  a3 --> e4
  d2 -->|"otherwise"| d5
  d5 -->|"media unsupported, over the size limit or more than 3 files"| a6
  a6 --> e7
  d5 -->|"otherwise"| d8
  d8 -->|"network lost before the acknowledgement arrives"| a9
  a9 --> e10
  d8 -->|"otherwise"| a11
  a11 --> d12
  d12 -->|"bearer token missing, invalid or expired"| a13
  a13 --> e14
  d12 -->|"otherwise"| a15
  a15 --> d16
  d16 -->|"idempotency key already used by a stored case"| a17
  a17 --> e18
  d16 -->|"otherwise"| a19
  a19 --> d20
  d20 -->|"database write fails"| a21
  a21 --> e22
  d20 -->|"saved"| a23
  a23 --> a24
  a24 --> a25
  a25 --> e26
  classDef final stroke-width:3px
  class e4,e7,e10,e14,e18,e22,e26 final
```

Main flow (all decisions take their main branch):

1. Choose Person, Pet or Asset, enter details and the last-known location
2. POST /missing-cases with bearer token and idempotency key
3. Forward with scope and correlation ID
4. Save the case as Submitted with its creation audit event in one transaction
5. New case ID
6. Queue the UC-10 police notice with an idempotency key
7. 201 with case ID and status Submitted
8. Outcome: Case stored as Submitted, police notice queued

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| a1 | action | Citizens (ACT-E1) | Choose Person, Pet or Asset, enter details and the last-known location | FR-01-03 |
| d2 | decision | iHanoi Alert Module | kind not chosen, or description empty after trim or over 1,000 characters, or last-known pin missing? | D-06 |
| a3 | action | Citizens (ACT-E1) | Show the field error and keep the form | FR-01-03 |
| e4 | end | iHanoi Alert Module | Outcome: No request sent, form kept | SYS-05 |
| d5 | decision | iHanoi Alert Module | media unsupported, over the size limit or more than 3 files? | D-06 |
| a6 | action | Citizens (ACT-E1) | Reject the file before upload | FR-01-03 |
| e7 | end | iHanoi Alert Module | Outcome: No request sent, form kept | SYS-05 |
| d8 | decision | iHanoi Alert Module | network lost before the acknowledgement arrives? | D-07, A-02 |
| a9 | action | Citizens (ACT-E1) | Keep the form on the device and show Retry | FR-01-03 |
| e10 | end | iHanoi Alert Module | Outcome: Form kept on device | SYS-05 |
| a11 | action | iHanoi Alert Module | POST /missing-cases with bearer token and idempotency key | FR-01-03 |
| d12 | decision | iHanoi Alert Module | bearer token missing, invalid or expired? | D-22 |
| a13 | action | iHanoi Alert Module | 401 with no case data | FR-01-03 |
| e14 | end | iHanoi Alert Module | Outcome: Rejected, no case | SYS-05 |
| a15 | action | iHanoi Alert Module | Forward with scope and correlation ID | FR-01-03 |
| d16 | decision | iHanoi Alert Module | idempotency key already used by a stored case? | D-08, A-04 |
| a17 | action | iHanoi Alert Module | 200 with the original case ID | FR-01-03 |
| e18 | end | iHanoi Alert Module | Outcome: Original case ID returned | SYS-05 |
| a19 | action | iHanoi Alert Module | Save the case as Submitted with its creation audit event in one transaction | FR-01-03, FR-04-03 |
| d20 | decision | iHanoi Alert Module | Save result? | ST-03 |
| a21 | action | iHanoi Alert Module | 503 retryable, nothing saved | FR-01-03 |
| e22 | end | iHanoi Alert Module | Outcome: No case, form kept | SYS-05 |
| a23 | action | iHanoi Alert Module | New case ID | FR-01-03 |
| a24 | action | iHanoi Alert Module | Queue the UC-10 police notice with an idempotency key | FR-03-02 |
| a25 | action | iHanoi Alert Module | 201 with case ID and status Submitted | FR-01-03 |
| e26 | end | iHanoi Alert Module | Outcome: Case stored as Submitted, police notice queued | SYS-05 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 1 main, 1 alternative and 5 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Exception | kind not chosen, or description empty after trim or over 1,000 characters, or last-known pin missing | Description 0 or 1,001 characters, no pin | No request sent, form kept | D-06 |
| Exception | media unsupported, over the size limit or more than 3 files | 4 files or a 10.1 MB photo | No request sent, form kept | D-06 |
| Exception | network lost before the acknowledgement arrives | No response within 10 s | Form kept on device | D-07, A-02 |
| Exception | bearer token missing, invalid or expired | Expired token | Rejected, no case | D-22 |
| Alternative | idempotency key already used by a stored case | Replay within 24 h | Original case ID returned | D-08, A-04 |
| Exception | database write fails | Write error | No case, form kept | ST-03 |
| Main | saved | One case row and one audit event | continues with the next step | ST-03 |

## 4. Object states used

Case: none (rejected) or Submitted (saved). The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

| Screen | What the user sees | Guard |
| :---- | :---- | :---- |
| [S-F01-04](../external-design/screens/screen-spec-S-F01-04.md) | Field error under the field that failed | kind not chosen, or description empty after trim or over 1,000 characters, or last-known pin missing |
| [S-F01-04](../external-design/screens/screen-spec-S-F01-04.md) | Field error under the photo tile | media unsupported, over the size limit or more than 3 files |
| [S-F01-04](../external-design/screens/screen-spec-S-F01-04.md) | Banner Could not send, form kept, Retry | network lost before the acknowledgement arrives |
| [S-F01-04](../external-design/screens/screen-spec-S-F01-04.md) | Blocked message, sign in again | bearer token missing, invalid or expired |
| [S-F01-04](../external-design/screens/screen-spec-S-F01-04.md) | Same confirmation as the first send | idempotency key already used by a stored case |
| [S-F01-04](../external-design/screens/screen-spec-S-F01-04.md) | Banner Could not send, form kept | database write fails |

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-05 | “Handed to Police” is an auditable handoff event, not a fifth status |
| D-06 | Incident requires description 1–1,000 characters after trim and a location pin |
| D-07 | If GPS permission is denied, the citizen may place a pin manually |
| D-13 | Agency and police lookup uses the versioned agency/station directory, category + geographic service area, then the nearest eligible station by distance |
| D-21 | API v1 surface: `POST /alerts`, `GET /alerts`, `GET /alerts/{id}`, `POST /missing-cases`, `POST /missing-cases/{id}/sightings`, `PATCH /cases/{id}/status`, `GET /review-queue`, `POST /review-queue/{id}/decisions`, `GET /cases/{id}/audit`, `GET /sla`, and partner-only `GET /integrations/v1/events` |
| A-02 (assumption) | Client request timeout is 10 s for app-to-gateway calls. Longest single wait the baseline already accepts (AI timeout 10 s in D-09). Beyond it the app shows Retry instead of a spinner. |
| A-04 (assumption) | Idempotency keys are kept for 24 h. Equal to the duplicate window of D-08, so key replay and similarity matching cover the same period. |
| D-22 | Authentication failure returns 401, insufficient scope 403, stale version 409, invalid input 422, rate limit 429 and transient upstream failure 503 |
| D-08 | A likely duplicate is an incident within 100 m and 24 h with normalised description similarity ≥0.85 |
| ST-03 | A state change and its audit entry commit in one transaction |

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 13 actions, 6 decisions, 7 end states, 27 edges |
| Branch minimums | 1 main, 1 alternative, 5 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
