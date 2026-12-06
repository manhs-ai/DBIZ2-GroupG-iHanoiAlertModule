# SD-UC-09 — Auto-route report to the agency

> One sequence for UC-09. Requirement: FR-02-03, FR-04-03 · SYS-09. Activity: [AD-UC-09](../activity/AD-UC-09.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  participant BE as CMP-03 Alert Service
  participant Q as CMP-04 Review and Delivery Queue
  participant DB as CMP-06 Database
  participant DIR as CMP-10 Agency and Station Directory
  participant AGY as CMP-11 Responsible agency endpoint
  BE->>DIR: Look up the agency by category and geographic service area
  break no active agency for the category and area
    BE->>Q: Queue UC-17 review with reason no agency match
    Note over BE: Outcome - In review queue, Submitted
  end
  BE->>AGY: Deliver the report with a delivery ID
  loop no acknowledgement and fewer than 4 attempts were made
    BE->>AGY: Resend with the same delivery ID after 1, 5 or 15 min
  end
  alt agency explicitly rejects the delivery
    AGY-->>BE: Rejection with reason
    BE->>Q: Queue UC-17 review with the rejection reason
    Note over BE: Outcome - In review queue, Submitted
  else no acknowledgement after 4 attempts
    BE->>Q: Move the item to the HPC operator queue
    opt late acknowledgement with the same delivery ID arrives
      AGY-->>BE: Late acknowledgement
      BE->>DB: Apply Routed once with its audit event
    end
    Note over BE: Outcome - Operator queue, Routed only if acknowledged
  else agency acknowledges with delivery ID, receiver ID and time
    AGY-->>BE: Acknowledgement
    BE->>DB: Set Routed and write the audit event in one transaction
    opt public_alert_approved is true
      BE->>BE: Call UC-04 geofenced alert
    end
    Note over BE: Outcome - Report Routed and audited
  end
```

## Participants

| Alias | Participant | Architecture reference |
| :---- | :---- | :---- |
| BE | CMP-03 Alert Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| Q | CMP-04 Review and Delivery Queue | [architecture §3](../architecture/architecture.md#3-physical-design) |
| DB | CMP-06 Database | [architecture §3](../architecture/architecture.md#3-physical-design) |
| DIR | CMP-10 Agency and Station Directory | [architecture §3](../architecture/architecture.md#3-physical-design) |
| AGY | CMP-11 Responsible agency endpoint | [architecture §3](../architecture/architecture.md#3-physical-design) |

## Trace and branches

- Fragments: 1 alt, 2 opt, 1 loop, 1 break. Guards: 1 main, 2 alternative, 4 exception.
- Requirement trace: FR-02-03, FR-04-03 → SYS-09 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-09 §3](../activity/AD-UC-09.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
