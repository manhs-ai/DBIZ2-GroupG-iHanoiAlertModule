# SD-UC-13 — LGSP cross-verification

> One sequence for UC-13. Requirement: FR-02-04 · SYS-13. Activity: [AD-UC-13](../activity/AD-UC-13.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  participant BE as CMP-03 Alert Service
  participant Q as CMP-04 Review and Delivery Queue
  participant LGSP as CMP-08 LGSP
  break cross-check is not deployed in this release
    BE->>Q: Return unconfirmed reason not deployed and hand the report to UC-17
    Note over BE: Outcome - Unconfirmed, review queue
  end
  BE->>LGSP: Query the local snapshot for evidence of the category, limit 5 s
  alt snapshot is missing or older than 26 h
    BE->>Q: Return unconfirmed with snapshot age and hand the report to UC-17
    Note over BE: Outcome - Unconfirmed, review queue
  else no answer within 5 s or lookup error
    BE->>Q: Return unconfirmed reason timeout and hand the report to UC-17
    Note over BE: Outcome - Unconfirmed, review queue
  else evidence contradicts or does not support the category
    LGSP-->>BE: Evidence that does not support the category
    BE->>Q: Return unconfirmed with evidence and hand the report to UC-17
    Note over BE: Outcome - Unconfirmed, review queue
  else evidence supports the category
    LGSP-->>BE: Confirmed with source, version and snapshot age
    Note over BE: Outcome - Confirmed, returned to UC-08
  end
```

## Participants

| Alias | Participant | Architecture reference |
| :---- | :---- | :---- |
| BE | CMP-03 Alert Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| Q | CMP-04 Review and Delivery Queue | [architecture §3](../architecture/architecture.md#3-physical-design) |
| LGSP | CMP-08 LGSP | [architecture §3](../architecture/architecture.md#3-physical-design) |

## Trace and branches

- Fragments: 1 alt, 0 opt, 0 loop, 1 break. Guards: 1 main, 1 alternative, 3 exception.
- Requirement trace: FR-02-04 → SYS-13 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-13 §3](../activity/AD-UC-13.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
