# Screen Spec: S-F01-01 Submit incident report

| Field | Value |
|---|---|
| Screen ID | `S-F01-01` |
| Screen name | Submit incident report |
| Actor | Citizens (ACT-E1) |
| Priority | Must |
| Feature | `F-01 Incident & Case Reporting` |
| Activity diagrams | AD-UC-01 (also AD-UC-02 duplicate notice) |
| Mockup image | img/ENG/S-F01-01-en-annotated.png (numbered components, English); img/VIE/S-F01-01-vi-annotated.png (numbered components, Vietnamese) |
| Use cases and requirements | UC-01, UC-02 · FR-01-01, FR-02-01 · SYS-01, SYS-02 |
| Status | v2.0 · component table rebuilt 28/11/2026; annotated-image differences are listed in section 10 |

> Component numbers (`#`) are the callout numbers of the annotated images. Component IDs `C-nn` equal the number. Values are D-xx decisions in [design-baseline](../../architecture/design-baseline.md) or labelled assumptions in [assumptions](../../project/assumptions.md). Token names are defined in [ui-conventions](../ui-conventions.md) section 0.

## 1. Purpose

**Shown when:** The citizen taps "Report an incident".

**The user leaves this screen when:** The report is sent (confirmation), a duplicate notice is shown, or the citizen cancels.

## 2. Mockup

![S-F01-01 numbered components](img/ENG/S-F01-01-en-annotated.png)

**All states (Default, Empty, Loading, Error, Success, plus the variants of section 4):** English: [`img/ENG/S-F01-01-en.png`](img/ENG/S-F01-01-en.png). Vietnamese version (Bản tiếng Việt): [`img/VIE/S-F01-01-vi.png`](img/VIE/S-F01-01-vi.png). The labels are in English, as in this Screen Spec (ui-conventions.md section 1).

Elements 10 and 11 (additional details, Cancel link) are part of the submission design.

**Numbered component images:** English: [img/ENG/S-F01-01-en-annotated.png](img/ENG/S-F01-01-en-annotated.png); Vietnamese: [img/VIE/S-F01-01-vi-annotated.png](img/VIE/S-F01-01-vi-annotated.png). The callout number maps to the # column below. Original mockups above preserve the exact UI text; if a callout image differs in text, use this specification and the original mockup as the source of truth.

## 3. Component table

### 3.1 Components

| # | ID | Element | Type | Content shown | Data source (field · FR · SYS) | Required | Validation |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | `SubmitReportHeader` | Header | "Report an incident" (static text, back arrow) | static | Yes | - |
| 2 | C-02 | `DescriptionInput` | Input | "What happened?" | Incident Report: description · FR-01-01 · SYS-01 | Yes | 1–1,000 characters after trim; counter "n / 1000" (D-06) |
| 3 | C-03 | `PhotoVideoPicker` | Input | "Add photos or videos (optional)": three tiles "Choose photo", "Take photo", "Record video" | Incident Report: media · FR-01-01 · SYS-01 | No | Up to 3; JPEG/PNG ≤10 MB or MP4 ≤50 MB and ≤30 s (D-06) |
| 4 | C-04 | `MediaThumbnailList` | List | Thumbnails of the selected files, shown in place of the empty tiles once a file is selected | Incident Report: media (selected files) · FR-01-01 · SYS-01 | No | Each item can be removed before sending |
| 5 | C-05 | `LocationMap` | Map | "Location" | Incident Report: GPS location (latitude, longitude) · FR-01-01 · SYS-01 | Yes | A location must be set: from the device GPS or by moving the pin |
| 6 | C-06 | `UseMyLocationButton` | Button | "Use my location" (chip on the top right corner of the map) | display text of the screen · FR-01-01 · SYS-01 | No | - |
| 7 | C-07 | `SendReportButton` | Button | "Send report" | display text of the screen · FR-01-01 · SYS-01 | Yes | Enabled only when "DescriptionInput" and "LocationMap" are valid |
| 8 | C-08 | `DuplicateNotice` | Banner | "A similar report already exists: A-1001". No new report was created. | Incident Report: alert ID of the existing report · FR-02-01 · SYS-02 | No | - |
| 9 | C-09 | `ConfirmationPanel` | Text | "Report sent. Alert ID A-1002. Status: Submitted. Track it in My reports." | Incident Report: alert ID and status · FR-01-01 · SYS-01 | No | - |
| 10 | C-10 | `AdditionalDetailsSelect` | Select / input | "Additional details" (optional): time, people involved, other information | Incident Report: additional details · FR-01-01 · SYS-01 | No | Free text, ≤500 characters (D-06) |
| 11 | C-11 | `CancelLink` | Link | "Cancel" (below "SendReportButton") | display text of the screen · FR-01-01 · SYS-01 | No | - |
| 12 | C-12 | `ViewMyReportButton` | Button | "View my report" in the Success state | Incident Report: alert ID · FR-01-01 · SYS-01 | No | - |
| 13 | C-13 | `BackToHomeButton` | Button | "Back to home" in the Success and Duplicate found states | display text of the screen · FR-01-01 · SYS-01 | No | - |

