# Architecture

> Lesson 4 · Reconstructed from sequence lifelines, the FE/BE/INT function list and the workbook. The source-derived requirements are separated from the **team's submission decisions** in [design-baseline.md](design-baseline.md). That baseline resolves implementation gaps without claiming to be an official Hanoi policy.

## 1. Requirements

Requirements form one chain: **SR** (stakeholder requirement, from the problems of [CVCA §4](../context/cvca.md)) → **SYS** (system requirement) → **FR** (function-list row in [W1](../function-list/w1-function-list.md)) → **UC** → **SD** and **AD** → **Screen**. Values are team design decisions D-xx in [design-baseline](design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md); they are not claims of official Hanoi policy.

Supporting actions that the 17 source UCs do not name are specified in [operational closures](operational-closures.md): approval of public alerts, resolution of operator queue items, core-platform role and preference inputs, and versioned configuration. The OC table identifies the source FR/SYS/UC, owner, entry point and outcome. These are team design extensions, not additional source requirements or evidence that an external client already exists.

### 1.1 Stakeholder requirements (SR)

The master list stays in [CVCA §5](../context/cvca.md); it is repeated here with the rationale so this file can be read alone. The verifier checks that both lists are identical.

| SR | Stakeholder | Requirement | Rationale | Problems addressed | Source functions |
|---|---|---|---|---|---|
| SR-01 | E1 | Report an incident with description, media and GPS | An agency can only act on a report that says what happened and where. Description, media and GPS also feed duplicate detection and routing. | P-2, P-3 | FR-01-01 |
| SR-02 | E1 | See the status of my report | Citizens get little feedback today. A visible status answers the question that otherwise becomes a phone call. | P-4 | FR-01-02 |
| SR-03 | E1 | Report a missing person, pet or asset; help find them | Missing person, pet and asset cases have no dedicated flow. They need their own record, police notice and sightings. | P-5 | FR-01-03, FR-01-05 |
| SR-04 | E1 | Be alerted to relevant incidents near me | A nearby citizen can only act on an incident they know about, and only the safe part of a report may be public. | P-4 | FR-03-01 |
| SR-05 | O1 | Receive each report at the right agency without manual triage | Staff classify complaints by hand and the route is unclear. Automatic routing removes the triage step when the AI is confident. | P-1, P-2 | FR-02-02, FR-02-03 |
| SR-06 | O1 / HPC | Avoid duplicate reports | The same incident reported by many citizens floods the agency. One report with one ID keeps the work item single. | P-1 | FR-02-01 |
| SR-07 | O1 | Uncertain cases get verified before routing | A wrong automatic route is worse than a slow one. Uncertain cases need a second source or a person before they are routed. | P-2 | FR-02-04, FR-02-05 |
| SR-08 | Police | Be notified automatically about cases needing them; update case status | Police must hear about missing cases and police-relevant incidents without being asked, and must be able to move the case forward. | P-5 | FR-03-02, FR-01-04 |
| SR-09 | G2 / HPC | Oversee SLA performance and audit every state change | HPC directs and funds the operation, so it must see whether routing and resolution meet their targets and who changed what. | P-3 | FR-04-02, FR-04-03; FR-04-01 deferred |
| SR-10 | P1 / O3 | Connect through authenticated APIs and synced data | Partners and government data sources join the module only through authenticated, role-checked interfaces. | – | FR-05-01, FR-05-02, FR-05-03 (FR-05-03 has no UC and no SYS; it is covered by NFR-04, see below) |

### 1.2 System requirements (SYS)

Each SYS states observable behaviour, why it exists, a measurable target and the SR it serves. A target that comes from a decision cites D-xx or ST-xx; a value the baseline did not fix is an assumption A-xx. Release priority follows W4.

