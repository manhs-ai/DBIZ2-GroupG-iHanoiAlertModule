# SD-UC-08 — Smart routing to the responsible agency

> One sequence for UC-08. Requirement: FR-02-03, FR-02-04, FR-02-05 · SYS-08. Activity: [AD-UC-08](../activity/AD-UC-08.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  participant BE as CMP-03 Alert Service
  participant Q as CMP-04 Review and Delivery Queue
  participant DB as CMP-06 Database
  participant HP as CMP-09 Hanoi Portal
  BE->>BE: Call UC-07 for category and score
  break UC-07 returned no valid result
    BE->>Q: Report already queued by UC-07 for UC-17
    Note over BE: Outcome - In review queue, Submitted
  end
  alt score above 0.90 and the directory matches an agency
    BE->>BE: Call UC-09 auto route
    Note over BE: Outcome - UC-09 delivers and sets Routed
  else score above 0.90 but no agency matches
    BE->>Q: Queue UC-17 review with reason no agency match
    Note over BE: Outcome - In review queue, Submitted
  else score 0.90 or lower
    BE->>BE: Call UC-13 LGSP cross-check
    alt LGSP confirms the category
      BE->>BE: Take the confirmed category
      BE->>HP: Send the report to Hanoi Portal with a delivery ID
      loop no acknowledgement and fewer than 4 attempts were made
        BE->>HP: Resend with the same delivery ID after 1, 5 or 15 min
      end
      alt no acknowledgement after 4 attempts
        BE->>Q: Move the item to the HPC operator queue
        Note over BE: Outcome - Submitted in operator queue, never Routed
      else Portal acknowledges with delivery ID, receiver ID and time
        HP-->>BE: Acknowledgement
        BE->>DB: Set Routed and write the audit event in one transaction
        alt no classification result within 24 h
          BE->>Q: Create an overdue item for the HPC operator, no agency is guessed
          Note over BE: Outcome - Routed, overdue operator item
        else classification result with the same delivery ID within 24 h
          HP-->>BE: Category, agency and delivery ID
          BE->>DB: Store the mapping and audit it
          Note over BE: Outcome - Routed, mapping stored
        end
      end
    else unconfirmed, stale, timed out or LGSP not deployed
      BE->>Q: UC-13 has handed the report to UC-17 for review
      alt reviewer chooses Cannot verify
        Note over BE: Outcome - Submitted in queue, no route
      else reviewer confirms the category
        BE->>BE: Take the verified category
        BE->>HP: Send the report to Hanoi Portal with a delivery ID
        loop no acknowledgement and fewer than 4 attempts were made
          BE->>HP: Resend with the same delivery ID after 1, 5 or 15 min
        end
        alt no acknowledgement after 4 attempts
          BE->>Q: Move the item to the HPC operator queue
          Note over BE: Outcome - Submitted in operator queue, never Routed
        else Portal acknowledges with delivery ID, receiver ID and time
          HP-->>BE: Acknowledgement
          BE->>DB: Set Routed and write the audit event in one transaction
          alt no classification result within 24 h
            BE->>Q: Create an overdue item for the HPC operator, no agency is guessed
            Note over BE: Outcome - Routed, overdue operator item
          else classification result with the same delivery ID within 24 h
            HP-->>BE: Category, agency and delivery ID
            BE->>DB: Store the mapping and audit it
            Note over BE: Outcome - Routed, mapping stored
          end
        end
      end
    end
  end
```

## Participants

| Alias | Participant | Architecture reference |
| :---- | :---- | :---- |
| BE | CMP-03 Alert Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| Q | CMP-04 Review and Delivery Queue | [architecture §3](../architecture/architecture.md#3-physical-design) |
| DB | CMP-06 Database | [architecture §3](../architecture/architecture.md#3-physical-design) |
| HP | CMP-09 Hanoi Portal | [architecture §3](../architecture/architecture.md#3-physical-design) |

## Trace and branches

- Fragments: 5 alt, 0 opt, 1 loop, 1 break. Guards: 3 main, 3 alternative, 7 exception.
- Requirement trace: FR-02-03, FR-02-04, FR-02-05 → SYS-08 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-08 §3](../activity/AD-UC-08.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
