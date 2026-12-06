# System logic and exception contract

> Submission baseline, 28/11/2026. This file holds the rules that cut across use cases: the status lifecycle, timeouts and retries, escalation, empty geofence and duplicate handling. Per-use-case flows with guards and boundary values are in the sequence and activity files, and the table in section 7 is generated from the same flow models. Numeric values are D-xx in [design-baseline](design-baseline.md) or labelled assumptions A-xx in [assumptions](../project/assumptions.md); they are team design decisions, not claims of official Hanoi policy.

## 1. State and transaction rules

| Rule | Contract |
|---|---|
| ST-01 | Incident status is Submitted → Routed → In Progress → Resolved. Missing cases begin Submitted and may go directly to In Progress when police accepts the case, then Resolved; they do not need an agency-routing step. Invalid transitions are rejected. “Handed to Police” is a handoff event, not a fifth status. D-05 |
| ST-02 | Duplicate detection occurs before creation. The same idempotency key returns the original ID. Candidate rule: 100 m, 24 h, description similarity ≥0.85; a likely duplicate returns its ID without creating another record. Matching failure holds submission for retry. D-08 |
| ST-03 | A state change and its audit entry commit in one transaction. On audit write failure, roll back the state change. Initial creation, handoffs and reviewer decisions also write audit events. D-19 |
| ST-04 | Failed agency or Hanoi Portal delivery leaves the report Submitted. Retry after 1, 5 and 15 min using one delivery ID; Routed requires receiver acknowledgement. D-12 |
| ST-05 | Notification failure never rolls back an already saved case or acknowledged route; enqueue retry and show delivery pending to authorised operators. D-13 |
| ST-06 | Public alerts require approval and contain only redacted area/category/guidance. Missing cases require owner opt-in plus HPC approval before a public notice. D-15, D-16 |

## 2. Status lifecycle

```mermaid
stateDiagram-v2
  state "In Progress" as InProgress
  [*] --> Submitted: report or case saved with its audit event
  Submitted --> Routed: agency or Portal acknowledgement (incident)
  Submitted --> InProgress: police acknowledges (missing case)
  Routed --> InProgress: officer starts work
  InProgress --> Resolved: officer resolves
  Resolved --> [*]
```

| From | To | Trigger | Guard | Who or what | Audit |
|---|---|---|---|---|---|
| none | Submitted | UC-01 or UC-05 save | Input valid, key not used, no duplicate, write succeeds | Citizen | Creation event, same transaction |
| Submitted | Routed | UC-09 or UC-08 delivery acknowledged | Acknowledgement carries delivery ID, receiver ID and time | System | Event, same transaction |
| Submitted | In Progress | UC-10 acknowledged by police | Missing case only | Police | Event, same transaction |
| Routed | In Progress | UC-06 | Role allowed, station scope, version current | Police or HPC staff | Event, same transaction |
| In Progress | Resolved | UC-06 | Role allowed, station scope, version current | Police or HPC staff | Event, same transaction |
| Submitted, Routed, In Progress | same status | UC-06 repeated request | Target equals current status | Police or HPC staff | None (A-10) |
| any other pair | rejected | UC-06 | Transition not allowed by ST-01, for example Resolved to In Progress or Submitted to Resolved | Police or HPC staff | Security event only when the role was wrong |

A handoff to police, a reviewer decision and a queue reassignment are events, not statuses (D-05). A report waiting in a review or operator queue keeps the status Submitted.

The approvals and operator actions that create or resolve those events have explicit API, role, audit and failure contracts in [OC-01/02](operational-closures.md). On the auto path, an agency acknowledgement sets Routed (SYS-09); on the manual path, a Hanoi Portal queue acknowledgement sets Routed (D-31). The receiver identity must be retained so the two meanings cannot be conflated.

## 3. Timeouts, retries and limits