| System ID | The system shall | Rationale | Measurable target | Linked SR | FR | UC | W4 scope |
|---|---|---|---|---|---|---|---|
| SYS-01 | Validate an incident description and location, reject invalid input without creating a record, and return an ID and Submitted status after persistence. | Reports with an empty or oversize description, no location or bad media are cut off before any record exists. Only a stored report gets an ID. | Description 1 to 1,000 characters after trim, details at most 500, at most 3 media files (D-06). Submit acknowledgement p95 at most 3 s after upload (D-32). | SR-01 | FR-01-01 | UC-01 | Must |
| SYS-02 | Check a new incident against nearby reports in a time window and return the existing ID for a likely duplicate without creating another report. | Duplicates are found before creation, otherwise two work items exist for one incident (P-1). | Duplicate when within 100 m and 24 h and similarity at least 0.85, boundaries inclusive (D-08, AT-01, AT-02). Matching call limit 3 s (A-01). | SR-06 | FR-02-01 | UC-02 | Should; dependency of UC-01 |
| SYS-03 | Show only the signed-in citizen's reports and their current four-state status. | Status visibility answers the passive-response problem (P-4) and must not leak other citizens' reports. | Status read p95 at most 2 s (D-32). A foreign ID and an unknown ID return the same response (D-17, AT-10). | SR-02 | FR-01-02 | UC-03 | Should |
| SYS-04 | Send a public alert only for a routed incident explicitly approved for public attention and recipients inside the configured geofence. | Public attention is a privacy decision. Sending nothing is safer than sending an unapproved or unredacted alert. | Radius 1 km from the pin (D-15). No alert without public_alert_approved (AT-11). A recipient at 1.1 km gets none (AT-12). Zero recipients is a success. | SR-04 | FR-03-01 | UC-04 | Should |
| SYS-05 | Validate and create a distinct missing person, pet or asset case with its last-known location. | Missing cases are a different record with different rules (P-5). | Kind, description 1 to 1,000 characters and a last-known pin are required (D-06). Police notice queued after save. | SR-03 | FR-01-03 | UC-05 | Must |
| SYS-06 | Permit an authorised officer to change a case to In Progress or Resolved and record an audit entry atomically. | Officers move a case forward, and every move must be traceable and safe against concurrent edits. | Allowed transitions only (ST-01). Stale version returns 409, wrong role 403 (D-17). Zero status changes without an audit event (AT-08). | SR-08 | FR-01-04, FR-04-03 | UC-06 | Should; audit Must |
| SYS-07 | Request an AI category and score, retain its provenance, and send absent or invalid results to manual review. | Routing needs a category and a confidence that can be judged. A bad AI answer must never route a report. | AI wait 10 s plus one immediate retry, valid score 0 to 1 (D-09). Invalid result goes to review. | SR-05 | FR-02-02 | UC-07 | Must |
| SYS-08 | Choose the auto path only for a valid score > 0.90 and a matching agency; otherwise hold for review or send to the manual path. | The 0.90 policy keeps risky routes out of the automatic path. | Auto route only when score is above 0.90 and an agency matches. Exactly 0.90 is manual (D-09, AT-03, AT-04). | SR-05, SR-07 | FR-02-03 | UC-08 | Must |
| SYS-09 | Deliver an auto-routed report to the selected agency once, then set Routed and audit the change. | Routed must mean the agency received the report, otherwise the report is lost silently. | Delivery attempts at 0, 1, 5 and 15 min with one delivery ID, then the operator queue (D-12). Routed only after acknowledgement (AT-06, AT-07). | SR-05 | FR-02-03, FR-04-03 | UC-09 | Must |
| SYS-10 | Select the nearest eligible police station for a missing case or police-relevant routed report and record delivery success or retry. | The nearest station is the one that can act, and a notice that is not confirmed must not look delivered. | Haversine distance, equal distance goes to the lower station ID (D-26, AT-15). Four attempts then the operator queue (D-12, AT-09). | SR-08 | FR-03-02 | UC-10 | Must |
| SYS-11 | Accept a sighting only for an active case and link it to that case without exposing the reporter to other citizens. | Sightings help only while the case is active, and the reporter must stay private. | Description at most 500 characters (D-06). Resolved case rejects a sighting, a case closed during entry returns 409 (D-27, AT-16). | SR-03 | FR-01-05 | UC-11 | Could |
| SYS-12 | Generate aggregate volume, category and resolution reports only for authorised staff. | Aggregate figures show volume and resolution to HPC. Deferred in Release 1. | Last calendar month by default, numerator and denominator shown, Unknown labelled (D-28). Roles per A-07. | SR-09 | FR-04-01 | UC-12 | Won't (deferred) |
| SYS-13 | Cross-check uncertain categories against available LGSP data; treat missing or stale data as unconfirmed. | A second data source can confirm a category, but stale data must not confirm anything. | Snapshot age at most 26 h, query limit 5 s, otherwise unconfirmed (D-10, D-29, AT-17). | SR-07, SR-10 | FR-02-04 | UC-13 | Could; dependency of UC-17 |
| SYS-14 | Compute and display routing and resolution duration against configured SLA thresholds. | HPC must see whether the module meets its own targets. | Routing 2 h and resolution 24 h (D-18). Breach is strictly greater than the threshold (A-06). Missing threshold shows unavailable (AT-14). | SR-09 | FR-04-02 | UC-14 | Could |
| SYS-15 | Append an audit event for every state change and show it only to authorised staff. | An audit trail only helps if no state change can skip it. | 100 percent of state changes have an event in the same transaction (ST-03, AT-08). Audit view limited to HPC_OPERATOR and HPC_AUDITOR (D-19). | SR-09 | FR-04-03 | UC-15 | Must |
| SYS-16 | Authenticate partner requests, authorise each endpoint by role, and reject unauthorised access without revealing case data. | Partners are outside the trust boundary, so every call is authenticated and scoped. | 401, 403, 422, 429 and 503 per D-22. At most 60 calls per minute per credential (D-22, AT-13). | SR-10 | FR-05-01, FR-05-02 | UC-16 | Must |
| SYS-17 | Queue an unconfirmed or unavailable cross-check for an authorised reviewer; only a verified category may return to routing. | Uncertain reports need a person, and a queue must not stall silently. | Item unattended for 2 h is reassigned to HPC_OPERATOR and marked overdue (D-30, AT-18). Cannot verify keeps the report Submitted (AT-05). | SR-07 | FR-02-05 | UC-17 | Must |

