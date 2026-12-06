# SD-UC-10 — Notify the nearest police station

> One sequence for UC-10. Requirement: FR-03-02 · SYS-10. Activity: [AD-UC-10](../activity/AD-UC-10.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  actor POL as Police station (ACT-P2)
  participant BE as CMP-03 Alert Service
  participant Q as CMP-04 Review and Delivery Queue
  participant NS as CMP-07 Notification Service
  participant DIR as CMP-10 Agency and Station Directory
  break ordinary incident with police_required false
    Note over BE: Outcome - No police notice
  end
  BE->>DIR: Find the nearest active station by Haversine distance from the case pin
  break case pin missing or no active station has coordinates
    BE->>Q: Send the case to the HPC operator queue
    Note over BE: Outcome - Case saved, operator queue
  end
  opt two stations have equal distance
    BE->>BE: Choose the lower station ID and record the directory version
  end
  BE->>NS: Send an idempotent notice, in-app and push
  NS->>POL: In-app notice and push prompt
  loop no in-app receipt and fewer than 4 attempts were made
    NS->>POL: Resend the same notice ID after 1, 5 or 15 min
  end
  alt no in-app receipt after 4 attempts
    NS-->>BE: Pending retry, delivery not claimed
    BE->>Q: Escalate to the HPC operator queue
    Note over BE: Outcome - Pending, operator notified
  else in-app receipt received
    POL-->>NS: In-app receipt
    NS-->>BE: Receipt and timestamp stored
    opt push provider failed but the in-app receipt exists
      NS->>NS: Retry only the push, the case stays delivered
    end
    Note over BE: Outcome - Notice delivered to the nearest station
  end
```

## Participants

| Alias | Participant | Architecture reference |
| :---- | :---- | :---- |
| POL | Police station (ACT-P2) | actor register, [w0-scope](../function-list/w0-scope.md) §6 |
| BE | CMP-03 Alert Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| Q | CMP-04 Review and Delivery Queue | [architecture §3](../architecture/architecture.md#3-physical-design) |
| NS | CMP-07 Notification Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| DIR | CMP-10 Agency and Station Directory | [architecture §3](../architecture/architecture.md#3-physical-design) |

## Trace and branches

- Fragments: 1 alt, 2 opt, 1 loop, 2 break. Guards: 1 main, 3 alternative, 3 exception.
- Requirement trace: FR-03-02 → SYS-10 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-10 §3](../activity/AD-UC-10.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
