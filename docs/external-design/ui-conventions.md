# UI Conventions: iHanoi Alert Module

> DBIZ2 Lesson 8 · v2.0, 28/11/2026. Shared design rules and a **decided token sheet**. Every Screen Spec uses the component names, token names and message patterns below. The values are the team's design choices derived from the existing blue-header and white-card mockups; they are not an official iHanoi brand guide. Where a value was not in the sources it is a labelled assumption (A-xx in [assumptions](../project/assumptions.md)). Contrast is computed by `tools/verify_design_docs.py` from the JSON block in section 0.12, in both themes.

## 0. Design tokens

### 0.1 Colour roles (light and dark)

The app follows the device theme setting (A-12). Tokens are named by role, so a component never names a hex value.

| Token | Role | Light | Dark | Usage |
|---|---|---|---|---|
| `color.primary` | primary | `#123A68` | `#8FC1F0` | Primary button fill, active navigation, header title |
| `color.primary.hover` | primary | `#0D2D52` | `#A9D0F5` | Primary button hover |
| `color.primary.pressed` | primary | `#091F3A` | `#C4DFF9` | Primary button pressed |
| `color.on.primary` | primary | `#FFFFFF` | `#0B2542` | Text and icons on the primary fill |
| `color.accent` | accent | `#1769AA` | `#6FB1F0` | Header gradient end, decorative accent (never the only carrier of meaning) |
| `color.canvas` | surface | `#F5F8FC` | `#0E1621` | Screen background |
| `color.surface` | surface | `#FFFFFF` | `#172233` | Cards, fields, modals |
| `color.surface.selected` | surface | `#E8F3FB` | `#1B3350` | Selected row, selected navigation |
| `color.text.primary` | text | `#172B4D` | `#E8EEF5` | Main text |
| `color.text.secondary` | text | `#475A6E` | `#A9B8CB` | Supporting text |
| `color.text.link` | text | `#0B5CAD` | `#8FC1F0` | Text link |
| `color.border.control` | border | `#6B7D93` | `#8296AE` | Boundary of an input, selector or button (non-text, 3:1) |
| `color.border.subtle` | border | `#B9C7D5` | `#33445A` | Decorative card outline and dividers (not needed to find a control) |
| `color.focus` | focus | `#005FCC` | `#7DB6FF` | 2 px keyboard focus ring with 2 px offset |
| `color.success` | success | `#17633A` | `#6CD08F` | Success text and icon; always with a word label |
| `color.success.bg` | success | `#E7F5EC` | `#12301F` | Success chip or banner background |
| `color.warning` | warning | `#7A4B00` | `#F2B84B` | Pending and SLA warning text and icon; always with a word label |
| `color.warning.bg` | warning | `#FFF2D5` | `#3A2B0A` | Warning chip or banner background |
| `color.danger` | danger | `#B42318` | `#FF8A80` | Error text and icon, destructive action; always with a word label |
| `color.danger.bg` | danger | `#FDECEA` | `#3D1511` | Error banner background |
| `color.info` | info | `#0B4F8A` | `#8FC1F0` | Information text and icon |
| `color.info.bg` | info | `#E8F3FB` | `#12304F` | Information banner and Submitted or Routed chip background |
| `color.disabled.bg` | disabled | `#DCE4EC` | `#2A3748` | Disabled control fill (exempt from contrast rules) |
| `color.disabled.text` | disabled | `#425466` | `#9AA9BB` | Disabled label (exempt from contrast rules) |

Semantic roles required by the screens: primary, success, warning, danger (the error colour), info, surface and text. Success, warning and danger always come with a word label and an icon (WCAG 1.4.1). Disabled controls are exempt from contrast rules by WCAG, and carry the word label "disabled" for screen readers.

### 0.2 Contrast check

Text pairs need at least 4.5:1, non-text pairs (control borders, focus ring, status icons) at least 3:1. Ratios are WCAG 2.x relative luminance, computed by script.

