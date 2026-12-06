# Activity Diagram: AD-UC-16 Manage integration and API access

> Generated from one flow model together with [SD-UC-16](../use-case/SD-UC-16.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-16` |
| Use case | `UC-16 Manage integration and API access` |
| Feature | `F-05 Platform Integration & Access` (W0 Table 2) |
| Priority | Must (W4 R1; W1 initial Must; FR-05-01, FR-05-02) |
| Primary actor | Technology Partners, e.g. Viettel (ACT-P1) |
| Owner | Owner E (Vân Thuỷ) |
| Lanes | Technology Partners (ACT-P1) · iHanoi Alert Module |
| Inputs | Context Diagram v3 (Technology Partners, Flow-05, Flow-06) · Use Case Diagram v3 (Technology Partners to UC-16) · Sequence: none exists for UC-16 (SQ-03 shows the API Gateway step, FR-05-01-INT) · Architecture/ADR: ADR-002 · W1 rows FR-05-01, FR-05-02 · W4 |
| Trigger | A technology partner calls an endpoint of the API v1 |
| Preconditions | The partner holds a credential with endpoint scopes |
| Success end state | Authenticated, authorised calls return a scoped response; every denial returns no case data |
| Failure end state(s) | 401, 403, 429, 422 and 503 follow D-22 and carry a stable code, a safe message and a correlation ID |
| FRs covered | `FR-05-01`, `FR-05-02` · system requirement SYS-16 |
| Business rules applied | BR-10 partners must be authenticated before the module exposes integration endpoints (FR-05-01); BR-05 role-based access (FR-05-02) |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner E (Vân Thuỷ) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["Technology Partners (ACT-P1)"]
    start(( ))
    a1["Call GET /integrations/v1/events with a credential"]
    a3["429 with Retry-After and no case data"]
    a6["401 with no case data"]
    a9["403 with no case data"]
    a15["503 retryable"]
    a18["422 with field codes"]
    a21["200 with an empty list"]
    a24["200 with the scoped response"]
  end
  subgraph L1["iHanoi Alert Module"]
    d2{"Gateway checks?"}
    a4["Audit the security event"]
    e5(["Outcome: Throttled, no data"])
    a7["Audit the security event"]
    e8(["Outcome: Rejected, no data"])
    a10["Audit the security event"]
    e11(["Outcome: Denied, no data"])
    a12["Forward the scoped request with correlation ID"]
    d13{"Backend result?"}
    a14["Error without sensitive detail"]
    e16(["Outcome: Retryable error"])
    a17["Validation error"]
    e19(["Outcome: Rejected, no data"])
    a20["Empty scoped list"]
    e22(["Outcome: Empty list delivered"])
    a23["Scoped response"]
    e25(["Outcome: Scoped data delivered"])
  end
  start --> a1
  a1 --> d2
  d2 -->|"more than 60 calls in one minute from this credential"| a3
  a3 --> a4
  a4 --> e5
  d2 -->|"credential missing, invalid or expired"| a6
  a6 --> a7
  a7 --> e8
  d2 -->|"endpoint scope or active role is insufficient"| a9
  a9 --> a10
  a10 --> e11
  d2 -->|"credential valid and scope sufficient"| a12
  a12 --> d13
  d13 -->|"backend unavailable"| a14
  a14 --> a15
  a15 --> e16
  d13 -->|"input is invalid"| a17
  a17 --> a18
  a18 --> e19
  d13 -->|"no event matches the filter"| a20
  a20 --> a21
  a21 --> e22
  d13 -->|"request processed"| a23
  a23 --> a24
  a24 --> e25
  classDef final stroke-width:3px
  class e5,e8,e11,e16,e19,e22,e25 final
```

Main flow (all decisions take their main branch):

1. Call GET /integrations/v1/events with a credential
2. Forward the scoped request with correlation ID
3. Scoped response
4. 200 with the scoped response
5. Outcome: Scoped data delivered

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| a1 | action | Technology Partners (ACT-P1) | Call GET /integrations/v1/events with a credential | FR-05-01, FR-05-02 |
| d2 | decision | iHanoi Alert Module | Gateway checks? | D-21, AT-13, D-22 |
| a3 | action | Technology Partners (ACT-P1) | 429 with Retry-After and no case data | FR-05-01, FR-05-02 |
| a4 | action | iHanoi Alert Module | Audit the security event | FR-05-01, FR-05-02, FR-04-03 |
| e5 | end | iHanoi Alert Module | Outcome: Throttled, no data | SYS-16 |
| a6 | action | Technology Partners (ACT-P1) | 401 with no case data | FR-05-01, FR-05-02 |
| a7 | action | iHanoi Alert Module | Audit the security event | FR-05-01, FR-05-02, FR-04-03 |
| e8 | end | iHanoi Alert Module | Outcome: Rejected, no data | SYS-16 |
| a9 | action | Technology Partners (ACT-P1) | 403 with no case data | FR-05-01, FR-05-02 |
| a10 | action | iHanoi Alert Module | Audit the security event | FR-05-01, FR-05-02, FR-04-03 |
| e11 | end | iHanoi Alert Module | Outcome: Denied, no data | SYS-16 |
| a12 | action | iHanoi Alert Module | Forward the scoped request with correlation ID | FR-05-01, FR-05-02 |
| d13 | decision | iHanoi Alert Module | Backend result? | D-21, A-23, D-22 |
| a14 | action | iHanoi Alert Module | Error without sensitive detail | FR-05-01, FR-05-02 |
| a15 | action | Technology Partners (ACT-P1) | 503 retryable | FR-05-01, FR-05-02 |
| e16 | end | iHanoi Alert Module | Outcome: Retryable error | SYS-16 |
| a17 | action | iHanoi Alert Module | Validation error | FR-05-01, FR-05-02 |
| a18 | action | Technology Partners (ACT-P1) | 422 with field codes | FR-05-01, FR-05-02 |
| e19 | end | iHanoi Alert Module | Outcome: Rejected, no data | SYS-16 |
| a20 | action | iHanoi Alert Module | Empty scoped list | FR-05-01, FR-05-02 |
| a21 | action | Technology Partners (ACT-P1) | 200 with an empty list | FR-05-01, FR-05-02 |
| e22 | end | iHanoi Alert Module | Outcome: Empty list delivered | SYS-16 |
| a23 | action | iHanoi Alert Module | Scoped response | FR-05-01, FR-05-02 |
| a24 | action | Technology Partners (ACT-P1) | 200 with the scoped response | FR-05-01, FR-05-02 |
| e25 | end | iHanoi Alert Module | Outcome: Scoped data delivered | SYS-16 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 2 main, 1 alternative and 5 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Exception | more than 60 calls in one minute from this credential | 61st call in a minute | Throttled, no data | D-22 |
| Exception | credential missing, invalid or expired | Expired credential | Rejected, no data | D-22 |
| Exception | endpoint scope or active role is insufficient | Credential without events scope | Denied, no data | D-21, AT-13 |
| Main | credential valid and scope sufficient | 60th call in the minute | continues with the next step | D-21, D-22 |
| Exception | backend unavailable | 503 from the backend | Retryable error | D-22 |
| Exception | input is invalid | Unknown filter value | Rejected, no data | D-22 |
| Alternative | no event matches the filter | Filter with zero matches | Empty list delivered | D-21, A-23 |
| Main | request processed | Scoped events returned | Scoped data delivered | D-21 |

## 4. Object states used

Case: read only for partners. The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

None. This use case is a system step or an API (see [screen-list](../external-design/screen-list.md), use cases without a screen).

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-21 | API v1 surface: `POST /alerts`, `GET /alerts`, `GET /alerts/{id}`, `POST /missing-cases`, `POST /missing-cases/{id}/sightings`, `PATCH /cases/{id}/status`, `GET /review-queue`, `POST /review-queue/{id}/decisions`, `GET /cases/{id}/audit`, `GET /sla`, and partner-only `GET /integrations/v1/events` |
| D-22 | Authentication failure returns 401, insufficient scope 403, stale version 409, invalid input 422, rate limit 429 and transient upstream failure 503 |
| A-23 (assumption) | A partner request that matches no event returns 200 with an empty list. An empty result is not an error. A 404 would tell one credential whether a record exists that it may not read. |

Acceptance cases from the baseline: AT-13 (see [design-baseline](../architecture/design-baseline.md) section F).

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 16 actions, 2 decisions, 7 end states, 26 edges |
| Branch minimums | 2 main, 1 alternative, 5 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
