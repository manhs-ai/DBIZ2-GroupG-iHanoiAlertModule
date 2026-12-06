# Submission design baseline — iHanoi Alert Module

> **Status: team design decision, v1.0 (28/11/2026).** This is the authoritative resolution of specification gaps for this submission. Values in W1/W4 remain the traceable source requirements and priorities; the rules below are the team's explicit implementation choices where those sources were silent. These choices do not assert official Hanoi policy. If an older diagram, open-question table, mockup, or ADR conflicts, this baseline and [system logic](system-logic.md) take precedence. No unresolved behaviour is left for an implementer to invent.

## A. Scope and role decisions

| ID | Final design decision | Trace / reason |
|---|---|
| D-01 | Release 1 includes Must and Should functions plus the five previously uncosted screens. Could functions are optional after acceptance. UC-12 and FR-03-03 stay deferred. | W4, screen-list; keeps a usable release within capacity |
| D-02 | One signed-in account may hold several roles, but the user selects an active role before staff actions. The server authorises by both active role and record scope on every request; the UI shows only permitted actions. | FR-05-02, S-F00-01 |
| D-03 | `HPC_REVIEWER` is the only role that may save a UC-17 category decision. `HPC_OPERATOR` may list and reassign review items but cannot confirm an AI category with that role. The two reviewer screens S-F02-01/02 are in Release 1; the operator's broader delivery queue uses OC-02. | FR-02-05 Must, UC-17, screen-list cost gap |
| D-04 | Police may view and update only cases assigned to their station. HPC operators may view agency cases and audit trails. Citizens may view only their own submissions and public alerts. Partners get endpoint-specific scopes, never blanket case access. | FR-05-02, UC-03/06/15/16 |
| D-05 | “Handed to Police” is an auditable handoff event, not a fifth status. For missing cases the police acknowledgement sets In Progress. For ordinary incidents, agency acknowledgement sets Routed; an officer starts work to set In Progress. | FR-01-02 four statuses, UC-06/10 |

## B. Validation, routing and integration

