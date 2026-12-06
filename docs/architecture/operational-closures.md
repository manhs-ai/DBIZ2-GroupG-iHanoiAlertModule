# Operational contracts for the existing 17 use cases

> Submission design decision, 04/12/2026. These contracts close supporting actions exposed by the UC exception flows. They do not claim that the current iHanoi or HPC systems already provide the integrations. W1/W4 remain the source of FR IDs, priorities and effort; an implementation team must estimate the added adapter work before DBIZ3.

## Trace and ownership

| Contract | Source requirement and use case | Owner and entry point | Observable result |
|---|---|---|---|
| OC-01 Public-alert approval | FR-03-01, SYS-04, UC-04; missing-case opt-in also FR-01-05, UC-11 | HPC_OPERATOR uses an authenticated HPC case-management client and `POST /public-alerts/{caseId}/approval`; the Alert Module owns the endpoint | Approved or revoked flag and audit event; UC-04 may publish only after approval and a Routed incident. |
| OC-02 Operator delivery queue | FR-02-03, SYS-08/09, UC-08/09; FR-03-02, SYS-10, UC-10; FR-02-05, SYS-17, UC-17 | HPC_OPERATOR uses an authenticated HPC operations client and `GET /operator-queue`, `POST /operator-queue/{itemId}/actions` | A failed handoff is retried, reassigned or closed with a reason; the case state changes only after a valid receiver acknowledgement. |
| OC-03 Active role | FR-05-02, SYS-16; all staff UCs | Core iHanoi identity/role switcher before entering the module; gateway receives an active-role claim | Allowed actions are visible; server checks active role and record scope again on every request. |
| OC-04 Alert preference | FR-03-01, SYS-04, UC-04 | Core iHanoi notification settings; Notification Service reads the consented preference and last location | Opted-out users receive no ordinary push but may open an alert link. |
| OC-05 Versioned configuration | FR-02-03/04, FR-03-02, FR-04-02; UC-08/10/13/14 | HPC data owner approves a signed deployment configuration; module reads its immutable version | Each decision records the version used; missing/invalid configuration follows the safe failure path. |

The HPC case-management and operations clients are integration consumers, not additional screens in this module. They are **required adapters to build or connect**, not evidence of an existing service. Their effort is unestimated in W2 and is not included in the 206.8 person-hour Release 1 figure; the separate estimate is in [W7](../function-list/w7-deferred-scope-and-adapter-estimate.md) (42.8 person-hours, of which 20.4 on the module side). Release 1 cannot be called implementation-complete until OC-01 and OC-02 are estimated and provided; the DBIZ2 design can still be reviewed with their contracts specified here.

## OC-01: approval and publication

1. Only `HPC_OPERATOR` for the case's service area may approve or revoke. The request supplies case ID, expected case version, decision, reason, idempotency key and correlation ID. The server returns 401/403/409/422 according to D-22 and never trusts a client-supplied `public_alert_approved` field.
2. The approval record stores actor, role, time, reason, case version, redacted preview and approval version. The flag update and FR-04-03 audit event commit atomically. An audit failure leaves the prior approval state.
3. An ordinary incident must be Routed before approval can trigger UC-04. UC-04 rechecks current status, approval version and the redacted payload immediately before dispatch. Revocation before dispatch suppresses the push. A revocation after dispatch prevents future sends and cannot retract delivered notifications.
4. A missing case needs owner opt-in plus HPC approval of a redacted notice before UC-11 exposes a sighting link. Neither step publishes exact GPS, name, contact or private media. If either consent is withdrawn, new sighting links are hidden and new sighting submissions are rejected; existing records remain governed by retention and access rules.

## OC-02: operator queue closure

Each queue item has a stable item ID, case ID, reason (`delivery_failed`, `agency_unmatched`, `station_unmatched`, `portal_result_overdue`, `review_overdue`), created time, assignee, attempt count, delivery ID when present, case version and state (`open`, `in_progress`, `closed`). The list defaults to oldest open item. Only `HPC_OPERATOR` within service-area scope may act.

