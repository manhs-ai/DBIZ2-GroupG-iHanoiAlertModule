# Screen Spec: S-F00-01 Alert home

| Field | Value |
|---|---|
| Screen ID | `S-F00-01` |
| Screen name | Alert home |
| Actor | Citizens (ACT-E1); Police (ACT-P2); HPC & Government Agencies (ACT-G2) |
| Priority | Must |
| Feature | `F-00 Shared screens (serves FR-05-02 of F-05)` |
| Activity diagrams | none: navigation hub. It leads to AD-UC-01, 03, 05, 06, 10, 14, 15, 17 |
| Mockup image | img/ENG/S-F00-01-en-annotated.png (numbered components, English); img/VIE/S-F00-01-vi-annotated.png (numbered components, Vietnamese) |
| Use cases and requirements | UC-01, UC-03, UC-05, UC-06, UC-10, UC-14, UC-15, UC-17 · FR-05-02 · SYS-16 |
| Status | v2.0 · component table rebuilt 28/11/2026; annotated-image differences are listed in section 10 |

> Component numbers (`#`) are the callout numbers of the annotated images. Component IDs `C-nn` equal the number. Values are D-xx decisions in [design-baseline](../../architecture/design-baseline.md) or labelled assumptions in [assumptions](../../project/assumptions.md). Token names are defined in [ui-conventions](../ui-conventions.md) section 0.

## 1. Purpose

**Shown when:** A signed-in user opens the Alert Module from iHanoi.

