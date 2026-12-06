# SD-UC-07 — AI classification and confidence scoring

> One sequence for UC-07. Requirement: FR-02-02 · SYS-07. Activity: [AD-UC-07](../activity/AD-UC-07.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  participant BE as CMP-03 Alert Service
  participant Q as CMP-04 Review and Delivery Queue
  participant AI as CMP-05 AI Service
  participant DB as CMP-06 Database
  break classification already stored for this report version
    BE-->>BE: Return the stored category and score
    Note over BE: Outcome - Stored result reused
  end
  BE->>AI: Classify the report, wait up to 10 s
  opt no answer within 10 s
    BE->>AI: Classify again, one immediate retry
  end
  alt still no answer after the retry
    BE->>DB: Record the failure and its provenance
    BE->>Q: Queue UC-17 review with reason AI unavailable
    Note over BE: Outcome - No auto route, report in review queue
  else answer has an unsupported category or a score outside 0 to 1 or not a number
    BE->>DB: Record the malformed answer
    BE->>Q: Queue UC-17 review with reason invalid AI result
    Note over BE: Outcome - No auto route, report in review queue
  else supported category and a score from 0 to 1
    AI-->>BE: Category, score and model version
    BE->>DB: Store category, score and provenance
    BE-->>BE: Return the result to UC-08
    Note over BE: Outcome - Valid result returned to UC-08
  end
```

## Participants

| Alias | Participant | Architecture reference |
| :---- | :---- | :---- |
| BE | CMP-03 Alert Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| Q | CMP-04 Review and Delivery Queue | [architecture §3](../architecture/architecture.md#3-physical-design) |
| AI | CMP-05 AI Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| DB | CMP-06 Database | [architecture §3](../architecture/architecture.md#3-physical-design) |

## Trace and branches

- Fragments: 1 alt, 1 opt, 0 loop, 1 break. Guards: 1 main, 1 alternative, 3 exception.
- Requirement trace: FR-02-02 → SYS-07 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-07 §3](../activity/AD-UC-07.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
