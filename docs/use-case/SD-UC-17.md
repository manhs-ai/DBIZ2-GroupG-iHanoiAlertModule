# SD-UC-17 — Human verification of a category

> One sequence for UC-17. Requirement: FR-02-05 · SYS-17. Activity: [AD-UC-17](../activity/AD-UC-17.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

UC-17 verifies an AI category. Delivery-failure and overdue Portal items in the broader HPC operator queue are resolved through [OC-02](../architecture/operational-closures.md#oc-02-operator-queue-closure); they cannot be approved as categories from this sequence.

```mermaid
sequenceDiagram
  actor RVW as HPC reviewer (ACT-G2)
  participant APP as CMP-01 iHanoi Mobile App
  participant GW as CMP-02 API Gateway
  participant BE as CMP-03 Alert Service
  participant Q as CMP-04 Review and Delivery Queue
  participant DB as CMP-06 Database
  opt queue item unattended for 2 h since the flag
    Q->>BE: Reassign to HPC_OPERATOR and mark overdue, report stays Submitted
  end
  RVW->>APP: Open a flagged report from the verification queue
  APP->>GW: GET /review-queue/{id} with bearer token
  GW->>BE: Forward with active role and correlation ID
  alt active role is not HPC_REVIEWER
    BE-->>APP: 403 with no case data
    Note over BE: Outcome - Denied
  else item already decided or no longer in the queue
    BE-->>APP: 404 and a refreshed queue
    Note over BE: Outcome - Queue refreshed
  else item is open and reviewable
    BE-->>APP: 200 with report, AI result and LGSP provenance
    RVW->>APP: Confirm the category or choose Cannot verify
    alt Cannot verify chosen with an empty reason
      APP-->>RVW: Show the field error and keep the form
      Note over APP: Outcome - No decision stored
    else Cannot verify chosen with a reason of 1 to 500 characters
      APP->>GW: POST /review-queue/{id}/decisions with the reason
      GW->>BE: Forward with expected version
      BE->>DB: Store the reason and audit it, report stays Submitted
      BE-->>APP: 200 pending reassignment
      Note over BE: Outcome - Stays Submitted in queue, no route
    else category confirmed
      APP->>GW: POST /review-queue/{id}/decisions with expected version
      GW->>BE: Forward with expected version
      alt version changed since the item was loaded
        BE-->>APP: 409 and a refreshed item
        Note over BE: Outcome - No routing, queue unchanged
      else database write fails
        BE-->>APP: 503 retryable
        Note over BE: Outcome - No routing
      else decision saved
        BE->>DB: Store reviewer, decision and audit event in one transaction
        BE-->>APP: 200 review receipt
        BE-->>BE: Return the verified category to UC-08
        Note over BE: Outcome - Verified category returned to UC-08
      end
    end
  end
```

## Participants

| Alias | Participant | Architecture reference |
| :---- | :---- | :---- |
| RVW | HPC reviewer (ACT-G2) | actor register, [w0-scope](../function-list/w0-scope.md) §6 |
| APP | CMP-01 iHanoi Mobile App | [architecture §3](../architecture/architecture.md#3-physical-design) |
| GW | CMP-02 API Gateway | [architecture §3](../architecture/architecture.md#3-physical-design) |
| BE | CMP-03 Alert Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| Q | CMP-04 Review and Delivery Queue | [architecture §3](../architecture/architecture.md#3-physical-design) |
| DB | CMP-06 Database | [architecture §3](../architecture/architecture.md#3-physical-design) |

## Trace and branches

- Fragments: 3 alt, 1 opt, 0 loop, 0 break. Guards: 3 main, 1 alternative, 6 exception.
- Requirement trace: FR-02-05 → SYS-17 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-17 §3](../activity/AD-UC-17.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
