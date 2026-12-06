# SD-UC-01 — Submit incident report

> One sequence for UC-01. Requirement: FR-01-01, FR-02-01 · SYS-01, SYS-02. Activity: [AD-UC-01](../activity/AD-UC-01.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  actor CIT as Citizen (ACT-E1)
  participant APP as CMP-01 iHanoi Mobile App
  participant GW as CMP-02 API Gateway
  participant BE as CMP-03 Alert Service
  participant Q as CMP-04 Review and Delivery Queue
  participant DB as CMP-06 Database
  CIT->>APP: Enter description, location and optional media, then tap Send report
  opt GPS permission denied and the citizen places the pin by hand
    APP-->>CIT: Ask the citizen to drag the pin on the map
  end
  break no GPS fix and no pin, so the location is empty
    APP-->>CIT: Keep Send disabled and show the location error
    Note over CIT: Outcome - No request sent, form kept
  end
  break media is not JPEG, PNG or MP4, is over 10 MB, over 50 MB or 30 s for video, or more than 3 files
    APP-->>CIT: Reject the file before upload with a field error
    Note over CIT: Outcome - No request sent, form kept
  end
  break network lost before the acknowledgement arrives
    APP-->>CIT: Keep the form on the device and show Retry
    Note over CIT: Outcome - Form kept on device, nothing assumed saved
  end
  APP->>GW: POST /alerts with bearer token and idempotency key
  break bearer token missing, invalid or expired
    GW-->>APP: 401 with no case data
    Note over GW: Outcome - Request rejected, no record
  end
  GW->>BE: Forward the request with scope, active role and correlation ID
  break description empty after trim, or over 1,000 characters, or additional details over 500 characters
    BE-->>APP: 422 with field errors
    Note over BE: Outcome - Rejected, no record
  end
  break idempotency key already used by a stored report
    BE-->>APP: 200 with the original alert ID
    Note over BE: Outcome - Original ID returned, no new record
  end
  BE->>BE: Call UC-02 duplicate check
  alt likely duplicate within 100 m, 24 h and similarity 0.85 or more
    BE-->>APP: 200 with the existing alert ID, no new record
    Note over BE: Outcome - Duplicate notice, no new record
  else matching unavailable so uniqueness cannot be assumed
    BE-->>APP: 503 retryable, nothing saved
    Note over BE: Outcome - Submission held for retry, no record
  else no candidate qualifies so the report is unique
    BE->>BE: Treat the report as unique
    BE->>DB: Save report as Submitted with its creation audit event in one transaction
    alt database write fails
      DB-->>BE: Error, transaction rolled back
      BE-->>APP: 503 retryable, nothing saved
      Note over BE: Outcome - No record, entered data kept
    else saved
      DB-->>BE: New alert ID
      BE-->>APP: 201 with alert ID and status Submitted
      BE->>Q: Queue UC-08 routing job with the alert ID
      Note over BE: Outcome - Report stored as Submitted, ID returned, routing queued
    end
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

- Fragments: 2 alt, 1 opt, 0 loop, 6 break. Guards: 2 main, 3 alternative, 7 exception.
- Requirement trace: FR-01-01, FR-02-01 → SYS-01, SYS-02 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-01 §3](../activity/AD-UC-01.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
