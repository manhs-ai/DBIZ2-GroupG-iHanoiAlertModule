# SD-UC-03 — Track report status

> One sequence for UC-03. Requirement: FR-01-02 · SYS-03. Activity: [AD-UC-03](../activity/AD-UC-03.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  actor CIT as Citizen (ACT-E1)
  participant APP as CMP-01 iHanoi Mobile App
  participant GW as CMP-02 API Gateway
  participant BE as CMP-03 Alert Service
  participant DB as CMP-06 Database
  CIT->>APP: Open My reports or one report ID
  APP->>GW: GET /alerts or GET /alerts/{id} with bearer token
  break bearer token missing, invalid or expired
    GW-->>APP: 401 with no case data
    Note over GW: Outcome - Rejected, no data
  end
  GW->>BE: Forward with citizen identity and correlation ID
  BE->>DB: Read the reports owned by this citizen
  alt backend or database unavailable or no answer within 10 s
    BE-->>APP: 503 retryable
    APP-->>CIT: Show the retry banner and no stale status
    Note over APP: Outcome - Retry offered, nothing shown as current
  else ID unknown or owned by another citizen
    BE-->>APP: Same not-available response for both cases
    Note over APP: Outcome - Not available, no private data
  else citizen owns no report
    BE-->>APP: 200 with an empty list
    APP-->>CIT: Show the empty state and the next action
    Note over APP: Outcome - Empty list shown
  else citizen owns one or more reports
    DB-->>BE: Status and timeline of each report
    BE-->>APP: 200 with status and timeline
    opt a listed item is a missing case
      APP-->>CIT: Show the case-kind badge next to the status
    end
    APP-->>CIT: Show the status steps of the chosen report
    Note over APP: Outcome - Own reports shown with current status
  end
```

## Participants

| Alias | Participant | Architecture reference |
| :---- | :---- | :---- |
| CIT | Citizen (ACT-E1) | actor register, [w0-scope](../function-list/w0-scope.md) §6 |
| APP | CMP-01 iHanoi Mobile App | [architecture §3](../architecture/architecture.md#3-physical-design) |
| GW | CMP-02 API Gateway | [architecture §3](../architecture/architecture.md#3-physical-design) |
| BE | CMP-03 Alert Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| DB | CMP-06 Database | [architecture §3](../architecture/architecture.md#3-physical-design) |

## Trace and branches

- Fragments: 1 alt, 1 opt, 0 loop, 1 break. Guards: 1 main, 2 alternative, 3 exception.
- Requirement trace: FR-01-02 → SYS-03 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-03 §3](../activity/AD-UC-03.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