| Foreground | Background | Use | Min | Light | Dark | Result |
|---|---|---|---|---|---|---|
| `color.text.primary` | `color.surface` | Body text on cards and fields | 4.5 | 14.10 | 13.69 | pass |
| `color.text.primary` | `color.canvas` | Body text on the screen background | 4.5 | 13.24 | 15.56 | pass |
| `color.text.secondary` | `color.surface` | Supporting text on cards | 4.5 | 7.11 | 7.92 | pass |
| `color.text.secondary` | `color.canvas` | Supporting text on the background | 4.5 | 6.67 | 9.01 | pass |
| `color.text.link` | `color.surface` | Text link on cards | 4.5 | 6.67 | 8.42 | pass |
| `color.on.primary` | `color.primary` | Primary button label | 4.5 | 11.47 | 8.14 | pass |
| `color.on.primary` | `color.primary.hover` | Primary button label on hover | 4.5 | 13.87 | 9.60 | pass |
| `color.on.primary` | `color.primary.pressed` | Primary button label when pressed | 4.5 | 16.55 | 11.25 | pass |
| `color.on.primary` | `color.accent` | Header title on the gradient end | 4.5 | 5.77 | 6.79 | pass |
| `color.primary` | `color.surface` | Secondary button label on cards | 4.5 | 11.47 | 8.42 | pass |
| `color.primary` | `color.surface.selected` | Selected navigation label | 4.5 | 10.18 | 6.76 | pass |
| `color.info` | `color.info.bg` | Information banner and Submitted or Routed chip | 4.5 | 7.46 | 7.08 | pass |
| `color.success` | `color.success.bg` | Resolved chip and success banner | 4.5 | 6.48 | 7.53 | pass |
| `color.warning` | `color.warning.bg` | In Progress chip, warning banner and SLA warning | 4.5 | 6.67 | 7.67 | pass |
| `color.danger` | `color.danger.bg` | Error banner | 4.5 | 5.75 | 7.00 | pass |
| `color.danger` | `color.surface` | Field error text under an input | 4.5 | 6.57 | 7.01 | pass |
| `color.danger` | `color.canvas` | Error text on the background | 4.5 | 6.17 | 7.96 | pass |
| `color.text.primary` | `color.surface.selected` | Text on a selected row | 4.5 | 12.52 | 10.99 | pass |
| `color.border.control` | `color.surface` | Input and button boundary on cards | 3.0 | 4.22 | 5.27 | pass |
| `color.border.control` | `color.canvas` | Input and button boundary on the background | 3.0 | 3.96 | 5.99 | pass |
| `color.focus` | `color.surface` | Focus ring on cards | 3.0 | 5.98 | 7.62 | pass |
| `color.focus` | `color.canvas` | Focus ring on the background | 3.0 | 5.62 | 8.66 | pass |
| `color.success` | `color.surface` | Success icon on cards (non-text) | 3.0 | 7.29 | 8.42 | pass |
| `color.warning` | `color.surface` | Warning icon on cards (non-text) | 3.0 | 7.41 | 8.94 | pass |
| `color.info` | `color.surface` | Information icon on cards (non-text) | 3.0 | 8.40 | 8.42 | pass |

The decorative outline `color.border.subtle` is not used to find a control, so it has no contrast requirement; every input and button uses `color.border.control` (A-16). The raster mockups under `screens/img/` still draw the older outline and the older warning and secondary-text hex values and are not regenerated; this sheet is authoritative (see [revision-log](../project/revision-log.md)).

### 0.3 Typography

Font `Roboto, Arial, sans-serif`; Vietnamese diacritics must render in every weight.

| Style | Size / line height (px) | Weight | Use |
|---|---|---|---|
| display | 28/36 | 600 | Screen title on the header |
| heading | 22/30 | 600 | Section titles |
| subheading | 18/26 | 600 | Card titles |
| body | 16/24 | 400 | Body text and field values |
| label | 14/20 | 400, 600 on buttons | Labels, button text, chips |
| caption | 12/18 | 400 | Supplementary only, never the only place for a rule or an error |

