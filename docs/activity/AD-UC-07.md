# Activity Diagram: AD-UC-07 AI classification and confidence scoring

> Generated from one flow model together with [SD-UC-07](../use-case/SD-UC-07.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-07` |
| Use case | `UC-07 AI classification and confidence scoring` |
| Feature | `F-02 AI Classification & Smart Routing` (W0 Table 2) |
| Priority | Must (W4 R1; W1 initial Must; FR-02-02) |
| Primary actor | System (AI Service); no human actor |
| Owner | Owner B (Nguyễn Tương Như) |
| Lanes | iHanoi Alert Module |
| Inputs | Context Diagram v3 (the AI Service is not an entity) · Use Case Diagram v3 (UC-01 includes UC-07, UC-08 includes UC-07) · Sequence v3: SQ-08, SQ-09, SQ-10 · Architecture/ADR: ADR-003 · W1 row FR-02-02 · W4 |
| Trigger | UC-08 asks for a category and score of a stored report |
| Preconditions | The report is stored with status Submitted |
| Success end state | A supported category and a score in 0 to 1 are stored with the model version |
| Failure end state(s) | No valid answer after the immediate retry: no auto route, the report is queued for UC-17 and the failure is logged |
| FRs covered | `FR-02-02` · system requirement SYS-07 |
| Business rules applied | None defined |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner B (Nguyễn Tương Như) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["iHanoi Alert Module"]
    start(( ))
    d1{"classification already stored for this report version?"}
    a2["Return the stored category and score"]
    e3(["Outcome: Stored result reused"])
    a4["Classify the report, wait up to 10 s"]
    d5{"no answer within 10 s?"}
    a6["Classify again, one immediate retry"]
    d7{"AI result?"}
    a8["Record the failure and its provenance"]
    a9["Queue UC-17 review with reason AI unavailable"]
    e10(["Outcome: No auto route, report in review queue"])
    a11["Record the malformed answer"]
    a12["Queue UC-17 review with reason invalid AI result"]
    e13(["Outcome: No auto route, report in review queue"])
    a14["Category, score and model version"]
    a15["Store category, score and provenance"]
    a16["Return the result to UC-08"]
    e17(["Outcome: Valid result returned to UC-08"])
  end
  start --> d1
  d1 -->|"classification already stored for this report version"| a2
  a2 --> e3
  d1 -->|"otherwise"| a4
  a4 --> d5
  d5 -->|"no answer within 10 s"| a6
  a6 --> d7
  d5 -->|"otherwise"| d7
  d7 -->|"still no answer after the retry"| a8
  a8 --> a9
  a9 --> e10
  d7 -->|"answer has an unsupported category or a score outside 0 to 1 or not a number"| a11
  a11 --> a12
  a12 --> e13
  d7 -->|"supported category and a score from 0 to 1"| a14
  a14 --> a15
  a15 --> a16
  a16 --> e17
  classDef final stroke-width:3px
  class e3,e10,e13,e17 final
```

Main flow (all decisions take their main branch):

1. Classify the report, wait up to 10 s
2. Category, score and model version
3. Store category, score and provenance
4. Return the result to UC-08
5. Outcome: Valid result returned to UC-08

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| d1 | decision | iHanoi Alert Module | classification already stored for this report version? | D-09 |
| a2 | action | iHanoi Alert Module | Return the stored category and score | FR-02-02 |
| e3 | end | iHanoi Alert Module | Outcome: Stored result reused | SYS-07 |
| a4 | action | iHanoi Alert Module | Classify the report, wait up to 10 s | FR-02-02 |
| d5 | decision | iHanoi Alert Module | no answer within 10 s? | D-09 |
| a6 | action | iHanoi Alert Module | Classify again, one immediate retry | FR-02-02 |
| d7 | decision | iHanoi Alert Module | AI result? | D-09 |
| a8 | action | iHanoi Alert Module | Record the failure and its provenance | FR-02-02 |
| a9 | action | iHanoi Alert Module | Queue UC-17 review with reason AI unavailable | FR-02-05 |
| e10 | end | iHanoi Alert Module | Outcome: No auto route, report in review queue | SYS-07 |
| a11 | action | iHanoi Alert Module | Record the malformed answer | FR-02-02 |
| a12 | action | iHanoi Alert Module | Queue UC-17 review with reason invalid AI result | FR-02-05 |
| e13 | end | iHanoi Alert Module | Outcome: No auto route, report in review queue | SYS-07 |
| a14 | action | iHanoi Alert Module | Category, score and model version | FR-02-02 |
| a15 | action | iHanoi Alert Module | Store category, score and provenance | FR-02-02 |
| a16 | action | iHanoi Alert Module | Return the result to UC-08 | FR-02-02 |
| e17 | end | iHanoi Alert Module | Outcome: Valid result returned to UC-08 | SYS-07 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 1 main, 1 alternative and 3 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Alternative | classification already stored for this report version | Replay of the routing job | Stored result reused | D-09 |
| Exception | no answer within 10 s | AI answers at 10.1 s | continues with the next step | D-09 |
| Exception | still no answer after the retry | Two timeouts in a row | No auto route, report in review queue | D-09 |
| Exception | answer has an unsupported category or a score outside 0 to 1 or not a number | Score 1.01, -0.01 or empty | No auto route, report in review queue | D-09 |
| Main | supported category and a score from 0 to 1 | Score 0.00, 0.90 or 1.00 | Valid result returned to UC-08 | D-09 |

## 4. Object states used

Report: Submitted (unchanged). The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

None. This use case is a system step or an API (see [screen-list](../external-design/screen-list.md), use cases without a screen).

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-09 | The 0.90 score is a **team routing policy parameter**, not an asserted AI-model default |

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 10 actions, 3 decisions, 4 end states, 19 edges |
| Branch minimums | 1 main, 1 alternative, 3 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