`POST /operator-queue/{itemId}/actions` accepts `retry`, `reassign`, or `close_with_reason`, plus expected item version, idempotency key, reason and correlation ID. A retry reuses the original delivery ID; it never sets Routed by itself. `reassign` records the new authorised assignee and leaves the case status unchanged. `close_with_reason` requires a reason and leaves the case status unchanged; it does not fabricate an acknowledgement. A stale version returns 409; a forbidden actor returns 403; an audit failure rolls back the queue action. A late acknowledgement is applied once by delivery ID, closes a matching open delivery item and follows D-12/D-31 for the case state. A Portal result overdue item closes only after a matching result or a recorded operator disposition; the module never invents an agency.

| Queue reason | Permitted operator actions | Closure rule |
|---|---|---|
| `delivery_failed` | Retry original delivery ID, reassign, close with reason | Receiver acknowledgement closes the delivery item and performs the valid case transition; manual closure leaves case status unchanged. |
| `agency_unmatched`, `station_unmatched` | Reassign; retry lookup only after a newer directory version is installed; close with reason | A new eligible match starts a delivery with a stable ID; no match leaves the case unchanged. |
| `portal_result_overdue` | Reassign, request result again with original delivery ID, close with reason | Only a matching Portal result stores category/agency mapping. Case may already be Routed from the earlier Portal receipt. |
| `review_overdue` | Reassign to an authorised reviewer; close with reason only if duplicate or invalid item is proved | No action confirms the AI category; only a reviewer decision in UC-17 can return to UC-08. |

This API is the resolution path for the queue outcomes of UC-08/09/10/17. It does not silently merge the operator's action into the reviewer decision of UC-17: `HPC_REVIEWER` still cannot retry a delivery, and `HPC_OPERATOR` still cannot confirm an AI category unless explicitly assigned the reviewer role.

## OC-03 to OC-05: platform and configuration boundaries

- The module has no sign-in or role-switch screen. The core iHanoi role switcher displays the active role in its own application header and issues a signed active-role claim; the gateway rejects a missing, expired or unrecognised claim and rechecks endpoint and record scope. S-F00-01 shows only actions allowed by that claim.
- The module has no preference-edit screen. The core iHanoi notification setting supplies the consented preference and last location to the Notification Service. Missing consent or location means no ordinary push, while the public alert detail remains readable to an authorised user with a link.
- The HPC data owner maintains routing directory, police rules and SLA thresholds as deployment configuration outside the module's end-user UCs. An invalid directory blocks auto routing and enters the operator/reviewer path; a missing SLA threshold displays `threshold unavailable`; an absent LGSP snapshot returns `unconfirmed` to UC-17.

## Acceptance examples

| ID | Given | Expected result |
|---|---|
| OC-AT-01 | A Routed incident has no approval | UC-04 sends no public push; suppression is audited. |
| OC-AT-02 | An HPC operator approves, then revokes before dispatch | No push; approval and revocation have separate audit events. |
| OC-AT-03 | A delivery item is retried twice by an operator | The same delivery ID is used; case remains Submitted until one receiver acknowledgement. |
| OC-AT-04 | An old queue-item version is submitted | 409; no assignment, status or audit mutation. |
| OC-AT-05 | A staff account opens the module without an active-role claim | Gateway denies staff action; no private case payload. |
| OC-AT-06 | A citizen has ordinary alerts off | No ordinary push; a valid opened public alert link remains readable. |
| OC-AT-07 | A directory version is missing | No auto route; item enters an authorised review/operator path with the configuration error recorded. |
| OC-AT-08 | HPC_OPERATOR opens a review list and tries to save a category decision | List/reassign access succeeds, but the category decision returns 403 and creates no decision or route; only HPC_REVIEWER may save it. |
