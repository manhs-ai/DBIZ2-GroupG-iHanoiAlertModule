# Activity Diagram: AD-UC-12 Generate reports and analytics (deferred)

> Generated from one flow model together with [SD-UC-12](../use-case/SD-UC-12.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-12` |
| Use case | `UC-12 Generate reports and analytics (deferred)` |
| Feature | `F-04 Oversight & Analytics` |
| Priority | Won't (W4 R4; W1 initial Should; FR-04-01). Deferred in W0 Table 3, pending client confirmation; drawn as a deferred design only |
| Primary actor | HPC & Government Agencies (ACT-G2) |
| Owner | Owner D (Phạm Khánh Linh) |
| Lanes | HPC and Government Agencies (ACT-G2) · iHanoi Alert Module |
| Inputs | Context Diagram v3 (entity HPC & Government Agencies, Flow-01) · Use Case Diagram v3 (UC-12) · Sequence: none identified for UC-12 (CVCA "Reports & analytics" O4 to G2) · Architecture/ADR: none · W0 Table 1 (UC-12), Table 3 (deferral), Table 4 (Incident Report, SLA & Routing Metrics, Audit Trail) · W1 rows FR-04-01 (FE, BE), FR-05-02 · W4 |
| Trigger | An authorised staff member requests an aggregate report once UC-12 is enabled |
| Preconditions | UC-12 is enabled (deferred in Release 1). The role is HPC_OPERATOR or HPC_AUDITOR |
| Success end state | The report shows volume, category and resolution rate for the period with numerator, denominator and completeness |
| Failure end state(s) | Disabled feature, forbidden role or query failure return no data |
| FRs covered | `FR-04-01` · system requirement SYS-12 |
| Business rules applied | BR-05 role-based access (FR-05-02); the report is deferred (D-01) and counts missing categories as Unknown (D-28) |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner D (Phạm Khánh Linh) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["HPC and Government Agencies (ACT-G2)"]
    start(( ))
    a1["Choose period and agency filter and request the report"]
  end
  subgraph L1["iHanoi Alert Module"]
    a2["GET /reports with bearer token and filters"]
    a3["Forward with active role and agency scope"]
    d4{"Request check?"}
    a5["404 feature not enabled"]
    e6(["Outcome: No data returned"])
    a7["403 with no data"]
    e8(["Outcome: Denied, no data"])
    a9["Aggregate volume, category and resolution for the period"]
    d10{"Aggregate result?"}
    a11["503 retryable"]
    e12(["Outcome: No data, Retry offered"])
    a13["200 with an empty result"]
    e14(["Outcome: Empty state shown"])
    a15["200 with Unknown labels and partial flag"]
    e16(["Outcome: Partial result labelled"])
    a17["200 with numerator, denominator and period"]
    e18(["Outcome: Complete report shown"])
  end
  start --> a1
  a1 --> a2
  a2 --> a3
  a3 --> d4
  d4 -->|"UC-12 is not enabled in this release"| a5
  a5 --> e6
  d4 -->|"role is not HPC_OPERATOR or HPC_AUDITOR, or the agency is outside scope"| a7
  a7 --> e8
  d4 -->|"feature enabled and role in scope"| a9
  a9 --> d10
  d10 -->|"query fails or exceeds 10 s"| a11
  a11 --> e12
  d10 -->|"zero records in the period"| a13
  a13 --> e14
  d10 -->|"some records lack category or resolution fields"| a15
  a15 --> e16
  d10 -->|"all records complete"| a17
  a17 --> e18
  classDef final stroke-width:3px
  class e6,e8,e12,e14,e16,e18 final
```

Main flow (all decisions take their main branch):

1. Choose period and agency filter and request the report
2. GET /reports with bearer token and filters
3. Forward with active role and agency scope
4. Aggregate volume, category and resolution for the period
5. 200 with numerator, denominator and period
6. Outcome: Complete report shown

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| a1 | action | HPC and Government Agencies (ACT-G2) | Choose period and agency filter and request the report | FR-04-01 |
| a2 | action | iHanoi Alert Module | GET /reports with bearer token and filters | FR-04-01 |
| a3 | action | iHanoi Alert Module | Forward with active role and agency scope | FR-04-01 |
| d4 | decision | iHanoi Alert Module | Request check? | A-07, D-01, D-28 |
| a5 | action | iHanoi Alert Module | 404 feature not enabled | FR-04-01 |
| e6 | end | iHanoi Alert Module | Outcome: No data returned | SYS-12 |
| a7 | action | iHanoi Alert Module | 403 with no data | FR-04-01 |
| e8 | end | iHanoi Alert Module | Outcome: Denied, no data | SYS-12 |
| a9 | action | iHanoi Alert Module | Aggregate volume, category and resolution for the period | FR-04-01 |
| d10 | decision | iHanoi Alert Module | Aggregate result? | A-02, D-28 |
| a11 | action | iHanoi Alert Module | 503 retryable | FR-04-01 |
| e12 | end | iHanoi Alert Module | Outcome: No data, Retry offered | SYS-12 |
| a13 | action | iHanoi Alert Module | 200 with an empty result | FR-04-01 |
| e14 | end | iHanoi Alert Module | Outcome: Empty state shown | SYS-12 |
| a15 | action | iHanoi Alert Module | 200 with Unknown labels and partial flag | FR-04-01 |
| e16 | end | iHanoi Alert Module | Outcome: Partial result labelled | SYS-12 |
| a17 | action | iHanoi Alert Module | 200 with numerator, denominator and period | FR-04-01 |
| e18 | end | iHanoi Alert Module | Outcome: Complete report shown | SYS-12 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 2 main, 2 alternative and 3 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Exception | UC-12 is not enabled in this release | Release 1 configuration | No data returned | D-01 |
| Exception | role is not HPC_OPERATOR or HPC_AUDITOR, or the agency is outside scope | Police or partner role | Denied, no data | A-07 |
| Main | feature enabled and role in scope | HPC_OPERATOR, last calendar month | continues with the next step | D-28 |
| Exception | query fails or exceeds 10 s | Database error | No data, Retry offered | A-02 |
| Alternative | zero records in the period | Empty month | Empty state shown | D-28 |
| Alternative | some records lack category or resolution fields | Missing category counted as Unknown | Partial result labelled | D-28 |
| Main | all records complete | Resolved 30 of 40 created = 75 percent | Complete report shown | D-28 |

## 4. Object states used

Report data: read only. The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

None. This use case is a system step or an API (see [screen-list](../external-design/screen-list.md), use cases without a screen).

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-01 | Release 1 includes Must and Should functions plus the five previously uncosted screens |
| D-28 | When deferred UC-12 is enabled, reports default to the last calendar month in Asia/Ho_Chi_Minh, with period and agency filters restricted to the user's scope |
| A-07 (assumption) | HPC_OPERATOR and HPC_AUDITOR are the roles for UC-12, UC-14 and UC-15. D-19 already names these two for the audit screen. Reusing them adds no new role. |
| A-02 (assumption) | Client request timeout is 10 s for app-to-gateway calls. Longest single wait the baseline already accepts (AI timeout 10 s in D-09). Beyond it the app shows Retry instead of a spinner. |

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 10 actions, 2 decisions, 6 end states, 19 edges |
| Branch minimums | 2 main, 2 alternative, 3 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
