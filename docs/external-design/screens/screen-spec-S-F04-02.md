# Screen Spec: S-F04-02 Audit trail

| Field | Value |
|---|---|
| Screen ID | `S-F04-02` |
| Screen name | Audit trail |
| Actor | HPC & Government Agencies (ACT-G2) |
| Priority | Must |
| Feature | `F-04 Oversight & Analytics` |
| Activity diagrams | AD-UC-15 (diagram A) |
| Mockup image | img/ENG/S-F04-02-en-annotated.png (numbered components, English); img/VIE/S-F04-02-vi-annotated.png (numbered components, Vietnamese) |
| Use cases and requirements | UC-15 · FR-04-03 · SYS-15 |
| Status | v2.0 · component table rebuilt 28/11/2026; annotated-image differences are listed in section 10 |

> Component numbers (`#`) are the callout numbers of the annotated images. Component IDs `C-nn` equal the number. Values are D-xx decisions in [design-baseline](../../architecture/design-baseline.md) or labelled assumptions in [assumptions](../../project/assumptions.md). Token names are defined in [ui-conventions](../ui-conventions.md) section 0.

## 1. Purpose

**Shown when:** An authorised HPC user opens the audit trail, or taps a row on the SLA dashboard.

**The user leaves this screen when:** The user updates the case status or goes back.

## 2. Mockup

![S-F04-02 numbered components](img/ENG/S-F04-02-en-annotated.png)

**All states (Default, Empty, Loading, Error, Success, plus the variants of section 4):** English: [`img/ENG/S-F04-02-en.png`](img/ENG/S-F04-02-en.png). Vietnamese version (Bản tiếng Việt): [`img/VIE/S-F04-02-vi.png`](img/VIE/S-F04-02-vi.png). The labels are in English, as in this Screen Spec (ui-conventions.md section 1).

**Numbered component images:** English: [img/ENG/S-F04-02-en-annotated.png](img/ENG/S-F04-02-en-annotated.png); Vietnamese: [img/VIE/S-F04-02-vi-annotated.png](img/VIE/S-F04-02-vi-annotated.png). The callout number maps to the # column below. Original mockups above preserve the exact UI text; if a callout image differs in text, use this specification and the original mockup as the source of truth.

## 3. Component table

### 3.1 Components

| # | ID | Element | Type | Content shown | Data source (field · FR · SYS) | Required | Validation |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | `AuditHeader` | Header | "Audit trail" (static text, back arrow) | static | Yes | - |
| 2 | C-02 | `CaseIdSearchInput` | Input | "Alert ID or case ID" | Incident Report / Missing Person / Pet / Asset Case: ID · FR-04-03 · SYS-15 | Yes | Format A-nnnn or M-nnn (A-18) |
| 3 | C-03 | `SearchCaseButton` | Button | "Show audit trail" | display text of the screen · FR-04-03 · SYS-15 | Yes | Enabled when "CaseIdSearchInput" is valid |
| 4 | C-04 | `AuditEntryList` | List | "16/10/2026 10:15 · officer.a · In Progress to Resolved" | Audit Trail: time, user, old status, new status · FR-04-03 · SYS-15 | Yes | - |
| 5 | C-05 | `OpenUpdateFromAuditButton` | Button | "Update case status" | display text of the screen · FR-04-03 · SYS-15 | No | - |

### 3.2 States, interaction and tokens

| ID | States | Interaction (action → response → target screen) | Tokens | In annotated image |
|---|---|---|---|---|
| C-01 | default; back arrow: focus, pressed | tap → Returns home → S-F00-01 | color.primary, color.accent, color.on.primary, space.4, icon action.back | yes |
| C-02 | default, focus, filled, error, disabled while sending | enter or choose a value → validated on blur and on send → stays | color.surface, color.border.control, color.text.primary, color.danger, radius.input, space.4 | yes |
| C-03 | default, hover, focus, pressed, disabled, loading | tap → Loads the audit trail of the case → stays | variant primary, color.primary, color.on.primary, size md or lg | yes |
| C-04 | loading (skeleton), empty, populated, error | scroll only; entries are read-only → stays | color.surface, color.border.subtle, color.text.primary, color.text.secondary, space.3 | yes |
| C-05 | default, hover, focus, pressed, disabled, loading | tap → Opens the status screen for this case (only if the role permits) → S-F01-06 | variant secondary, color.primary, color.border.control, size md | yes |

