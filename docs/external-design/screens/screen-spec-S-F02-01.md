# Screen Spec: S-F02-01 Verification queue

| Field | Value |
|---|---|
| Screen ID | `S-F02-01` |
| Screen name | Verification queue |
| Actor | HPC & Government Agencies (ACT-G2), reviewer |
| Priority | Must |
| Feature | `F-02 AI Classification & Smart Routing` |
| Activity diagrams | AD-UC-17 |
| Mockup image | img/ENG/S-F02-01-en-annotated.png (numbered components, English); img/VIE/S-F02-01-vi-annotated.png (numbered components, Vietnamese) |
| Use cases and requirements | UC-17 · FR-02-05 · SYS-17 |
| Status | v2.0 · component table rebuilt 28/11/2026; annotated-image differences are listed in section 10 |

> Component numbers (`#`) are the callout numbers of the annotated images. Component IDs `C-nn` equal the number. Values are D-xx decisions in [design-baseline](../../architecture/design-baseline.md) or labelled assumptions in [assumptions](../../project/assumptions.md). Token names are defined in [ui-conventions](../ui-conventions.md) section 0.

## 1. Purpose

**Shown when:** A reviewer taps "Verification queue".

**The user leaves this screen when:** The reviewer opens a report or goes back.

## 2. Mockup

![S-F02-01 numbered components](img/ENG/S-F02-01-en-annotated.png)

**All states (Default, Empty, Loading, Error, Success, plus the variants of section 4):** English: [`img/ENG/S-F02-01-en.png`](img/ENG/S-F02-01-en.png). Vietnamese version (Bản tiếng Việt): [`img/VIE/S-F02-01-vi.png`](img/VIE/S-F02-01-vi.png). The labels are in English, as in this Screen Spec (ui-conventions.md section 1).

**Numbered component images:** English: [img/ENG/S-F02-01-en-annotated.png](img/ENG/S-F02-01-en-annotated.png); Vietnamese: [img/VIE/S-F02-01-vi-annotated.png](img/VIE/S-F02-01-vi-annotated.png). The callout number maps to the # column below. Original mockups above preserve the exact UI text; if a callout image differs in text, use this specification and the original mockup as the source of truth.

## 3. Component table

### 3.1 Components

| # | ID | Element | Type | Content shown | Data source (field · FR · SYS) | Required | Validation |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | `QueueHeader` | Header | "Verification queue" (static text, back arrow) | static | Yes | - |
| 2 | C-02 | `FlaggedReportList` | List | "A-1003 · Fire · 0.85 · flagged 09:50" | Incident Report: alert ID, AI category, confidence score, flagged time · FR-02-05 · SYS-17 | Yes | - |
| 3 | C-03 | `OverdueBadge` | Chip | "Overdue" with a clock icon on an item unattended for 2 h | Review queue: flagged time (D-30, FR-02-05) · FR-02-05 · SYS-17 | Yes per overdue item | - |
| 4 | C-04 | `ReassignButton` | Button | "Reassign" on each item, visible to HPC_OPERATOR only | Review queue: assignee (D-03) · FR-02-05 · SYS-17 | No | Enabled for the operator role only |

### 3.2 States, interaction and tokens

| ID | States | Interaction (action → response → target screen) | Tokens | In annotated image |
|---|---|---|---|---|
| C-01 | default; back arrow: focus, pressed | tap → Returns home → S-F00-01 | color.primary, color.accent, color.on.primary, space.4, icon action.back | yes |
| C-02 | loading (skeleton), empty, populated, error | tap (HPC_REVIEWER only) → Opens the report for category review → S-F02-02; HPC_OPERATOR sees the row but cannot open the decision view | color.surface, color.border.subtle, color.text.primary, color.text.secondary, space.3 | yes |
| C-03 | visible | display only | color.info, color.info.bg, color.warning, color.warning.bg, radius.pill, icon status.submitted | numbered sample below the historical frame |
| C-04 | default, hover, focus, pressed, disabled, loading | tap (HPC_OPERATOR only) → Opens an in-screen chooser of eligible reviewers, confirms the assignee, then saves through OC-02 → stays | variant secondary, color.primary, color.border.control, size md | numbered sample below the historical frame |

## 4. Screen states


| State | What the user sees | Trigger |
|---|---|---|
| Default | Flagged reports, oldest first, each with alert ID, AI category, score and flagged time | The screen opens |
| Empty (no data) | "No reports are waiting for verification." | No report is flagged |
| Loading | Skeleton rows | The list is being fetched |
| Error | Banner "Could not load the queue. Try again." with Retry; access denied when the active role is neither HPC_REVIEWER nor HPC_OPERATOR | The request fails or the role is not permitted |
| Success / confirmation | After a valid operator reassignment, show "Item reassigned" with the new assignee and refreshed queue row; the report stays Submitted | HPC_OPERATOR uses C-04 and the server saves the reassignment and audit event |

