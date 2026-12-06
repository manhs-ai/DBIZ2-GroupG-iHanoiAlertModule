# SD-UC-11 — Sighting assistance

> One sequence for UC-11. Requirement: FR-01-05 · SYS-11. Activity: [AD-UC-11](../activity/AD-UC-11.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  actor CIT as Citizen (ACT-E1)
  participant APP as CMP-01 iHanoi Mobile App
  participant GW as CMP-02 API Gateway
  participant BE as CMP-03 Alert Service
  participant DB as CMP-06 Database
  CIT->>APP: Enter a sighting with description and pin for the case
  break description empty after trim or over 500 characters, or pin missing
    APP-->>CIT: Show the field error and keep the form
    Note over APP: Outcome - No request sent
  end
  APP->>GW: POST /missing-cases/{id}/sightings with idempotency key and expected case version
  break bearer token missing, invalid or expired
    GW-->>APP: 401 with no case data
    Note over GW: Outcome - Rejected
  end
  GW->>BE: Forward with scope and correlation ID
  BE->>DB: Check the case status, approval and the idempotency key
  alt case is Resolved, unknown or not approved for public notice
    BE-->>APP: 404 with the same message for every reason
    Note over BE: Outcome - No sighting created
  else same idempotency key already stored
    BE-->>APP: 200 with the existing sighting receipt
    Note over BE: Outcome - Existing receipt returned
  else case version changed since the form opened
    BE-->>APP: 409, no sighting stored
    Note over BE: Outcome - Conflict, no sighting
  else case is Submitted or In Progress, key is new, version is current
    BE->>DB: Link the private sighting to the case
    BE-->>APP: 201 with the sighting receipt
    Note over BE: Outcome - Private sighting stored, reporter hidden from other citizens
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

- Fragments: 1 alt, 0 opt, 0 loop, 2 break. Guards: 1 main, 1 alternative, 4 exception.
- Requirement trace: FR-01-05 → SYS-11 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-11 §3](../activity/AD-UC-11.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