## 4. Screen states


| State | What the user sees | Trigger |
|---|---|---|
| Default | Search box and, after a search, the read-only list of entries for the case (all entries, no edit or delete) | The screen opens, or a case was passed in from the dashboard |
| Empty (no data) | "No audit entries for this case." or "No case found with this ID." | The case has no entries or does not exist |
| Loading | Skeleton rows | The trail is being fetched |
| Error | "Could not load the audit trail. Try again." or access denied: "You are not allowed to view audit trails." | The request fails or the role is not permitted |
| Success / confirmation | Not applicable: the screen only reads data | - |

Loading uses a skeleton for lists and a spinner on the primary button (ui-conventions §3). Error keeps entered data. Empty and success are described in the table; a state that cannot occur says why.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | SearchCaseButton | tap | Loads the audit trail of the case | stays |
| 2 | OpenUpdateFromAuditButton | tap | Opens the status screen for this case (only if the role permits) | `S-F01-06` |
| 3 | Back arrow | tap | Returns home | `S-F00-01` |

## 6. Exception and alternative flows shown on this screen

Taken from the activity diagrams of the use cases of this screen; the guard text is the same as in the AD and SD files.

| Use case | Path | Guard | What the user sees | Pattern | Boundary to test | Source |
|---|---|---|---|---|---|---|
| [UC-15](../../activity/AD-UC-15.md) | Exception | role is not HPC_OPERATOR or HPC_AUDITOR | Blocked message, no events | Blocked message (ui-conventions §3) | Police, citizen or partner role | D-19, A-07 |
| [UC-15](../../activity/AD-UC-15.md) | Exception | case does not exist | Blocked message: This case is not available | Blocked message (ui-conventions §3) | Unknown case ID | D-17 |
| [UC-15](../../activity/AD-UC-15.md) | Alternative | more than 50 events | First 50 events and a Load more action | List with Load more | 51 events | A-08 |

## 7. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | The trail is read-only: no edit and no delete | AD-UC-15, FR-04-03 |
| SR-002 | An entry holds time, user, old status and new status | AD-UC-15 |
| SR-003 | Only HPC & Government Agencies staff may view the trail | AD-UC-15; FR-05-02 |

## 8. Linked requirements

| FR ID | What this screen does for it |
|---|---|
| FR-04-03 | Lets an authorised user view the full audit trail for a case |
| FR-05-02 | Role check |

System requirements: SYS-15 ([architecture §1](../../architecture/architecture.md#1-requirements)).

## 9. Accessibility and responsive notes

- Smallest supported width is 360 px (`bp.xs`). Side padding 16 px up to 599 px, 24 px from 600 px (`bp.sm`), 32 px from 1024 px (`bp.md`); citizen forms keep 640 px at most, staff screens 1200 px.
- Every interactive component is at least 44 × 44 CSS px and has a visible focus ring (`color.focus`, 2 px, 2 px offset). Tab order follows the visual order of the components on the screen, top to bottom; the component numbers identify elements and do not set the order.
- Status, errors and breach labels carry text and an icon, never colour alone; all colour pairs are contrast-checked in ui-conventions §0.2.
- Narrow layout: Entries show two lines: time and user, then the status change.
- Header (C-01): title is a heading level 1, the back arrow has the accessible name "Back".
- Input (C-02): label above the field, error linked to the field and announced, the word required is read for required fields.
- Button (C-03, C-05): label is a verb that says what happens; a loading button announces the progress verb.
- List (C-04): list semantics, each row is one 44 px target with its status as text.

## 10. Annotated image check

The annotated images `img/ENG/S-F04-02-en-annotated.png` and `img/VIE/S-F04-02-vi-annotated.png` were regenerated on 28/11/2026 from the plain mockups so that the badge numbers match section 3. This table lists the residual differences that remain in the image; the component table wins.

| Image | Result |
|---|---|
| ENG annotated | Regenerated 28/11/2026 from the plain mockup: each drawn component carries the number of its row in section 3 |
| VIE annotated | Regenerated the same way from the Vietnamese mockup; numbers are identical to the ENG image |
