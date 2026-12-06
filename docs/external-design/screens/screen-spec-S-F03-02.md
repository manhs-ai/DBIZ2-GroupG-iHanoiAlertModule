# Screen Spec: S-F03-02 Police case notification

| Field | Value |
|---|---|
| Screen ID | `S-F03-02` |
| Screen name | Police case notification |
| Actor | Police (ACT-P2) |
| Priority | Must |
| Feature | `F-03 Alerts & Notifications` |
| Activity diagrams | AD-UC-10 |
| Mockup image | img/ENG/S-F03-02-en-annotated.png (numbered components, English); img/VIE/S-F03-02-vi-annotated.png (numbered components, Vietnamese) |
| Use cases and requirements | UC-10 · FR-03-02 · SYS-10 |
| Status | v2.0 · component table rebuilt 28/11/2026; annotated-image differences are listed in section 10 |

> Component numbers (`#`) are the callout numbers of the annotated images. Component IDs `C-nn` equal the number. Values are D-xx decisions in [design-baseline](../../architecture/design-baseline.md) or labelled assumptions in [assumptions](../../project/assumptions.md). Token names are defined in [ui-conventions](../ui-conventions.md) section 0.

## 1. Purpose

**Shown when:** The police station is notified of a missing case or a routed report that requires police attention.

**The user leaves this screen when:** The officer updates the case status or goes back.

## 2. Mockup

![S-F03-02 numbered components](img/ENG/S-F03-02-en-annotated.png)

**All states (Default, Empty, Loading, Error, Success, plus the variants of section 4):** English: [`img/ENG/S-F03-02-en.png`](img/ENG/S-F03-02-en.png). Vietnamese version (Bản tiếng Việt): [`img/VIE/S-F03-02-vi.png`](img/VIE/S-F03-02-vi.png). The labels are in English, as in this Screen Spec (ui-conventions.md section 1).

**Numbered component images:** English: [img/ENG/S-F03-02-en-annotated.png](img/ENG/S-F03-02-en-annotated.png); Vietnamese: [img/VIE/S-F03-02-vi-annotated.png](img/VIE/S-F03-02-vi-annotated.png). The callout number maps to the # column below. Original mockups above preserve the exact UI text; if a callout image differs in text, use this specification and the original mockup as the source of truth.

## 3. Component table

### 3.1 Components

| # | ID | Element | Type | Content shown | Data source (field · FR · SYS) | Required | Validation |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | `PoliceNoticeHeader` | Header | "New case for your station" (static text, back arrow) | static | Yes | - |
| 2 | C-02 | `CaseTypeChip` | Chip | "Missing person" | Missing Person / Pet / Asset Case or Incident Report: record type · FR-03-02 · SYS-10 | Yes | - |
| 3 | C-03 | `PoliceCaseSummary` | Text | "Case M-101 · description · created 16/10/2026 09:40" | Missing Person / Pet / Asset Case or Incident Report: ID, description, created time · FR-03-02 · SYS-10 | Yes | - |
| 4 | C-04 | `PoliceCaseMap` | Map | "Last-known location" | Missing Person / Pet / Asset Case or Incident Report: location · FR-03-02 · SYS-10 | Yes | - |
| 5 | C-05 | `NotifiedStationText` | Text | "Notified station: <station name>" | Agency and Station Directory: nearest active station (D-13, D-26) · FR-03-02 · SYS-10 | Yes | - |
| 6 | C-06 | `OpenUpdateStatusButton` | Button | "Update case status" | display text of the screen · FR-03-02 · SYS-10 | No | - |

### 3.2 States, interaction and tokens

| ID | States | Interaction (action → response → target screen) | Tokens | In annotated image |
|---|---|---|---|---|
| C-01 | default; back arrow: focus, pressed | tap → Returns home → S-F00-01 | color.primary, color.accent, color.on.primary, space.4, icon action.back | yes |
| C-02 | visible | display only | color.info, color.info.bg, color.warning, color.warning.bg, radius.pill | yes |
| C-03 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-04 | loading, pin set, no location, read only | drag pin or use device location → coordinates set → stays | color.surface, color.border.control, icon map.pin, radius.card | yes |
| C-05 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-06 | default, hover, focus, pressed, disabled, loading | tap → Opens the status screen (shown only if the role permits) → S-F01-06 | variant secondary, color.primary, color.border.control, size md | yes |

