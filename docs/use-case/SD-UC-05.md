# SD-UC-05 — Report missing person, pet or asset

> One sequence for UC-05. Requirement: FR-01-03 · SYS-05. Activity: [AD-UC-05](../activity/AD-UC-05.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  actor CIT as Citizen (ACT-E1)
  participant APP as CMP-01 iHanoi Mobile App
  participant GW as CMP-02 API Gateway
  participant BE as CMP-03 Alert Service
  participant Q as CMP-04 Review and Delivery Queue
  participant DB as CMP-06 Database
  CIT->>APP: Choose Person, Pet or Asset, enter details and the last-known location
  break kind not chosen, or description empty after trim or over 1,000 characters, or last-known pin missing
    APP-->>CIT: Show the field error and keep the form
    Note over APP: Outcome - No request sent, form kept
  end
  break media unsupported, over the size limit or more than 3 files
    APP-->>CIT: Reject the file before upload
    Note over APP: Outcome - No request sent, form kept
  end
  break network lost before the acknowledgement arrives
    APP-->>CIT: Keep the form on the device and show Retry
    Note over APP: Outcome - Form kept on device
  end
  APP->>GW: POST /missing-cases with bearer token and idempotency key
  break bearer token missing, invalid or expired
    GW-->>APP: 401 with no case data
    Note over GW: Outcome - Rejected, no case
  end
  GW->>BE: Forward with scope and correlation ID
  break idempotency key already used by a stored case
    BE-->>APP: 200 with the original case ID
    Note over BE: Outcome - Original case ID returned
  end
  BE->>DB: Save the case as Submitted with its creation audit event in one transaction
  alt database write fails
    BE-->>APP: 503 retryable, nothing saved
    Note over BE: Outcome - No case, form kept
  else saved
    DB-->>BE: New case ID
    BE->>Q: Queue the UC-10 police notice with an idempotency key
    BE-->>APP: 201 with case ID and status Submitted
    Note over BE: Outcome - Case stored as Submitted, police notice queued
  end
```

## Participants

| Alias | Participant | Architecture reference |
| :---- | :---- | :---- |
| CIT | Citizen (ACT-E1) | actor register, [w0-scope](../function-list/w0-scope.md) §6 |
| APP | CMP-01 iHanoi Mobile App | [architecture §3](../architecture/architecture.md#3-physical-design) |
| GW | CMP-02 API Gateway | [architecture §3](../architecture/architecture.md#3-physical-design) |
| BE | CMP-03 Alert Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| Q | CMP-04 Review and Delivery Queue | [architecture §3](../architecture/architecture.md#3-physical-design) |
| DB | CMP-06 Database | [architecture §3](../architecture/architecture.md#3-physical-design) |

## Trace and branches

- Fragments: 1 alt, 0 opt, 0 loop, 5 break. Guards: 1 main, 1 alternative, 5 exception.
- Requirement trace: FR-01-03 → SYS-05 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-05 §3](../activity/AD-UC-05.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