### 3.2 States, interaction and tokens

| ID | States | Interaction (action → response → target screen) | Tokens | In annotated image |
|---|---|---|---|---|
| C-01 | default; back arrow: focus, pressed | tap → If the form has content, opens the modal "Discard report?"; otherwise returns home → S-F00-01 | color.primary, color.accent, color.on.primary, space.4, icon action.back | yes |
| C-02 | default, focus, filled, error, disabled while sending | enter or choose a value → validated on blur and on send → stays | color.surface, color.border.control, color.text.primary, color.danger, radius.input, space.4 | yes |
| C-03 | default, focus, filled, error, disabled while sending | tap → Opens the device picker; adds the file to "MediaThumbnailList" → stays | color.surface, color.border.control, color.text.primary, color.danger, radius.input, space.4 | yes |
| C-04 | loading (skeleton), empty, populated, error | tap the remove control of a thumbnail → the file is removed before sending and its empty tile returns → stays | color.surface, color.border.subtle, color.text.primary, color.text.secondary, space.3 | yes |
| C-05 | loading, pin set, no location, read only | drag pin → Updates the location → stays | color.surface, color.border.control, icon map.pin, radius.card | yes |
| C-06 | default, hover, focus, pressed, disabled, loading | tap → Fills "LocationMap" from the device GPS; asks for permission first if needed (modal: Location permission) → stays | variant secondary, color.primary, color.border.control, size md | yes |
| C-07 | default, hover, focus, pressed, disabled, loading | tap → Validates, sends, then shows the Success or Duplicate found state → stays | variant primary, color.primary, color.on.primary, size md or lg | yes |
| C-08 | hidden, visible in the Duplicate found state | display only | color.info, color.info.bg, icon message.info | yes |
| C-09 | hidden, visible in the Success state | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-10 | default, focus, filled, error, disabled | enter or choose a value → validated on blur and on send → stays | color.surface, color.border.control, color.text.primary, radius.input | yes |
| C-11 | default, focus, pressed | tap → If the form has content, opens the modal "Discard report?"; otherwise returns home → S-F00-01 | color.text.link, variant text | yes |
| C-12 | default, hover, focus, pressed, disabled, loading | tap → Opens the new report → S-F01-03 | variant primary, color.primary, color.on.primary, size md or lg | yes |
| C-13 | default, hover, focus, pressed, disabled, loading | tap → Returns home; the modal "Discard report?" does not apply because the report is already sent or rejected as a duplicate → S-F00-01 | variant primary, color.primary, color.on.primary, size md or lg | yes |

## 4. Screen states


| State | What the user sees | Trigger |
|---|---|---|
| Default | Blank form; "SendReportButton" is disabled until the description and the location are valid; "LocationMap" shows the device location when permission is granted | The screen opens |
| Empty (no data) | Not applicable: this is an input form; the blank form is the Default state | - |
| Loading | "SendReportButton" shows a spinner and is disabled; fields are locked | The citizen taps "Send report" |
| Error | Field-level message under "DescriptionInput" or "LocationMap" (see ui-conventions.md section 4). System error: banner "Could not send. Your report is kept on this screen. Try again." | Validation fails or the request fails |
| Duplicate found | "DuplicateNotice" banner with the existing alert ID and a "Back to home" button; no new record is created | The duplicate check finds a likely duplicate (FR-02-01) |
| Success / confirmation | "ConfirmationPanel" with alert ID and status Submitted, buttons "View my report" and "Back to home" | The report is saved (status Submitted) |

