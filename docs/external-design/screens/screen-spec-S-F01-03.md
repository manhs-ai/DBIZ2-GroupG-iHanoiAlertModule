# Screen Spec: S-F01-03 Report status detail

| Field | Value |
|---|---|
| Screen ID | `S-F01-03` |
| Screen name | Report status detail |
| Actor | Citizens (ACT-E1) |
| Priority | Should |
| Feature | `F-01 Incident & Case Reporting` |
| Activity diagrams | AD-UC-03 |
| Mockup image | img/ENG/S-F01-03-en-annotated.png (numbered components, English); img/VIE/S-F01-03-vi-annotated.png (numbered components, Vietnamese) |
| Use cases and requirements | UC-03 · FR-01-02 · SYS-03 |
| Status | v2.0 · component table rebuilt 28/11/2026; annotated-image differences are listed in section 10 |

> Component numbers (`#`) are the callout numbers of the annotated images. Component IDs `C-nn` equal the number. Values are D-xx decisions in [design-baseline](../../architecture/design-baseline.md) or labelled assumptions in [assumptions](../../project/assumptions.md). Token names are defined in [ui-conventions](../ui-conventions.md) section 0.

## 1. Purpose

**Shown when:** The citizen opens one of their reports.

**The user leaves this screen when:** The citizen goes back.

## 2. Mockup

![S-F01-03 numbered components](img/ENG/S-F01-03-en-annotated.png)

**All states (Default, Empty, Loading, Error, Success, plus the variants of section 4):** English: [`img/ENG/S-F01-03-en.png`](img/ENG/S-F01-03-en.png). Vietnamese version (Bản tiếng Việt): [`img/VIE/S-F01-03-vi.png`](img/VIE/S-F01-03-vi.png). The labels are in English, as in this Screen Spec (ui-conventions.md section 1).

**Numbered component images:** English: [img/ENG/S-F01-03-en-annotated.png](img/ENG/S-F01-03-en-annotated.png); Vietnamese: [img/VIE/S-F01-03-vi-annotated.png](img/VIE/S-F01-03-vi-annotated.png). The callout number maps to the # column below. Original mockups above preserve the exact UI text; if a callout image differs in text, use this specification and the original mockup as the source of truth.

## 3. Component table

### 3.1 Components

| # | ID | Element | Type | Content shown | Data source (field · FR · SYS) | Required | Validation |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | `ReportDetailHeader` | Header | "Report A-1002" | static | Yes | - |
| 2 | C-02 | `StatusChip` | Chip | "Status: Routed" | Incident Report: status · FR-01-02 · SYS-03 | Yes | - |
| 3 | C-03 | `StatusSteps` | Text | "Submitted > Routed > In Progress > Resolved" | status list of FR-01-02 · FR-01-02 · SYS-03 | Yes | - |
| 4 | C-04 | `DescriptionText` | Text | "Description of the report" | Incident Report: description · FR-01-02 · SYS-03 | Yes | - |
| 5 | C-05 | `MediaGallery` | Image | "Photos and videos" | Incident Report: media · FR-01-02 · SYS-03 | No | - |
| 6 | C-06 | `LocationMapView` | Map | "Location" | Incident Report: GPS location (read only) · FR-01-02 · SYS-03 | Yes | - |
| 7 | C-07 | `SubmittedAtText` | Text | "Sent 16/10/2026 09:40" | Incident Report: submitted date and time · FR-01-02 · SYS-03 | Yes | - |

### 3.2 States, interaction and tokens

| ID | States | Interaction (action → response → target screen) | Tokens | In annotated image |
|---|---|---|---|---|
| C-01 | default; back arrow: focus, pressed | tap → Returns to the list → S-F01-02 | color.primary, color.accent, color.on.primary, space.4, icon action.back | yes |
| C-02 | visible | display only | color.info, color.info.bg, color.warning, color.warning.bg, radius.pill | yes |
| C-03 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-04 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-05 | loading, loaded, no media | tap → Shows the media full screen → stays | color.border.subtle, radius.input | yes |
| C-06 | loading, pin set, no location, read only | drag pin or use device location → coordinates set → stays | color.surface, color.border.control, icon map.pin, radius.card | yes |
| C-07 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |

