# Activity Diagram: AD-UC-15 Audit trail (record and view)

> Generated from one flow model together with [SD-UC-15](../use-case/SD-UC-15.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-15` |
| Use case | `UC-15 Audit trail (record and view)` |
| Feature | `F-04 Oversight & Analytics` (W0 Table 2) |
| Priority | Must (W4 R1; W1 initial Must; FR-04-03) |
| Primary actor | HPC & Government Agencies (ACT-G2), authorised staff (view). The recording is done by the system |
| Owner | Owner D (Phạm Khánh Linh) |
| Lanes | iHanoi Alert Module · HPC and Government Agencies (ACT-G2) |
| Inputs | Context Diagram v3 (HPC & Government Agencies, Flow-01 audit-trail views) · Use Case Diagram v3 (HPC & Government Agencies to UC-15) · Sequence: none exists for UC-15 · Architecture/ADR: none · W0 Table 4 (Audit Trail) · W1 rows FR-04-03, FR-05-02 · W4 |
| Trigger | (A) another UC changes a state, hands off or records a reviewer decision. (B) HPC staff open the audit trail of a case |
| Preconditions | (A) the state change is in progress. (B) the role is HPC_OPERATOR or HPC_AUDITOR |
| Success end state | (A) the audit event is stored in the same transaction as the change. (B) the ordered, read-only history is shown |
| Failure end state(s) | (A) an audit write failure rolls the state change back ; (B) forbidden role or unknown case shows no events |
| FRs covered | `FR-04-03`, `FR-05-02` · system requirement SYS-15 |
| Business rules applied | BR-04 every state change is audited; BR-05 role-based access; the audit trail is read-only for the user |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner D (Phạm Khánh Linh) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["iHanoi Alert Module"]
    start(( ))
    d1{"Trigger?"}
    a2["Write the state change and its audit event in one transaction"]
    d3{"Audit write?"}
    a4["Rollback of the state change"]
    a5["Reject the change as retryable"]
    e6(["Outcome: State unchanged, no event"])
    a7["Event ID"]
    e8(["Outcome: Event stored"])
    a10["GET /cases/{id}/audit with bearer token"]
    a11["Forward with active role and correlation ID"]
    d12{"View check?"}
    a13["Record the access-denial security event"]
    a14["403 with no events"]
    e15(["Outcome: Denied, no events"])
    a16["404 not available"]
    e17(["Outcome: Not available"])
    a18["Read the ordered, immutable events"]
    d19{"more than 50 events?"}
    a20["Return the first 50 events and a cursor"]
    a21["200 with the audit timeline"]
    e22(["Outcome: Audit timeline shown, read only"])
  end
  subgraph L1["HPC and Government Agencies (ACT-G2)"]
    a9["Open the audit trail of a case"]
  end
  start --> d1
  d1 -->|"state change event from another UC"| a2
  a2 --> d3
  d3 -->|"audit write fails"| a4
  a4 --> a5
  a5 --> e6
  d3 -->|"audit write succeeds"| a7
  a7 --> e8
  d1 -->|"HPC staff request the audit history of a case"| a9
  a9 --> a10
  a10 --> a11
  a11 --> d12
  d12 -->|"role is not HPC_OPERATOR or HPC_AUDITOR"| a13
  a13 --> a14
  a14 --> e15
  d12 -->|"case does not exist"| a16
  a16 --> e17
  d12 -->|"role allowed and case exists"| a18
  a18 --> d19
  d19 -->|"more than 50 events"| a20
  a20 --> a21
  d19 -->|"otherwise"| a21
  a21 --> e22
  classDef final stroke-width:3px
  class e6,e8,e15,e17,e22 final
```

Main flow (all decisions take their main branch):

1. Write the state change and its audit event in one transaction
2. Event ID
3. Outcome: Event stored

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| d1 | decision | iHanoi Alert Module | Trigger? | D-19 |
| a2 | action | iHanoi Alert Module | Write the state change and its audit event in one transaction | FR-04-03, FR-05-02 |
| d3 | decision | iHanoi Alert Module | Audit write? | D-19, ST-03, AT-08 |
| a4 | action | iHanoi Alert Module | Rollback of the state change | FR-04-03, FR-05-02 |
| a5 | action | iHanoi Alert Module | Reject the change as retryable | FR-04-03, FR-05-02 |
| e6 | end | iHanoi Alert Module | Outcome: State unchanged, no event | SYS-15 |
| a7 | action | iHanoi Alert Module | Event ID | FR-04-03, FR-05-02 |
| e8 | end | iHanoi Alert Module | Outcome: Event stored | SYS-15 |
| a9 | action | HPC and Government Agencies (ACT-G2) | Open the audit trail of a case | FR-04-03, FR-05-02 |
| a10 | action | iHanoi Alert Module | GET /cases/{id}/audit with bearer token | FR-04-03, FR-05-02 |
| a11 | action | iHanoi Alert Module | Forward with active role and correlation ID | FR-04-03, FR-05-02 |
| d12 | decision | iHanoi Alert Module | View check? | D-17, D-19, A-07 |
| a13 | action | iHanoi Alert Module | Record the access-denial security event | FR-04-03, FR-05-02 |
| a14 | action | iHanoi Alert Module | 403 with no events | FR-04-03, FR-05-02 |
| e15 | end | iHanoi Alert Module | Outcome: Denied, no events | SYS-15 |
| a16 | action | iHanoi Alert Module | 404 not available | FR-04-03, FR-05-02 |
| e17 | end | iHanoi Alert Module | Outcome: Not available | SYS-15 |
| a18 | action | iHanoi Alert Module | Read the ordered, immutable events | FR-04-03, FR-05-02 |
| d19 | decision | iHanoi Alert Module | more than 50 events? | A-08 |
| a20 | action | iHanoi Alert Module | Return the first 50 events and a cursor | FR-04-03, FR-05-02 |
| a21 | action | iHanoi Alert Module | 200 with the audit timeline | FR-04-03, FR-05-02 |
| e22 | end | iHanoi Alert Module | Outcome: Audit timeline shown, read only | SYS-15 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 3 main, 2 alternative and 3 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Main | state change event from another UC | Routed, In Progress, Resolved, handoff or reviewer decision | State unchanged, no event | D-19 |
| Alternative | HPC staff request the audit history of a case | Operator opens a case | Denied, no events | D-19 |
| Exception | audit write fails | Audit store unavailable | State unchanged, no event | ST-03, AT-08 |
| Main | audit write succeeds | Event with ID, actor, old and new state | Event stored | D-19 |
| Exception | role is not HPC_OPERATOR or HPC_AUDITOR | Police, citizen or partner role | Denied, no events | D-19, A-07 |
| Exception | case does not exist | Unknown case ID | Not available | D-17 |
| Main | role allowed and case exists | HPC_AUDITOR and an existing case | Audit timeline shown, read only | D-19 |
| Alternative | more than 50 events | 51 events | continues with the next step | A-08 |

## 4. Object states used

Case: unchanged by view. Audit event: appended, never edited. The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

| Screen | What the user sees | Guard |
| :---- | :---- | :---- |
| [S-F04-02](../external-design/screens/screen-spec-S-F04-02.md) | Blocked message, no events | role is not HPC_OPERATOR or HPC_AUDITOR |
| [S-F04-02](../external-design/screens/screen-spec-S-F04-02.md) | Blocked message: This case is not available | case does not exist |
| [S-F04-02](../external-design/screens/screen-spec-S-F04-02.md) | First 50 events and a Load more action | more than 50 events |

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-17 | Status transitions follow ST-01 in system-logic |
| D-19 | Every create, status change, handoff, reviewer decision and access-denial security event records event ID, case ID, actor/role, action, old/new state where relevant, timestamp with timezone, correlation ID, source and reason |
| A-08 (assumption) | The audit view returns 50 events per page. A normal case has about ten events, so 50 keeps one page small and still complete in practice. |
| A-07 (assumption) | HPC_OPERATOR and HPC_AUDITOR are the roles for UC-12, UC-14 and UC-15. D-19 already names these two for the audit screen. Reusing them adds no new role. |
| ST-03 | A state change and its audit entry commit in one transaction |

Acceptance cases from the baseline: AT-08 (see [design-baseline](../architecture/design-baseline.md) section F).

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 13 actions, 4 decisions, 5 end states, 24 edges |
| Branch minimums | 3 main, 2 alternative, 3 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
