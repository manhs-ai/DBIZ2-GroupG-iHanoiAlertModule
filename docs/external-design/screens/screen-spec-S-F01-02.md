# Screen Spec: S-F01-02 My reports

| Field | Value |
|---|---|
| Screen ID | `S-F01-02` |
| Screen name | My reports |
| Actor | Citizens (ACT-E1) |
| Priority | Should |
| Feature | `F-01 Incident & Case Reporting` |
| Activity diagrams | AD-UC-03 |
| Mockup image | img/ENG/S-F01-02-en-annotated.png (numbered components, English); img/VIE/S-F01-02-vi-annotated.png (numbered components, Vietnamese) |
| Use cases and requirements | UC-03 · FR-01-02 · SYS-03 |
| Status | v2.0 · component table rebuilt 28/11/2026; annotated-image differences are listed in section 10 |

> Component numbers (`#`) are the callout numbers of the annotated images. Component IDs `C-nn` equal the number. Values are D-xx decisions in [design-baseline](../../architecture/design-baseline.md) or labelled assumptions in [assumptions](../../project/assumptions.md). Token names are defined in [ui-conventions](../ui-conventions.md) section 0.

## 1. Purpose

**Shown when:** The citizen taps "My reports".

**The user leaves this screen when:** The citizen opens a report or goes back.

## 2. Mockup

![S-F01-02 numbered components](img/ENG/S-F01-02-en-annotated.png)

**All states (Default, Empty, Loading, Error, Success, plus the variants of section 4):** English: [`img/ENG/S-F01-02-en.png`](img/ENG/S-F01-02-en.png). Vietnamese version (Bản tiếng Việt): [`img/VIE/S-F01-02-vi.png`](img/VIE/S-F01-02-vi.png). The labels are in English, as in this Screen Spec (ui-conventions.md section 1).

**Numbered component images:** English: [img/ENG/S-F01-02-en-annotated.png](img/ENG/S-F01-02-en-annotated.png); Vietnamese: [img/VIE/S-F01-02-vi-annotated.png](img/VIE/S-F01-02-vi-annotated.png). The callout number maps to the # column below. Original mockups above preserve the exact UI text; if a callout image differs in text, use this specification and the original mockup as the source of truth.

## 3. Component table

### 3.1 Components

| # | ID | Element | Type | Content shown | Data source (field · FR · SYS) | Required | Validation |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | `MyReportsHeader` | Header | "My reports" (static text, back arrow) | static | Yes | - |
| 2 | C-02 | `ReportList` | List | "Report A-1002 · Submitted" | Incident Report: alert ID, description (first line), submitted date and time, status · FR-01-02 · SYS-03 | Yes | - |
| 3 | C-03 | `StatusChip` | Status chip | One of Submitted, Routed, In Progress, Resolved with text and icon in each report row | display text of the screen · FR-01-02 · SYS-03 | Yes per row | Chip tokens of ui-conventions §0.9 |
| 4 | C-04 | `NewReportButton` | Button | "Report an incident" in the default list | display text of the screen · FR-01-02 · SYS-03 | No | - |
| 5 | C-05 | `EmptyStateButton` | Button | "Report an incident" in the empty state | display text of the screen · FR-01-02 · SYS-03 | No | Same navigation as `NewReportButton` |
| 6 | C-06 | `ErrorRetryBanner` | Banner and button | "Could not load your reports. Try again." and Retry in the error state | display text of the screen · FR-01-02 · SYS-03 | No | Retry the current query only |
| 7 | C-07 | `CaseKindBadge` | Chip | "Missing person", "Missing pet" or "Missing asset" badge next to the status of a missing case | Missing Person / Pet / Asset Case: type (D-24) · FR-01-02 · SYS-03 | Yes per missing case | - |

### 3.2 States, interaction and tokens

| ID | States | Interaction (action → response → target screen) | Tokens | In annotated image |
|---|---|---|---|---|
| C-01 | default; back arrow: focus, pressed | tap → Returns home → S-F00-01 | color.primary, color.accent, color.on.primary, space.4, icon action.back | yes |
| C-02 | loading (skeleton), empty, populated, error | tap → Opens the report → S-F01-03 | color.surface, color.border.subtle, color.text.primary, color.text.secondary, space.3 | yes |
| C-03 | Submitted, Routed, In Progress, Resolved | display only | color.info, color.info.bg, color.warning, color.warning.bg, color.success, color.success.bg, radius.pill | yes |
| C-04 | default, hover, focus, pressed, disabled, loading | tap → Opens the form → S-F01-01 | variant secondary, color.primary, color.border.control, size md | yes |
| C-05 | default, hover, focus, pressed, disabled, loading | tap → Opens the form, same as NewReportButton → S-F01-01 | variant primary, color.primary, color.on.primary, size md or lg | yes |
| C-06 | visible, hidden; Retry: default, focus, pressed, loading | tap Retry → repeats the current query only → stays | color.danger, color.danger.bg, icon message.error, icon action.retry, variant text | yes |
| C-07 | visible | display only | color.info, color.info.bg, color.warning, color.warning.bg, radius.pill, icon status.submitted | no (component added after the images) |