### 0.4 Spacing, radius, elevation

| Token | Value | Use |
|---|---|---|
| `space.1` | 4 px | 4 px base grid |
| `space.2` | 8 px | 4 px base grid |
| `space.3` | 12 px | 4 px base grid |
| `space.4` | 16 px | 4 px base grid |
| `space.5` | 24 px | 4 px base grid |
| `space.6` | 32 px | 4 px base grid |
| `space.7` | 48 px | 4 px base grid |
| `radius.input` | 8 px | Inputs |
| `radius.card` | 16 px | Cards and modals |
| `radius.pill` | 999 px | Buttons and status chips |
| `elevation.0` | light none; dark none | Flat |
| `elevation.1` | light 0 2px 8px rgba(23,43,77,0.10); dark 0 2px 8px rgba(0,0,0,0.40) | Cards |
| `elevation.2` | light 0 8px 24px rgba(23,43,77,0.20); dark 0 8px 24px rgba(0,0,0,0.55) | Modals (A-14) |

### 0.5 Breakpoints and layout

| Token | Value | Rule |
|---|---|---|
| `bp.xs` | 360 px | Smallest supported width. One column, 16 px side padding |
| `bp.sm` | 600 px | From 600 px: 24 px padding, forms keep a 640 px maximum width |
| `bp.md` | 1024 px | From 1024 px: 32 px padding, staff screens use up to 1200 px content width and may show list and detail side by side |
| `layout.form.max` | 640 px | Citizen forms |
| `layout.staff.max` | 1200 px | Staff dashboards and queues |

### 0.6 Icon set

Set: Material Symbols Outlined (A-13), 24 px, weight 400, inside a target of at least 44 × 44 px. An icon never stands alone: it comes with a text label or an accessible name.

| Meaning key | Icon name |
|---|---|
| `status.submitted` | `schedule` |
| `status.routed` | `arrow_forward` |
| `status.in_progress` | `build` |
| `status.resolved` | `check_circle` |
| `message.error` | `error` |
| `message.warning` | `warning` |
| `message.info` | `info` |
| `message.success` | `check_circle` |
| `action.back` | `arrow_back` |
| `action.close` | `close` |
| `action.retry` | `refresh` |
| `action.location` | `my_location` |
| `action.photo` | `add_a_photo` |
| `action.video` | `videocam` |
| `action.remove` | `cancel` |
| `map.pin` | `location_on` |
| `alert.push` | `notifications` |
| `access.denied` | `lock` |
| `case.person` | `person_search` |
| `case.pet` | `pets` |
| `case.asset` | `inventory_2` |

### 0.7 Buttons

One primary action per view. Every button has the states default, hover (desktop), focus, pressed, disabled and loading; a loading button shows a spinner and a verb in progress ("Sending…"), is disabled and locks the form.

| Variant | Fill | Label | Border | Hover | Pressed | Use |
|---|---|---|---|---|---|---|
| primary | `color.primary` | `color.on.primary` | `color.primary` | `color.primary.hover` | `color.primary.pressed` | The main action of the screen |
| secondary | `color.surface` | `color.primary` | `color.border.control` | `color.surface.selected` | `color.surface.selected` | Alternative action, never beside a second primary |
| text | `none` | `color.text.link` | `none` | `color.surface.selected` | `color.surface.selected` | Low-emphasis action such as Cancel or Retry |
| destructive | `color.surface` | `color.danger` | `color.danger` | `color.danger.bg` | `color.danger.bg` | Irreversible action, with an explicit confirmation modal |

| Size | Height | Horizontal padding | Use |
|---|---|---|---|
| lg | 56 px | 24 px | Full-width primary action (A-15) |
| md | 48 px | 16 px | Default (A-15) |
| sm | 44 px | 12 px | Compact staff tables (A-15) |

