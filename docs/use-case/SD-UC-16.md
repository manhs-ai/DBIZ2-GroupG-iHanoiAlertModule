# SD-UC-16 — Manage integration and API access

> One sequence for UC-16. Requirement: FR-05-01, FR-05-02 · SYS-16. Activity: [AD-UC-16](../activity/AD-UC-16.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  actor PTN as Technology partner (ACT-P1)
  participant GW as CMP-02 API Gateway
  participant BE as CMP-03 Alert Service
  PTN->>GW: Call GET /integrations/v1/events with a credential
  alt more than 60 calls in one minute from this credential
    GW-->>PTN: 429 with Retry-After and no case data
    GW->>GW: Audit the security event
    Note over GW: Outcome - Throttled, no data
  else credential missing, invalid or expired
    GW-->>PTN: 401 with no case data
    GW->>GW: Audit the security event
    Note over GW: Outcome - Rejected, no data
  else endpoint scope or active role is insufficient
    GW-->>PTN: 403 with no case data
    GW->>GW: Audit the security event
    Note over GW: Outcome - Denied, no data
  else credential valid and scope sufficient
    GW->>BE: Forward the scoped request with correlation ID
    alt backend unavailable
      BE-->>GW: Error without sensitive detail
      GW-->>PTN: 503 retryable
      Note over GW: Outcome - Retryable error
    else input is invalid
      BE-->>GW: Validation error
      GW-->>PTN: 422 with field codes
      Note over GW: Outcome - Rejected, no data
    else no event matches the filter
      BE-->>GW: Empty scoped list
      GW-->>PTN: 200 with an empty list
      Note over GW: Outcome - Empty list delivered
    else request processed
      BE-->>GW: Scoped response
      GW-->>PTN: 200 with the scoped response
      Note over GW: Outcome - Scoped data delivered
    end
  end
```

## Participants

| Alias | Participant | Architecture reference |
| :---- | :---- | :---- |
| PTN | Technology partner (ACT-P1) | actor register, [w0-scope](../function-list/w0-scope.md) §6 |
| GW | CMP-02 API Gateway | [architecture §3](../architecture/architecture.md#3-physical-design) |
| BE | CMP-03 Alert Service | [architecture §3](../architecture/architecture.md#3-physical-design) |

## Trace and branches

- Fragments: 2 alt, 0 opt, 0 loop, 0 break. Guards: 2 main, 1 alternative, 5 exception.
- Requirement trace: FR-05-01, FR-05-02 → SYS-16 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-16 §3](../activity/AD-UC-16.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
