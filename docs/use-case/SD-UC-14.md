# SD-UC-14 — SLA dashboard

> One sequence for UC-14. Requirement: FR-04-02 · SYS-14. Activity: [AD-UC-14](../activity/AD-UC-14.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  actor HPC as HPC staff (ACT-G2)
  participant APP as CMP-01 iHanoi Mobile App
  participant GW as CMP-02 API Gateway
  participant BE as CMP-03 Alert Service
  participant DB as CMP-06 Database
  HPC->>APP: Open the dashboard and choose the filters
  APP->>GW: GET /sla with bearer token and filters
  GW->>BE: Forward with active role and scope
  break role is not HPC_OPERATOR or HPC_AUDITOR
    BE-->>APP: 403 with no data
    Note over BE: Outcome - Denied, no data
  end
  BE->>DB: Read creation, routing and resolution times
  alt source unavailable or no answer within 10 s
    BE-->>APP: 503 retryable
    Note over BE: Outcome - Retry offered
  else no records match the filters
    BE-->>APP: 200 with an empty result
    Note over BE: Outcome - Empty state shown
  else SLA threshold configuration is missing
    BE-->>APP: 200 with durations and threshold unavailable
    Note over BE: Outcome - Durations shown without breach
  else records and thresholds present
    BE->>BE: Compute elapsed times against 2 h and 24 h
    opt elapsed time is greater than the threshold
      BE->>BE: Add the breach label to that row
    end
    BE-->>APP: 200 with durations and breach labels
    Note over BE: Outcome - Dashboard shown
  end
```

## Participants

| Alias | Participant | Architecture reference |
| :---- | :---- | :---- |
| HPC | HPC staff (ACT-G2) | actor register, [w0-scope](../function-list/w0-scope.md) §6 |
| APP | CMP-01 iHanoi Mobile App | [architecture §3](../architecture/architecture.md#3-physical-design) |
| GW | CMP-02 API Gateway | [architecture §3](../architecture/architecture.md#3-physical-design) |
| BE | CMP-03 Alert Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| DB | CMP-06 Database | [architecture §3](../architecture/architecture.md#3-physical-design) |

## Trace and branches

- Fragments: 1 alt, 1 opt, 0 loop, 1 break. Guards: 1 main, 2 alternative, 3 exception.
- Requirement trace: FR-04-02 → SYS-14 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-14 §3](../activity/AD-UC-14.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
