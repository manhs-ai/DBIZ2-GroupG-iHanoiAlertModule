# Screen Spec: S-F01-04 Report missing person / pet / asset

| Field | Value |
|---|---|
| Screen ID | `S-F01-04` |
| Screen name | Report missing person / pet / asset |
| Actor | Citizens (ACT-E1) |
| Priority | Must |
| Feature | `F-01 Incident & Case Reporting` |
| Activity diagrams | AD-UC-05 |
| Mockup image | img/ENG/S-F01-04-en-annotated.png (numbered components, English); img/VIE/S-F01-04-vi-annotated.png (numbered components, Vietnamese) |
| Use cases and requirements | UC-05 · FR-01-03 · SYS-05 |
| Status | v2.0 · component table rebuilt 28/11/2026; annotated-image differences are listed in section 10 |

> Component numbers (`#`) are the callout numbers of the annotated images. Component IDs `C-nn` equal the number. Values are D-xx decisions in [design-baseline](../../architecture/design-baseline.md) or labelled assumptions in [assumptions](../../project/assumptions.md). Token names are defined in [ui-conventions](../ui-conventions.md) section 0.

## 1. Purpose

**Shown when:** The citizen taps "Report missing person / pet / asset".

**The user leaves this screen when:** The case is created (confirmation) or the citizen cancels.

## 2. Mockup

![S-F01-04 numbered components](img/ENG/S-F01-04-en-annotated.png)

**All states (Default, Empty, Loading, Error, Success, plus the variants of section 4):** English: [`img/ENG/S-F01-04-en.png`](img/ENG/S-F01-04-en.png). Vietnamese version (Bản tiếng Việt): [`img/VIE/S-F01-04-vi.png`](img/VIE/S-F01-04-vi.png). The labels are in English, as in this Screen Spec (ui-conventions.md section 1).

**Numbered component images:** English: [img/ENG/S-F01-04-en-annotated.png](img/ENG/S-F01-04-en-annotated.png); Vietnamese: [img/VIE/S-F01-04-vi-annotated.png](img/VIE/S-F01-04-vi-annotated.png). The callout number maps to the # column below. Original mockups above preserve the exact UI text; if a callout image differs in text, use this specification and the original mockup as the source of truth.

## 3. Component table

### 3.1 Components

| # | ID | Element | Type | Content shown | Data source (field · FR · SYS) | Required | Validation |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | `MissingHeader` | Header | "Report missing person / pet / asset" (static text, back arrow) | static | Yes | - |
| 2 | C-02 | `CaseTypeSelector` | Input | "Person \| Pet \| Asset" | Missing Person / Pet / Asset Case: type · FR-01-03 · SYS-05 | Yes | One option must be selected |
| 3 | C-03 | `MissingDescriptionInput` | Input | "Description" | Missing Person / Pet / Asset Case: description · FR-01-03 · SYS-05 | Yes | 1–1,000 characters after trim (D-06) |
| 4 | C-04 | `LastKnownLocationMap` | Map | "Last-known location" | Missing Person / Pet / Asset Case: last-known location · FR-01-03 · SYS-05 | Yes | A location must be set by pin or by the device GPS |
| 5 | C-05 | `MissingPhotoPicker` | Input | "Add photo (optional)" | Missing Person / Pet / Asset Case: media · FR-01-03 · SYS-05 | No | JPEG/PNG ≤10 MB; up to 3 files (D-06) |
| 6 | C-06 | `DeclareButton` | Button | "Declare missing" | display text of the screen · FR-01-03 · SYS-05 | Yes | Enabled when type, description and location are valid |
| 7 | C-07 | `CaseCreatedPanel` | Text | "Case M-101 created. The nearest police station has been notified" | Missing Person / Pet / Asset Case: case ID · FR-01-03 · SYS-05 | No | - |

### 3.2 States, interaction and tokens

| ID | States | Interaction (action → response → target screen) | Tokens | In annotated image |
|---|---|---|---|---|
| C-01 | default; back arrow: focus, pressed | tap → Asks "Discard report?" if the form has content, then returns home → S-F00-01 | color.primary, color.accent, color.on.primary, space.4, icon action.back | yes |
| C-02 | default, focus, filled, error, disabled while sending | tap → Selects the type → stays | color.surface, color.border.control, color.text.primary, color.danger, radius.input, space.4 | yes |
| C-03 | default, focus, filled, error, disabled while sending | enter or choose a value → validated on blur and on send → stays | color.surface, color.border.control, color.text.primary, color.danger, radius.input, space.4 | yes |
| C-04 | loading, pin set, no location, read only | drag pin → Sets the location → stays | color.surface, color.border.control, icon map.pin, radius.card | yes |
| C-05 | default, focus, filled, error, disabled while sending | enter or choose a value → validated on blur and on send → stays | color.surface, color.border.control, color.text.primary, color.danger, radius.input, space.4 | yes |
| C-06 | default, hover, focus, pressed, disabled, loading | tap → Validates, creates the case, shows the Success state → stays | variant primary, color.primary, color.on.primary, size md or lg | yes |
| C-07 | hidden, visible in the Success state | display only | color.text.primary, color.text.secondary, space.2 | yes |