| Subject | Value | Source | Used in |
|---|---|---|---|
| AI classification call | 10 s, then one immediate retry, then review | D-09 | UC-07 |
| Duplicate matching call | 3 s, then undetermined and retry by the caller | A-01 | UC-02, UC-01 |
| Client request wait | 10 s, then Retry banner | A-02 | UC-01, UC-03, UC-05, UC-12, UC-14, UC-17 |
| Delivery to agency or Hanoi Portal | Send, then retry after 1, 5 and 15 min (4 attempts), one delivery ID | D-12 | UC-08, UC-09 |
| Police notice and push | Same schedule; the in-app receipt is authoritative | D-13, D-12 | UC-10, UC-04 |
| LGSP cross-check | Query limit 5 s, snapshot age at most 26 h | D-29, D-10 | UC-13 |
| Reviewer attention | 2 h from flag creation, then HPC_OPERATOR and overdue | D-30 | UC-17 |
| Hanoi Portal classification result | 24 h, then an overdue operator item | D-31 | UC-08 |
| Idempotency key retention | 24 h | A-04 | UC-01, UC-02, UC-05, UC-11 |
| Partner API rate | 60 calls per minute per credential, then 429 with Retry-After | D-22 | UC-16 |
| Routing and resolution SLA | 2 h and 24 h, breach is strictly greater | D-18, A-06 | UC-14 |
| Audit page size | 50 events | A-08 | UC-15 |
| Retention after resolution | 90 days, team test value | D-20 | data jobs |

## 4. Escalation chain

| Trigger | First action | Escalation | Final state |
|---|---|---|---|
| AI timeout twice, or invalid AI result | Queue UC-17 review | After 2 h unattended, reassign to HPC_OPERATOR (D-30) | Submitted in a queue, never auto-routed |
| Score above 0.90 but no agency match | Queue UC-17 review | Same as above | Submitted in a queue |
| LGSP unconfirmed, stale or not deployed | Queue UC-17 review | Same as above | Submitted in a queue |
| Delivery not acknowledged | Retry 1, 5, 15 min | After the fourth attempt the HPC operator queue (D-12) | Submitted; a late acknowledgement with the same delivery ID is applied once (AT-07) |
| Agency rejects the delivery | Queue UC-17 review, no retry | As above | Submitted in a queue (A-09) |
| No police station found or no receipt | Retry 1, 5, 15 min | HPC operator queue (D-26, D-12) | Case saved, notice pending, no delivery claimed |
| Portal acknowledged but no classification result | Wait 24 h | Overdue item for the HPC operator (D-31) | Routed, no agency guessed |
| Push failure | Retry 1, 5, 15 min | Delivery pending shown to operators (ST-05) | Case unchanged |

## 5. Empty geofence and public alerts