Loading uses a skeleton for lists and a spinner on the primary button (ui-conventions §3). Error keeps entered data. Empty and success are described in the table; a state that cannot occur says why.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | UseMyLocationButton | tap | Fills "LocationMap" from the device GPS; asks for permission first if needed (modal: Location permission) | stays |
| 2 | LocationMap | drag pin | Updates the location | stays |
| 3 | PhotoVideoPicker | tap | Opens the device picker; adds the file to "MediaThumbnailList" | stays |
| 4 | SendReportButton | tap | Validates, sends, then shows the Success or Duplicate found state | stays |
| 5 | View my report button (Success) | tap | Opens the new report | `S-F01-03` |
| 6 | Back to home button (Success, Duplicate) | tap | Returns home | `S-F00-01` |
| 7 | Back arrow, CancelLink | tap | If the form has content, opens the modal "Discard report?"; otherwise returns home | `S-F00-01` |

## 6. Exception and alternative flows shown on this screen

Taken from the activity diagrams of the use cases of this screen; the guard text is the same as in the AD and SD files.

| Use case | Path | Guard | What the user sees | Pattern | Boundary to test | Source |
|---|---|---|---|---|---|---|
| [UC-01](../../activity/AD-UC-01.md) | Alternative | GPS permission denied and the citizen places the pin by hand | Location permission modal, then manual pin | Modal: Location permission | No GPS permission, pin placed on the map | D-07 |
| [UC-01](../../activity/AD-UC-01.md) | Exception | no GPS fix and no pin, so the location is empty | Send button disabled, inline location error | Primary button disabled, plus field error | Location empty | D-07 |
| [UC-01](../../activity/AD-UC-01.md) | Exception | media is not JPEG, PNG or MP4, is over 10 MB, over 50 MB or 30 s for video, or more than 3 files | Field error under the media picker | Text input error pattern (ui-conventions §4, validation error) | 4 files, or a 10.1 MB photo, or a 31 s video | D-06 |
| [UC-01](../../activity/AD-UC-01.md) | Exception | network lost before the acknowledgement arrives | Banner Could not send, report kept on this screen, Retry | Banner, with Retry when the request can be repeated | Request sent, no response within 10 s | D-07, A-02 |
| [UC-01](../../activity/AD-UC-01.md) | Exception | bearer token missing, invalid or expired | Blocked message, sign in again | Blocked message (ui-conventions §3) | Token expired one second ago | D-21, D-22 |
| [UC-01](../../activity/AD-UC-01.md) | Exception | description empty after trim, or over 1,000 characters, or additional details over 500 characters | Field error under the description | Text input error pattern (ui-conventions §4, validation error) | Description of 0, 1,000 or 1,001 characters | D-06 |
| [UC-01](../../activity/AD-UC-01.md) | Alternative | idempotency key already used by a stored report | Same confirmation as the first send | Same confirmation as the first send | Same key replayed within 24 h | D-08, A-04 |
| [UC-01](../../activity/AD-UC-01.md) | Alternative | likely duplicate within 100 m, 24 h and similarity 0.85 or more | Duplicate notice with the existing alert ID | Banner: duplicate pattern | Candidate at exactly 100 m, 24 h, similarity 0.85 | D-08 |
| [UC-01](../../activity/AD-UC-01.md) | Exception | matching unavailable so uniqueness cannot be assumed | Banner Could not send, Try again | Banner, with Retry when the request can be repeated | Match query fails or exceeds 3 s | D-08, A-01 |
| [UC-01](../../activity/AD-UC-01.md) | Exception | database write fails | Banner Could not send, report kept on this screen | Banner, with Retry when the request can be repeated | Write error or commit timeout | ST-03 |
| [UC-02](../../activity/AD-UC-02.md) | Exception | query fails or exceeds 3 s | Banner Could not send, Try again | Banner, with Retry when the request can be repeated | No answer within 3 s | D-08, A-01 |
| [UC-02](../../activity/AD-UC-02.md) | Alternative | one or more candidates within 100 m and 24 h with similarity 0.85 or more | Duplicate notice with the existing alert ID | Banner: duplicate pattern | Candidate at 100 m, 24 h, similarity 0.85 | D-08 |

