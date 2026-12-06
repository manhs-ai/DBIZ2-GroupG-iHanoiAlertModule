# Screen Spec: S-F04-01 SLA dashboard

| Field | Value |
|---|---|
| Screen ID | `S-F04-01` |
| Screen name | SLA dashboard |
| Actor | HPC & Government Agencies (ACT-G2) |
| Priority | Could |
| Feature | `F-04 Oversight & Analytics` |
| Activity diagrams | AD-UC-14 |
| Mockup image | img/ENG/S-F04-01-en-annotated.png (numbered components, English); img/VIE/S-F04-01-vi-annotated.png (numbered components, Vietnamese) |
| Use cases and requirements | UC-14 · FR-04-02 · SYS-14 |
| Status | v2.0 · component table rebuilt 28/11/2026; annotated-image differences are listed in section 10 |

> Component numbers (`#`) are the callout numbers of the annotated images. Component IDs `C-nn` equal the number. Values are D-xx decisions in [design-baseline](../../architecture/design-baseline.md) or labelled assumptions in [assumptions](../../project/assumptions.md). Token names are defined in [ui-conventions](../ui-conventions.md) section 0.

## 1. Purpose

**Shown when:** An authorised HPC user taps "SLA dashboard".

**The user leaves this screen when:** The user opens a case audit trail or goes back.

## 2. Mockup

![S-F04-01 numbered components](img/ENG/S-F04-01-en-annotated.png)

**All states (Default, Empty, Loading, Error, Success, plus the variants of section 4):** English: [`img/ENG/S-F04-01-en.png`](img/ENG/S-F04-01-en.png). Vietnamese version (Bản tiếng Việt): [`img/VIE/S-F04-01-vi.png`](img/VIE/S-F04-01-vi.png). The labels are in English, as in this Screen Spec (ui-conventions.md section 1).

**Numbered component images:** English: [img/ENG/S-F04-01-en-annotated.png](img/ENG/S-F04-01-en-annotated.png); Vietnamese: [img/VIE/S-F04-01-vi-annotated.png](img/VIE/S-F04-01-vi-annotated.png). The callout number maps to the # column below. Original mockups above preserve the exact UI text; if a callout image differs in text, use this specification and the original mockup as the source of truth.

## 3. Component table

### 3.1 Components

| # | ID | Element | Type | Content shown | Data source (field · FR · SYS) | Required | Validation |
|---|---|---|---|---|---|---|---|
| 1 | C-01 | `SlaHeader` | Header | "SLA dashboard" (static text, back arrow) | static | Yes | - |
| 2 | C-02 | `SlaThresholdText` | Text | "Routing SLA: 2 h · Resolution SLA: 24 h" | versioned SLA thresholds, or "threshold unavailable" when config is missing · FR-04-02 · SYS-14 | Yes | D-18 |
| 3 | C-03 | `SlaReportList` | List | "A-1002 · routed 3.0 h · OVER SLA" | SLA & Routing Metrics: alert ID, routing time, resolution time, over/within marker · FR-04-02 · SYS-14 | Yes | - |
| 4 | C-04 | `RefreshButton` | Button | "Refresh" | display text of the screen · FR-04-02 · SYS-14 | No | - |

### 3.2 States, interaction and tokens

| ID | States | Interaction (action → response → target screen) | Tokens | In annotated image |
|---|---|---|---|---|
| C-01 | default; back arrow: focus, pressed | tap → Returns home → S-F00-01 | color.primary, color.accent, color.on.primary, space.4, icon action.back | yes |
| C-02 | visible, hidden | display only | color.text.primary, color.text.secondary, space.2 | yes |
| C-03 | loading (skeleton), empty, populated, error | tap → Opens the audit trail of that case → S-F04-02 | color.surface, color.border.subtle, color.text.primary, color.text.secondary, space.3 | yes |
| C-04 | default, hover, focus, pressed, disabled, loading | tap → Recalculates the times → stays | variant text, color.text.link, size sm | yes |

## 4. Screen states