| ID | Final design decision | Trace / reason |
|---|---|---|
| D-06 | Incident requires description 1–1,000 characters after trim and a location pin. Additional details ≤500 characters. Missing case requires kind (person/pet/asset), description 1–1,000 characters and last-known pin. Sighting requires description 1–500 characters and a pin. Media is optional: up to 3 files, JPEG/PNG ≤10 MB each or MP4 ≤50 MB and ≤30 s; reject unsupported files before upload. | FR-01-01/03/05; screen specs |
| D-07 | If GPS permission is denied, the citizen may place a pin manually. If neither GPS nor pin is available, submit is disabled with an inline location error. A network loss retains the form locally on that device until the user retries or discards it. | UC-01/05, UI state contract |
| D-08 | A likely duplicate is an incident within 100 m and 24 h with normalised description similarity ≥0.85. If the same idempotency key is replayed, return the original ID first. On likely duplicate, return the existing ID and create no new report. If matching is unavailable, hold the submission for retry; never assume uniqueness. Radius, window and similarity are versioned configuration values. | FR-02-01, UC-02; conservative false-positive guard |
| D-09 | The 0.90 score is a **team routing policy parameter**, not an asserted AI-model default. Valid score is 0–1. Only `score > 0.90` plus an agency-directory match may auto-route. Exactly 0.90 is manual. Missing/invalid AI output or missing directory match goes to reviewer, with status Submitted. AI call timeout is 10 s; one immediate retry, then reviewer queue. | FR-02-02/03/05, ADR-001 |
| D-10 | LGSP cross-check is a Could enhancement. If deployed, use a daily snapshot; data age must be ≤26 h and its source/version is stored. A stale, failed or absent snapshot returns `unconfirmed` and invokes UC-17. The Must release therefore works without LGSP. | FR-02-04 Could vs FR-02-05 Must, ADR-004 |
| D-11 | Reviewer sees AI evidence and LGSP provenance. They may confirm the AI category or choose Cannot verify with a reason. Only a confirmed category returns to UC-08. Cannot verify remains Submitted in the queue for reassignment; no route occurs. Category correction is a later change request and is absent from this screen. | UC-17, S-F02-02 |
| D-12 | Auto route or Hanoi Portal handoff uses an idempotent delivery ID. Set Routed only after a receiver acknowledgement containing delivery ID, receiver ID and time. Send once immediately, then retry after 1, 5 and 15 min; after all four failed attempts send to the HPC operator queue, retaining Submitted. A late acknowledgement with the same ID is applied once. | UC-08/09, FR-02-03, ST-04 |
| D-13 | Agency and police lookup uses the versioned agency/station directory, category + geographic service area, then the nearest eligible station by distance. No match enters the operator queue. A police notice uses in-app delivery plus push as a prompt; the in-app receipt is authoritative. Push failure retries independently and cannot undo case creation. | FR-02-03-INT, FR-03-02, UC-10 |
| D-14 | Police receives all missing cases and only ordinary incidents explicitly marked `police_required` by routing policy. Public alerts require `public_alert_approved=true`; a routed case alone does not trigger publication. Approval is written only by the scoped HPC operator action in [OC-01](operational-closures.md#oc-01-approval-and-publication), with a versioned audit event. | FR-03-01/02, UC-04/10 |

## C. Public data, status, SLA and audit

| ID | Final design decision | Trace / reason |
|---|---|---|
| D-15 | Public geofence radius is 1 km from the incident pin. No recipient is a successful zero-delivery result. A public alert contains category, approximate area rounded to a neighbourhood, time and safety guidance; it excludes exact GPS, name, contact, private media and sighting identity. Denied device location affects targeting but never blocks reading an opened alert. | UC-04, FR-03-01; privacy by default |
| D-16 | Missing cases do **not** automatically produce a public alert in Release 1. Community sightings (Could) are enabled only when the case owner opts in and an HPC operator approves a redacted missing-case notice. The S-F03-01 sighting button appears only for an active, approved missing case. “Nearby” uses the same 1 km radius; an alert link may be shared, but the sighting API still checks active status. | UC-05/11, FR-01-05, S-F03-01 |
| D-17 | Status transitions follow ST-01 in system-logic. The versioned case row and audit event commit atomically. A stale version returns 409; forbidden role returns 403. Missing/non-owned citizen records return the same “not available” message. | UC-03/06/15 |
| D-18 | Routing SLA is 2 h from successful report creation to acknowledged route. Resolution SLA is 24 h from creation to Resolved. Dashboard shows elapsed and breach labels; thresholds are versioned configuration, and a missing value shows “threshold unavailable” rather than 0. These are **course-design targets**, not a claim of government service commitment. | FR-04-02, S-F04-01 sample values |
| D-19 | Every create, status change, handoff, reviewer decision and access-denial security event records event ID, case ID, actor/role, action, old/new state where relevant, timestamp with timezone, correlation ID, source and reason. State-change audit failure rolls back the state mutation. Only HPC_OPERATOR and HPC_AUDITOR can open the audit screen in Release 1; citizens, police and partners cannot. | FR-04-03, UC-15 |
| D-20 | Raw media and exact GPS are stored behind role checks and are never placed in public notification payloads. Access and retention follow a configuration set by the HPC data owner before production; the submission design uses 90 days after resolution as a **team test value** and requires deletion/anonymisation jobs to be acceptance-tested. | Privacy boundary, UC-04/11/15 |

## D. API and UI contract

| ID | Final design decision | Trace / reason |
|---|---|---|
| D-21 | API v1 surface: `POST /alerts`, `GET /alerts`, `GET /alerts/{id}`, `POST /missing-cases`, `POST /missing-cases/{id}/sightings`, `PATCH /cases/{id}/status`, `GET /review-queue`, `POST /review-queue/{id}/decisions`, `GET /cases/{id}/audit`, `GET /sla`, and partner-only `GET /integrations/v1/events`. Supporting HPC-only endpoints are `POST /public-alerts/{caseId}/approval`, `GET /operator-queue` and `POST /operator-queue/{itemId}/actions`, specified in [OC-01/02](operational-closures.md). Gateway requires bearer authentication, endpoint scope, active role, record scope and request correlation ID. Write endpoints require an idempotency key; status/review/approval/queue writes also require expected version. | FR-05-01/02; UC-16 endpoint gap; OC-01/02 |
| D-22 | Authentication failure returns 401, insufficient scope 403, stale version 409, invalid input 422, rate limit 429 and transient upstream failure 503. Error body has stable code, safe message, correlation ID and retryability; no private case data. Limit partner calls to 60/min per credential, with 429 and `Retry-After`; security events are audited. | UC-16, FR-05-01/02 |
| D-23 | Screen-spec images remain one file **per screen** and may contain that screen's states. The numbered component inventory is authoritative for fields and actions; UI Conventions §0 is authoritative for tokens. Vietnamese is the release language; English mockups are review translations. | Teacher feedback 6–7, 13 screen specs |
| D-24 | The citizen's “My reports” list also contains their own missing cases with a visible case-kind badge. Staff navigation uses the record ID from notification, reviewer queue or dashboard. No global case search is in Release 1. | UC-03/05, S-F01-02, S-F04-02 |

## D2. Remaining operational decisions

| ID | Final design decision | Trace / reason |
|---|---|---|
| D-25 | Geofenced push targets accounts whose last consented app location is within 1 km and whose alert preference is on. The preference is managed by core iHanoi notification settings and read by this module under [OC-04](operational-closures.md#oc-03-to-oc-05-platform-and-configuration-boundaries). A user may turn ordinary alerts off; the app still allows them to open a shared/public alert detail. OS notification denial prevents push only. Send failures retry under D-12's schedule, and no-recipient is recorded as zero delivery. | AD-UC-04 questions 2–3, UC-04 |
| D-26 | Station distance uses the Haversine great-circle distance from the case's last-known pin to active station coordinates in the versioned Government Agency & Routing Directory. The smallest distance wins; equal distances resolve by ascending station ID. Missing coordinates or no active station sends the notice to the HPC operator queue. The `police_required` flag comes from a versioned category-to-police rule; the default is false for ordinary incidents. | AD-UC-10 questions 1–4, FR-03-02 |
| D-27 | For missing cases, `active` means Submitted or In Progress; Resolved rejects new sightings. The 1 km rule determines who receives a nearby notice, while any signed-in citizen with an approved case link may submit a sighting for an active case. The server checks the current case version at save time, so a case closed during entry returns 409 with no sighting. | AD-UC-11 questions 1–4, FR-01-05 |
| D-28 | When deferred UC-12 is enabled, reports default to the last calendar month in Asia/Ho_Chi_Minh, with period and agency filters restricted to the user's scope. Volume counts unique created incident IDs; category groups by the latest verified category (missing shown as Unknown); resolution rate is resolved/created in the chosen cohort, with numerator and denominator displayed. Zero records gives an empty state; incomplete fields are labelled Unknown and excluded only from the affected metric. | AD-UC-12 questions 1–3, FR-04-01 |
| D-29 | LGSP daily sync is asynchronous. A cross-check query against the local snapshot has a 5 s limit; timeout, stale/missing snapshot or lookup error returns `unconfirmed` with reason and snapshot age. No request waits on a live LGSP network call. | D-10 |
| D-30 | Reviewer queue has a 2 h internal attention timer from flag creation. At the limit, the item is reassigned to HPC_OPERATOR and marked overdue; it remains Submitted and is never auto-approved. The routing SLA also remains visible as breached if applicable. | UC-14/17 |
| D-31 | Hanoi Portal acknowledgement means the report entered its manual-classification queue, so it may become Routed. The Portal later returns classification result with the same delivery ID; the module records category/agency mapping and an audit event. If no result arrives within 24 h, the HPC operator queue receives an overdue item. The module never guesses a final agency. On the **auto** path, SYS-09 sets Routed only after the selected agency acknowledges; on the **manual** path, UC-08 sets Routed after the Portal acknowledges receipt into its queue. The two acknowledgements are distinct and must retain their receiver IDs. | FR-02-03, SYS-08/09, OC-02 |
| D-32 | Course-design non-functional targets: p95 report/status reads ≤2 s, p95 submit acknowledgement ≤3 s after media upload finishes, monthly module availability ≥99.5%, and durable retry-queue recovery after restart. Measure from the gateway under 100 concurrent readers plus 20 submissions/min for 15 min. These are acceptance targets, not claims about current iHanoi service levels. | Architecture NFR-05/06, W5 volume scenario |

## E. Capacity and release arithmetic

W4 base effort is 196.8 person-hours for Must + Should. Five uncovered screens add 10.0, so the **submission Release 1 plan is 206.8 person-hours**, leaving 33.2 of the 240-hour team capacity. The 8.0 hours of Must screens are included in that 10.0. The full Could ceiling would be 247.4 hours and is **not** the release commitment. If optional work starts, FR-01-05 (7.4 h) and FR-04-02 (10.8 h) can fit, bringing the plan to 225.0 h; FR-02-04 (22.4 h) cannot be added on top without reducing scope. This resolves the screen-list capacity gap without changing W2's historical estimate.

**Estimate boundary:** 206.8 hours covers W4 Must + Should and the five screen additions, not the HPC approval/queue adapters in [OC-01/02](operational-closures.md). Those adapters are now estimated with the W2 method in [W7](../function-list/w7-deferred-scope-and-adapter-estimate.md): 20.4 person-hours on the module side (OC-01-BE, OC-02-BE) and 22.4 for the two HPC clients (OC-01-INT, OC-02-INT), 42.8 in total. If HPC supplies the clients the plan is 227.2 hours with 12.8 hours of headroom; if the team builds them it is 249.6 hours, **9.6 over the 240-hour capacity**. No option is applied yet (W7 section 3 lists them), so 33.2 hours remains provisional headroom, not a validated buffer, and the HPC clients still have to be confirmed before DBIZ3 commits Release 1. The source workbook figures remain unchanged for traceability.

## F. Acceptance examples for the decision boundary

| ID | Given | Expected result |
|---|---|---|
| AT-01 | Two incident submissions 80 m/3 h apart with text similarity .90 | Second returns first ID; one report record |
| AT-02 | 100 m/24 h boundary and similarity .85 | Duplicate candidate; one record (inclusive boundary) |
| AT-03 | AI score .90, LGSP not deployed | HPC_REVIEWER queue; Submitted, no agency delivery |
| AT-04 | AI score .91, no directory match | Reviewer queue; Submitted, no route |
| AT-05 | Reviewer selects Cannot verify | Reason saved, remains Submitted, no Portal delivery |
| AT-06 | Portal times out on initial send and all 3 retries | Submitted, operator queue and four attempts with one delivery ID |
| AT-07 | Portal acknowledges after retry | One Routed transition and one audit event |
| AT-08 | Audit store fails during status change | Transaction rolls back; old status remains |
| AT-09 | Missing case is created; police push fails | Case ID returned; in-app notice pending retry; no false delivery confirmation |
| AT-10 | Citizen opens another citizen's ID | Same unavailable response as unknown ID; no private data |
| AT-11 | Public alert lacks approval | No citizen push, even after successful route |
| AT-12 | Alert approved, recipient is 1.1 km away | No recipient delivery |
| AT-13 | Partner credential lacks endpoint scope | 403 and audit event; no case payload |
| AT-14 | SLA threshold config missing | Dashboard says threshold unavailable, no fabricated breach |
| AT-15 | Two active stations have equal distance | Choose lower station ID; record directory version |
| AT-16 | Missing case resolves while a citizen types a sighting | Save returns 409; no sighting created |
| AT-17 | LGSP snapshot is 27 h old | Return unconfirmed and queue UC-17 |
| AT-18 | Reviewer has not acted for 2 h | Reassign overdue item to HPC_OPERATOR; status remains Submitted |
| AT-19 | Portal acknowledges but sends no classification result in 24 h | Keep Routed and show overdue operator item; do not invent agency |
| AT-20 | 100 concurrent readers plus 20 submissions/min for 15 min | Gateway p95 reads ≤2 s and submit acknowledgement ≤3 s after upload; retry queue survives restart |

This baseline answers the seven questions of [W5 §4](../function-list/w5-handover.md#4-decision-register-for-the-former-workbook-questions) and the gaps recorded in the 17 activity files. Financial assumptions about real demand and hosting price remain scenario inputs rather than system-behaviour gaps; the submitted cash-flow figures retain their original labels.
