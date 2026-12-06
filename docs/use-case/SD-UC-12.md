# SD-UC-12 — Generate reports and analytics (deferred)

> One sequence for UC-12. Requirement: FR-04-01 · SYS-12. Activity: [AD-UC-12](../activity/AD-UC-12.md), which holds the same guards. Cross-use-case rules: [system logic](../architecture/system-logic.md). A call to another use case is a named message, and its internal steps live in that use case's own file. Participants are the components of [architecture §3](../architecture/architecture.md).

```mermaid
sequenceDiagram
  actor HPC as HPC staff (ACT-G2)
  participant APP as CMP-01 iHanoi Mobile App
  participant GW as CMP-02 API Gateway
  participant BE as CMP-03 Alert Service
  participant DB as CMP-06 Database
  HPC->>APP: Choose period and agency filter and request the report
  APP->>GW: GET /reports with bearer token and filters
  GW->>BE: Forward with active role and agency scope
  alt UC-12 is not enabled in this release
    BE-->>APP: 404 feature not enabled
    Note over BE: Outcome - No data returned
  else role is not HPC_OPERATOR or HPC_AUDITOR, or the agency is outside scope
    BE-->>APP: 403 with no data
    Note over BE: Outcome - Denied, no data
  else feature enabled and role in scope
    BE->>DB: Aggregate volume, category and resolution for the period
    alt query fails or exceeds 10 s
      BE-->>APP: 503 retryable
      Note over BE: Outcome - No data, Retry offered
    else zero records in the period
      BE-->>APP: 200 with an empty result
      Note over BE: Outcome - Empty state shown
    else some records lack category or resolution fields
      BE-->>APP: 200 with Unknown labels and partial flag
      Note over BE: Outcome - Partial result labelled
    else all records complete
      BE-->>APP: 200 with numerator, denominator and period
      Note over BE: Outcome - Complete report shown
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

- Fragments: 2 alt, 0 opt, 0 loop, 0 break. Guards: 2 main, 2 alternative, 3 exception.
- Requirement trace: FR-04-01 → SYS-12 (see the traceability matrix in [architecture §1](../architecture/architecture.md#1-requirements)).
- Boundary values and expected outcomes for each guard are in [AD-UC-12 §3](../activity/AD-UC-12.md).
- Each `alt` guard excludes the others at its decision point. An error branch never claims a successful state change (ST-03, ST-04).
