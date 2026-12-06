# Activity Diagram: AD-UC-10 Notify the nearest police station

> Generated from one flow model together with [SD-UC-10](../use-case/SD-UC-10.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-10` |
| Use case | `UC-10 Notify the nearest police station` |
| Feature | `F-03 Alerts & Notifications` |
| Priority | Must (W4 R1; W1 initial Must; FR-03-02) |
| Primary actor | Police (ACT-P2), as recipient; the module initiates automatically from a business event |
| Owner | Owner C (Trần Khánh Ngọc) |
| Lanes | iHanoi Alert Module · Police (ACT-P2) |
| Inputs | Context Diagram v3 (entity Police, Flow-09, Flow-10) · Use Case Diagram v3 (UC-10; UC-05 to UC-10) · Sequence v3: SQ-12 (shared with UC-04) · Architecture/ADR: none · W0 Tables 1, 2 and 4 · W1 row FR-03-02 (FR-03-02-BE) · W4 |
| Trigger | UC-05 queued a missing-case notice, or a routed incident has police_required set |
| Preconditions | The case is stored. The station directory has a version |
| Success end state | The nearest active station receives the notice in the app, the in-app receipt is stored with its time |
| Failure end state(s) | No station or no receipt after 4 attempts goes to the HPC operator queue; delivery is never claimed without a receipt |
| FRs covered | `FR-03-02` · system requirement SYS-10 |
| Business rules applied | BR-06: the nearest police station is notified automatically (FR-03-02); nearest station is decided in D-13 and D-26 |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner C (Trần Khánh Ngọc) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["iHanoi Alert Module"]
    start(( ))
    d1{"ordinary incident with police_required false?"}
    e2(["Outcome: No police notice"])
    a3["Find the nearest active station by Haversine distance from the case pin"]
    d4{"case pin missing or no active station has coordinates?"}
    a5["Send the case to the HPC operator queue"]
    e6(["Outcome: Case saved, operator queue"])
    d7{"two stations have equal distance?"}
    a8["Choose the lower station ID and record the directory version"]
    a9["Send an idempotent notice, in-app and push"]
    a10["In-app notice and push prompt"]
    d11{"no in-app receipt and fewer than 4 attempts were made?"}
    a12["Resend the same notice ID after 1, 5 or 15 min"]
    d13{"Receipt?"}
    a14["Pending retry, delivery not claimed"]
    a15["Escalate to the HPC operator queue"]
    e16(["Outcome: Pending, operator notified"])
    a18["Receipt and timestamp stored"]
    d19{"push provider failed but the in-app receipt exists?"}
    a20["Retry only the push, the case stays delivered"]
    e21(["Outcome: Notice delivered to the nearest station"])
  end
  subgraph L1["Police (ACT-P2)"]
    a17["In-app receipt"]
  end
  start --> d1
  d1 -->|"ordinary incident with police_required false"| e2
  d1 -->|"otherwise"| a3
  a3 --> d4
  d4 -->|"case pin missing or no active station has coordinates"| a5
  a5 --> e6
  d4 -->|"otherwise"| d7
  d7 -->|"two stations have equal distance"| a8
  a8 --> a9
  d7 -->|"otherwise"| a9
  a9 --> a10
  a10 --> d11
  d11 -->|"no in-app receipt and fewer than 4 attempts were made"| a12
  a12 -->|"next attempt"| d11
  d11 -->|"receipt or attempts used"| d13
  d13 -->|"no in-app receipt after 4 attempts"| a14
  a14 --> a15
  a15 --> e16
  d13 -->|"in-app receipt received"| a17
  a17 --> a18
  a18 --> d19
  d19 -->|"push provider failed but the in-app receipt exists"| a20
  a20 --> e21
  d19 -->|"otherwise"| e21
  classDef final stroke-width:3px
  class e2,e6,e16,e21 final
```

Main flow (all decisions take their main branch):

1. Find the nearest active station by Haversine distance from the case pin
2. Send an idempotent notice, in-app and push
3. In-app notice and push prompt
4. In-app receipt
5. Receipt and timestamp stored
6. Outcome: Notice delivered to the nearest station

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| d1 | decision | iHanoi Alert Module | ordinary incident with police_required false? | D-14 |
| e2 | end | iHanoi Alert Module | Outcome: No police notice | SYS-10 |
| a3 | action | iHanoi Alert Module | Find the nearest active station by Haversine distance from the case pin | FR-03-02 |
| d4 | decision | iHanoi Alert Module | case pin missing or no active station has coordinates? | D-26 |
| a5 | action | iHanoi Alert Module | Send the case to the HPC operator queue | FR-03-02 |
| e6 | end | iHanoi Alert Module | Outcome: Case saved, operator queue | SYS-10 |
| d7 | decision | iHanoi Alert Module | two stations have equal distance? | D-26, AT-15 |
| a8 | action | iHanoi Alert Module | Choose the lower station ID and record the directory version | FR-03-02 |
| a9 | action | iHanoi Alert Module | Send an idempotent notice, in-app and push | FR-03-02 |
| a10 | action | iHanoi Alert Module | In-app notice and push prompt | FR-03-02 |
| d11 | decision | iHanoi Alert Module | no in-app receipt and fewer than 4 attempts were made? | D-12, D-13 |
| a12 | action | iHanoi Alert Module | Resend the same notice ID after 1, 5 or 15 min | FR-03-02 |
| d13 | decision | iHanoi Alert Module | Receipt? | D-12, AT-09, D-13 |
| a14 | action | iHanoi Alert Module | Pending retry, delivery not claimed | FR-03-02 |
| a15 | action | iHanoi Alert Module | Escalate to the HPC operator queue | FR-03-02 |
| e16 | end | iHanoi Alert Module | Outcome: Pending, operator notified | SYS-10 |
| a17 | action | Police (ACT-P2) | In-app receipt | FR-03-02 |
| a18 | action | iHanoi Alert Module | Receipt and timestamp stored | FR-03-02 |
| d19 | decision | iHanoi Alert Module | push provider failed but the in-app receipt exists? | D-13 |
| a20 | action | iHanoi Alert Module | Retry only the push, the case stays delivered | FR-03-02 |
| e21 | end | iHanoi Alert Module | Outcome: Notice delivered to the nearest station | SYS-10 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 1 main, 3 alternative and 3 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Alternative | ordinary incident with police_required false | Incident category without police rule | No police notice | D-14 |
| Exception | case pin missing or no active station has coordinates | Empty directory or no coordinates | Case saved, operator queue | D-26 |
| Alternative | two stations have equal distance | Same distance at metre precision | continues with the next step | D-26, AT-15 |
| Exception | no in-app receipt and fewer than 4 attempts were made | Retries at 1, 5 and 15 min | continues with the next step | D-12, D-13 |
| Exception | no in-app receipt after 4 attempts | Four attempts, no receipt | Pending, operator notified | D-12, AT-09 |
| Main | in-app receipt received | Receipt with station ID and time | Notice delivered to the nearest station | D-13 |
| Alternative | push provider failed but the in-app receipt exists | Push error, receipt present | continues with the next step | D-13 |

## 4. Object states used

Case: unchanged. Notice: delivered, pending or queued. The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

| Screen | What the user sees | Guard |
| :---- | :---- | :---- |
| [S-F03-02](../external-design/screens/screen-spec-S-F03-02.md) | No notice appears, operator queue gets the case | case pin missing or no active station has coordinates |
| [S-F03-02](../external-design/screens/screen-spec-S-F03-02.md) | Notice pending, no delivery claim | no in-app receipt after 4 attempts |
| [S-F03-02](../external-design/screens/screen-spec-S-F03-02.md) | Notice appears in the station list | in-app receipt received |

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-13 | Agency and police lookup uses the versioned agency/station directory, category + geographic service area, then the nearest eligible station by distance |
| D-14 | Police receives all missing cases and only ordinary incidents explicitly marked `police_required` by routing policy |
| D-26 | Station distance uses the Haversine great-circle distance from the case's last-known pin to active station coordinates in the versioned Government Agency & Routing Directory |
| D-12 | Auto route or Hanoi Portal handoff uses an idempotent delivery ID |

Acceptance cases from the baseline: AT-15, AT-09 (see [design-baseline](../architecture/design-baseline.md) section F).

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 11 actions, 6 decisions, 4 end states, 25 edges |
| Branch minimums | 1 main, 3 alternative, 3 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
