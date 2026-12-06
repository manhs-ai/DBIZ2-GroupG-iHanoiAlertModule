# Screen Spec: S-F02-02 Verify report category

| Field | Value |
|---|---|
| Screen ID | `S-F02-02` |
| Screen name | Verify report category |
| Actor | HPC & Government Agencies (ACT-G2), reviewer |
| Priority | Must |
| Feature | `F-02 AI Classification & Smart Routing` |
| Activity diagrams | AD-UC-17 |
| Mockup image | img/ENG/S-F02-02-en-annotated.png (numbered components, English); img/VIE/S-F02-02-vi-annotated.png (numbered components, Vietnamese) |
| Use cases and requirements | UC-17 · FR-02-05 · SYS-17 |
| Status | v2.0 · component table rebuilt 28/11/2026; annotated-image differences are listed in section 10 |

> Component numbers (`#`) are the callout numbers of the annotated images. Component IDs `C-nn` equal the number. Values are D-xx decisions in [design-baseline](../../architecture/design-baseline.md) or labelled assumptions in [assumptions](../../project/assumptions.md). Token names are defined in [ui-conventions](../ui-conventions.md) section 0.

## 1. Purpose

**Shown when:** A reviewer opens a flagged report.

**The user leaves this screen when:** The reviewer sends the result or goes back.

## 2. Mockup

![S-F02-02 numbered components](img/ENG/S-F02-02-en-annotated.png)

**All states (Default, Empty, Loading, Error, Success, plus the variants of section 4):** English: [`img/ENG/S-F02-02-en.png`](img/ENG/S-F02-02-en.png). Vietnamese version (Bản tiếng Việt): [`img/VIE/S-F02-02-vi.png`](img/VIE/S-F02-02-vi.png). The labels are in English, as in this Screen Spec (ui-conventions.md section 1).

**Numbered component images:** English: [img/ENG/S-F02-02-en-annotated.png](img/ENG/S-F02-02-en-annotated.png); Vietnamese: [img/VIE/S-F02-02-vi-annotated.png](img/VIE/S-F02-02-vi-annotated.png). The callout number maps to the # column below. Original mockups above preserve the exact UI text; if a callout image differs in text, use this specification and the original mockup as the source of truth.

## 3. Component table

### 3.1 Components

| # | ID | Element | Type | Content shown | Data source (field · FR · SYS) | Required | Validation |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | `ReviewHeader` | Header | "Verify report A-1003" (static text; alert ID; back arrow) | static | Yes | - |
| 2 | C-02 | `ReportContentText` | Text | "Description, photos and location of the report" | Incident Report: description, media, location · FR-02-05 · SYS-17 | Yes | - |
| 3 | C-03 | `AiCategoryText` | Text | "AI category: Fire · confidence 0.85" | Incident Report: AI category and confidence score · FR-02-02 · SYS-07 | Yes | - |
| 4 | C-04 | `LgspResultText` | Text | "LGSP did not confirm the category" | LGSP Integrated Data: cross-check result · FR-02-04 · SYS-13 | Yes | - |
| 5 | C-05 | `CategoryCorrectButton` | Button | "Category is correct" | display text of the screen · FR-02-05 · SYS-17 | Yes | - |
| 6 | C-06 | `CannotVerifyButton` | Button | "Cannot verify" | display text of the screen · FR-02-05 · SYS-17 | Yes | - |
| 7 | C-07 | `ReviewSentPanel` | Text | "Review sent. The report goes to routing" | Incident Report: review result · FR-02-05 · SYS-17 | No | - |
| 8 | C-08 | `CannotVerifyReasonInput` | Text area | Conditional modal after "Cannot verify" | reviewer decision reason · FR-02-05 · SYS-17 | Yes when Cannot verify | 1–500 characters after trim; save is disabled until valid (D-11) |

### 3.2 States, interaction and tokens

| ID | States | Interaction (action → response → target screen) | Tokens | In annotated image |
|---|---|---|---|---|
| C-01 | default; back arrow: focus, pressed | tap → Returns to the queue → S-F02-01 | color.primary, color.accent, color.on.primary, space.4, icon action.back | yes |
| C-02 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-03 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-04 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-05 | default, hover, focus, pressed, disabled, loading | tap → Returns the result to routing (UC-08), which routes the report to Hanoi Portal (SQ-16); shows the Success state → S-F02-01 | variant primary, color.primary, color.on.primary, size md or lg | yes |
| C-06 | default, hover, focus, pressed, disabled, loading | tap → Opens `CannotVerifyReasonInput`; after a valid reason and server receipt, keeps the report Submitted in the reviewer queue for reassignment (D-11) → S-F02-01 after receipt | variant secondary, color.primary, color.border.control, size md | yes |
| C-07 | hidden, visible in the Success state | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-08 | default, focus, filled, error, disabled | enter or choose a value → validated on blur and on send → stays | color.surface, color.border.control, color.text.primary, color.text.secondary, radius.input | yes (drawn as a sample under the frames) |

## 4. Screen states


