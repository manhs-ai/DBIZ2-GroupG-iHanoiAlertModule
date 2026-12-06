# Screen Spec: S-F01-05 Submit sighting

| Field | Value |
|---|---|
| Screen ID | `S-F01-05` |
| Screen name | Submit sighting |
| Actor | Citizens (ACT-E1) |
| Priority | Could |
| Feature | `F-01 Incident & Case Reporting` |
| Activity diagrams | AD-UC-11 |
| Mockup image | img/ENG/S-F01-05-en-annotated.png (numbered components, English); img/VIE/S-F01-05-vi-annotated.png (numbered components, Vietnamese) |
| Use cases and requirements | UC-11 · FR-01-05 · SYS-11 |
| Status | v2.0 · component table rebuilt 28/11/2026; annotated-image differences are listed in section 10 |

> Component numbers (`#`) are the callout numbers of the annotated images. Component IDs `C-nn` equal the number. Values are D-xx decisions in [design-baseline](../../architecture/design-baseline.md) or labelled assumptions in [assumptions](../../project/assumptions.md). Token names are defined in [ui-conventions](../ui-conventions.md) section 0.

## 1. Purpose

**Shown when:** A nearby citizen taps "I saw them" on an alert about an active missing case.

**The user leaves this screen when:** The sighting is sent or the citizen goes back.

## 2. Mockup

![S-F01-05 numbered components](img/ENG/S-F01-05-en-annotated.png)

**All states (Default, Empty, Loading, Error, Success, plus the variants of section 4):** English: [`img/ENG/S-F01-05-en.png`](img/ENG/S-F01-05-en.png). Vietnamese version (Bản tiếng Việt): [`img/VIE/S-F01-05-vi.png`](img/VIE/S-F01-05-vi.png). The labels are in English, as in this Screen Spec (ui-conventions.md section 1).

**Numbered component images:** English: [img/ENG/S-F01-05-en-annotated.png](img/ENG/S-F01-05-en-annotated.png); Vietnamese: [img/VIE/S-F01-05-vi-annotated.png](img/VIE/S-F01-05-vi-annotated.png). The callout number maps to the # column below. Original mockups above preserve the exact UI text; if a callout image differs in text, use this specification and the original mockup as the source of truth.

## 3. Component table

### 3.1 Components

| # | ID | Element | Type | Content shown | Data source (field · FR · SYS) | Required | Validation |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | `SightingHeader` | Header | "Report a sighting" (static text, back arrow) | static | Yes | - |
| 2 | C-02 | `CaseSummaryText` | Text | "Missing pet: brown poodle, red collar" | Missing Person / Pet / Asset Case: type, description, last-known location · FR-01-05 · SYS-11 | Yes | - |
| 3 | C-03 | `SightingDescriptionInput` | Input | "What did you see?" | Sighting: description (linked to the case) · FR-01-05 · SYS-11 | Yes | 1–500 characters after trimming (D-06) |
| 4 | C-04 | `SightingLocationMap` | Map | "Where did you see it?" | Sighting: pin · FR-01-05 · SYS-11 | Yes | GPS or manually placed pin required (D-06, D-07) |
| 5 | C-05 | `SightingPhotoPicker` | Input | "Add photo (optional)" | Sighting: media · FR-01-05 · SYS-11 | No | JPEG/PNG ≤10 MB; part of the three-file limit (D-06) |
| 6 | C-06 | `SendSightingButton` | Button | "Send sighting" | display text of the screen · FR-01-05 · SYS-11 | Yes | Enabled when description and pin are valid; server rechecks active case (D-27) |
| 7 | C-07 | `SightingSentPanel` | Text | "Thank you. Your sighting was linked to the case" | Sighting: linked to case · FR-01-05 · SYS-11 | No | - |

### 3.2 States, interaction and tokens

| ID | States | Interaction (action → response → target screen) | Tokens | In annotated image |
|---|---|---|---|---|
| C-01 | default; back arrow: focus, pressed | tap → Returns to the alert → S-F03-01 | color.primary, color.accent, color.on.primary, space.4, icon action.back | yes |
| C-02 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-03 | default, focus, filled, error, disabled while sending | enter or choose a value → validated on blur and on send → stays | color.surface, color.border.control, color.text.primary, color.danger, radius.input, space.4 | yes |
| C-04 | loading, pin set, no location, read only | drag pin or use device location → coordinates set → stays | color.surface, color.border.control, icon map.pin, radius.card | yes |
| C-05 | default, focus, filled, error, disabled while sending | enter or choose a value → validated on blur and on send → stays | color.surface, color.border.control, color.text.primary, color.danger, radius.input, space.4 | yes |
| C-06 | default, hover, focus, pressed, disabled, loading | tap → Validates and sends; shows the Success state → stays | variant primary, color.primary, color.on.primary, size md or lg | yes |
| C-07 | hidden, visible in the Success state | display only | color.text.primary, color.text.secondary, space.2 | yes |

