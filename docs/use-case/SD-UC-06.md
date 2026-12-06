# SD-UC-06 — Update case status

> One sequence for UC-06. Requirement: FR-01-04, FR-04-03 · SYS-06. Activity: [AD-UC-06](../activity/AD-UC-06.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  actor OFC as Police officer or HPC staff (ACT-P2, ACT-G2)
  participant APP as CMP-01 iHanoi Mobile App
  participant GW as CMP-02 API Gateway
  participant BE as CMP-03 Alert Service
  participant DB as CMP-06 Database
  OFC->>APP: Choose In Progress or Resolved and confirm in the Confirm status change modal
  APP->>GW: PATCH /cases/{id}/status with expected version and idempotency key
  GW->>BE: Forward with active role, station scope and correlation ID
  break active role lacks permission or the case is outside the officer's scope
    BE-->>APP: 403 with no case detail
    Note over BE: Outcome - Denied, status unchanged
  end
  alt requested status equals the current status
    BE-->>APP: 200 with the current status and no new audit entry
    Note over BE: Outcome - Idempotent, no change
  else transition not allowed by ST-01
    BE-->>APP: 422 with the allowed transitions
    Note over BE: Outcome - Rejected, status unchanged
  else expected version older than the stored version
    BE-->>APP: 409 with the current state
    Note over BE: Outcome - Conflict, status unchanged
  else transition allowed and version current
    BE->>DB: Write the new status and its audit event in one transaction
    alt audit write or database fails
      DB-->>BE: Rollback of status and audit entry
      BE-->>APP: 503 retryable
      Note over BE: Outcome - Rolled back, old status remains
    else committed
      DB-->>BE: Committed
      BE-->>APP: 200 with the new status and timestamp
      opt new status is Resolved
        BE->>BE: Close sighting intake for this case
      end
      Note over BE: Outcome - Status updated and audited
    end
  end
```

## Participants

| Alias | Participant | Architecture reference |
| :---- | :---- | :---- |
| OFC | Police officer or HPC staff (ACT-P2, ACT-G2) | actor register, [w0-scope](../function-list/w0-scope.md) §6 |
| APP | CMP-01 iHanoi Mobile App | [architecture §3](../architecture/architecture.md#3-physical-design) |
| GW | CMP-02 API Gateway | [architecture §3](../architecture/architecture.md#3-physical-design) |
| BE | CMP-03 Alert Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| DB | CMP-06 Database | [architecture §3](../architecture/architecture.md#3-physical-design) |

## Trace and branches

- Fragments: 2 alt, 1 opt, 0 loop, 1 break. Guards: 2 main, 2 alternative, 4 exception.
- Requirement trace: FR-01-04, FR-04-03 → SYS-06 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-06 §3](../activity/AD-UC-06.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