Focus: a 2 px `color.focus` ring with a 2 px offset on every interactive element. Disabled: `color.disabled.bg` fill and `color.disabled.text` label, not focusable by mouse, and announced as disabled.

### 0.8 Form and message patterns

| Part | Rule |
|---|---|
| Input height | 48 px minimum, `radius.input` |
| Border | 1 px `color.border.control`; error 2 px `color.danger` |
| Label | Above the field, label style; a star marks a required field and screen readers hear the word required |
| Hint and error | Below the field in label style. An error names what is wrong and how to fix it, and has the `message.error` icon |
| Counter | n / max, right aligned under a text area |
| Banner | Info, warning, danger or success background and text pair, icon at the left, optional Retry at the right |
| Modal | Surface with `elevation.2`, one question, two buttons (confirm, cancel), focus trapped inside, Escape closes |
| Toast | Shown after the server acknowledges the write, disappears after 4 s, never the only confirmation |

### 0.9 Status chips

| Status | Background | Text and icon | Icon | Vietnamese label |
|---|---|---|---|---|
| Submitted | `color.info.bg` | `color.info` | `schedule` | Đã gửi |
| Routed | `color.info.bg` | `color.info` | `arrow_forward` | Đã chuyển |
| In Progress | `color.warning.bg` | `color.warning` | `build` | Đang xử lý |
| Resolved | `color.success.bg` | `color.success` | `check_circle` | Đã giải quyết |

A chip always shows the word, never only the colour. "Handed to Police" is not a status; the chip shows In Progress (D-05).

### 0.10 Motion

150 to 200 ms ease-out for state changes. When the device asks for reduced motion, state changes are instant. Motion never delays a critical status message.

### 0.11 Touch, keyboard and contrast rules

- Interactive targets are at least 44 × 44 CSS px, including icon buttons and list rows.
- Visible focus, logical tab order that follows the component number in the screen spec, Enter and Space activate buttons.
- Text 4.5:1, large text and non-text 3:1, checked in section 0.2.

### 0.12 Machine-readable tokens

The same values as JSON, for tools and for the verifier. Do not edit one without the other; the verifier recomputes the contrast pairs from this block and checks that every token name used in the screen specs exists here.

