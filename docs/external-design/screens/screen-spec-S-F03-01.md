# Screen Spec: S-F03-01 Geofenced alert detail

| Field | Value |
|---|---|
| Screen ID | `S-F03-01` |
| Screen name | Geofenced alert detail |
| Actor | Citizens (ACT-E1) |
| Priority | Should |
| Feature | `F-03 Alerts & Notifications` |
| Activity diagrams | AD-UC-04 |
| Mockup image | img/ENG/S-F03-01-en-annotated.png (numbered components, English); img/VIE/S-F03-01-vi-annotated.png (numbered components, Vietnamese) |
| Use cases and requirements | UC-04 · FR-03-01 · SYS-04 |
| Status | v2.0 · component table rebuilt 28/11/2026; annotated-image differences are listed in section 10 |

> Component numbers (`#`) are the callout numbers of the annotated images. Component IDs `C-nn` equal the number. Values are D-xx decisions in [design-baseline](../../architecture/design-baseline.md) or labelled assumptions in [assumptions](../../project/assumptions.md). Token names are defined in [ui-conventions](../ui-conventions.md) section 0.

## 1. Purpose

**Shown when:** The citizen taps the push notification or an item in "RecentAlertsList".

**The user leaves this screen when:** The citizen goes back or reports a sighting.

## 2. Mockup

![S-F03-01 numbered components](img/ENG/S-F03-01-en-annotated.png)

**All states (Default, Empty, Loading, Error, Success, plus the variants of section 4):** English: [`img/ENG/S-F03-01-en.png`](img/ENG/S-F03-01-en.png). Vietnamese version (Bản tiếng Việt): [`img/VIE/S-F03-01-vi.png`](img/VIE/S-F03-01-vi.png). The labels are in English, as in this Screen Spec (ui-conventions.md section 1).

**Numbered component images:** English: [img/ENG/S-F03-01-en-annotated.png](img/ENG/S-F03-01-en-annotated.png); Vietnamese: [img/VIE/S-F03-01-vi-annotated.png](img/VIE/S-F03-01-vi-annotated.png). The callout number maps to the # column below. Original mockups above preserve the exact UI text; if a callout image differs in text, use this specification and the original mockup as the source of truth.

## 3. Component table

### 3.1 Components

| # | ID | Element | Type | Content shown | Data source (field · FR · SYS) | Required | Validation |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | `AlertHeader` | Header | "Alert near you" (static text, back arrow) | static | Yes | - |
| 2 | C-02 | `AlertCategoryText` | Text | Approved category, neighbourhood-level area and safety guidance; never raw incident description | display text of the screen · FR-03-01 · SYS-04 | Yes | Public content approved under D-15 |
| 3 | C-03 | `AlertAreaMap` | Map | Approximate neighbourhood area; never exact report GPS or private pin | display text of the screen · FR-03-01 · SYS-04 | Yes | Area approved under D-15 |
| 4 | C-04 | `AlertTimeText` | Text | "Alert sent 16/10/2026 09:45" | Incident Report: routed time · FR-03-01 · SYS-04 | Yes | - |
| 5 | C-05 | `ReportSightingButton` | Button | "I saw them (missing cases only)" (static text; shown only for an active missing case) | static | No | - |
| 6 | C-06 | `AlertBackButton` | Button | "Back" | display text of the screen · FR-03-01 · SYS-04 | No | - |

### 3.2 States, interaction and tokens

| ID | States | Interaction (action → response → target screen) | Tokens | In annotated image |
|---|---|---|---|---|
| C-01 | default; back arrow: focus, pressed | display only | color.primary, color.accent, color.on.primary, space.4, icon action.back | yes |
| C-02 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-03 | loading, pin set, no location, read only | drag pin or use device location → coordinates set → stays | color.surface, color.border.control, icon map.pin, radius.card | yes |
| C-04 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-05 | default, hover, focus, pressed, disabled, loading | tap → Opens the sighting form (runs the eligibility check first) → S-F01-05 | variant primary, color.primary, color.on.primary, size lg | yes |
| C-06 | default, hover, focus, pressed, disabled, loading | tap → Returns to the previous screen → S-F00-01 | variant text, color.text.link, size sm | yes |

