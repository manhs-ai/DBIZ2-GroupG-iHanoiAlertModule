# SD-UC-02 — Duplicate detection

> One sequence for UC-02. Requirement: FR-02-01 · SYS-02. Activity: [AD-UC-02](../activity/AD-UC-02.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  participant BE as CMP-03 Alert Service
  participant DB as CMP-06 Database
  BE->>BE: Read idempotency key, location, time and normalised description
  break idempotency key already stored
    BE-->>BE: Return the original alert ID
    Note over BE: Outcome - Duplicate by key, original ID
  end
  BE->>DB: Query reports within 100 m and 24 h of the candidate, boundaries inclusive
  alt query fails or exceeds 3 s
    BE-->>BE: Return undetermined, the caller must retry
    Note over BE: Outcome - Undetermined, uniqueness never assumed
  else one or more candidates within 100 m and 24 h with similarity 0.85 or more
    opt more than one candidate qualifies
      BE->>BE: Select the oldest qualifying report
    end
    BE-->>BE: Return the existing alert ID, no create
    Note over BE: Outcome - Duplicate found, existing ID returned
  else no candidate qualifies
    BE-->>BE: Return unique, the caller may create
    Note over BE: Outcome - Unique, the caller may create
  end
```

## Participants

| Alias | Participant | Architecture reference |
| :---- | :---- | :---- |
| BE | CMP-03 Alert Service | [architecture §3](../architecture/architecture.md#3-physical-design) |
| DB | CMP-06 Database | [architecture §3](../architecture/architecture.md#3-physical-design) |

## Trace and branches

- Fragments: 1 alt, 1 opt, 0 loop, 1 break. Guards: 1 main, 3 alternative, 1 exception.
- Requirement trace: FR-02-01 → SYS-02 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-02 §3](../activity/AD-UC-02.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
