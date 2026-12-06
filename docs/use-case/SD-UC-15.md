# SD-UC-15 — Audit trail (record and view)

> One sequence for UC-15. Requirement: FR-04-03, FR-05-02 · SYS-15. Activity: [AD-UC-15](../activity/AD-UC-15.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  actor HPC as HPC staff (ACT-G2)
  participant APP as CMP-01 iHanoi Mobile App
  participant GW as CMP-02 API Gateway
  participant BE as CMP-03 Alert Service
  participant DB as CMP-06 Database
  alt state change event from another UC
    BE->>DB: Write the state change and its audit event in one transaction
    alt audit write fails
      DB-->>BE: Rollback of the state change
      BE-->>BE: Reject the change as retryable
      Note over BE: Outcome - State unchanged, no event
    else audit write succeeds
      DB-->>BE: Event ID
      Note over BE: Outcome - Event stored
    end
  else HPC staff request the audit history of a case
    HPC->>APP: Open the audit trail of a case
    APP->>GW: GET /cases/{id}/audit with bearer token
    GW->>BE: Forward with active role and correlation ID
    alt role is not HPC_OPERATOR or HPC_AUDITOR
      BE->>DB: Record the access-denial security event
      BE-->>APP: 403 with no events
      Note over BE: Outcome - Denied, no events
    else case does not exist
      BE-->>APP: 404 not available
      Note over BE: Outcome - Not available
    else role allowed and case exists
      BE->>DB: Read the ordered, immutable events
      opt more than 50 events
        BE->>BE: Return the first 50 events and a cursor
      end
      BE-->>APP: 200 with the audit timeline
      Note over BE: Outcome - Audit timeline shown, read only
    end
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

- Fragments: 3 alt, 1 opt, 0 loop, 0 break. Guards: 3 main, 2 alternative, 3 exception.
- Requirement trace: FR-04-03, FR-05-02 → SYS-15 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-15 §3](../activity/AD-UC-15.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