Loading uses a skeleton for lists and a spinner on the primary button (ui-conventions §3). Error keeps entered data. Empty and success are described in the table; a state that cannot occur says why.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | FlaggedReportList item | tap by HPC_REVIEWER | Opens the report for category review; HPC_OPERATOR may reassign the item from this list but cannot enter the decision view | `S-F02-02` |
| 2 | Back arrow | tap | Returns home | `S-F00-01` |
| 3 | ReassignButton | tap by HPC_OPERATOR | Open a modal with eligible reviewers and Cancel/Confirm. Confirm sends the chosen reviewer and expected item version through OC-02; on 409 refresh the item, on success show the new assignee and audit receipt | stays |

## 6. Exception and alternative flows shown on this screen

Taken from the activity diagrams of the use cases of this screen; the guard text is the same as in the AD and SD files.

| Use case | Path | Guard | What the user sees | Pattern | Boundary to test | Source |
|---|---|---|---|---|---|---|
| [UC-17](../../activity/AD-UC-17.md) | Exception | queue item unattended for 2 h since the flag | Item marked overdue and reassigned | Chip: overdue | Item at 2 h 0 min | D-30, AT-18 |
| [UC-17](../../activity/AD-UC-17.md) | Exception | active role is not HPC_REVIEWER | Category detail blocked; HPC_OPERATOR may still list and reassign items | Blocked message (ui-conventions §3) | HPC_OPERATOR, citizen or police role | D-03 |
| [UC-17](../../activity/AD-UC-17.md) | Exception | item already decided or no longer in the queue | Banner: item changed, queue refreshed | Banner, with Retry when the request can be repeated | Another reviewer decided first | D-11 |

## 7. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | The review list contains every report queued for UC-17: unconfirmed LGSP result, missing/invalid AI output, no agency-directory match or explicit agency rejection. An item retains its reason and Submitted status; exactly 0.90 is on the manual branch. | FR-02-05, D-09, D-10, A-09 |
| SR-002 | A flagged report keeps the status Submitted | AD-UC-17 decision 2 |
| SR-003 | Only active role HPC_REVIEWER may make a review decision; HPC_OPERATOR assigns or reassigns queue items | D-02, D-03 |
| SR-004 | Items are listed oldest flagged first; a value of exactly 0.9 confidence is in the list (manual branch) | A-19, D-09 |
| SR-005 | This screen holds AI category review items only. Failed delivery and Portal-result items use the HPC operations client and OC-02 API; the reviewer cannot close those items from here. | OC-02, D-03 |
| SR-006 | Reassign modal lists only active HPC_REVIEWER accounts within the operator's service-area scope. Confirm is disabled until one is selected; Cancel changes nothing. An audit failure leaves the prior assignee. | OC-02, D-03, D-19 |

## 8. Linked requirements

| FR ID | What this screen does for it |
|---|---|
| FR-02-05 | Gives the reviewer access to the reports flagged for human verification |

System requirements: SYS-17 ([architecture §1](../../architecture/architecture.md#1-requirements)).

## 9. Accessibility and responsive notes

- Smallest supported width is 360 px (`bp.xs`). Side padding 16 px up to 599 px, 24 px from 600 px (`bp.sm`), 32 px from 1024 px (`bp.md`); citizen forms keep 640 px at most, staff screens 1200 px.
- Every interactive component is at least 44 × 44 CSS px and has a visible focus ring (`color.focus`, 2 px, 2 px offset). Tab order follows the visual order of the components on the screen, top to bottom; the component numbers identify elements and do not set the order.
- Status, errors and breach labels carry text and an icon, never colour alone; all colour pairs are contrast-checked in ui-conventions §0.2.
- Narrow layout: Rows show two lines: alert ID and category, then score and time.
- Header (C-01): title is a heading level 1, the back arrow has the accessible name "Back".
- List (C-02): list semantics, each row is one 44 px target with its status as text.
- Chip (C-03): the word is the accessible name.
- Button (C-04): label is a verb that says what happens; a loading button announces the progress verb.

## 10. Annotated image check

The annotated images `img/ENG/S-F02-01-en-annotated.png` and `img/VIE/S-F02-01-vi-annotated.png` were regenerated on 28/11/2026 from the plain mockups so that the badge numbers match section 3. This table lists the residual differences that remain in the image; the component table wins.

| Image | Result |
|---|---|
| ENG annotated | Regenerated 28/11/2026 from the plain mockup: each drawn component carries the number of its row in section 3 |
| VIE annotated | Regenerated the same way from the Vietnamese mockup; numbers are identical to the ENG image |
| Content | The image shows a "Flagged" status chip on each row; it is part of FlaggedReportList (C-02) and is not a separate component. The sample row in the image reads with a date, while C-02 shows the flagged time (for example "flagged 09:50"); C-02 wins. |
| Content | Components that the mockup frames do not show are drawn as numbered samples in a strip under the frames, using the token values; they are not part of the original mockup |
| Image scope | C-03 and C-04 appear as numbered samples beneath the annotated frames; they are not in the historical plain mockup. |
| Historical frame | The Success frame says the screen only reads data, and the access-denied frame says a non-reviewer cannot open the queue. Both predate the HPC_OPERATOR reassignment action. Sections 3–7 are authoritative: HPC_OPERATOR may list and reassign but may not open S-F02-02 or save a category decision. A revised production mockup must show the reassignment modal and receipt. |