- A public alert is sent only for a Routed report with `public_alert_approved` true and a redacted payload (ST-06, D-14, D-15).
- Only the scoped HPC operator approval action in [OC-01](operational-closures.md#oc-01-approval-and-publication) can set that flag. An unapproved case remains private even after a successful route; approval and publication are separate auditable events.
- The geofence is 1 km around the incident pin. When no consenting user with alerts on is inside it, the result is **zero delivery**, recorded as a success, not an error and not a retry (D-15, AT-12).
- A user who denied location permission or turned alerts off is skipped, and can still open a shared alert (D-25).
- A failed push is retried 1, 5 and 15 min after the first send, then shown as delivery pending. The case and its Routed status are never rolled back (ST-05).

## 6. Duplicate handling and concurrency

| Case | Rule | Where |
|---|---|---|
| Same idempotency key again | Return the original ID or receipt, create nothing (A-04) | UC-01, UC-05, UC-11 |
| Similar incident within 100 m and 24 h, similarity 0.85 or more | Return the existing ID, create nothing; boundaries inclusive (D-08) | UC-02 |
| Several candidates qualify | Return the oldest (A-03) | UC-02 |
| Matching cannot answer | Hold the submission, never assume uniqueness (D-08) | UC-02, UC-01 |
| Two officers change one case | The older expected version gets 409 and reloads (D-17) | UC-06 |
| Two reviewers decide one item | The second gets 409 and a refreshed item (D-11) | UC-17 |
| Case closes while a citizen writes a sighting | 409 and no sighting (D-27, AT-16) | UC-11 |
| Same delivery ID acknowledged twice | Apply once (D-12) | UC-08, UC-09 |
| Same status requested twice | Return the status, no second audit entry (A-10) | UC-06 |

## 7. Paths of every use case

Generated from the flow models. Each row lists the guards of the use case; the sequence ([SD](../use-case/use-case-diagram.md#sequence-index)) and activity ([AD](../activity/activity-index.md)) files carry the same guard text, the boundary values and the outcome.

| UC | Main outcome | Alternative paths | Exception paths | Files |
|---|---|---|---|---|
| UC-01 Submit incident report | Report stored as Submitted, ID returned, routing queued | GPS permission denied and the citizen places the pin by hand<br>idempotency key already used by a stored report<br>likely duplicate within 100 m, 24 h and similarity 0.85 or more | no GPS fix and no pin, so the location is empty<br>media is not JPEG, PNG or MP4, is over 10 MB, over 50 MB or 30 s for video, or more than 3 files<br>network lost before the acknowledgement arrives<br>bearer token missing, invalid or expired<br>description empty after trim, or over 1,000 characters, or additional details over 500 characters<br>matching unavailable so uniqueness cannot be assumed<br>database write fails | [SD](../use-case/SD-UC-01.md), [AD](../activity/AD-UC-01.md) |
| UC-02 Duplicate detection | Unique, the caller may create | idempotency key already stored<br>one or more candidates within 100 m and 24 h with similarity 0.85 or more<br>more than one candidate qualifies | query fails or exceeds 3 s | [SD](../use-case/SD-UC-02.md), [AD](../activity/AD-UC-02.md) |
| UC-03 Track report status | Own reports shown with current status | citizen owns no report<br>a listed item is a missing case | bearer token missing, invalid or expired<br>backend or database unavailable or no answer within 10 s<br>ID unknown or owned by another citizen | [SD](../use-case/SD-UC-03.md), [AD](../activity/AD-UC-03.md) |
| UC-04 Geofenced alert | Redacted alert delivered | recipient denied location permission or turned alerts off<br>no eligible recipient within 1 km | report not Routed or public_alert_approved is false<br>payload still contains exact GPS, name, contact or private media<br>push fails and fewer than 4 attempts were made<br>all 4 attempts failed | [SD](../use-case/SD-UC-04.md), [AD](../activity/AD-UC-04.md) |
| UC-05 Report missing person, pet or asset | Case stored as Submitted, police notice queued | idempotency key already used by a stored case | kind not chosen, or description empty after trim or over 1,000 characters, or last-known pin missing<br>media unsupported, over the size limit or more than 3 files<br>network lost before the acknowledgement arrives<br>bearer token missing, invalid or expired<br>database write fails | [SD](../use-case/SD-UC-05.md), [AD](../activity/AD-UC-05.md) |
| UC-06 Update case status | Status updated and audited | requested status equals the current status<br>new status is Resolved | active role lacks permission or the case is outside the officer's scope<br>transition not allowed by ST-01<br>expected version older than the stored version<br>audit write or database fails | [SD](../use-case/SD-UC-06.md), [AD](../activity/AD-UC-06.md) |
| UC-07 AI classification and confidence scoring | Valid result returned to UC-08 | classification already stored for this report version | no answer within 10 s<br>still no answer after the retry<br>answer has an unsupported category or a score outside 0 to 1 or not a number | [SD](../use-case/SD-UC-07.md), [AD](../activity/AD-UC-07.md) |
| UC-08 Smart routing to the responsible agency | UC-09 delivers and sets Routed | score 0.90 or lower<br>LGSP confirms the category<br>reviewer confirms the category | UC-07 returned no valid result<br>score above 0.90 but no agency matches<br>unconfirmed, stale, timed out or LGSP not deployed<br>reviewer chooses Cannot verify<br>no acknowledgement and fewer than 4 attempts were made<br>no acknowledgement after 4 attempts<br>no classification result within 24 h | [SD](../use-case/SD-UC-08.md), [AD](../activity/AD-UC-08.md) |
| UC-09 Auto-route report to the agency | Report Routed and audited | late acknowledgement with the same delivery ID arrives<br>public_alert_approved is true | no active agency for the category and area<br>no acknowledgement and fewer than 4 attempts were made<br>agency explicitly rejects the delivery<br>no acknowledgement after 4 attempts | [SD](../use-case/SD-UC-09.md), [AD](../activity/AD-UC-09.md) |
| UC-10 Notify the nearest police station | Notice delivered to the nearest station | ordinary incident with police_required false<br>two stations have equal distance<br>push provider failed but the in-app receipt exists | case pin missing or no active station has coordinates<br>no in-app receipt and fewer than 4 attempts were made<br>no in-app receipt after 4 attempts | [SD](../use-case/SD-UC-10.md), [AD](../activity/AD-UC-10.md) |
| UC-11 Sighting assistance | Private sighting stored, reporter hidden from other citizens | same idempotency key already stored | description empty after trim or over 500 characters, or pin missing<br>bearer token missing, invalid or expired<br>case is Resolved, unknown or not approved for public notice<br>case version changed since the form opened | [SD](../use-case/SD-UC-11.md), [AD](../activity/AD-UC-11.md) |
| UC-12 Generate reports and analytics (deferred) | Complete report shown | zero records in the period<br>some records lack category or resolution fields | UC-12 is not enabled in this release<br>role is not HPC_OPERATOR or HPC_AUDITOR, or the agency is outside scope<br>query fails or exceeds 10 s | [SD](../use-case/SD-UC-12.md), [AD](../activity/AD-UC-12.md) |
| UC-13 LGSP cross-verification | Confirmed, returned to UC-08 | evidence contradicts or does not support the category | cross-check is not deployed in this release<br>snapshot is missing or older than 26 h<br>no answer within 5 s or lookup error | [SD](../use-case/SD-UC-13.md), [AD](../activity/AD-UC-13.md) |
| UC-14 SLA dashboard | Dashboard shown | no records match the filters<br>elapsed time is greater than the threshold | role is not HPC_OPERATOR or HPC_AUDITOR<br>source unavailable or no answer within 10 s<br>SLA threshold configuration is missing | [SD](../use-case/SD-UC-14.md), [AD](../activity/AD-UC-14.md) |
| UC-15 Audit trail (record and view) | Event stored | HPC staff request the audit history of a case<br>more than 50 events | audit write fails<br>role is not HPC_OPERATOR or HPC_AUDITOR<br>case does not exist | [SD](../use-case/SD-UC-15.md), [AD](../activity/AD-UC-15.md) |
| UC-16 Manage integration and API access | Scoped data delivered | no event matches the filter | more than 60 calls in one minute from this credential<br>credential missing, invalid or expired<br>endpoint scope or active role is insufficient<br>backend unavailable<br>input is invalid | [SD](../use-case/SD-UC-16.md), [AD](../activity/AD-UC-16.md) |
| UC-17 Human verification of a category | Verified category returned to UC-08 | Cannot verify chosen with a reason of 1 to 500 characters | queue item unattended for 2 h since the flag<br>active role is not HPC_REVIEWER<br>item already decided or no longer in the queue<br>Cannot verify chosen with an empty reason<br>version changed since the item was loaded<br>database write fails | [SD](../use-case/SD-UC-17.md), [AD](../activity/AD-UC-17.md) |

## 8. Ownership of parameters

The implementation values are D-01…D-32 in [design-baseline](design-baseline.md) and A-xx in [assumptions](../project/assumptions.md). Configuration is versioned, and the acceptance cases AT-01…AT-20 lock the branch outcomes. Production data retention is deployment configuration owned by HPC; the course submission uses the D-20 test value.