| State | What the user sees | Trigger |
|---|---|---|
| Default | Report content, AI category with score, LGSP result and the two outcome buttons | The screen opens for a flagged report |
| Empty (no data) | Not applicable: the screen always shows one report | - |
| Loading | Skeleton in place of the content; buttons disabled | The report is being fetched |
| Error | "This report is not available for review." or a system-error banner with Retry | The report is no longer flagged, the role is not permitted, or the request fails |
| Success / confirmation | "ReviewSentPanel", then the queue; for "Cannot verify", the panel says the report remains pending and shows its recorded reason | The reviewer submits either decision and receives a server receipt |

Loading uses a skeleton for lists and a spinner on the primary button (ui-conventions §3). Error keeps entered data. Empty and success are described in the table; a state that cannot occur says why.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | CategoryCorrectButton | tap | Returns the result to routing (UC-08), which routes the report to Hanoi Portal (SQ-16); shows the Success state | `S-F02-01` |
| 2 | CannotVerifyButton | tap | Opens `CannotVerifyReasonInput`; after a valid reason and server receipt, keeps the report Submitted in the reviewer queue for reassignment (D-11) | `S-F02-01` after receipt |
| 3 | Back arrow | tap | Returns to the queue | `S-F02-01` |

## 6. Exception and alternative flows shown on this screen

Taken from the activity diagrams of the use cases of this screen; the guard text is the same as in the AD and SD files.

| Use case | Path | Guard | What the user sees | Pattern | Boundary to test | Source |
|---|---|---|---|---|---|---|
| [UC-17](../../activity/AD-UC-17.md) | Main | item is open and reviewable | Report, AI result, LGSP provenance | Text blocks | Open item with AI result and LGSP provenance | D-11 |
| [UC-17](../../activity/AD-UC-17.md) | Exception | active role is not HPC_REVIEWER | Category decision view blocked; no report payload | Blocked message | HPC_OPERATOR or another role | D-03 |
| [UC-17](../../activity/AD-UC-17.md) | Exception | Cannot verify chosen with an empty reason | Field error: give a reason | Text input error pattern (ui-conventions §4, validation error) | Reason of 0 characters | A-05 |
| [UC-17](../../activity/AD-UC-17.md) | Alternative | Cannot verify chosen with a reason of 1 to 500 characters | Receipt: stays in queue for reassignment | Receipt text | Reason of 1 or 500 characters | D-11, A-05 |
| [UC-17](../../activity/AD-UC-17.md) | Exception | version changed since the item was loaded | Banner: item changed, refresh | Banner, with Retry when the request can be repeated | Two reviewers save together | D-17, D-11 |
| [UC-17](../../activity/AD-UC-17.md) | Exception | database write fails | Banner: Could not save, Retry | Banner, with Retry when the request can be repeated | Write error | ST-03 |

## 7. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | Verified: the result goes back to UC-08, which does the final routing under FR-02-03 | AD-UC-17 decision 1 |
| SR-002 | Not verified: retain Submitted and return to the review queue with a reason; do not route | D-11 |
| SR-003 | At 2 h since flag creation, reassign to HPC_OPERATOR as overdue; do not auto-approve | D-30 |

## 8. Linked requirements

| FR ID | What this screen does for it |
|---|---|
| FR-02-05 | Lets the reviewer verify the category before final routing |
| FR-02-03 | The verified result is routed by UC-08 |

System requirements: SYS-17 ([architecture §1](../../architecture/architecture.md#1-requirements)).

## 9. Accessibility and responsive notes

- Smallest supported width is 360 px (`bp.xs`). Side padding 16 px up to 599 px, 24 px from 600 px (`bp.sm`), 32 px from 1024 px (`bp.md`); citizen forms keep 640 px at most, staff screens 1200 px.
- Every interactive component is at least 44 × 44 CSS px and has a visible focus ring (`color.focus`, 2 px, 2 px offset). Tab order follows the visual order of the components on the screen, top to bottom; the component numbers identify elements and do not set the order.
- Status, errors and breach labels carry text and an icon, never colour alone; all colour pairs are contrast-checked in ui-conventions §0.2.
- Narrow layout: Report content, AI result and LGSP result stack; the two buttons stay at the bottom.
- Header (C-01): title is a heading level 1, the back arrow has the accessible name "Back".
- Button (C-05, C-06): label is a verb that says what happens; a loading button announces the progress verb.
- Text area (C-08): label above, counter read as "n of max characters".

## 10. Annotated image check

The annotated images `img/ENG/S-F02-02-en-annotated.png` and `img/VIE/S-F02-02-vi-annotated.png` were regenerated on 28/11/2026 from the plain mockups so that the badge numbers match section 3. This table lists the residual differences that remain in the image; the component table wins.

| Image | Result |
|---|---|
| ENG annotated | Regenerated 28/11/2026 from the plain mockup: each drawn component carries the number of its row in section 3 |
| VIE annotated | Regenerated the same way from the Vietnamese mockup; numbers are identical to the ENG image |
| Content | Components that the mockup frames do not show are drawn as numbered samples in a strip under the frames, using the token values; they are not part of the original mockup |