## 4. Screen states


| State | What the user sees | Trigger |
|---|---|---|
| Default | Reports of the signed-in citizen, newest first; each row shows alert ID, first line of the description, date and time, and a status chip with text | The screen opens |
| Empty (no data) | "You have not sent any reports yet." and the "Report an incident" button | The citizen owns no report |
| Loading | Skeleton rows | The list is being fetched |
| Error | Banner "Could not load your reports. Try again." with Retry | The request fails |
| Success / confirmation | Not applicable: the screen only reads data | - |

Loading uses a skeleton for lists and a spinner on the primary button (ui-conventions §3). Error keeps entered data. Empty and success are described in the table; a state that cannot occur says why.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | ReportList item | tap | Opens the report | `S-F01-03` |
| 2 | NewReportButton | tap | Opens the form | `S-F01-01` |
| 3 | Pull down | swipe | Reloads the list | stays |
| 4 | Back arrow | tap | Returns home | `S-F00-01` |

## 6. Exception and alternative flows shown on this screen

Taken from the activity diagrams of the use cases of this screen; the guard text is the same as in the AD and SD files.

| Use case | Path | Guard | What the user sees | Pattern | Boundary to test | Source |
|---|---|---|---|---|---|---|
| [UC-03](../../activity/AD-UC-03.md) | Exception | bearer token missing, invalid or expired | Blocked message, sign in again | Blocked message (ui-conventions §3) | Token expired | D-22 |
| [UC-03](../../activity/AD-UC-03.md) | Exception | backend or database unavailable or no answer within 10 s | Error banner with Retry, skeleton replaced | Banner, with Retry | 503 or 10 s timeout | A-02 |
| [UC-03](../../activity/AD-UC-03.md) | Alternative | citizen owns no report | Empty state with the Report an incident button | Empty state (ui-conventions §4) | Zero rows | D-24 |
| [UC-03](../../activity/AD-UC-03.md) | Main | citizen owns one or more reports | List with status chips, missing cases carry a case-kind badge | List item and chip | Reports in all four statuses | D-24 |

## 7. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | Only the citizen's own reports are listed | AD-UC-03 (owner-only) |
| SR-002 | Status is one of Submitted, Routed, In Progress, Resolved; "Handed to Police" is shown as In Progress | FR-01-02; AD-UC-03 |
| SR-003 | A report flagged for human verification stays Submitted until it is routed | AD-UC-03 decision 1 |

## 8. Linked requirements

| FR ID | What this screen does for it |
|---|---|
| FR-01-02 | Lists the citizen's reports with current status |

System requirements: SYS-03 ([architecture §1](../../architecture/architecture.md#1-requirements)).

## 9. Accessibility and responsive notes

- Smallest supported width is 360 px (`bp.xs`). Side padding 16 px up to 599 px, 24 px from 600 px (`bp.sm`), 32 px from 1024 px (`bp.md`); citizen forms keep 640 px at most, staff screens 1200 px.
- Every interactive component is at least 44 × 44 CSS px and has a visible focus ring (`color.focus`, 2 px, 2 px offset). Tab order follows the visual order of the components on the screen, top to bottom; the component numbers identify elements and do not set the order.
- Status, errors and breach labels carry text and an icon, never colour alone; all colour pairs are contrast-checked in ui-conventions §0.2.
- Narrow layout: Rows keep one line per report; the status chip moves under the first line on narrow screens.
- Header (C-01): title is a heading level 1, the back arrow has the accessible name "Back".
- List (C-02): list semantics, each row is one 44 px target with its status as text.
- Status chip (C-03): the word of the status is the accessible name.
- Button (C-04, C-05): label is a verb that says what happens; a loading button announces the progress verb.
- Banner and button (C-06): role alert, Retry reachable by keyboard right after the message.
- Chip (C-07): the word is the accessible name.

## 10. Annotated image check

The annotated images `img/ENG/S-F01-02-en-annotated.png` and `img/VIE/S-F01-02-vi-annotated.png` were regenerated on 28/11/2026 from the plain mockups so that the badge numbers match section 3. This table lists the residual differences that remain in the image; the component table wins.

| Image | Result |
|---|---|
| ENG annotated | Regenerated 28/11/2026 from the plain mockup: each drawn component carries the number of its row in section 3 |
| VIE annotated | Regenerated the same way from the Vietnamese mockup; numbers are identical to the ENG image |
| Content | Components that the mockup frames do not show are drawn as numbered samples in a strip under the frames, using the token values; they are not part of the original mockup |
| Image scope | C-07 appears as a numbered sample beneath the annotated frames; it is not in the historical plain mockup. |
