# Activity Diagram: AD-UC-01 Submit incident report

> Generated from one flow model together with [SD-UC-01](../use-case/SD-UC-01.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-01` |
| Use case | `UC-01 Submit incident report` |
| Feature | `F-01 Incident & Case Reporting` (W0 Table 2) |
| Priority | Must (W4 R1; W1 initial Must; FR-01-01) |
| Primary actor | Citizens & Community Users (ACT-E1) |
| Owner | Owner A (Lê Minh Anh) |
| Lanes | Citizens (ACT-E1) · iHanoi Alert Module |
| Inputs | Context Diagram v3 (ENT-CIT, Flow-03, Flow-04) · Use Case Diagram v3 (Citizens to UC-01; UC-01 includes UC-02 and UC-07) · Sequence: `SD-UC-01` (basic flow and SQ-01 to SQ-19) · Architecture/ADR: ADR-001, ADR-003 · W1 rows FR-01-01, FR-02-01, FR-02-02, FR-02-03 · W4 |
| Trigger | A signed-in citizen taps Send report on S-F01-01 with a description, a location and optional media |
| Preconditions | The citizen holds a valid iHanoi session. The device is online or the form is kept locally (D-07) |
| Success end state | One report exists with status Submitted and a creation audit event. The citizen receives the alert ID. UC-08 is queued |
| Failure end state(s) | No record is created on invalid input, rejected media, missing location or storage failure; entered data is kept ; A replayed key or a likely duplicate returns the existing ID and creates no record |
| FRs covered | `FR-01-01`, `FR-02-01` · system requirement SYS-01, SYS-02 |
| Business rules applied | BR-03 duplicate rule (flag instead of creating a new record, FR-02-01); BR-09 a new report is saved as Submitted |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Manhs |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["Citizens (ACT-E1)"]
    start(( ))
    a1["Enter description, location and optional media, then tap Send report"]
    a3["Ask the citizen to drag the pin on the map"]
    a5["Keep Send disabled and show the location error"]
    e6(["Outcome: No request sent, form kept"])
    a8["Reject the file before upload with a field error"]
    e9(["Outcome: No request sent, form kept"])
    a11["Keep the form on the device and show Retry"]
    e12(["Outcome: Form kept on device, nothing assumed saved"])
  end
  subgraph L1["iHanoi Alert Module"]
    d2{"GPS permission denied and the citizen places the pin by hand?"}
    d4{"no GPS fix and no pin, so the location is empty?"}
    d7{"media is not JPEG, PNG or MP4, is over 10 MB, over 50 MB or 30 s for video, or more than 3 files?"}
    d10{"network lost before the acknowledgement arrives?"}
    a13["POST /alerts with bearer token and idempotency key"]
    d14{"bearer token missing, invalid or expired?"}
    a15["401 with no case data"]
    e16(["Outcome: Request rejected, no record"])
    a17["Forward the request with scope, active role and correlation ID"]
    d18{"description empty after trim, or over 1,000 characters, or additional details over 500 characters?"}
    a19["422 with field errors"]
    e20(["Outcome: Rejected, no record"])
    d21{"idempotency key already used by a stored report?"}
    a22["200 with the original alert ID"]
    e23(["Outcome: Original ID returned, no new record"])
    a24["Call UC-02 duplicate check"]
    d25{"UC-02 result?"}
    a26["200 with the existing alert ID, no new record"]
    e27(["Outcome: Duplicate notice, no new record"])
    a28["503 retryable, nothing saved"]
    e29(["Outcome: Submission held for retry, no record"])
    a30["Treat the report as unique"]
    a31["Save report as Submitted with its creation audit event in one transaction"]
    d32{"Save result?"}
    a33["Error, transaction rolled back"]
    a34["503 retryable, nothing saved"]
    e35(["Outcome: No record, entered data kept"])
    a36["New alert ID"]
    a37["201 with alert ID and status Submitted"]
    a38["Queue UC-08 routing job with the alert ID"]
    e39(["Outcome: Report stored as Submitted, ID returned, routing queued"])
  end
  start --> a1
  a1 --> d2
  d2 -->|"GPS permission denied and the citizen places the pin by hand"| a3
  a3 --> d4
  d2 -->|"otherwise"| d4
  d4 -->|"no GPS fix and no pin, so the location is empty"| a5
  a5 --> e6
  d4 -->|"otherwise"| d7
  d7 -->|"media is not JPEG, PNG or MP4, is over 10 MB, over 50 MB or 30 s for video, or more than 3 files"| a8
  a8 --> e9
  d7 -->|"otherwise"| d10
  d10 -->|"network lost before the acknowledgement arrives"| a11
  a11 --> e12
  d10 -->|"otherwise"| a13
  a13 --> d14
  d14 -->|"bearer token missing, invalid or expired"| a15
  a15 --> e16
  d14 -->|"otherwise"| a17
  a17 --> d18
  d18 -->|"description empty after trim, or over 1,000 characters, or additional details over 500 characters"| a19
  a19 --> e20
  d18 -->|"otherwise"| d21
  d21 -->|"idempotency key already used by a stored report"| a22
  a22 --> e23
  d21 -->|"otherwise"| a24
  a24 --> d25
  d25 -->|"likely duplicate within 100 m, 24 h and similarity 0.85 or more"| a26
  a26 --> e27
  d25 -->|"matching unavailable so uniqueness cannot be assumed"| a28
  a28 --> e29
  d25 -->|"no candidate qualifies so the report is unique"| a30
  a30 --> a31
  a31 --> d32
  d32 -->|"database write fails"| a33
  a33 --> a34
  a34 --> e35
  d32 -->|"saved"| a36
  a36 --> a37
  a37 --> a38
  a38 --> e39
  classDef final stroke-width:3px
  class e6,e9,e12,e16,e20,e23,e27,e29,e35,e39 final
```

Main flow (all decisions take their main branch):

1. Enter description, location and optional media, then tap Send report
2. POST /alerts with bearer token and idempotency key
3. Forward the request with scope, active role and correlation ID
4. Call UC-02 duplicate check
5. Treat the report as unique
6. Save report as Submitted with its creation audit event in one transaction
7. New alert ID
8. 201 with alert ID and status Submitted
9. Queue UC-08 routing job with the alert ID
10. Outcome: Report stored as Submitted, ID returned, routing queued

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| a1 | action | Citizens (ACT-E1) | Enter description, location and optional media, then tap Send report | FR-01-01, FR-02-01 |
| d2 | decision | iHanoi Alert Module | GPS permission denied and the citizen places the pin by hand? | D-07 |
| a3 | action | Citizens (ACT-E1) | Ask the citizen to drag the pin on the map | FR-01-01, FR-02-01 |
| d4 | decision | iHanoi Alert Module | no GPS fix and no pin, so the location is empty? | D-07 |
| a5 | action | Citizens (ACT-E1) | Keep Send disabled and show the location error | FR-01-01, FR-02-01 |
| e6 | end | Citizens (ACT-E1) | Outcome: No request sent, form kept | SYS-01, SYS-02 |
| d7 | decision | iHanoi Alert Module | media is not JPEG, PNG or MP4, is over 10 MB, over 50 MB or 30 s for video, or more than 3 files? | D-06 |
| a8 | action | Citizens (ACT-E1) | Reject the file before upload with a field error | FR-01-01, FR-02-01 |
| e9 | end | Citizens (ACT-E1) | Outcome: No request sent, form kept | SYS-01, SYS-02 |
| d10 | decision | iHanoi Alert Module | network lost before the acknowledgement arrives? | D-07, A-02 |
| a11 | action | Citizens (ACT-E1) | Keep the form on the device and show Retry | FR-01-01, FR-02-01 |
| e12 | end | Citizens (ACT-E1) | Outcome: Form kept on device, nothing assumed saved | SYS-01, SYS-02 |
| a13 | action | iHanoi Alert Module | POST /alerts with bearer token and idempotency key | FR-01-01, FR-02-01 |
| d14 | decision | iHanoi Alert Module | bearer token missing, invalid or expired? | D-21, D-22 |
| a15 | action | iHanoi Alert Module | 401 with no case data | FR-01-01, FR-02-01 |
| e16 | end | iHanoi Alert Module | Outcome: Request rejected, no record | SYS-01, SYS-02 |
| a17 | action | iHanoi Alert Module | Forward the request with scope, active role and correlation ID | FR-01-01, FR-02-01 |
| d18 | decision | iHanoi Alert Module | description empty after trim, or over 1,000 characters, or additional details over 500 characters? | D-06 |
| a19 | action | iHanoi Alert Module | 422 with field errors | FR-01-01, FR-02-01 |
| e20 | end | iHanoi Alert Module | Outcome: Rejected, no record | SYS-01, SYS-02 |
| d21 | decision | iHanoi Alert Module | idempotency key already used by a stored report? | D-08, A-04 |
| a22 | action | iHanoi Alert Module | 200 with the original alert ID | FR-01-01, FR-02-01 |
| e23 | end | iHanoi Alert Module | Outcome: Original ID returned, no new record | SYS-01, SYS-02 |
| a24 | action | iHanoi Alert Module | Call UC-02 duplicate check | FR-02-01 |
| d25 | decision | iHanoi Alert Module | UC-02 result? | D-08, A-01 |
| a26 | action | iHanoi Alert Module | 200 with the existing alert ID, no new record | FR-01-01, FR-02-01 |
| e27 | end | iHanoi Alert Module | Outcome: Duplicate notice, no new record | SYS-01, SYS-02 |
| a28 | action | iHanoi Alert Module | 503 retryable, nothing saved | FR-01-01, FR-02-01 |
| e29 | end | iHanoi Alert Module | Outcome: Submission held for retry, no record | SYS-01, SYS-02 |
| a30 | action | iHanoi Alert Module | Treat the report as unique | FR-01-01, FR-02-01 |
| a31 | action | iHanoi Alert Module | Save report as Submitted with its creation audit event in one transaction | FR-01-01, FR-04-03 |
| d32 | decision | iHanoi Alert Module | Save result? | ST-03 |
| a33 | action | iHanoi Alert Module | Error, transaction rolled back | FR-01-01, FR-02-01 |
| a34 | action | iHanoi Alert Module | 503 retryable, nothing saved | FR-01-01, FR-02-01 |
| e35 | end | iHanoi Alert Module | Outcome: No record, entered data kept | SYS-01, SYS-02 |
| a36 | action | iHanoi Alert Module | New alert ID | FR-01-01, FR-02-01 |
| a37 | action | iHanoi Alert Module | 201 with alert ID and status Submitted | FR-01-01, FR-02-01 |
| a38 | action | iHanoi Alert Module | Queue UC-08 routing job with the alert ID | FR-02-03 |
| e39 | end | iHanoi Alert Module | Outcome: Report stored as Submitted, ID returned, routing queued | SYS-01, SYS-02 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 2 main, 3 alternative and 7 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Alternative | GPS permission denied and the citizen places the pin by hand | No GPS permission, pin placed on the map | continues with the next step | D-07 |
| Exception | no GPS fix and no pin, so the location is empty | Location empty | No request sent, form kept | D-07 |
| Exception | media is not JPEG, PNG or MP4, is over 10 MB, over 50 MB or 30 s for video, or more than 3 files | 4 files, or a 10.1 MB photo, or a 31 s video | No request sent, form kept | D-06 |
| Exception | network lost before the acknowledgement arrives | Request sent, no response within 10 s | Form kept on device, nothing assumed saved | D-07, A-02 |
| Exception | bearer token missing, invalid or expired | Token expired one second ago | Request rejected, no record | D-21, D-22 |
| Exception | description empty after trim, or over 1,000 characters, or additional details over 500 characters | Description of 0, 1,000 or 1,001 characters | Rejected, no record | D-06 |
| Alternative | idempotency key already used by a stored report | Same key replayed within 24 h | Original ID returned, no new record | D-08, A-04 |
| Alternative | likely duplicate within 100 m, 24 h and similarity 0.85 or more | Candidate at exactly 100 m, 24 h, similarity 0.85 | Duplicate notice, no new record | D-08 |
| Exception | matching unavailable so uniqueness cannot be assumed | Match query fails or exceeds 3 s | Submission held for retry, no record | D-08, A-01 |
| Main | no candidate qualifies so the report is unique | Candidate at 101 m, or 24 h 1 min, or similarity 0.84 | continues with the next step | D-08 |
| Exception | database write fails | Write error or commit timeout | No record, entered data kept | ST-03 |
| Main | saved | One row and one audit event | continues with the next step | ST-03 |

## 4. Object states used

Report: none (rejected) or Submitted (saved). The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

| Screen | What the user sees | Guard |
| :---- | :---- | :---- |
| [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) | Location permission modal, then manual pin | GPS permission denied and the citizen places the pin by hand |
| [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) | Send button disabled, inline location error | no GPS fix and no pin, so the location is empty |
| [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) | Field error under the media picker | media is not JPEG, PNG or MP4, is over 10 MB, over 50 MB or 30 s for video, or more than 3 files |
| [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) | Banner Could not send, report kept on this screen, Retry | network lost before the acknowledgement arrives |
| [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) | Blocked message, sign in again | bearer token missing, invalid or expired |
| [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) | Field error under the description | description empty after trim, or over 1,000 characters, or additional details over 500 characters |
| [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) | Same confirmation as the first send | idempotency key already used by a stored report |
| [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) | Duplicate notice with the existing alert ID | likely duplicate within 100 m, 24 h and similarity 0.85 or more |
| [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) | Banner Could not send, Try again | matching unavailable so uniqueness cannot be assumed |
| [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) | Banner Could not send, report kept on this screen | database write fails |

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-06 | Incident requires description 1–1,000 characters after trim and a location pin |
| D-07 | If GPS permission is denied, the citizen may place a pin manually |
| D-08 | A likely duplicate is an incident within 100 m and 24 h with normalised description similarity ≥0.85 |
| D-21 | API v1 surface: `POST /alerts`, `GET /alerts`, `GET /alerts/{id}`, `POST /missing-cases`, `POST /missing-cases/{id}/sightings`, `PATCH /cases/{id}/status`, `GET /review-queue`, `POST /review-queue/{id}/decisions`, `GET /cases/{id}/audit`, `GET /sla`, and partner-only `GET /integrations/v1/events` |
| D-22 | Authentication failure returns 401, insufficient scope 403, stale version 409, invalid input 422, rate limit 429 and transient upstream failure 503 |
| A-02 (assumption) | Client request timeout is 10 s for app-to-gateway calls. Longest single wait the baseline already accepts (AI timeout 10 s in D-09). Beyond it the app shows Retry instead of a spinner. |
| A-04 (assumption) | Idempotency keys are kept for 24 h. Equal to the duplicate window of D-08, so key replay and similarity matching cover the same period. |
| A-01 (assumption) | Duplicate-matching call limit is 3 s. Shorter than the 10 s client wait (A-02) and inside the 3 s submit-acknowledgement target of D-32, so a held submission still answers in time. |
| ST-03 | A state change and its audit entry commit in one transaction |

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 20 actions, 9 decisions, 10 end states, 41 edges |
| Branch minimums | 2 main, 3 alternative, 7 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
