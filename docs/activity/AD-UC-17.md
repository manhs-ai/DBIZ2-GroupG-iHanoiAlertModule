# Activity Diagram: AD-UC-17 Human verification of a category

> Generated from one flow model together with [SD-UC-17](../use-case/SD-UC-17.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-17` |
| Use case | `UC-17 Human verification of a category` |
| Feature | `F-02 AI Classification & Smart Routing` (W0 Table 2) |
| Priority | Must (W4 R1; W1 initial Must; FR-02-05) |
| Primary actor | HPC & Government Agencies (ACT-G2), authorised staff acting as reviewer |
| Owner | Owner B (Nguyễn Tương Như) |
| Lanes | iHanoi Alert Module · HPC and Government Agencies (ACT-G2) |
| Inputs | Context Diagram v3 (HPC & Government Agencies, Flow-02) · Use Case Diagram v3 (UC-13 to UC-17, UC-17 to UC-08, HPC & Government Agencies to UC-17) · Sequence: none exists for UC-17; steps taken from SQ-13 to SQ-16 of `SD-UC-01` · Architecture/ADR: ADR-001 · W1 rows FR-02-05 (references FR-02-04, FR-02-03) · W4 and W5 |
| Trigger | UC-07, UC-08, UC-09 or UC-13 queued a report for category review; unrelated operator delivery items follow OC-02 |
| Preconditions | The report is Submitted and flagged. The reviewer has the HPC_REVIEWER role active |
| Success end state | A confirmed category returns to UC-08. Cannot verify keeps the report Submitted in the queue |
| Failure end state(s) | Forbidden role, decided or missing item, version conflict or save failure route nothing |
| FRs covered | `FR-02-05` · system requirement SYS-17 |
| Business rules applied | BR-02: scores of 0.9 or below that LGSP does not confirm get human verification before final routing (FR-02-05); the 0.9 is a team routing parameter (D-09) |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner B (Nguyễn Tương Như) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["iHanoi Alert Module"]
    start(( ))
    d1{"queue item unattended for 2 h since the flag?"}
    a2["Reassign to HPC_OPERATOR and mark overdue, report stays Submitted"]
    a4["GET /review-queue/{id} with bearer token"]
    a5["Forward with active role and correlation ID"]
    d6{"Item check?"}
    a7["403 with no case data"]
    e8(["Outcome: Denied"])
    a9["404 and a refreshed queue"]
    e10(["Outcome: Queue refreshed"])
    a11["200 with report, AI result and LGSP provenance"]
    d13{"Reviewer decision?"}
    e15(["Outcome: No decision stored"])
    a16["POST /review-queue/{id}/decisions with the reason"]
    a17["Forward with expected version"]
    a18["Store the reason and audit it, report stays Submitted"]
    a19["200 pending reassignment"]
    e20(["Outcome: Stays Submitted in queue, no route"])
    a21["POST /review-queue/{id}/decisions with expected version"]
    a22["Forward with expected version"]
    d23{"Save result?"}
    a24["409 and a refreshed item"]
    e25(["Outcome: No routing, queue unchanged"])
    a26["503 retryable"]
    e27(["Outcome: No routing"])
    a28["Store reviewer, decision and audit event in one transaction"]
    a29["200 review receipt"]
    a30["Return the verified category to UC-08"]
    e31(["Outcome: Verified category returned to UC-08"])
  end
  subgraph L1["HPC and Government Agencies (ACT-G2)"]
    a3["Open a flagged report from the verification queue"]
    a12["Confirm the category or choose Cannot verify"]
    a14["Show the field error and keep the form"]
  end
  start --> d1
  d1 -->|"queue item unattended for 2 h since the flag"| a2
  a2 --> a3
  d1 -->|"otherwise"| a3
  a3 --> a4
  a4 --> a5
  a5 --> d6
  d6 -->|"active role is not HPC_REVIEWER"| a7
  a7 --> e8
  d6 -->|"item already decided or no longer in the queue"| a9
  a9 --> e10
  d6 -->|"item is open and reviewable"| a11
  a11 --> a12
  a12 --> d13
  d13 -->|"Cannot verify chosen with an empty reason"| a14
  a14 --> e15
  d13 -->|"Cannot verify chosen with a reason of 1 to 500 characters"| a16
  a16 --> a17
  a17 --> a18
  a18 --> a19
  a19 --> e20
  d13 -->|"category confirmed"| a21
  a21 --> a22
  a22 --> d23
  d23 -->|"version changed since the item was loaded"| a24
  a24 --> e25
  d23 -->|"database write fails"| a26
  a26 --> e27
  d23 -->|"decision saved"| a28
  a28 --> a29
  a29 --> a30
  a30 --> e31
  classDef final stroke-width:3px
  class e8,e10,e15,e20,e25,e27,e31 final
```

Main flow (all decisions take their main branch):

1. Open a flagged report from the verification queue
2. GET /review-queue/{id} with bearer token
3. Forward with active role and correlation ID
4. 200 with report, AI result and LGSP provenance
5. Confirm the category or choose Cannot verify
6. POST /review-queue/{id}/decisions with expected version
7. Forward with expected version
8. Store reviewer, decision and audit event in one transaction
9. 200 review receipt
10. Return the verified category to UC-08
11. Outcome: Verified category returned to UC-08

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| d1 | decision | iHanoi Alert Module | queue item unattended for 2 h since the flag? | D-30, AT-18 |
| a2 | action | iHanoi Alert Module | Reassign to HPC_OPERATOR and mark overdue, report stays Submitted | FR-02-05 |
| a3 | action | HPC and Government Agencies (ACT-G2) | Open a flagged report from the verification queue | FR-02-05 |
| a4 | action | iHanoi Alert Module | GET /review-queue/{id} with bearer token | FR-02-05 |
| a5 | action | iHanoi Alert Module | Forward with active role and correlation ID | FR-02-05 |
| d6 | decision | iHanoi Alert Module | Item check? | D-03, D-11 |
| a7 | action | iHanoi Alert Module | 403 with no case data | FR-02-05 |
| e8 | end | iHanoi Alert Module | Outcome: Denied | SYS-17 |
| a9 | action | iHanoi Alert Module | 404 and a refreshed queue | FR-02-05 |
| e10 | end | iHanoi Alert Module | Outcome: Queue refreshed | SYS-17 |
| a11 | action | iHanoi Alert Module | 200 with report, AI result and LGSP provenance | FR-02-05 |
| a12 | action | HPC and Government Agencies (ACT-G2) | Confirm the category or choose Cannot verify | FR-02-05 |
| d13 | decision | iHanoi Alert Module | Reviewer decision? | A-05, D-11 |
| a14 | action | HPC and Government Agencies (ACT-G2) | Show the field error and keep the form | FR-02-05 |
| e15 | end | iHanoi Alert Module | Outcome: No decision stored | SYS-17 |
| a16 | action | iHanoi Alert Module | POST /review-queue/{id}/decisions with the reason | FR-02-05 |
| a17 | action | iHanoi Alert Module | Forward with expected version | FR-02-05 |
| a18 | action | iHanoi Alert Module | Store the reason and audit it, report stays Submitted | FR-04-03 |
| a19 | action | iHanoi Alert Module | 200 pending reassignment | FR-02-05 |
| e20 | end | iHanoi Alert Module | Outcome: Stays Submitted in queue, no route | SYS-17 |
| a21 | action | iHanoi Alert Module | POST /review-queue/{id}/decisions with expected version | FR-02-05 |
| a22 | action | iHanoi Alert Module | Forward with expected version | FR-02-05 |
| d23 | decision | iHanoi Alert Module | Save result? | D-17, D-11, ST-03 |
| a24 | action | iHanoi Alert Module | 409 and a refreshed item | FR-02-05 |
| e25 | end | iHanoi Alert Module | Outcome: No routing, queue unchanged | SYS-17 |
| a26 | action | iHanoi Alert Module | 503 retryable | FR-02-05 |
| e27 | end | iHanoi Alert Module | Outcome: No routing | SYS-17 |
| a28 | action | iHanoi Alert Module | Store reviewer, decision and audit event in one transaction | FR-04-03 |
| a29 | action | iHanoi Alert Module | 200 review receipt | FR-02-05 |
| a30 | action | iHanoi Alert Module | Return the verified category to UC-08 | FR-02-03 |
| e31 | end | iHanoi Alert Module | Outcome: Verified category returned to UC-08 | SYS-17 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 3 main, 1 alternative and 6 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Exception | queue item unattended for 2 h since the flag | Item at 2 h 0 min | continues with the next step | D-30, AT-18 |
| Exception | active role is not HPC_REVIEWER | HPC_OPERATOR, citizen or police role | Denied access to the category decision | D-03 |
| Exception | item already decided or no longer in the queue | Another reviewer decided first | Queue refreshed | D-11 |
| Main | item is open and reviewable | Open item with AI result and LGSP provenance | continues with the next step | D-11 |
| Exception | Cannot verify chosen with an empty reason | Reason of 0 characters | No decision stored | A-05 |
| Alternative | Cannot verify chosen with a reason of 1 to 500 characters | Reason of 1 or 500 characters | Stays Submitted in queue, no route | D-11, A-05 |
| Main | category confirmed | HPC_REVIEWER confirms | continues with the next step | D-11 |
| Exception | version changed since the item was loaded | Two reviewers save together | No routing, queue unchanged | D-17, D-11 |
| Exception | database write fails | Write error | No routing | ST-03 |
| Main | decision saved | Decision and audit event stored | Verified category returned to UC-08 | ST-03 |

## 4. Object states used

Report: Submitted (unchanged by review). Queue item: open, reassigned, decided. The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

| Screen | What the user sees | Guard |
| :---- | :---- | :---- |
| [S-F02-01](../external-design/screens/screen-spec-S-F02-01.md) | Item marked overdue and reassigned | queue item unattended for 2 h since the flag |
| [S-F02-02](../external-design/screens/screen-spec-S-F02-02.md) | Blocked category detail; operator may still use the queue list | active role is not HPC_REVIEWER |
| [S-F02-01](../external-design/screens/screen-spec-S-F02-01.md) | Banner: item changed, queue refreshed | item already decided or no longer in the queue |
| [S-F02-02](../external-design/screens/screen-spec-S-F02-02.md) | Report, AI result, LGSP provenance | item is open and reviewable |
| [S-F02-02](../external-design/screens/screen-spec-S-F02-02.md) | Field error: give a reason | Cannot verify chosen with an empty reason |
| [S-F02-02](../external-design/screens/screen-spec-S-F02-02.md) | Receipt: stays in queue for reassignment | Cannot verify chosen with a reason of 1 to 500 characters |
| [S-F02-02](../external-design/screens/screen-spec-S-F02-02.md) | Banner: item changed, refresh | version changed since the item was loaded |
| [S-F02-02](../external-design/screens/screen-spec-S-F02-02.md) | Banner: Could not save, Retry | database write fails |

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-03 | `HPC_REVIEWER` is the named role for UC-17 |
| D-11 | Reviewer sees AI evidence and LGSP provenance |
| D-30 | Reviewer queue has a 2 h internal attention timer from flag creation |
| D-22 | Authentication failure returns 401, insufficient scope 403, stale version 409, invalid input 422, rate limit 429 and transient upstream failure 503 |
| A-05 (assumption) | Cannot verify needs a reason of 1 to 500 characters. D-19 requires a reason in the audit event, and 500 characters is the free-text cap already used in D-06. |
| A-02 (assumption) | Client request timeout is 10 s for app-to-gateway calls. Longest single wait the baseline already accepts (AI timeout 10 s in D-09). Beyond it the app shows Retry instead of a spinner. |
| D-17 | Status transitions follow ST-01 in system-logic |
| ST-03 | A state change and its audit entry commit in one transaction |

Acceptance cases from the baseline: AT-18 (see [design-baseline](../architecture/design-baseline.md) section F).

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 20 actions, 4 decisions, 7 end states, 33 edges |
| Branch minimums | 3 main, 1 alternative, 6 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