## 4. Screen states


| State | What the user sees | Trigger |
|---|---|---|
| Default | Case summary and a blank sighting form | The screen opens for an active, publicly approved case link; notification recipients are nearby, but link holders may also submit (D-27) |
| Empty (no data) | Not applicable: input form | - |
| Loading | "SendSightingButton" shows a spinner | The citizen taps "Send sighting" |
| Error | Access denied or closed case: "You cannot report a sighting for this case." If the case closed during entry, 409 with no sighting. System error: banner with Retry and retained values. | Permission, active-state check or request fails |
| Success / confirmation | "SightingSentPanel" with a "Back" button; case status is unchanged | The sighting is linked to the case |

Loading uses a skeleton for lists and a spinner on the primary button (ui-conventions §3). Error keeps entered data. Empty and success are described in the table; a state that cannot occur says why.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | SendSightingButton | tap | Validates and sends; shows the Success state | stays |
| 2 | Back button (Success) | tap | Returns to the alert | `S-F03-01` |
| 3 | Back arrow | tap | Returns to the alert | `S-F03-01` |

## 6. Exception and alternative flows shown on this screen

Taken from the activity diagrams of the use cases of this screen; the guard text is the same as in the AD and SD files.

| Use case | Path | Guard | What the user sees | Pattern | Boundary to test | Source |
|---|---|---|---|---|---|---|
| [UC-11](../../activity/AD-UC-11.md) | Exception | description empty after trim or over 500 characters, or pin missing | Field error under the field that failed | Text input error pattern (ui-conventions §4, validation error) | Description of 0 or 501 characters | D-06 |
| [UC-11](../../activity/AD-UC-11.md) | Exception | bearer token missing, invalid or expired | Blocked message, sign in again | Blocked message (ui-conventions §3) | Expired token | D-22 |
| [UC-11](../../activity/AD-UC-11.md) | Exception | case is Resolved, unknown or not approved for public notice | Blocked message: This case is not available | Blocked message (ui-conventions §3) | Resolved case, or an invented ID | D-27 |
| [UC-11](../../activity/AD-UC-11.md) | Alternative | same idempotency key already stored | Same receipt as the first send | Same confirmation as the first send | Replay within 24 h | A-04 |
| [UC-11](../../activity/AD-UC-11.md) | Exception | case version changed since the form opened | Banner: This case was closed, nothing was sent | Banner, with Retry when the request can be repeated | Case resolved while the citizen types | D-27, AT-16 |

## 7. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | The case must be Submitted or In Progress and approved for public viewing. The 1 km radius selects alert recipients; any signed-in citizen with its link may submit while active. | FR-01-05; D-16, D-27 |
| SR-002 | Role check before the screen opens | FR-05-02 |
| SR-003 | A sighting is linked to the case and does not change the case status | FR-01-05 |

## 8. Linked requirements

| FR ID | What this screen does for it |
|---|---|
| FR-01-05 | Lets a nearby citizen submit sighting information linked to the case |
| FR-05-02 | Role check |

System requirements: SYS-11 ([architecture §1](../../architecture/architecture.md#1-requirements)).

## 9. Accessibility and responsive notes

- Smallest supported width is 360 px (`bp.xs`). Side padding 16 px up to 599 px, 24 px from 600 px (`bp.sm`), 32 px from 1024 px (`bp.md`); citizen forms keep 640 px at most, staff screens 1200 px.
- Every interactive component is at least 44 × 44 CSS px and has a visible focus ring (`color.focus`, 2 px, 2 px offset). Tab order follows the visual order of the components on the screen, top to bottom; the component numbers identify elements and do not set the order.
- Status, errors and breach labels carry text and an icon, never colour alone; all colour pairs are contrast-checked in ui-conventions §0.2.
- Narrow layout: Case summary collapses to two lines with a "more" link.
- Header (C-01): title is a heading level 1, the back arrow has the accessible name "Back".
- Input (C-03, C-05): label above the field, error linked to the field and announced, the word required is read for required fields.
- Map (C-04): text readout of the coordinates, accessible name "Location", the Use my location button is the keyboard route to set it.
- Button (C-06): label is a verb that says what happens; a loading button announces the progress verb.

## 10. Annotated image check

The annotated images `img/ENG/S-F01-05-en-annotated.png` and `img/VIE/S-F01-05-vi-annotated.png` were regenerated on 28/11/2026 from the plain mockups so that the badge numbers match section 3. This table lists the residual differences that remain in the image; the component table wins.

| Image | Result |
|---|---|
| ENG annotated | Regenerated 28/11/2026 from the plain mockup: each drawn component carries the number of its row in section 3 |
| VIE annotated | Regenerated the same way from the Vietnamese mockup; numbers are identical to the ENG image |
| Content | VIE access-denied frame checked on 02/12/2026: it carries no caption that needs correction |
