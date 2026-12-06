# Activity Diagram: AD-UC-08 Smart routing to the responsible agency

> Generated from one flow model together with [SD-UC-08](../use-case/SD-UC-08.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-08` |
| Use case | `UC-08 Smart routing to the responsible agency` |
| Feature | `F-02 AI Classification & Smart Routing` (W0 Table 2) |
| Priority | Must (W4 R1; W1 initial Must; FR-02-03) |
| Primary actor | System (routing engine); no human actor |
| Owner | Owner B (Nguyễn Tương Như) |
| Lanes | iHanoi Alert Module · Hanoi Portal (external system) |
| Inputs | Context Diagram v3 plus Flow-11 to Hanoi Portal (added) · Use Case Diagram v3 (UC-08 to UC-07, UC-08 to UC-09 [confidence > 0.9], UC-08 to UC-13 [confidence ≤ 0.9], UC-13 to UC-17, UC-17 to UC-08; UC-01 calls UC-08 as described in the SD) · Sequence v3: SQ-11, SQ-16 (SQ-08 to SQ-10 via UC-07, SQ-13 to SQ-15 via UC-13) · Architecture/ADR: ADR-001, ADR-004 · W1 row FR-02-03 (calls FR-02-02, FR-02-04, FR-02-05) · W4 |
| Trigger | UC-01 queued a routing job, or UC-17 returned a reviewed report |
| Preconditions | The report is stored with status Submitted |
| Success end state | Score above 0.90 with an agency match: UC-09 routes automatically. Otherwise the report is confirmed by UC-13 or UC-17 and delivered to Hanoi Portal. Routed is set only after an acknowledgement |
| Failure end state(s) | Invalid AI result, missing agency match, unconfirmed category or failed delivery keep the report Submitted in a queue |
| FRs covered | `FR-02-03`, `FR-02-04`, `FR-02-05` · system requirement SYS-08 |
| Business rules applied | BR-01 and BR-02: confidence threshold 0.9 (FR-02-03) |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner B (Nguyễn Tương Như) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["iHanoi Alert Module"]
    start(( ))
    a1["Call UC-07 for category and score"]
    d2{"UC-07 returned no valid result?"}
    a3["Report already queued by UC-07 for UC-17"]
    e4(["Outcome: In review queue, Submitted"])
    d5{"Score and agency match?"}
    a6["Call UC-09 auto route"]
    e7(["Outcome: UC-09 delivers and sets Routed"])
    a8["Queue UC-17 review with reason no agency match"]
    e9(["Outcome: In review queue, Submitted"])
    a10["Call UC-13 LGSP cross-check"]
    d11{"UC-13 result?"}
    a12["Take the confirmed category"]
    a13["UC-13 has handed the report to UC-17 for review"]
    d14{"Reviewer decision?"}
    e15(["Outcome: Submitted in queue, no route"])
    a16["Take the verified category"]
    a17["Send the report to Hanoi Portal with a delivery ID"]
    d18{"no acknowledgement and fewer than 4 attempts were made?"}
    a19["Resend with the same delivery ID after 1, 5 or 15 min"]
    d20{"Portal acknowledgement?"}
    a21["Move the item to the HPC operator queue"]
    e22(["Outcome: Submitted in operator queue, never Routed"])
    a24["Set Routed and write the audit event in one transaction"]
    d25{"Portal classification result?"}
    a26["Create an overdue item for the HPC operator, no agency is guessed"]
    e27(["Outcome: Routed, overdue operator item"])
    a29["Store the mapping and audit it"]
    e30(["Outcome: Routed, mapping stored"])
  end
  subgraph L1["Hanoi Portal (external system)"]
    a23["Acknowledgement"]
    a28["Category, agency and delivery ID"]
  end
  start --> a1
  a1 --> d2
  d2 -->|"UC-07 returned no valid result"| a3
  a3 --> e4
  d2 -->|"otherwise"| d5
  d5 -->|"score above 0.90 and the directory matches an agency"| a6
  a6 --> e7
  d5 -->|"score above 0.90 but no agency matches"| a8
  a8 --> e9
  d5 -->|"score 0.90 or lower"| a10
  a10 --> d11
  d11 -->|"LGSP confirms the category"| a12
  d11 -->|"unconfirmed, stale, timed out or LGSP not deployed"| a13
  a13 --> d14
  d14 -->|"reviewer chooses Cannot verify"| e15
  d14 -->|"reviewer confirms the category"| a16
  a12 --> a17
  a16 --> a17
  a17 --> d18
  d18 -->|"no acknowledgement and fewer than 4 attempts were made"| a19
  a19 -->|"next attempt"| d18
  d18 -->|"acknowledged or attempts used"| d20
  d20 -->|"no acknowledgement after 4 attempts"| a21
  a21 --> e22
  d20 -->|"Portal acknowledges with delivery ID, receiver ID and time"| a23
  a23 --> a24
  a24 --> d25
  d25 -->|"no classification result within 24 h"| a26
  a26 --> e27
  d25 -->|"classification result with the same delivery ID within 24 h"| a28
  a28 --> a29
  a29 --> e30
  classDef final stroke-width:3px
  class e4,e7,e9,e15,e22,e27,e30 final
```

Main flow (all decisions take their main branch):

1. Call UC-07 for category and score
2. Call UC-09 auto route
3. Outcome: UC-09 delivers and sets Routed

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| a1 | action | iHanoi Alert Module | Call UC-07 for category and score | FR-02-02 |
| d2 | decision | iHanoi Alert Module | UC-07 returned no valid result? | D-09 |
| a3 | action | iHanoi Alert Module | Report already queued by UC-07 for UC-17 | FR-02-05 |
| e4 | end | iHanoi Alert Module | Outcome: In review queue, Submitted | SYS-08 |
| d5 | decision | iHanoi Alert Module | Score and agency match? | D-09, AT-03, AT-04 |
| a6 | action | iHanoi Alert Module | Call UC-09 auto route | FR-02-03 |
| e7 | end | iHanoi Alert Module | Outcome: UC-09 delivers and sets Routed | SYS-08 |
| a8 | action | iHanoi Alert Module | Queue UC-17 review with reason no agency match | FR-02-05 |
| e9 | end | iHanoi Alert Module | Outcome: In review queue, Submitted | SYS-08 |
| a10 | action | iHanoi Alert Module | Call UC-13 LGSP cross-check | FR-02-04 |
| d11 | decision | iHanoi Alert Module | UC-13 result? | D-10, AT-17 |
| a12 | action | iHanoi Alert Module | Take the confirmed category | FR-02-03, FR-02-04, FR-02-05 |
| a13 | action | iHanoi Alert Module | UC-13 has handed the report to UC-17 for review | FR-02-05 |
| d14 | decision | iHanoi Alert Module | Reviewer decision? | D-11, AT-05 |
| e15 | end | iHanoi Alert Module | Outcome: Submitted in queue, no route | SYS-08 |
| a16 | action | iHanoi Alert Module | Take the verified category | FR-02-03, FR-02-04, FR-02-05 |
| a17 | action | iHanoi Alert Module | Send the report to Hanoi Portal with a delivery ID | FR-02-03 |
| d18 | decision | iHanoi Alert Module | no acknowledgement and fewer than 4 attempts were made? | D-12 |
| a19 | action | iHanoi Alert Module | Resend with the same delivery ID after 1, 5 or 15 min | FR-02-03 |
| d20 | decision | iHanoi Alert Module | Portal acknowledgement? | D-12, AT-06, AT-07 |
| a21 | action | iHanoi Alert Module | Move the item to the HPC operator queue | FR-02-03 |
| e22 | end | iHanoi Alert Module | Outcome: Submitted in operator queue, never Routed | SYS-08 |
| a23 | action | Hanoi Portal (external system) | Acknowledgement | FR-02-03 |
| a24 | action | iHanoi Alert Module | Set Routed and write the audit event in one transaction | FR-04-03 |
| d25 | decision | iHanoi Alert Module | Portal classification result? | D-31, AT-19 |
| a26 | action | iHanoi Alert Module | Create an overdue item for the HPC operator, no agency is guessed | FR-02-03 |
| e27 | end | iHanoi Alert Module | Outcome: Routed, overdue operator item | SYS-08 |
| a28 | action | Hanoi Portal (external system) | Category, agency and delivery ID | FR-02-03 |
| a29 | action | iHanoi Alert Module | Store the mapping and audit it | FR-04-03 |
| e30 | end | iHanoi Alert Module | Outcome: Routed, mapping stored | SYS-08 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 3 main, 3 alternative and 7 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Exception | UC-07 returned no valid result | Timeout or malformed answer | In review queue, Submitted | D-09 |
| Main | score above 0.90 and the directory matches an agency | Score 0.91 with a matching agency | UC-09 delivers and sets Routed | D-09, AT-04 |
| Exception | score above 0.90 but no agency matches | Score 0.91, directory has no agency | In review queue, Submitted | D-09, AT-04 |
| Alternative | score 0.90 or lower | Score exactly 0.90 goes the manual way | Submitted in queue, no route | D-09, AT-03 |
| Alternative | LGSP confirms the category | Snapshot confirms the category | continues with the next step | D-10 |
| Exception | unconfirmed, stale, timed out or LGSP not deployed | Snapshot 27 h old, or Could scope not shipped | Submitted in queue, no route | D-10, AT-17 |
| Exception | reviewer chooses Cannot verify | Reason saved | Submitted in queue, no route | D-11, AT-05 |
| Alternative | reviewer confirms the category | Verified by HPC_REVIEWER | continues with the next step | D-11 |
| Exception | no acknowledgement and fewer than 4 attempts were made | Retries 1, 5 and 15 min after the first send | continues with the next step | D-12 |
| Exception | no acknowledgement after 4 attempts | Four attempts, no acknowledgement | Submitted in operator queue, never Routed | D-12, AT-06 |
| Main | Portal acknowledges with delivery ID, receiver ID and time | Acknowledgement on the second attempt | continues with the next step | D-12, AT-07 |
| Exception | no classification result within 24 h | Result at 24 h 1 min | Routed, overdue operator item | D-31, AT-19 |
| Main | classification result with the same delivery ID within 24 h | Result at 23 h | Routed, mapping stored | D-31 |

## 4. Object states used

Report: Submitted to Routed (only after acknowledgement). The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

None. This use case is a system step or an API (see [screen-list](../external-design/screen-list.md), use cases without a screen).

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-09 | The 0.90 score is a **team routing policy parameter**, not an asserted AI-model default |
| D-10 | LGSP cross-check is a Could enhancement |
| D-11 | Reviewer sees AI evidence and LGSP provenance |
| D-12 | Auto route or Hanoi Portal handoff uses an idempotent delivery ID |
| D-13 | Agency and police lookup uses the versioned agency/station directory, category + geographic service area, then the nearest eligible station by distance |
| D-31 | Hanoi Portal acknowledgement means the report entered its manual-classification queue, so it may become Routed |

Acceptance cases from the baseline: AT-04, AT-03, AT-17, AT-05, AT-06, AT-07, AT-19 (see [design-baseline](../architecture/design-baseline.md) section F).

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 16 actions, 7 decisions, 7 end states, 33 edges |
| Branch minimums | 3 main, 3 alternative, 7 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