| State | What the user sees | Trigger |
|---|---|---|
| Default | Thresholds and one row per report with its times; over-threshold times carry the text "OVER SLA" and an icon | The screen opens (times calculated when opened) |
| Empty (no data) | "No reports to show yet." | No report exists |
| Loading | Skeleton rows | The times are being calculated |
| Error | "Could not load the dashboard. Try again." or access denied: "You are not allowed to view the dashboard." | The request fails or the role is not permitted |
| Success / confirmation | Not applicable: the screen only reads data | - |

Loading uses a skeleton for lists and a spinner on the primary button (ui-conventions §3). Error keeps entered data. Empty and success are described in the table; a state that cannot occur says why.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | SlaReportList item | tap | Opens the audit trail of that case | `S-F04-02` |
| 2 | RefreshButton | tap | Recalculates the times | stays |
| 3 | Back arrow | tap | Returns home | `S-F00-01` |

## 6. Exception and alternative flows shown on this screen

Taken from the activity diagrams of the use cases of this screen; the guard text is the same as in the AD and SD files.

| Use case | Path | Guard | What the user sees | Pattern | Boundary to test | Source |
|---|---|---|---|---|---|---|
| [UC-14](../../activity/AD-UC-14.md) | Exception | role is not HPC_OPERATOR or HPC_AUDITOR | Blocked message, no figures | Blocked message (ui-conventions §3) | Police role | A-07 |
| [UC-14](../../activity/AD-UC-14.md) | Exception | source unavailable or no answer within 10 s | Error banner with Retry | Banner, with Retry | 503 or 10 s timeout | A-02 |
| [UC-14](../../activity/AD-UC-14.md) | Alternative | no records match the filters | Empty state | Empty state (ui-conventions §4) | Zero rows | D-18 |
| [UC-14](../../activity/AD-UC-14.md) | Exception | SLA threshold configuration is missing | Label: threshold unavailable, no breach shown | Status text | No threshold row | D-18, AT-14 |
| [UC-14](../../activity/AD-UC-14.md) | Alternative | elapsed time is greater than the threshold | Breach label with text and icon | Status text with icon | Routing 2.1 h breaches, exactly 2.0 h does not | D-18, A-06 |

## 7. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | Only HPC & Government Agencies staff authorised by role may open the dashboard | FR-05-02; AD-UC-14 |
| SR-002 | A time strictly greater than its threshold is over the SLA | AD-UC-14 |
| SR-003 | A breach changes the display only; no notification is sent | AD-UC-14 |
| SR-004 | Over SLA is shown by text and icon, never by colour alone | ui-conventions.md section 5 |

## 8. Linked requirements

| FR ID | What this screen does for it |
|---|---|
| FR-04-02 | Displays routing and resolution times against SLA thresholds |

System requirements: SYS-14 ([architecture §1](../../architecture/architecture.md#1-requirements)).

## 9. Accessibility and responsive notes

- Smallest supported width is 360 px (`bp.xs`). Side padding 16 px up to 599 px, 24 px from 600 px (`bp.sm`), 32 px from 1024 px (`bp.md`); citizen forms keep 640 px at most, staff screens 1200 px.
- Every interactive component is at least 44 × 44 CSS px and has a visible focus ring (`color.focus`, 2 px, 2 px offset). Tab order follows the visual order of the components on the screen, top to bottom; the component numbers identify elements and do not set the order.
- Status, errors and breach labels carry text and an icon, never colour alone; all colour pairs are contrast-checked in ui-conventions §0.2.
- Narrow layout: Each row shows two lines; thresholds wrap above the list.
- Header (C-01): title is a heading level 1, the back arrow has the accessible name "Back".
- List (C-03): list semantics, each row is one 44 px target with its status as text.
- Button (C-04): label is a verb that says what happens; a loading button announces the progress verb.

## 10. Annotated image check

The annotated images `img/ENG/S-F04-01-en-annotated.png` and `img/VIE/S-F04-01-vi-annotated.png` were regenerated on 28/11/2026 from the plain mockups so that the badge numbers match section 3. This table lists the residual differences that remain in the image; the component table wins.

| Image | Result |
|---|---|
| ENG annotated | Regenerated 28/11/2026 from the plain mockup: each drawn component carries the number of its row in section 3 |
| VIE annotated | Regenerated the same way from the Vietnamese mockup; numbers are identical to the ENG image |