```json
{
 "version": "2.0",
 "colors": {
  "light": {
   "color.primary": "#123A68",
   "color.primary.hover": "#0D2D52",
   "color.primary.pressed": "#091F3A",
   "color.on.primary": "#FFFFFF",
   "color.accent": "#1769AA",
   "color.canvas": "#F5F8FC",
   "color.surface": "#FFFFFF",
   "color.surface.selected": "#E8F3FB",
   "color.text.primary": "#172B4D",
   "color.text.secondary": "#475A6E",
   "color.text.link": "#0B5CAD",
   "color.border.control": "#6B7D93",
   "color.border.subtle": "#B9C7D5",
   "color.focus": "#005FCC",
   "color.success": "#17633A",
   "color.success.bg": "#E7F5EC",
   "color.warning": "#7A4B00",
   "color.warning.bg": "#FFF2D5",
   "color.danger": "#B42318",
   "color.danger.bg": "#FDECEA",
   "color.info": "#0B4F8A",
   "color.info.bg": "#E8F3FB",
   "color.disabled.bg": "#DCE4EC",
   "color.disabled.text": "#425466"
  },
  "dark": {
   "color.primary": "#8FC1F0",
   "color.primary.hover": "#A9D0F5",
   "color.primary.pressed": "#C4DFF9",
   "color.on.primary": "#0B2542",
   "color.accent": "#6FB1F0",
   "color.canvas": "#0E1621",
   "color.surface": "#172233",
   "color.surface.selected": "#1B3350",
   "color.text.primary": "#E8EEF5",
   "color.text.secondary": "#A9B8CB",
   "color.text.link": "#8FC1F0",
   "color.border.control": "#8296AE",
   "color.border.subtle": "#33445A",
   "color.focus": "#7DB6FF",
   "color.success": "#6CD08F",
   "color.success.bg": "#12301F",
   "color.warning": "#F2B84B",
   "color.warning.bg": "#3A2B0A",
   "color.danger": "#FF8A80",
   "color.danger.bg": "#3D1511",
   "color.info": "#8FC1F0",
   "color.info.bg": "#12304F",
   "color.disabled.bg": "#2A3748",
   "color.disabled.text": "#9AA9BB"
  }
 },
 "contrast_pairs": [
  {
   "fg": "color.text.primary",
   "bg": "color.surface",
   "min": 4.5,
   "use": "Body text on cards and fields"
  },
  {
   "fg": "color.text.primary",
   "bg": "color.canvas",
   "min": 4.5,
   "use": "Body text on the screen background"
  },
  {
   "fg": "color.text.secondary",
   "bg": "color.surface",
   "min": 4.5,
   "use": "Supporting text on cards"
  },
  {
   "fg": "color.text.secondary",
   "bg": "color.canvas",
   "min": 4.5,
   "use": "Supporting text on the background"
  },
  {
   "fg": "color.text.link",
   "bg": "color.surface",
   "min": 4.5,
   "use": "Text link on cards"
  },
  {
   "fg": "color.on.primary",
   "bg": "color.primary",
   "min": 4.5,
   "use": "Primary button label"
  },
  {
   "fg": "color.on.primary",
   "bg": "color.primary.hover",
   "min": 4.5,
   "use": "Primary button label on hover"
  },
  {
   "fg": "color.on.primary",
   "bg": "color.primary.pressed",
   "min": 4.5,
   "use": "Primary button label when pressed"
  },
  {
   "fg": "color.on.primary",
   "bg": "color.accent",
   "min": 4.5,
   "use": "Header title on the gradient end"
  },
  {
   "fg": "color.primary",
   "bg": "color.surface",
   "min": 4.5,
   "use": "Secondary button label on cards"
  },
  {
   "fg": "color.primary",
   "bg": "color.surface.selected",
   "min": 4.5,
   "use": "Selected navigation label"
  },
  {
   "fg": "color.info",
   "bg": "color.info.bg",
   "min": 4.5,
   "use": "Information banner and Submitted or Routed chip"
  },
  {
   "fg": "color.success",
   "bg": "color.success.bg",
   "min": 4.5,
   "use": "Resolved chip and success banner"
  },
  {
   "fg": "color.warning",
   "bg": "color.warning.bg",
   "min": 4.5,
   "use": "In Progress chip, warning banner and SLA warning"
  },
  {
   "fg": "color.danger",
   "bg": "color.danger.bg",
   "min": 4.5,
   "use": "Error banner"
  },
  {
   "fg": "color.danger",
   "bg": "color.surface",
   "min": 4.5,
   "use": "Field error text under an input"
  },
  {
   "fg": "color.danger",
   "bg": "color.canvas",
   "min": 4.5,
   "use": "Error text on the background"
  },
  {
   "fg": "color.text.primary",
   "bg": "color.surface.selected",
   "min": 4.5,
   "use": "Text on a selected row"
  },
  {
   "fg": "color.border.control",
   "bg": "color.surface",
   "min": 3.0,
   "use": "Input and button boundary on cards"
  },
  {
   "fg": "color.border.control",
   "bg": "color.canvas",
   "min": 3.0,
   "use": "Input and button boundary on the background"
  },
  {
   "fg": "color.focus",
   "bg": "color.surface",
   "min": 3.0,
   "use": "Focus ring on cards"
  },
  {
   "fg": "color.focus",
   "bg": "color.canvas",
   "min": 3.0,
   "use": "Focus ring on the background"
  },
  {
   "fg": "color.success",
   "bg": "color.surface",
   "min": 3.0,
   "use": "Success icon on cards (non-text)"
  },
  {
   "fg": "color.warning",
   "bg": "color.surface",
   "min": 3.0,
   "use": "Warning icon on cards (non-text)"
  },
  {
   "fg": "color.info",
   "bg": "color.surface",
   "min": 3.0,
   "use": "Information icon on cards (non-text)"
  }
 ],
 "typography": {
  "font.family": "Roboto, Arial, sans-serif",
  "scale": {
   "display": "28/36",
   "heading": "22/30",
   "subheading": "18/26",
   "body": "16/24",
   "label": "14/20",
   "caption": "12/18"
  },
  "weight": {
   "heading": 600,
   "button": 600,
   "body": 400
  }
 },
 "spacing": {
  "space.1": 4,
  "space.2": 8,
  "space.3": 12,
  "space.4": 16,
  "space.5": 24,
  "space.6": 32,
  "space.7": 48
 },
 "radius": {
  "radius.input": 8,
  "radius.card": 16,
  "radius.pill": 999
 },
 "elevation": {
  "elevation.0": {
   "light": "none",
   "dark": "none"
  },
  "elevation.1": {
   "light": "0 2px 8px rgba(23,43,77,0.10)",
   "dark": "0 2px 8px rgba(0,0,0,0.40)"
  },
  "elevation.2": {
   "light": "0 8px 24px rgba(23,43,77,0.20)",
   "dark": "0 8px 24px rgba(0,0,0,0.55)"
  }
 },
 "breakpoints": {
  "bp.xs": 360,
  "bp.sm": 600,
  "bp.md": 1024,
  "layout.form.max": 640,
  "layout.staff.max": 1200
 },
 "page_padding": {
  "bp.xs": 16,
  "bp.sm": 24,
  "bp.md": 32
 },
 "icons": {
  "set": "Material Symbols Outlined",
  "size": 24,
  "stroke": "2 px weight 400",
  "target": 44,
  "map": {
   "status.submitted": "schedule",
   "status.routed": "arrow_forward",
   "status.in_progress": "build",
   "status.resolved": "check_circle",
   "message.error": "error",
   "message.warning": "warning",
   "message.info": "info",
   "message.success": "check_circle",
   "action.back": "arrow_back",
   "action.close": "close",
   "action.retry": "refresh",
   "action.location": "my_location",
   "action.photo": "add_a_photo",
   "action.video": "videocam",
   "action.remove": "cancel",
   "map.pin": "location_on",
   "alert.push": "notifications",
   "access.denied": "lock",
   "case.person": "person_search",
   "case.pet": "pets",
   "case.asset": "inventory_2"
  }
 },
 "buttons": {
  "sizes": {
   "lg": {
    "height": 56,
    "padding": 24
   },
   "md": {
    "height": 48,
    "padding": 16
   },
   "sm": {
    "height": 44,
    "padding": 12
   }
  },
  "variants": {
   "primary": {
    "fill": "color.primary",
    "text": "color.on.primary",
    "border": "color.primary",
    "hover": "color.primary.hover",
    "pressed": "color.primary.pressed"
   },
   "secondary": {
    "fill": "color.surface",
    "text": "color.primary",
    "border": "color.border.control",
    "hover": "color.surface.selected",
    "pressed": "color.surface.selected"
   },
   "text": {
    "fill": "none",
    "text": "color.text.link",
    "border": "none",
    "hover": "color.surface.selected",
    "pressed": "color.surface.selected"
   },
   "destructive": {
    "fill": "color.surface",
    "text": "color.danger",
    "border": "color.danger",
    "hover": "color.danger.bg",
    "pressed": "color.danger.bg"
   }
  },
  "states": [
   "default",
   "hover",
   "focus",
   "pressed",
   "disabled",
   "loading"
  ]
 },
 "form": {
  "input.height": 48,
  "input.border": "1 px color.border.control",
  "input.border.error": "2 px color.danger",
  "label": "above, 14/20",
  "hint.error": "below, 14/20, with an icon",
  "required.marker": "star after the label plus the word required for screen readers",
  "counter": "n / max, right aligned under the field"
 },
 "status": {
  "Submitted": {
   "bg": "color.info.bg",
   "fg": "color.info",
   "icon": "status.submitted",
   "vi": "Đã gửi"
  },
  "Routed": {
   "bg": "color.info.bg",
   "fg": "color.info",
   "icon": "status.routed",
   "vi": "Đã chuyển"
  },
  "In Progress": {
   "bg": "color.warning.bg",
   "fg": "color.warning",
   "icon": "status.in_progress",
   "vi": "Đang xử lý"
  },
  "Resolved": {
   "bg": "color.success.bg",
   "fg": "color.success",
   "icon": "status.resolved",
   "vi": "Đã giải quyết"
  }
 },
 "formats": {
  "date": "dd/mm/yyyy",
  "time": "hh:mm",
  "datetime": "dd/mm/yyyy hh:mm",
  "currency": "120.000 ₫",
  "score": "0.00 to 1.00, two decimals",
  "duration": "3.0 h",
  "alert_id": "A-0000",
  "case_id": "M-000",
  "coordinates": "21.0136, 105.8014"
 }
}
```