**Release dependency:** SYS-17 is Must while SYS-13 is Could. For Release 1, absent LGSP data goes directly to the UC-17 queue. The two reviewer screens are in the Release 1 plan ([screen-list](../external-design/screen-list.md)). Failed AI, absent agency mapping, failed portal handoff and failed notification cannot silently advance the report state; the rules are in [system-logic](system-logic.md).

### 1.3 Traceability matrix

One row per system requirement. `SD` and `AD` are the sequence and activity files of the use case; Screen is the screen that shows the behaviour, or the reason there is none.

| SR | SYS | FR | UC | SD | AD | Screen |
|---|---|---|---|---|---|---|
| SR-01 | SYS-01 | FR-01-01 | UC-01 | [SD-UC-01](../use-case/SD-UC-01.md) | [AD-UC-01](../activity/AD-UC-01.md) | [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) |
| SR-06 | SYS-02 | FR-02-01 | UC-02 | [SD-UC-02](../use-case/SD-UC-02.md) | [AD-UC-02](../activity/AD-UC-02.md) | [S-F01-01](../external-design/screens/screen-spec-S-F01-01.md) |
| SR-02 | SYS-03 | FR-01-02 | UC-03 | [SD-UC-03](../use-case/SD-UC-03.md) | [AD-UC-03](../activity/AD-UC-03.md) | [S-F01-02](../external-design/screens/screen-spec-S-F01-02.md), [S-F01-03](../external-design/screens/screen-spec-S-F01-03.md) |
| SR-04 | SYS-04 | FR-03-01 | UC-04 | [SD-UC-04](../use-case/SD-UC-04.md) | [AD-UC-04](../activity/AD-UC-04.md) | [S-F03-01](../external-design/screens/screen-spec-S-F03-01.md) |
| SR-03 | SYS-05 | FR-01-03 | UC-05 | [SD-UC-05](../use-case/SD-UC-05.md) | [AD-UC-05](../activity/AD-UC-05.md) | [S-F01-04](../external-design/screens/screen-spec-S-F01-04.md) |
| SR-08 | SYS-06 | FR-01-04, FR-04-03 | UC-06 | [SD-UC-06](../use-case/SD-UC-06.md) | [AD-UC-06](../activity/AD-UC-06.md) | [S-F01-06](../external-design/screens/screen-spec-S-F01-06.md) |
| SR-05 | SYS-07 | FR-02-02 | UC-07 | [SD-UC-07](../use-case/SD-UC-07.md) | [AD-UC-07](../activity/AD-UC-07.md) | none: system step |
| SR-05, SR-07 | SYS-08 | FR-02-03 | UC-08 | [SD-UC-08](../use-case/SD-UC-08.md) | [AD-UC-08](../activity/AD-UC-08.md) | none: system step |
| SR-05 | SYS-09 | FR-02-03, FR-04-03 | UC-09 | [SD-UC-09](../use-case/SD-UC-09.md) | [AD-UC-09](../activity/AD-UC-09.md) | none: system step |
| SR-08 | SYS-10 | FR-03-02 | UC-10 | [SD-UC-10](../use-case/SD-UC-10.md) | [AD-UC-10](../activity/AD-UC-10.md) | [S-F03-02](../external-design/screens/screen-spec-S-F03-02.md) |
| SR-03 | SYS-11 | FR-01-05 | UC-11 | [SD-UC-11](../use-case/SD-UC-11.md) | [AD-UC-11](../activity/AD-UC-11.md) | [S-F01-05](../external-design/screens/screen-spec-S-F01-05.md) |
| SR-09 | SYS-12 | FR-04-01 | UC-12 | [SD-UC-12](../use-case/SD-UC-12.md) | [AD-UC-12](../activity/AD-UC-12.md) | none: deferred |
| SR-07, SR-10 | SYS-13 | FR-02-04 | UC-13 | [SD-UC-13](../use-case/SD-UC-13.md) | [AD-UC-13](../activity/AD-UC-13.md) | none: system step |
| SR-09 | SYS-14 | FR-04-02 | UC-14 | [SD-UC-14](../use-case/SD-UC-14.md) | [AD-UC-14](../activity/AD-UC-14.md) | [S-F04-01](../external-design/screens/screen-spec-S-F04-01.md) |
| SR-09 | SYS-15 | FR-04-03 | UC-15 | [SD-UC-15](../use-case/SD-UC-15.md) | [AD-UC-15](../activity/AD-UC-15.md) | [S-F04-02](../external-design/screens/screen-spec-S-F04-02.md) |
| SR-10 | SYS-16 | FR-05-01, FR-05-02 | UC-16 | [SD-UC-16](../use-case/SD-UC-16.md) | [AD-UC-16](../activity/AD-UC-16.md) | none: API |
| SR-07 | SYS-17 | FR-02-05 | UC-17 | [SD-UC-17](../use-case/SD-UC-17.md) | [AD-UC-17](../activity/AD-UC-17.md) | [S-F02-01](../external-design/screens/screen-spec-S-F02-01.md), [S-F02-02](../external-design/screens/screen-spec-S-F02-02.md) |

