# Activity Diagram: AD-UC-02 Duplicate detection

> Generated from one flow model together with [SD-UC-02](../use-case/SD-UC-02.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-02` |
| Use case | `UC-02 Duplicate detection` |
| Feature | `F-02 AI Classification & Smart Routing` (W0 Table 2) |
| Priority | Should (W4 R2; W1 initial Must; FR-02-01) |
| Primary actor | System (duplicate check), as in W0 Table 1\. Called by UC-01 |
| Owner | Owner B (Nguyễn Tương Như) |
| Lanes | iHanoi Alert Module |
| Inputs | Context Diagram v3 (system boundary "iHanoi Alert Module") · Use Case Diagram v3 (UC-01 includes UC-02) · Sequence: `SD-UC-01`, SQ-04 and SQ-05 (alt [duplicate found]) · Architecture/ADR: none · W1 row FR-02-01 · W4 note on radius and time window |
| Trigger | UC-01 calls the duplicate check before it creates a report |
| Preconditions | The candidate report passed field validation. Location and creation time are known |
| Success end state | The caller learns that the report is unique, or receives the ID of the existing report. No record is created by this use case |
| Failure end state(s) | Matching unavailable: the caller must not assume uniqueness and holds the submission for retry |
| FRs covered | `FR-02-01` · system requirement SYS-02 |
| Business rules applied | BR-03 (FR-02-01): same location within a time window; a duplicate is flagged and no new record is created |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Manhs |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["iHanoi Alert Module"]
    start(( ))
    a1["Read idempotency key, location, time and normalised description"]
    d2{"idempotency key already stored?"}
    a3["Return the original alert ID"]
    e4(["Outcome: Duplicate by key, original ID"])
    a5["Query reports within 100 m and 24 h of the candidate, boundaries inclusive"]
    d6{"Query result?"}
    a7["Return undetermined, the caller must retry"]
    e8(["Outcome: Undetermined, uniqueness never assumed"])
    d9{"more than one candidate qualifies?"}
    a10["Select the oldest qualifying report"]
    a11["Return the existing alert ID, no create"]
    e12(["Outcome: Duplicate found, existing ID returned"])
    a13["Return unique, the caller may create"]
    e14(["Outcome: Unique, the caller may create"])
  end
  start --> a1
  a1 --> d2
  d2 -->|"idempotency key already stored"| a3
  a3 --> e4
  d2 -->|"otherwise"| a5
  a5 --> d6
  d6 -->|"query fails or exceeds 3 s"| a7
  a7 --> e8
  d6 -->|"one or more candidates within 100 m and 24 h with similarity 0.85 or more"| d9
  d9 -->|"more than one candidate qualifies"| a10
  a10 --> a11
  d9 -->|"otherwise"| a11
  a11 --> e12
  d6 -->|"no candidate qualifies"| a13
  a13 --> e14
  classDef final stroke-width:3px
  class e4,e8,e12,e14 final
```

Main flow (all decisions take their main branch):

1. Read idempotency key, location, time and normalised description
2. Query reports within 100 m and 24 h of the candidate, boundaries inclusive
3. Return unique, the caller may create
4. Outcome: Unique, the caller may create

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| a1 | action | iHanoi Alert Module | Read idempotency key, location, time and normalised description | FR-02-01 |
| d2 | decision | iHanoi Alert Module | idempotency key already stored? | D-08, A-04 |
| a3 | action | iHanoi Alert Module | Return the original alert ID | FR-02-01 |
| e4 | end | iHanoi Alert Module | Outcome: Duplicate by key, original ID | SYS-02 |
| a5 | action | iHanoi Alert Module | Query reports within 100 m and 24 h of the candidate, boundaries inclusive | FR-02-01 |
| d6 | decision | iHanoi Alert Module | Query result? | D-08, A-01 |
| a7 | action | iHanoi Alert Module | Return undetermined, the caller must retry | FR-02-01 |
| e8 | end | iHanoi Alert Module | Outcome: Undetermined, uniqueness never assumed | SYS-02 |
| d9 | decision | iHanoi Alert Module | more than one candidate qualifies? | A-03 |
| a10 | action | iHanoi Alert Module | Select the oldest qualifying report | FR-02-01 |
| a11 | action | iHanoi Alert Module | Return the existing alert ID, no create | FR-02-01 |
| e12 | end | iHanoi Alert Module | Outcome: Duplicate found, existing ID returned | SYS-02 |
| a13 | action | iHanoi Alert Module | Return unique, the caller may create | FR-02-01 |
| e14 | end | iHanoi Alert Module | Outcome: Unique, the caller may create | SYS-02 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 1 main, 3 alternative and 1 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Alternative | idempotency key already stored | Replay of the same key | Duplicate by key, original ID | D-08, A-04 |
| Exception | query fails or exceeds 3 s | No answer within 3 s | Undetermined, uniqueness never assumed | D-08, A-01 |
| Alternative | one or more candidates within 100 m and 24 h with similarity 0.85 or more | Candidate at 100 m, 24 h, similarity 0.85 | Duplicate found, existing ID returned | D-08 |
| Main | no candidate qualifies | No row, or 101 m, or similarity 0.84 | Unique, the caller may create | D-08 |
| Alternative | more than one candidate qualifies | Two reports qualify: A-1001 older, A-1003 newer | continues with the next step | A-03 |

## 4. Object states used

Report: none created here. The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

| Screen | What the user sees | Guard |
| :---- | :---- | :---- |
| [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) | Banner Could not send, Try again | query fails or exceeds 3 s |
| [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) | Duplicate notice with the existing alert ID | one or more candidates within 100 m and 24 h with similarity 0.85 or more |

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-08 | A likely duplicate is an incident within 100 m and 24 h with normalised description similarity ≥0.85 |
| A-01 (assumption) | Duplicate-matching call limit is 3 s. Shorter than the 10 s client wait (A-02) and inside the 3 s submit-acknowledgement target of D-32, so a held submission still answers in time. |
| A-03 (assumption) | When several reports qualify as duplicates, return the oldest ID. The oldest report is the origin of the cluster, and the choice is deterministic for tests. |
| A-04 (assumption) | Idempotency keys are kept for 24 h. Equal to the duplicate window of D-08, so key replay and similarity matching cover the same period. |

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 7 actions, 3 decisions, 4 end states, 16 edges |
| Branch minimums | 1 main, 3 alternative, 1 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