The active-role switcher and its visible role label belong to the core iHanoi header, outside this module screen ([OC-03](../../architecture/operational-closures.md#oc-03-to-oc-05-platform-and-configuration-boundaries)). The module receives a signed active-role claim and shows only the actions allowed for that role; a missing claim denies staff actions.

**The user leaves this screen when:** The user taps an action, a list item, or leaves the Alert Module.

## 2. Mockup

![S-F00-01 numbered components](img/ENG/S-F00-01-en-annotated.png)

**All states (Default, Empty, Loading, Error, Success, plus the variants of section 4):** English: [`img/ENG/S-F00-01-en.png`](img/ENG/S-F00-01-en.png). Vietnamese version (Bản tiếng Việt): [`img/VIE/S-F00-01-vi.png`](img/VIE/S-F00-01-vi.png). The labels are in English, as in this Screen Spec (ui-conventions.md section 1).

**Numbered component images:** English: [img/ENG/S-F00-01-en-annotated.png](img/ENG/S-F00-01-en-annotated.png); Vietnamese: [img/VIE/S-F00-01-vi-annotated.png](img/VIE/S-F00-01-vi-annotated.png). The callout number maps to the # column below. Original mockups above preserve the exact UI text; if a callout image differs in text, use this specification and the original mockup as the source of truth.

## 3. Component table

### 3.1 Components

| # | ID | Element | Type | Content shown | Data source (field · FR · SYS) | Required | Validation |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | `AlertHomeHeader` | Header | "iHanoi Alert" (static text) | static | Yes | - |
| 2 | C-02 | `ReportIncidentButton` | Button | "Report an incident" (static text; shown to Citizens only) | static | Yes | - |
| 3 | C-03 | `ReportMissingButton` | Button | "Report missing person / pet / asset" (static text; Citizens only) | static | Yes | - |
| 4 | C-04 | `MyReportsButton` | Button | "My reports" (static text; Citizens only) | static | Yes | - |
| 5 | C-05 | `RecentAlertsList` | List | "Alerts near you" | Incident Report routed for public attention · FR-03-01 · SYS-04 | No | - |
| 6 | C-06 | `CaseNotificationsList` | List | "Recent case notifications" | Incident Report and Missing Person / Pet / Asset Case notified to the station · FR-03-02 · SYS-10 | No | - |
| 7 | C-07 | `VerificationQueueButton` | Button | "Verification queue" (static text; HPC reviewers only) | static | Yes | - |
| 8 | C-08 | `SlaDashboardButton` | Button | "SLA dashboard" (static text; HPC staff only) | static | Yes | - |
| 9 | C-09 | `AuditTrailButton` | Button | "Audit trail" (static text; HPC staff only) | static | Yes | - |

### 3.2 States, interaction and tokens

| ID | States | Interaction (action → response → target screen) | Tokens | In annotated image |
|---|---|---|---|---|
| C-01 | default; back arrow: focus, pressed | display only | color.primary, color.accent, color.on.primary, space.4, icon action.back | yes |
| C-02 | default, hover, focus, pressed, disabled, loading | tap → Opens the form → S-F01-01 | variant primary, color.primary, color.on.primary, size lg | yes |
| C-03 | default, hover, focus, pressed, disabled, loading | tap → Opens the form → S-F01-04 | variant primary, color.primary, color.on.primary, size lg | yes |
| C-04 | default, hover, focus, pressed, disabled, loading | tap → Opens the list → S-F01-02 | variant primary, color.primary, color.on.primary, size lg | yes |
| C-05 | loading (skeleton), empty, populated, error | tap → Opens the alert → S-F03-01 | color.surface, color.border.subtle, color.text.primary, color.text.secondary, space.3 | yes |
| C-06 | loading (skeleton), empty, populated, error | tap → Opens the notification → S-F03-02 | color.surface, color.border.subtle, color.text.primary, color.text.secondary, space.3 | yes |
| C-07 | default, hover, focus, pressed, disabled, loading | tap → Opens the queue → S-F02-01 | variant primary, color.primary, color.on.primary, size lg | yes |
| C-08 | default, hover, focus, pressed, disabled, loading | tap → Opens the dashboard → S-F04-01 | variant primary, color.primary, color.on.primary, size lg | yes |
| C-09 | default, hover, focus, pressed, disabled, loading | tap → Opens the audit trail → S-F04-02 | variant primary, color.primary, color.on.primary, size lg | yes |

## 4. Screen states


| State | What the user sees | Trigger |
|---|---|---|
| Default | The buttons and lists permitted for the user's role (the mockup shows all roles at once; one role never sees all of them) | The user opens the Alert Module |
| Empty (no data) | "RecentAlertsList": "No alerts near you." "CaseNotificationsList": "No new case notifications." | No alert or notification exists |
| Loading | Skeleton rows in the two lists; buttons are already usable | Lists are being fetched |
| Error | Banner in place of the list: "Could not load. Try again." with a Retry button | The list request fails |
| Success / confirmation | Not applicable: nothing is saved on this screen | - |

Loading uses a skeleton for lists and a spinner on the primary button (ui-conventions §3). Error keeps entered data. Empty and success are described in the table; a state that cannot occur says why.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | ReportIncidentButton | tap | Opens the form | `S-F01-01` |
| 2 | ReportMissingButton | tap | Opens the form | `S-F01-04` |
| 3 | MyReportsButton | tap | Opens the list | `S-F01-02` |
| 4 | RecentAlertsList item | tap | Opens the alert | `S-F03-01` |
| 5 | CaseNotificationsList item | tap | Opens the notification | `S-F03-02` |
| 6 | VerificationQueueButton | tap | Opens the queue | `S-F02-01` |
| 7 | SlaDashboardButton | tap | Opens the dashboard | `S-F04-01` |
| 8 | AuditTrailButton | tap | Opens the audit trail | `S-F04-02` |
| 9 | Retry button | tap | Reloads the lists | stays |

## 6. Exception and alternative flows shown on this screen

Taken from the activity diagrams of the use cases of this screen; the guard text is the same as in the AD and SD files.

| Use case | Path | Guard | What the user sees | Pattern | Boundary to test | Source |
|---|---|---|---|---|---|---|
| – | – | This screen is a hub with no exception flow of its own; each use case reached from it lists its own | – | – | – | – |

## 7. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | Only the functions permitted for the user's role are shown; denied functions are hidden, not disabled | FR-05-02, BR-05 |
| SR-002 | Technology partners have no screen: they use the API (AD-UC-16) | FR-05-01 |
| SR-003 | Sign in is provided by the core iHanoi platform; this module starts after it | AD-UC-01 precondition |
| SR-004 | Staff choose the active role in the core iHanoi header before opening this module. The gateway checks that claim and record scope on every staff request; this screen does not contain a second role selector. | D-02, OC-03, FR-05-02 |

## 8. Linked requirements

| FR ID | What this screen does for it |
|---|---|
| FR-05-02 | Shows each role only the actions it may use |
| FR-03-01 | "RecentAlertsList" is a second way into the geofenced alert (S-F03-01) |
| FR-03-02 | "CaseNotificationsList" gives police a way into the notification (S-F03-02) |

System requirements: SYS-16 ([architecture §1](../../architecture/architecture.md#1-requirements)).

## 9. Accessibility and responsive notes

- Smallest supported width is 360 px (`bp.xs`). Side padding 16 px up to 599 px, 24 px from 600 px (`bp.sm`), 32 px from 1024 px (`bp.md`); citizen forms keep 640 px at most, staff screens 1200 px.
- Every interactive component is at least 44 × 44 CSS px and has a visible focus ring (`color.focus`, 2 px, 2 px offset). Tab order follows the visual order of the components on the screen, top to bottom; the component numbers identify elements and do not set the order.
- Status, errors and breach labels carry text and an icon, never colour alone; all colour pairs are contrast-checked in ui-conventions §0.2.
- Narrow layout: Nothing collapses: the screen is a single column of buttons and lists.
- Header (C-01): title is a heading level 1, the back arrow has the accessible name "Back".
- Button (C-02, C-03, C-04, C-07, C-08, C-09): label is a verb that says what happens; a loading button announces the progress verb.
- List (C-05, C-06): list semantics, each row is one 44 px target with its status as text.

## 10. Annotated image check

The annotated images `img/ENG/S-F00-01-en-annotated.png` and `img/VIE/S-F00-01-vi-annotated.png` were regenerated on 28/11/2026 from the plain mockups so that the badge numbers match section 3. This table lists the residual differences that remain in the image; the component table wins.

| Image | Result |
|---|---|
| ENG annotated | Regenerated 28/11/2026 from the plain mockup: each drawn component carries the number of its row in section 3 |
| VIE annotated | Regenerated the same way from the Vietnamese mockup; numbers are identical to the ENG image |