## 7. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | Description and location are mandatory; photo/video and additional details are optional. The citizen does not choose a category or a priority | AD-UC-01 |
| SR-002 | A likely duplicate creates no new record; the citizen is shown the existing alert ID and has no confirm or cancel choice | FR-02-01, BR-03 |
| SR-003 | A new report is saved as Submitted and the confirmation shows that status | FR-01-01, BR-09 |
| SR-004 | The confirmation does not wait for classification or routing | AD-UC-01 decision 1 |
| SR-005 | Only signed-in citizens can open this screen | FR-05-02 |
| SR-006 | The system classifies (FR-02-02) and routes (FR-02-03) after submission; uncertainty goes to the reviewer (FR-02-05). The citizen tracks status in S-F01-02/03. FR-03-03 is deferred, so the screen promises no later notification. | FR-02-02, FR-02-03, FR-02-05; D-01 |

## 8. Linked requirements

| FR ID | What this screen does for it |
|---|---|
| FR-01-01 | Captures description, media and GPS; shows the confirmation with alert ID and status |
| FR-02-01 | Shows the duplicate notice |
| FR-03-03 | Deferred under W4; this screen does not promise a service-update notification |
| FR-05-02 | Role check before the screen opens |

System requirements: SYS-01, SYS-02 ([architecture §1](../../architecture/architecture.md#1-requirements)).

## 9. Accessibility and responsive notes

- Smallest supported width is 360 px (`bp.xs`). Side padding 16 px up to 599 px, 24 px from 600 px (`bp.sm`), 32 px from 1024 px (`bp.md`); citizen forms keep 640 px at most, staff screens 1200 px.
- Every interactive component is at least 44 × 44 CSS px and has a visible focus ring (`color.focus`, 2 px, 2 px offset). Tab order follows the visual order of the components on the screen, top to bottom; the component numbers identify elements and do not set the order.
- Status, errors and breach labels carry text and an icon, never colour alone; all colour pairs are contrast-checked in ui-conventions §0.2.
- Narrow layout: On a narrow screen the map and thumbnails stack under the description; buttons keep full width.
- Header (C-01): title is a heading level 1, the back arrow has the accessible name "Back".
- Input (C-02, C-03): label above the field, error linked to the field and announced, the word required is read for required fields.
- List (C-04): list semantics, each row is one 44 px target with its status as text.
- Map (C-05): text readout of the coordinates, accessible name "Location", the Use my location button is the keyboard route to set it.
- Button (C-06, C-07, C-12, C-13): label is a verb that says what happens; a loading button announces the progress verb.
- Banner (C-08): role alert for errors, role status for information.

## 10. Annotated image check

The annotated images `img/ENG/S-F01-01-en-annotated.png` and `img/VIE/S-F01-01-vi-annotated.png` were regenerated on 28/11/2026 from the plain mockups so that the badge numbers match section 3. This table lists the residual differences that remain in the image; the component table wins.

| Image | Result |
|---|---|
| ENG annotated | Regenerated 28/11/2026 from the plain mockup: each drawn component carries the number of its row in section 3 |
| VIE annotated | Regenerated the same way from the Vietnamese mockup; numbers are identical to the ENG image |
| Content | C-04 MediaThumbnailList has no frame of its own: marker 4 points to the three empty tiles that it replaces once a file is selected |
| Content | C-12 and C-13 are the buttons of the Success and Duplicate found frames; C-13 is marked in both frames |
| Image scope | C-12 and C-13 have callouts on the Success and Duplicate frames of the annotated images; the plain mockups remain historical source frames. |