Coverage in the other direction:

| SR | Covered by SYS | Through UC |
|---|---|---|
| SR-01 | SYS-01 | UC-01 |
| SR-02 | SYS-03 | UC-03 |
| SR-03 | SYS-05, SYS-11 | UC-05, UC-11 |
| SR-04 | SYS-04 | UC-04 |
| SR-05 | SYS-07, SYS-08, SYS-09 | UC-07, UC-08, UC-09 |
| SR-06 | SYS-02 | UC-02 |
| SR-07 | SYS-08, SYS-13, SYS-17 | UC-08, UC-13, UC-17 |
| SR-08 | SYS-06, SYS-10 | UC-06, UC-10 |
| SR-09 | SYS-12, SYS-14, SYS-15 | UC-12, UC-14, UC-15 |
| SR-10 | SYS-13, SYS-16 | UC-13, UC-16 |

Every SR has at least one SYS and every SYS has at least one UC (checked by `tools/verify_design_docs.py`). Two function rows have no use case and therefore no SYS: FR-05-03 (automatic staging deployment, Should) is covered by NFR-04 below, and FR-03-03 (Won't) is deferred.

### 1.4 Functional grouping
The 19 L2 functions in [w1-function-list.md](../function-list/w1-function-list.md), grouped by feature, implement the SYS requirements in 1.2:

| Feature | Functions | Release priority (W4) |
|---|---|---|
| F-01 Incident & Case Reporting | FR-01-01…05 | Must: 01, 03 · Should: 02, 04 · Could: 05 |
| F-02 AI Classification & Smart Routing | FR-02-01…05 | Must: 02, 03, 05 · Should: 01 · Could: 04 |
| F-03 Alerts & Notifications | FR-03-01…03 | Must: 02 · Should: 01 · Won't: 03 |
| F-04 Oversight & Analytics | FR-04-01…03 | Must: 03 · Could: 02 · Won't: 01 |
| F-05 Platform Integration & Access | FR-05-01…03 | Must: 01, 02 · Should: 03 |

### 1.5 Non-functional requirements (derived; no NFR document exists)
| ID | Requirement | Source | Status |
|---|---|---|---|
| NFR-01 | Role-based access on every endpoint | FR-05-02 | Specified (EARS) |
| NFR-02 | Every state change is audited | FR-04-03 | Specified |
| NFR-03 | Authenticated partner API access | FR-05-01 | Specified |
| NFR-04 | Automatic staging deployment after merge to main | FR-05-03 | Specified; Should |
| NFR-05 | Expected load about 2,000 reports a year (about 5–6 a day) | Cash-flow assumption S19 | Unverified |
| NFR-06 | Gateway p95 read ≤2 s; submit acknowledgement ≤3 s after upload; monthly availability ≥99.5%; durable retry queue | Team design D-32 | Submission acceptance target, not source requirement |
| NFR-07 | Private media/GPS behind role checks, public redaction and 90-day post-resolution test retention | Team design D-20 | Submission data-handling target |

## 2. Functional design

```mermaid
flowchart TB
  Citizen[Citizen] --> Validate{Valid description and location?}
  Validate -->|no| FieldError[Field error; no record]
  Validate -->|yes| Duplicate{UC-02 likely duplicate?}
  Duplicate -->|yes| Existing[Return existing ID; no create]
  Duplicate -->|unavailable| Retry[Controlled retry or review]
  Duplicate -->|no| Save[UC-01 save Submitted]
  Save --> AI[UC-07 classify and score]
  AI --> ValidAI{Valid category and score?}
  ValidAI -->|no| Review
  ValidAI -->|yes| Score{Score > 0.90 and agency matched?}
  Score -->|yes| Auto[UC-09 agency handoff]
  Score -->|no| LGSP{UC-13 available and confirms?}
  LGSP -->|yes| Portal[Hanoi Portal handoff]
  LGSP -->|no or unavailable| Review[UC-17 human review]
  Review -->|verified| Portal
  Review -->|cannot verify| Hold[Remain Submitted in queue]
  Auto --> Receipt{Agency receipt?}
  Portal --> Receipt
  Receipt -->|yes| Routed[Routed plus UC-15 audit]
  Receipt -->|no| Retry
  Routed --> Public{Public alert approved?}
  Public -->|yes| Alert[UC-04 geofenced alert]
  Public -->|no| NoPublic[No public alert]
  Missing[UC-05 missing case] --> Police[UC-10 police notice]
  Missing --> Sightings[UC-11 sightings while active]
  Routed --> Status[UC-03 status view]
  Routed --> SLA[UC-14 SLA dashboard]
  Routed --> Audit[UC-15 audit view]
```

This is the functional decision path, not a claim that every branch ships in the Must release. UC-13, UC-11 and UC-14 retain their W4 priorities. UC-12 is deferred; UC-16 and FR-05-02 guard all relevant API entry points. The full failure matrix is in [system-logic](system-logic.md).

Main data: Incident Report, Missing Case, SLA & Routing Metrics, Audit Trail (maintained); Citizen Account Directory, Agency & Routing Directory, LGSP Integrated Data (read only). See [w0-scope.md](../function-list/w0-scope.md) Table 4.

## 3. Physical design

Every sequence diagram uses only the participants below. The component ID (CMP-xx) is the one printed in the diagram.

### 3.1 Components

| ID | Component | Responsibility | Functions | Boundary |
|---|---|---|---|---|
| CMP-01 | iHanoi Mobile App | Capture reports, show status, alerts and the staff screens | all FE rows | Inside the module |
| CMP-02 | API Gateway | Authenticate, check scope and role, rate limit, route and expose partner endpoints | FR-05-01, FR-05-02 | Inside the module |
| CMP-03 | Alert Service | Business logic: validation, duplicates, routing rules, status, audit | all BE rows | Inside the module |
| CMP-04 | Review and Delivery Queue | Durable review items, delivery retries and operator escalation with idempotency keys | FR-02-05, FR-02-03, FR-03-02 | Inside the module |
| CMP-05 | AI Service | Category and confidence score | FR-02-02-INT | Behind the Alert Service (ADR-003) |
| CMP-06 | Database | Reports, cases, metrics, audit | ILFs | Inside the module |
| CMP-07 | Notification Service | Push alerts and police notices | FR-03-01-INT, FR-03-02 | Inside the module |
| CMP-08 | LGSP | Government data snapshot and cross-check | FR-02-04-INT | External (O3) |
| CMP-09 | Hanoi Portal | Target of manual routing (context Flow-11) | FR-02-03-INT | External (O2) |
| CMP-10 | Agency and Station Directory | Versioned agency and police-station lookup, read only | FR-02-03-INT | Read-only data of the Government Agency and Routing Directory |
| CMP-11 | Responsible agency endpoint | Receives an auto-routed report and acknowledges it | FR-02-03-INT | External (part of O1) |

### 3.2 Actors in the sequences

| Alias | Actor | Register code |
|---|---|---|
| CIT | Citizen (ACT-E1) | ACT-E1 |
| NCIT | Nearby citizen (ACT-E1) | ACT-E1 |
| OFC | Police officer or HPC staff (ACT-P2, ACT-G2) | ACT-P2 or ACT-G2 |
| POL | Police station (ACT-P2) | ACT-P2 |
| HPC | HPC staff (ACT-G2) | ACT-G2 |
| RVW | HPC reviewer (ACT-G2) | ACT-G2 with role HPC_REVIEWER |
| PTN | Technology partner (ACT-P1) | ACT-P1 |

Actor codes follow the register in [w0-scope.md](../function-list/w0-scope.md) §6 (CVCA codes are the master).

### 3.3 Component diagram

```mermaid
flowchart LR
  App[CMP-01 iHanoi Mobile App] --> GW[CMP-02 API Gateway]
  Partner[ACT-P1 Technology partners] --> GW
  GW --> BE[CMP-03 Alert Service]
  BE --> DB[(CMP-06 Database)]
  BE --> Q[(CMP-04 Review and Delivery Queue)]
  Q --> BE
  BE --> AI[CMP-05 AI Service]
  BE --> NS[CMP-07 Notification Service]
  BE --> LGSP[CMP-08 LGSP]
  BE --> HP[CMP-09 Hanoi Portal]
  BE --> DIR[(CMP-10 Agency and Station Directory)]
  BE --> AGY[CMP-11 Responsible agency endpoint]
  NS --> App
  NS --> Police[ACT-P2 Police]
```

## 4. Three layers

The workbook's three technical layers drive both cost and scheduling:

| Layer | What lives here | L3 rows | Base h | AI leverage | Band |
|---|---|---|---|---|---|
| FE | Mobile screens, forms, dashboards | 8 | 52 | 0.35 | Junior |
| BE | Business logic, state, persistence, authorisation | 17 | 136 | 0.70 | Senior |
| INT | AI service, LGSP, push, Hanoi Portal, gateway, CI/CD | 6 | 80 | 1.00 | Senior |

(Hours are from W1. INT is 30% of base hours but 108 of 237.4 in-scope person-hours, about 45%, and is built first.)

## 5. Decisions

| ADR | Decision | Status |
|---|---|---|
| [ADR-001](adr/ADR-001-confidence-threshold-routing.md) | Route by team policy threshold 0.90 | Submission baseline D-09 |
| [ADR-002](adr/ADR-002-api-gateway-rbac.md) | Single API gateway with role-based access | Submission baseline D-02/04/21/22 |
| [ADR-003](adr/ADR-003-ai-service-boundary.md) | AI classification as a separate service behind the backend | Submission baseline D-09 |
| [ADR-004](adr/ADR-004-lgsp-daily-batch.md) | LGSP data via daily batch sync when Could scope ships | Submission baseline D-10/29 |
| [ADR-005](adr/ADR-005-module-boundary.md) | Alert Module as a bounded module inside iHanoi | Submission baseline D-01/21 |
