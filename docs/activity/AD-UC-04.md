# Activity Diagram: AD-UC-04 Geofenced alert

> Generated from one flow model together with [SD-UC-04](../use-case/SD-UC-04.md). Every guard below appears word for word in the sequence diagram and on an edge of the diagram, so the two files cannot contradict each other. Cross-use-case rules are in [system-logic](../architecture/system-logic.md). Values are D-xx decisions in [design-baseline](../architecture/design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| Field | Value |
| :---- | :---- |
| AD ID | `AD-UC-04` |
| Use case | `UC-04 Geofenced alert` |
| Feature | `F-03 Alerts & Notifications` (W0 Table 2) |
| Priority | Should (W4 R2; W1 initial Must; FR-03-01) |
| Primary actor | Citizens & Community Users (ACT-E1). The use case is started by the system, not by the citizen |
| Owner | Owner C (Trần Khánh Ngọc) |
| Lanes | iHanoi Alert Module |
| Inputs | Context Diagram v3 (ENT-CIT, Flow-04 "geofenced alerts and case status") · Use Case Diagram v3 (Citizens to UC-04; UC-09 to UC-04) · Sequence: `SD-UC-01`, SQ-12 (inside alt [confidence > 0.9]) · Architecture/ADR: ADR-001 · W1 row FR-03-01 · CVCA "Response & alert" O4 to E1 |
| Trigger | UC-09 has set a report to Routed and calls UC-04 |
| Preconditions | The report is Routed. A public alert exists only when public_alert_approved is true; OC-01 defines the scoped HPC action that sets or revokes this flag |
| Success end state | Eligible citizens within 1 km receive a redacted alert, or zero recipients is recorded as a valid result |
| Failure end state(s) | Unapproved or unredacted content sends nothing ; Failed pushes are retried 3 times then shown as pending delivery; the case is never rolled back |
| FRs covered | `FR-03-01` · system requirement SYS-04 |
| Business rules applied | none with a BR ID in W1. Only citizens inside the affected geofenced area are notified (FR-03-01) |
| Version / status | v2.0 · rebuilt from the flow model on 28/11/2026; independent peer review not recorded |
| Author | Owner C (Trần Khánh Ngọc) |

## 1. Diagram

Notation: `flowchart` with one subgraph per lane. Rounded stadium with a thick border = end state, diamond = decision, rectangle = action. An edge label is the guard of the branch. `otherwise` is the implicit no branch of an optional or break guard. `next attempt` returns to a retry loop.

```mermaid
flowchart TB
  subgraph L0["iHanoi Alert Module"]
    start(( ))
    a1["Check that the report is Routed and public_alert_approved is true"]
    d2{"report not Routed or public_alert_approved is false?"}
    a3["Audit the suppression reason"]
    e4(["Outcome: No public alert sent"])
    a5["Build the redacted payload: category, neighbourhood area, time, guidance"]
    d6{"payload still contains exact GPS, name, contact or private media?"}
    a7["Audit the redaction failure"]
    e8(["Outcome: No public alert sent"])
    a9["Resolve recipients within 1 km of the pin with alert preference on"]
    d10{"recipient denied location permission or turned alerts off?"}
    a11["Skip that recipient, the alert stays readable by link"]
    d12{"Recipients?"}
    a13["Zero-delivery result recorded as success"]
    e14(["Outcome: Zero delivery recorded"])
    a15["Push the redacted alert"]
    d16{"push fails and fewer than 4 attempts were made?"}
    a17["Retry the same notification ID after 1, 5 or 15 min"]
    d18{"Delivery result?"}
    a19["Mark delivery pending for operators"]
    e20(["Outcome: Delivery pending, case unchanged"])
    a21["Receipt recorded"]
    e22(["Outcome: Redacted alert delivered"])
  end
  start --> a1
  a1 --> d2
  d2 -->|"report not Routed or public_alert_approved is false"| a3
  a3 --> e4
  d2 -->|"otherwise"| a5
  a5 --> d6
  d6 -->|"payload still contains exact GPS, name, contact or private media"| a7
  a7 --> e8
  d6 -->|"otherwise"| a9
  a9 --> d10
  d10 -->|"recipient denied location permission or turned alerts off"| a11
  a11 --> d12
  d10 -->|"otherwise"| d12
  d12 -->|"no eligible recipient within 1 km"| a13
  a13 --> e14
  d12 -->|"at least one eligible recipient within 1 km"| a15
  a15 --> d16
  d16 -->|"push fails and fewer than 4 attempts were made"| a17
  a17 -->|"next attempt"| d16
  d16 -->|"delivered or attempts used"| d18
  d18 -->|"all 4 attempts failed"| a19
  a19 --> e20
  d18 -->|"push delivered"| a21
  a21 --> e22
  classDef final stroke-width:3px
  class e4,e8,e14,e20,e22 final
```

Main flow (all decisions take their main branch):

1. Check that the report is Routed and public_alert_approved is true
2. Build the redacted payload: category, neighbourhood area, time, guidance
3. Resolve recipients within 1 km of the pin with alert preference on
4. Push the redacted alert
5. Receipt recorded
6. Outcome: Redacted alert delivered

## 2. Node trace

| Node | Kind | Lane | Text | Traces to |
| :---- | :---- | :---- | :---- | :---- |
| a1 | action | iHanoi Alert Module | Check that the report is Routed and public_alert_approved is true | FR-03-01 |
| d2 | decision | iHanoi Alert Module | report not Routed or public_alert_approved is false? | D-14 |
| a3 | action | iHanoi Alert Module | Audit the suppression reason | FR-03-01, FR-04-03 |
| e4 | end | iHanoi Alert Module | Outcome: No public alert sent | SYS-04 |
| a5 | action | iHanoi Alert Module | Build the redacted payload: category, neighbourhood area, time, guidance | FR-03-01 |
| d6 | decision | iHanoi Alert Module | payload still contains exact GPS, name, contact or private media? | D-15 |
| a7 | action | iHanoi Alert Module | Audit the redaction failure | FR-03-01, FR-04-03 |
| e8 | end | iHanoi Alert Module | Outcome: No public alert sent | SYS-04 |
| a9 | action | iHanoi Alert Module | Resolve recipients within 1 km of the pin with alert preference on | FR-03-01 |
| d10 | decision | iHanoi Alert Module | recipient denied location permission or turned alerts off? | D-25 |
| a11 | action | iHanoi Alert Module | Skip that recipient, the alert stays readable by link | FR-03-01 |
| d12 | decision | iHanoi Alert Module | Recipients? | D-15, AT-12 |
| a13 | action | iHanoi Alert Module | Zero-delivery result recorded as success | FR-03-01 |
| e14 | end | iHanoi Alert Module | Outcome: Zero delivery recorded | SYS-04 |
| a15 | action | iHanoi Alert Module | Push the redacted alert | FR-03-01 |
| d16 | decision | iHanoi Alert Module | push fails and fewer than 4 attempts were made? | D-25, D-12 |
| a17 | action | iHanoi Alert Module | Retry the same notification ID after 1, 5 or 15 min | FR-03-01 |
| d18 | decision | iHanoi Alert Module | Delivery result? | D-12, ST-05, D-25 |
| a19 | action | iHanoi Alert Module | Mark delivery pending for operators | FR-03-01 |
| e20 | end | iHanoi Alert Module | Outcome: Delivery pending, case unchanged | SYS-04 |
| a21 | action | iHanoi Alert Module | Receipt recorded | FR-03-01 |
| e22 | end | iHanoi Alert Module | Outcome: Redacted alert delivered | SYS-04 |

## 3. Paths, guards and acceptance tests

Every use case has one main path, alternative paths and exception paths. This diagram has 2 main, 2 alternative and 4 exception guards. The example column gives the boundary value to test.

| Path | Guard | Example or boundary to test | Then (outcome) | Basis |
| :---- | :---- | :---- | :---- | :---- |
| Exception | report not Routed or public_alert_approved is false | Routed report without approval flag | No public alert sent | D-14 |
| Exception | payload still contains exact GPS, name, contact or private media | Redaction check finds one forbidden field | No public alert sent | D-15 |
| Alternative | recipient denied location permission or turned alerts off | One user with consent revoked | continues with the next step | D-25 |
| Alternative | no eligible recipient within 1 km | Zero recipients, nearest user at 1.1 km | Zero delivery recorded | D-15, AT-12 |
| Main | at least one eligible recipient within 1 km | Recipient at 999 m | continues with the next step | D-15 |
| Exception | push fails and fewer than 4 attempts were made | Retries at 1, 5 and 15 min after the first send | continues with the next step | D-25, D-12 |
| Exception | all 4 attempts failed | 4 failed attempts | Delivery pending, case unchanged | D-12, ST-05 |
| Main | push delivered | Receipt from the push provider | Redacted alert delivered | D-25 |

## 4. Object states used

Report: unchanged (Routed). Notification: delivered, pending or zero-delivery. The full status list is Submitted, Routed, In Progress, Resolved (W1 FR-01-02); "Handed to Police" is an event, not a status (D-05).

## 5. Screens touched

| Screen | What the user sees | Guard |
| :---- | :---- | :---- |
| [S-F03-01](../external-design/screens/screen-spec-S-F03-01.md) | No alert is shown to citizens | report not Routed or public_alert_approved is false |
| [S-F03-01](../external-design/screens/screen-spec-S-F03-01.md) | Nobody is notified, no screen change | no eligible recipient within 1 km |
| [S-F03-01](../external-design/screens/screen-spec-S-F03-01.md) | Operator sees delivery pending | all 4 attempts failed |

## 6. Decisions and assumptions applied

| ID | Rule |
| :---- | :---- |
| D-14 | Police receives all missing cases and only ordinary incidents explicitly marked `police_required` by routing policy |
| D-15 | Public geofence radius is 1 km from the incident pin |
| D-25 | Geofenced push targets accounts whose last consented app location is within 1 km and whose alert preference is on |
| D-12 | Auto route or Hanoi Portal handoff uses an idempotent delivery ID |
| ST-05 | A notification failure never rolls back a saved case |

Acceptance cases from the baseline: AT-12 (see [design-baseline](../architecture/design-baseline.md) section F).

## 7. Verification log

| Check | Result |
| :---- | :---- |
| Size | 11 actions, 6 decisions, 5 end states, 25 edges |
| Branch minimums | 2 main, 2 alternative, 4 exception guards (minimum 1 alternative and 1 exception) |
| Guards equal in SD and AD | Checked by `tools/verify_design_docs.py` for every use case |
| Mermaid renders | Checked by `tools/verify_design_docs.py` with `mmdc` |
| Every end state is reachable and every path ends | By construction of the model and re-checked by the verifier |
| Lanes use the actor names of the register in [w0-scope](../function-list/w0-scope.md) section 6 | Yes |
| Independent review | Not performed. The author and the checker are the same team |