## 1. Language and tone

- Interface language for Release 1 is Vietnamese. English sheets are review translations and are not a promised product localisation. Both language sheets use the same component IDs and state order.
- Address the user as: "bạn" in Vietnamese, "you" in English; no formal titles on any screen, including staff screens.
- Button labels are verbs that say what happens: "Send report", "Declare missing", "Update status", "Show audit trail", not "OK" or "Submit".
- Messages are short and name the object: "Report sent", not "Success".

## 2. Formats

| Item | Format | Example |
|---|---|---|
| Date | dd/mm/yyyy | 16/10/2026 |
| Time | 24-hour, hh:mm | 09:00 |
| Date and time together | date, then time | 16/10/2026 09:40 |
| Currency | The module shows no money amounts. If one is ever needed: thousands separated by a dot, then ₫ | 120.000 ₫ |
| Phone | Display with the national prefix and spaces | 0912 345 678 |
| Names | Family name first, then given name (Vietnamese order) | Nguyễn Văn An |
| Alert ID | `A-` and four digits | A-1002 |
| Case ID (missing person / pet / asset) | `M-` and three digits | M-101 |
| Coordinates | latitude, longitude, four decimals (A-17) | 21.0136, 105.8014 |
| Confidence score | two decimals, 0.00 to 1.00 | 0.85 |
| Duration (SLA) | hours with one decimal | 3.0 h |
| Status | exactly one of Submitted, Routed, In Progress, Resolved; "Handed to Police" is shown as In Progress until decided. Vietnamese labels: Đã gửi, Đã chuyển, Đang xử lý, Đã giải quyết | Routed |

