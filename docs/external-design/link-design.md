# Link design

> DBIZ2 Lesson 8 · External design of the iHanoi Alert Module. This file holds the link to the Figma design and the frame count of every screen. Updated 06/12/2026.

**Figma file:** https://www.figma.com/design/Yh3dhQ5kjRlwqQg8RYdZMm/iHanoi-Alert-Module---Screen-states--L8--EN---VI?node-id=5-65170

The Figma file holds the frames of the 13 screens in English and Vietnamese: **78 frames per language**, 66 of them the states of section 4 of the Screen Specs and 12 variant frames. Each screen is one image per language and the image header shows its frame count ("Mobile UI · N frames").

| Screen ID | Screen name | Frames in Figma and PNG | States in Screen Spec section 4 | Variant frames |
|---|---|---|---|---|
| S-F00-01 | Alert home | 5 | 5 | 0 |
| S-F01-01 | Submit incident report | 7 | 6 | 1 |
| S-F01-02 | My reports | 5 | 5 | 0 |
| S-F01-03 | Report status detail | 5 | 5 | 0 |
| S-F01-04 | Report missing person / pet / asset | 6 | 5 | 1 |
| S-F01-05 | Submit sighting | 6 | 5 | 1 |
| S-F01-06 | Update case status | 7 | 5 | 2 |
| S-F02-01 | Verification queue | 6 | 5 | 1 |
| S-F02-02 | Verify report category | 6 | 5 | 1 |
| S-F03-01 | Geofenced alert detail | 6 | 5 | 1 |
| S-F03-02 | Police case notification | 6 | 5 | 1 |
| S-F04-01 | SLA dashboard | 6 | 5 | 1 |
| S-F04-02 | Audit trail | 7 | 5 | 2 |

How to read the three numbers: *Frames* is what a reviewer sees in Figma and in `screens/img/`. *States* is the number of rows of the table "Screen states" in the spec (Default, Empty, Loading, Error, Success, and where used Duplicate found). *Variant frames* are the extra frames of the same image that show a variant that the spec describes inside one of its section 4 rows. I checked S-F04-02 by eye: it has the five base frames plus "Default: entries shown" and "Error: access denied". For the other screens the counts come from the image headers (read by OCR) and from the spec tables; the content of their variant frames was not opened one by one.

## Where each kind of file is

| What | Where |
|---|---|
| The same screens as images | `screens/img/ENG/` (English) and `screens/img/VIE/` (Vietnamese) |
| Text version of every image: frames, states, numbered components | [`screens/img/image-index.md`](screens/img/image-index.md) |
| Element tables, states, interactions per screen | `screens/screen-spec-<Screen ID>.md` |
| Which FR, UC and test each screen serves | [Traceability matrix](../architecture/traceability-matrix.md), section 3 |

## Not in Figma on purpose

No screen was added, removed or changed in the 06/12/2026 revision, so the Figma file needs no update for it. Two functions have no frame because they are deferred (Won't in W4):

| Function | Screen | Note |
|---|---|---|
| FR-03-03 Guidance and service-update notifications | none | No use case yet. See [W7 section 1](../function-list/w7-deferred-scope-and-adapter-estimate.md#1-deferred-functions) |
| FR-04-01 Reports and analytics (UC-12) | **S-F04-03 reserved**, not designed | Design it only when UC-12 is enabled; rules are in D-28 |

The HPC approval and operator-queue adapters (OC-01, OC-02) are API integrations used from HPC clients, not screens of this module, so they have no frame either.