## 4. Screen states


| State | What the user sees | Trigger |
|---|---|---|
| Default | Category and description, affected area on a map, alert time | The screen opens |
| Empty (no data) | Not applicable: an alert always has content | - |
| Loading | Skeleton in place of the content | The alert is being fetched |
| Error | "This alert is no longer available." | The alert was withdrawn or the request fails |
| Success / confirmation | Not applicable: the screen only reads data | - |

Loading uses a skeleton for lists and a spinner on the primary button (ui-conventions §3). Error keeps entered data. Empty and success are described in the table; a state that cannot occur says why.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | ReportSightingButton | tap | Opens the sighting form (runs the eligibility check first) | `S-F01-05` |
| 2 | AlertBackButton / back arrow | tap | Returns to the previous screen | `S-F00-01` |

## 6. Exception and alternative flows shown on this screen

Taken from the activity diagrams of the use cases of this screen; the guard text is the same as in the AD and SD files.

| Use case | Path | Guard | What the user sees | Pattern | Boundary to test | Source |
|---|---|---|---|---|---|---|
| [UC-04](../../activity/AD-UC-04.md) | Exception | report not Routed or public_alert_approved is false | No alert is shown to citizens | No screen change | Routed report without approval flag | D-14 |
| [UC-04](../../activity/AD-UC-04.md) | Alternative | no eligible recipient within 1 km | Nobody is notified, no screen change | No screen change | Zero recipients, nearest user at 1.1 km | D-15, AT-12 |
| [UC-04](../../activity/AD-UC-04.md) | Exception | all 4 attempts failed | Operator sees delivery pending | Status text | 4 failed attempts | D-12, ST-05 |

## 7. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | Only citizens inside the affected geofenced area are notified | FR-03-01 |
| SR-002 | An acknowledged route plus `public_alert_approved=true` triggers an incident alert; a missing case also needs owner opt-in and HPC approval | D-14, D-16 |
| SR-003 | Identity, exact GPS, contact and private media are never shown | D-15 |

## 8. Linked requirements

| FR ID | What this screen does for it |
|---|---|
| FR-03-01 | Shows the geofenced alert that the citizen was notified about |

System requirements: SYS-04 ([architecture §1](../../architecture/architecture.md#1-requirements)).

## 9. Accessibility and responsive notes

- Smallest supported width is 360 px (`bp.xs`). Side padding 16 px up to 599 px, 24 px from 600 px (`bp.sm`), 32 px from 1024 px (`bp.md`); citizen forms keep 640 px at most, staff screens 1200 px.
- Every interactive component is at least 44 × 44 CSS px and has a visible focus ring (`color.focus`, 2 px, 2 px offset). Tab order follows the visual order of the components on the screen, top to bottom; the component numbers identify elements and do not set the order.
- Status, errors and breach labels carry text and an icon, never colour alone; all colour pairs are contrast-checked in ui-conventions §0.2.
- Narrow layout: Map above text on narrow screens; buttons keep full width.
- Header (C-01): title is a heading level 1, the back arrow has the accessible name "Back".
- Map (C-03): text readout of the coordinates, accessible name "Location", the Use my location button is the keyboard route to set it.
- Button (C-05, C-06): label is a verb that says what happens; a loading button announces the progress verb.

## 10. Annotated image check

The annotated images `img/ENG/S-F03-01-en-annotated.png` and `img/VIE/S-F03-01-vi-annotated.png` were regenerated on 28/11/2026 from the plain mockups so that the badge numbers match section 3. This table lists the residual differences that remain in the image; the component table wins.

| Image | Result |
|---|---|
| ENG annotated | Regenerated 28/11/2026 from the plain mockup: each drawn component carries the number of its row in section 3 |
| VIE annotated | Regenerated the same way from the Vietnamese mockup; numbers are identical to the ENG image |