These two patterns are fixed for all screens, test data and examples (A-18).

## 3. Components (use these names in every Screen Spec)

| Component | When to use | Notes | Tokens |
|---|---|---|---|
| Header | Top of every screen: title and back arrow | One per screen; the back arrow returns to the screen the user came from | gradient `color.primary` to `color.accent`, title `color.on.primary` (display style), icon `action.back` |
| Primary button | The one main action of a screen | One per screen | variant primary, size lg or md |
| Secondary button | Alternative actions | Outlined; never next to a second primary button | variant secondary |
| Text input | One-line free text or an ID | Label above, error below, a star marks required fields | fill `color.surface`, border `color.border.control`, text `color.text.primary`, `radius.input` |
| Text area | Descriptions | As a text input, several lines, with a counter | as text input, hint `color.text.secondary` |
| Segmented selector | Choose exactly one of two to four short options | "Person / Pet / Asset" | border `color.border.control`, selected fill `color.surface.selected` with text `color.primary` |
| Photo picker | Add photos or videos | Shows thumbnails with a remove action | dashed `color.border.control`, icons `action.photo`, `action.video`, `action.remove` |
| Map | Show or set a location | Draggable pin when it is an input; read only otherwise; has a text readout of the coordinates | icon `map.pin`, chip `color.surface` with `color.text.primary` |
| List item | One record in a list | Two lines: ID and short text, then date, time or status; whole row is the 44 px target | `color.surface`, divider `color.border.subtle`, text `color.text.primary` and `color.text.secondary` |
| Status chip | Show a status | Text plus an icon, never colour alone | section 0.9, `radius.pill` |
| Status steps | Show where a report is in its life | Four steps; the current step is marked with an icon and text | chip tokens of section 0.9 |
| Banner | Non-blocking information or an error inside a screen | Sits where the content would be | `color.info`, `color.warning`, `color.danger` or `color.success` on its `.bg` token, icon `message.*` |
| Modal | Confirm or cancel a single action | Never for navigation; examples: "Discard report?", "Confirm status change" | `color.surface`, `radius.card`, `elevation.2` |
| Toast | Short confirmation after success | Disappears by itself after 4 s | `color.surface`, `elevation.2` |
| Skeleton | Loading state of a list or a detail screen | Grey bars in the shape of the content; no full-screen spinner; buttons that do not depend on the data stay usable | `color.border.subtle` bars |
| Spinner button | Loading state after the user taps the primary button | Spinner and a verb in progress, disabled, form fields locked | variant primary, state loading |
| Retry action | Inside an error banner when the request can be repeated | Text button "Retry" at the right end of the banner | variant text, icon `action.retry` |
| Blocked message | Access denied or "not available" in place of the whole content | Icon `access.denied` plus one sentence from section 4, and a way back | `color.text.primary` on `color.surface` |

