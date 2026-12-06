# SD-UC-04 — Geofenced alert

> One sequence for UC-04. Requirement: FR-03-01 · SYS-04. Activity: [AD-UC-04](../activity/AD-UC-04.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

The approval flag is set by the scoped HPC action in [OC-01](../architecture/operational-closures.md#oc-01-approval-and-publication). This sequence starts at publication; it does not assume that routing automatically grants public approval.

```mermaid
sequenceDiagram
  actor NCIT as Nearby citizen (ACT-E1)
  participant BE as CMP-03 Alert Service
  participant DB as CMP-06 Database
  participant NS as CMP-07 Notification Service
  BE->>BE: Check that the report is Routed and public_alert_approved is true
  break report not Routed or public_alert_approved is false
    BE->>DB: Audit the suppression reason
    Note over BE: Outcome - No public alert sent
  end
  BE->>BE: Build the redacted payload: category, neighbourhood area, time, guidance
  break payload still contains exact GPS, name, contact or private media
    BE->>DB: Audit the redaction failure
    Note over BE: Outcome - No public alert sent
  end
  BE->>NS: Resolve recipients within 1 km of the pin with alert preference on
  opt recipient denied location permission or turned alerts off
    NS->>NS: Skip that recipient, the alert stays readable by link
  end
  alt no eligible recipient within 1 km
    NS-->>BE: Zero-delivery result recorded as success
    Note over NS: Outcome - Zero delivery recorded
  else at least one eligible recipient within 1 km
    NS->>NCIT: Push the redacted alert
    loop push fails and fewer than 4 attempts were made
      NS->>NS: Retry the same notification ID after 1, 5 or 15 min
    end
    alt all 4 attempts failed
      NS-->>BE: Mark delivery pending for operators
      Note over NS: Outcome - Delivery pending, case unchanged
    else push delivered
      NS-->>BE: Receipt recorded
      Note over NS: Outcome - Redacted alert delivered
    end
  end
```

## Participants

| Alias | Participant | Architecture reference |
| :---- | :---- | :---- |
| NCIT | Nearby citizen (ACT-E1) | actor register, [w0-scope](../function-list/w0-scope.md) §6 |
| BE | CMP-03 Alert Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| DB | CMP-06 Database | [architecture §3](../architecture/architecture.md#3-physical-design) |
| NS | CMP-07 Notification Service | [architecture §3](../architecture/architecture.md#3-physical-design) |

## Trace and branches

- Fragments: 2 alt, 1 opt, 1 loop, 2 break. Guards: 2 main, 2 alternative, 4 exception.
- Requirement trace: FR-03-01 → SYS-04 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-04 §3](../activity/AD-UC-04.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