## 4. Screen states


| State | What the user sees | Trigger |
|---|---|---|
| Default | Record type, summary, map and the notified station | The screen opens |
| Empty (no data) | Not applicable: a notification always has content | - |
| Loading | Skeleton in place of the content | The record is being fetched |
| Error | "This case is not available." or a system-error banner with Retry | Record missing, role not permitted, or request fails |
| Success / confirmation | Not applicable: the screen only reads data; the in-app delivery receipt of UC-10 is handled by the system and is not shown here | - |

Loading uses a skeleton for lists and a spinner on the primary button (ui-conventions §3). Error keeps entered data. Empty and success are described in the table; a state that cannot occur says why.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | OpenUpdateStatusButton | tap | Opens the status screen (shown only if the role permits) | `S-F01-06` |
| 2 | Back arrow | tap | Returns home | `S-F00-01` |

## 6. Exception and alternative flows shown on this screen

Taken from the activity diagrams of the use cases of this screen; the guard text is the same as in the AD and SD files.

| Use case | Path | Guard | What the user sees | Pattern | Boundary to test | Source |
|---|---|---|---|---|---|---|
| [UC-10](../../activity/AD-UC-10.md) | Exception | case pin missing or no active station has coordinates | No notice appears, operator queue gets the case | No screen change | Empty directory or no coordinates | D-26 |
| [UC-10](../../activity/AD-UC-10.md) | Exception | no in-app receipt after 4 attempts | Notice pending, no delivery claim | Status text, no delivery claim | Four attempts, no receipt | D-12, AT-09 |
| [UC-10](../../activity/AD-UC-10.md) | Main | in-app receipt received | Notice appears in the station list | List item | Receipt with station ID and time | D-13 |

## 7. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | The notification goes automatically to the nearest police station; receipt implies no response or acknowledgement | FR-03-02; AD-UC-10 reading notes |
| SR-002 | Only officers of the selected station see the notice; selection uses Haversine distance and station-ID tie break | D-26 |
| SR-003 | Role check before "OpenUpdateStatusButton" is shown | FR-05-02 |

## 8. Linked requirements

| FR ID | What this screen does for it |
|---|---|
| FR-03-02 | Delivers the automatic notification to the police user |

System requirements: SYS-10 ([architecture §1](../../architecture/architecture.md#1-requirements)).

## 9. Accessibility and responsive notes

- Smallest supported width is 360 px (`bp.xs`). Side padding 16 px up to 599 px, 24 px from 600 px (`bp.sm`), 32 px from 1024 px (`bp.md`); citizen forms keep 640 px at most, staff screens 1200 px.
- Every interactive component is at least 44 × 44 CSS px and has a visible focus ring (`color.focus`, 2 px, 2 px offset). Tab order follows the visual order of the components on the screen, top to bottom; the component numbers identify elements and do not set the order.
- Status, errors and breach labels carry text and an icon, never colour alone; all colour pairs are contrast-checked in ui-conventions §0.2.
- Narrow layout: Map moves below the summary on narrow screens.
- Header (C-01): title is a heading level 1, the back arrow has the accessible name "Back".
- Chip (C-02): the word is the accessible name.
- Map (C-04): text readout of the coordinates, accessible name "Location", the Use my location button is the keyboard route to set it.
- Button (C-06): label is a verb that says what happens; a loading button announces the progress verb.

## 10. Annotated image check

The annotated images `img/ENG/S-F03-02-en-annotated.png` and `img/VIE/S-F03-02-vi-annotated.png` were regenerated on 28/11/2026 from the plain mockups so that the badge numbers match section 3. This table lists the residual differences that remain in the image; the component table wins.

| Image | Result |
|---|---|
| ENG annotated | Regenerated 28/11/2026 from the plain mockup: each drawn component carries the number of its row in section 3 |
| VIE annotated | Regenerated the same way from the Vietnamese mockup; numbers are identical to the ENG image |
| Content | VIE success frame checked on 02/12/2026: its text says the screen does not confirm receipt, as in the ENG image |
