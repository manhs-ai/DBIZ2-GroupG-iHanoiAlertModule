# Screen Spec: S-F01-06 Update case status

| Field | Value |
|---|---|
| Screen ID | `S-F01-06` |
| Screen name | Update case status |
| Actor | Police (ACT-P2); HPC & Government Agencies (ACT-G2) |
| Priority | Should |
| Feature | `F-01 Incident & Case Reporting` |
| Activity diagrams | AD-UC-06 (calls AD-UC-15 diagram B) |
| Mockup image | img/ENG/S-F01-06-en-annotated.png (numbered components, English); img/VIE/S-F01-06-vi-annotated.png (numbered components, Vietnamese) |
| Use cases and requirements | UC-06 · FR-01-04, FR-04-03 · SYS-06 |
| Status | v2.0 · component table rebuilt 28/11/2026; annotated-image differences are listed in section 10 |

> Component numbers (`#`) are the callout numbers of the annotated images. Component IDs `C-nn` equal the number. Values are D-xx decisions in [design-baseline](../../architecture/design-baseline.md) or labelled assumptions in [assumptions](../../project/assumptions.md). Token names are defined in [ui-conventions](../ui-conventions.md) section 0.

## 1. Purpose

**Shown when:** An authorised user chooses to update the status of a case.

**The user leaves this screen when:** The status is updated or the user cancels.

## 2. Mockup

![S-F01-06 numbered components](img/ENG/S-F01-06-en-annotated.png)

**All states (Default, Empty, Loading, Error, Success, plus the variants of section 4):** English: [`img/ENG/S-F01-06-en.png`](img/ENG/S-F01-06-en.png). Vietnamese version (Bản tiếng Việt): [`img/VIE/S-F01-06-vi.png`](img/VIE/S-F01-06-vi.png). The labels are in English, as in this Screen Spec (ui-conventions.md section 1).

**Numbered component images:** English: [img/ENG/S-F01-06-en-annotated.png](img/ENG/S-F01-06-en-annotated.png); Vietnamese: [img/VIE/S-F01-06-vi-annotated.png](img/VIE/S-F01-06-vi-annotated.png). The callout number maps to the # column below. Original mockups above preserve the exact UI text; if a callout image differs in text, use this specification and the original mockup as the source of truth.

## 3. Component table

### 3.1 Components

| # | ID | Element | Type | Content shown | Data source (field · FR · SYS) | Required | Validation |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | `UpdateStatusHeader` | Header | "Update case A-1002" (static text; case ID; back arrow) | static | Yes | - |
| 2 | C-02 | `CaseSummaryCard` | Text | "Fallen tree, Nguyen Trai street · Status: In Progress" | Incident Report / Missing Person / Pet / Asset Case: ID, description, location, current status · FR-01-04 · SYS-06 | Yes | - |
| 3 | C-03 | `NewStatusSelector` | Input | "Resolved \| Handed to Police" | Incident Report / Case: status · FR-01-04 · SYS-06 | Yes | Exactly one outcome per update |
| 4 | C-04 | `AuditNoteText` | Text | "This change is recorded in the audit trail" (static text (FR-04-03)) | static | Yes | - |
| 5 | C-05 | `UpdateStatusButton` | Button | "Update status" | display text of the screen · FR-01-04 · SYS-06 | Yes | Enabled when an outcome is selected |
| 6 | C-06 | `CancelButton` | Button | "Cancel" | display text of the screen · FR-01-04 · SYS-06 | No | - |
| 7 | C-07 | `StatusUpdatedToast` | Text | "Status updated to Resolved" | Incident Report / Case: status · FR-01-04 · SYS-06 | No | - |

### 3.2 States, interaction and tokens

| ID | States | Interaction (action → response → target screen) | Tokens | In annotated image |
|---|---|---|---|---|
| C-01 | default; back arrow: focus, pressed | display only | color.primary, color.accent, color.on.primary, space.4, icon action.back | yes |
| C-02 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-03 | default, focus, filled, error, disabled while sending | tap → Selects the outcome and enables the button → stays | color.surface, color.border.control, color.text.primary, color.danger, radius.input, space.4 | yes |
| C-04 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-05 | default, hover, focus, pressed, disabled, loading | tap → Opens the modal "Confirm status change"; on confirm the system updates the status and records the audit entry (AD-UC-15) → previous screen: S-F03-02 or S-F04-02 | variant primary, color.primary, color.on.primary, size md or lg | yes |
| C-06 | default, hover, focus, pressed, disabled, loading | tap → Leaves without change → previous screen: S-F03-02 or S-F04-02 | variant text, color.text.link, size sm | yes |
| C-07 | hidden, visible in the Success state | display only | color.text.primary, color.text.secondary, space.2 | yes |

## 4. Screen states