## 4. Messages

| Situation | Pattern | Example |
|---|---|---|
| Validation error | what is wrong + how to fix | "Describe what happened so the right agency can act." under the description field |
| System error | what happened + what the user can do now | "Could not send. Your report is kept on this screen. Try again." |
| Access denied | what is not allowed, no detail about why | "You are not allowed to change this case." |
| Not available | one message for "does not exist" and "not yours" | "This report is not available." |
| Empty state | why it is empty + the next action | "You have not sent any reports yet." with the button "Report an incident" |
| Duplicate | what exists + its ID | "A similar report already exists: A-1001." |
| Success | what was done | "Report sent. Alert ID A-1002. Status: Submitted." |

## 5. Accessibility minimums

- Body text contrast at least 4.5:1 (WCAG 2.2, 1.4.3), non-text 3:1 (1.4.11); computed in section 0.2.
- Information is never carried by colour alone (1.4.1): statuses, SLA breach labels and errors use text and an icon.
- Tap targets at least 44 × 44 CSS px. Every screen spec uses this value.
- Smallest supported width is 360 px. Breakpoints are in section 0.5.
- Every component has an accessible name; a map has a text readout of its coordinates; focus order follows the component number.

## 6. State mockups

- Every screen has one state sheet, `screens/img/ENG/<Screen ID>-en.png` (English) and `screens/img/VIE/<Screen ID>-vi.png` (Vietnamese), and one annotated image with numbered components.
- Frames follow the states of the screen spec: Default, Empty, Loading, Error and Success first, then the other states (system error, duplicate, modal, access denied). A state marked Not applicable keeps its frame with the reason.
- The images are raster files. They were not regenerated in this revision. Where an image differs from its spec (component numbers, texts or hex values), the spec wins and the difference is listed in the spec's section 9 and in [revision-log](../project/revision-log.md).
- Sample data uses the formats of section 2; routing and resolution SLA targets are 2 h and 24 h (D-18); station names are examples from the versioned directory (D-13).
- Visual style: blue gradient header with a topic icon, large screen title, white rounded card, pill chips for statuses, navy pill buttons (outline for secondary), grey skeleton bars while loading, dashed tiles for photos, a map block with a location chip.
- A primary button whose validation rule is not met is drawn disabled in the Default state.