## 4. Screen states


| State | What the user sees | Trigger |
|---|---|---|
| Default | Status chip, four-step status line, description, media, location and sent time | The citizen opens an owned report |
| Empty (no data) | Not applicable: a report always has a description and a location | - |
| Loading | Skeleton in place of the content | The report is being fetched |
| Error | "This report is not available." The same message appears whether the report does not exist or belongs to someone else, so its existence is not revealed | The report does not exist or is not owned by the citizen (FR-05-02) |
| Success / confirmation | Not applicable: the screen only reads data | - |

Loading uses a skeleton for lists and a spinner on the primary button (ui-conventions §3). Error keeps entered data. Empty and success are described in the table; a state that cannot occur says why.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | MediaGallery item | tap | Shows the media full screen | stays |
| 2 | Back arrow | tap | Returns to the list | `S-F01-02` |

## 6. Exception and alternative flows shown on this screen

Taken from the activity diagrams of the use cases of this screen; the guard text is the same as in the AD and SD files.

| Use case | Path | Guard | What the user sees | Pattern | Boundary to test | Source |
|---|---|---|---|---|---|---|
| [UC-03](../../activity/AD-UC-03.md) | Exception | ID unknown or owned by another citizen | Blocked message: This report is not available | Blocked message (ui-conventions §3) | A-9999 or another citizen's A-1001 | D-17 |

## 7. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | Owner-only access: a report that does not exist or belongs to someone else is denied with the same message | AD-UC-03; FR-05-02 |
| SR-002 | A citizen who received a duplicate notice can see the existing alert ID but cannot open that report unless they own it | AD-UC-03 |
| SR-003 | Status is read when the screen opens; there is no push or polling | AD-UC-03 reading notes |

## 8. Linked requirements

| FR ID | What this screen does for it |
|---|---|
| FR-01-02 | Displays the current status of the report |
| FR-05-02 | Denies access to reports the citizen does not own |

System requirements: SYS-03 ([architecture §1](../../architecture/architecture.md#1-requirements)).

## 9. Accessibility and responsive notes

- Smallest supported width is 360 px (`bp.xs`). Side padding 16 px up to 599 px, 24 px from 600 px (`bp.sm`), 32 px from 1024 px (`bp.md`); citizen forms keep 640 px at most, staff screens 1200 px.
- Every interactive component is at least 44 × 44 CSS px and has a visible focus ring (`color.focus`, 2 px, 2 px offset). Tab order follows the visual order of the components on the screen, top to bottom; the component numbers identify elements and do not set the order.
- Status, errors and breach labels carry text and an icon, never colour alone; all colour pairs are contrast-checked in ui-conventions §0.2.
- Narrow layout: The status line wraps to two rows; the map keeps full width.
- Header (C-01): title is a heading level 1, the back arrow has the accessible name "Back".
- Chip (C-02): the word is the accessible name.
- Image (C-05): alternative text from the report description, a text label when no media exists.
- Map (C-06): text readout of the coordinates, accessible name "Location", the Use my location button is the keyboard route to set it.

## 10. Annotated image check

The annotated images `img/ENG/S-F01-03-en-annotated.png` and `img/VIE/S-F01-03-vi-annotated.png` were regenerated on 28/11/2026 from the plain mockups so that the badge numbers match section 3. This table lists the residual differences that remain in the image; the component table wins.

| Image | Result |
|---|---|
| ENG annotated | Opened; callouts 1 to 7 match the component numbers |
| VIE annotated | Not opened individually in this revision; assumed to follow the ENG image, so not claimed as matching |