## 4. Screen states


| State | What the user sees | Trigger |
|---|---|---|
| Default | Blank form with the type not yet chosen | The screen opens |
| Empty (no data) | Not applicable: input form | - |
| Loading | "DeclareButton" shows a spinner; fields are locked | The citizen taps "Declare missing" |
| Error | Field-level message when description or location is missing (D-06); banner "Could not send. Try again." on a system error | Validation or request fails |
| Success / confirmation | "CaseCreatedPanel" with the case ID and a "Back to home" button | The case is created |

Loading uses a skeleton for lists and a spinner on the primary button (ui-conventions §3). Error keeps entered data. Empty and success are described in the table; a state that cannot occur says why.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | CaseTypeSelector | tap | Selects the type | stays |
| 2 | LastKnownLocationMap | drag pin | Sets the location | stays |
| 3 | DeclareButton | tap | Validates, creates the case, shows the Success state | stays |
| 4 | Back to home button (Success) | tap | Returns home | `S-F00-01` |
| 5 | Back arrow | tap | Asks "Discard report?" if the form has content, then returns home | `S-F00-01` |

## 6. Exception and alternative flows shown on this screen

Taken from the activity diagrams of the use cases of this screen; the guard text is the same as in the AD and SD files.

| Use case | Path | Guard | What the user sees | Pattern | Boundary to test | Source |
|---|---|---|---|---|---|---|
| [UC-05](../../activity/AD-UC-05.md) | Exception | kind not chosen, or description empty after trim or over 1,000 characters, or last-known pin missing | Field error under the field that failed | Text input error pattern (ui-conventions §4, validation error) | Description 0 or 1,001 characters, no pin | D-06 |
| [UC-05](../../activity/AD-UC-05.md) | Exception | media unsupported, over the size limit or more than 3 files | Field error under the photo tile | Text input error pattern (ui-conventions §4, validation error) | 4 files or a 10.1 MB photo | D-06 |
| [UC-05](../../activity/AD-UC-05.md) | Exception | network lost before the acknowledgement arrives | Banner Could not send, form kept, Retry | Banner, with Retry when the request can be repeated | No response within 10 s | D-07, A-02 |
| [UC-05](../../activity/AD-UC-05.md) | Exception | bearer token missing, invalid or expired | Blocked message, sign in again | Blocked message (ui-conventions §3) | Expired token | D-22 |
| [UC-05](../../activity/AD-UC-05.md) | Alternative | idempotency key already used by a stored case | Same confirmation as the first send | Same confirmation as the first send | Replay within 24 h | D-08, A-04 |
| [UC-05](../../activity/AD-UC-05.md) | Exception | database write fails | Banner Could not send, form kept | Banner, with Retry when the request can be repeated | Write error | ST-03 |

## 7. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | A missing person / pet / asset case is a separate record from an incident report | FR-01-03, BR-08 |
| SR-002 | Description and last-known location are required | FR-01-03 |
| SR-003 | Creating the case notifies the nearest police station automatically; the citizen sees only the confirmation | FR-03-02, AD-UC-05 |

## 8. Linked requirements

| FR ID | What this screen does for it |
|---|---|
| FR-01-03 | Captures the declaration and creates the case |
| FR-03-02 | The confirmation states that the police station was notified |

System requirements: SYS-05 ([architecture §1](../../architecture/architecture.md#1-requirements)).

## 9. Accessibility and responsive notes

- Smallest supported width is 360 px (`bp.xs`). Side padding 16 px up to 599 px, 24 px from 600 px (`bp.sm`), 32 px from 1024 px (`bp.md`); citizen forms keep 640 px at most, staff screens 1200 px.
- Every interactive component is at least 44 × 44 CSS px and has a visible focus ring (`color.focus`, 2 px, 2 px offset). Tab order follows the visual order of the components on the screen, top to bottom; the component numbers identify elements and do not set the order.
- Status, errors and breach labels carry text and an icon, never colour alone; all colour pairs are contrast-checked in ui-conventions §0.2.
- Narrow layout: Selector segments stay on one row; map and photo stack under the description.
- Header (C-01): title is a heading level 1, the back arrow has the accessible name "Back".
- Input (C-02, C-03, C-05): label above the field, error linked to the field and announced, the word required is read for required fields.
- Map (C-04): text readout of the coordinates, accessible name "Location", the Use my location button is the keyboard route to set it.
- Button (C-06): label is a verb that says what happens; a loading button announces the progress verb.

## 10. Annotated image check

The annotated images `img/ENG/S-F01-04-en-annotated.png` and `img/VIE/S-F01-04-vi-annotated.png` were regenerated on 28/11/2026 from the plain mockups so that the badge numbers match section 3. This table lists the residual differences that remain in the image; the component table wins.

| Image | Result |
|---|---|
| ENG annotated | Regenerated 28/11/2026 from the plain mockup: each drawn component carries the number of its row in section 3 |
| VIE annotated | Regenerated the same way from the Vietnamese mockup; numbers are identical to the ENG image |