| State | What the user sees | Trigger |
|---|---|---|
| Default | Case summary, outcome selector (none selected), "Update status" disabled | The screen opens for a permitted user |
| Empty (no data) | Not applicable: the screen is always opened for one case | - |
| Loading | "UpdateStatusButton" shows a spinner | The user confirms in the modal |
| Error | Access denied: "You are not allowed to change this case." System error: banner "Could not update. Try again." | Role not permitted, or the request fails |
| Success / confirmation | "StatusUpdatedToast", then the previous screen | The status is updated and the audit entry is recorded |

Loading uses a skeleton for lists and a spinner on the primary button (ui-conventions §3). Error keeps entered data. Empty and success are described in the table; a state that cannot occur says why.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | NewStatusSelector | tap | Selects the outcome and enables the button | stays |
| 2 | UpdateStatusButton | tap | Opens the modal "Confirm status change"; on confirm the system updates the status and records the audit entry (AD-UC-15) | previous screen: `S-F03-02` or `S-F04-02` |
| 3 | CancelButton / back arrow | tap | Leaves without change | previous screen: `S-F03-02` or `S-F04-02` |

## 6. Exception and alternative flows shown on this screen

Taken from the activity diagrams of the use cases of this screen; the guard text is the same as in the AD and SD files.

| Use case | Path | Guard | What the user sees | Pattern | Boundary to test | Source |
|---|---|---|---|---|---|---|
| [UC-06](../../activity/AD-UC-06.md) | Exception | active role lacks permission or the case is outside the officer's scope | Blocked message: You are not allowed to change this case | Blocked message (ui-conventions §3) | Role Citizen, or a case of another station | D-04 |
| [UC-06](../../activity/AD-UC-06.md) | Alternative | requested status equals the current status | Same result, no second toast | Same confirmation as the first send | In Progress requested twice | A-10 |
| [UC-06](../../activity/AD-UC-06.md) | Exception | transition not allowed by ST-01 | Field error under the status selector | Text input error pattern (ui-conventions §4, validation error) | Resolved back to In Progress, or Submitted to Resolved for an incident | ST-01, D-17 |
| [UC-06](../../activity/AD-UC-06.md) | Exception | expected version older than the stored version | Banner: This case changed, reload | Banner, with Retry when the request can be repeated | Two officers act at the same time | D-17 |
| [UC-06](../../activity/AD-UC-06.md) | Exception | audit write or database fails | Banner: Could not update, status unchanged, Retry | Banner, with Retry when the request can be repeated | Audit store down | ST-03, AT-08 |

## 7. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | Only Police and HPC & Government Agencies staff may use this screen; other roles are denied | FR-05-02, BR-05, BR-07 |
| SR-002 | One outcome per update: Resolved or Handed to Police | FR-01-04; AD-UC-06 |
| SR-003 | Every update writes an audit entry | FR-04-03, BR-04 |
| SR-004 | “Handed to Police” is an audit/handoff event; the citizen-facing status is In Progress, not a fifth status | D-05 |

## 8. Linked requirements

| FR ID | What this screen does for it |
|---|---|
| FR-01-04 | Lets an authorised user mark the case |
| FR-04-03 | Records the change in the audit trail |
| FR-05-02 | Role check |

System requirements: SYS-06 ([architecture §1](../../architecture/architecture.md#1-requirements)).

## 9. Accessibility and responsive notes

- Smallest supported width is 360 px (`bp.xs`). Side padding 16 px up to 599 px, 24 px from 600 px (`bp.sm`), 32 px from 1024 px (`bp.md`); citizen forms keep 640 px at most, staff screens 1200 px.
- Every interactive component is at least 44 × 44 CSS px and has a visible focus ring (`color.focus`, 2 px, 2 px offset). Tab order follows the visual order of the components on the screen, top to bottom; the component numbers identify elements and do not set the order.
- Status, errors and breach labels carry text and an icon, never colour alone; all colour pairs are contrast-checked in ui-conventions §0.2.
- Narrow layout: Selector segments stack vertically; buttons keep full width.
- Header (C-01): title is a heading level 1, the back arrow has the accessible name "Back".
- Input (C-03): label above the field, error linked to the field and announced, the word required is read for required fields.
- Button (C-05, C-06): label is a verb that says what happens; a loading button announces the progress verb.

## 10. Annotated image check

The annotated images `img/ENG/S-F01-06-en-annotated.png` and `img/VIE/S-F01-06-vi-annotated.png` were regenerated on 28/11/2026 from the plain mockups so that the badge numbers match section 3. This table lists the residual differences that remain in the image; the component table wins.

| Image | Result |
|---|---|
| ENG annotated | Regenerated 28/11/2026 from the plain mockup: each drawn component carries the number of its row in section 3 |
| VIE annotated | Regenerated the same way from the Vietnamese mockup; numbers are identical to the ENG image |
| Content | The confirm modal and the Back button of the access-denied frame are not numbered; their behaviour is in section 5 |
