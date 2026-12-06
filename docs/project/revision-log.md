# Revision log — design documents after the lecturer's review

Revision of 28/11/2026. This log records the measured state before the revision (baseline), every change, the checks that were run, and what could not be done. Numbers come from scripts run on the files, not from the old `verify_design_docs.py`, whose counts were hard-coded.

## 0. Baseline before the revision

Measured on the submitted zip `DBIZ2-GroupG-iHanoiAlertModule-main.zip` (extracted, untouched).

| Measure | Baseline |
|---|---|
| Files | 127 (74 Markdown, 52 PNG, 1 Python script) |
| Mermaid blocks | 71 in 43 files; 58 rendered, 13 failed (all 13 in SD-UC files: a `;` inside message text) |
| Relative links | 363, 0 broken |
| Sequence branches (`else` and `opt` arms in the 17 SD files) | 47 |
| Decision nodes in the original AD diagrams | 21 in total; AD-UC-04, AD-UC-09 and AD-UC-10 had none |
| AD §8 "Submission decision flow" | 17 of 17 generated from one template (`success`, `alternative`, `failure` with the same text) |
| Undecided-gap markers in Markdown (the verifier lists the patterns) | 133 occurrences (24 in the screen specs) |
| Inline assumed tags without an ID | 4 |
| Screen specs stating a 24×24 px tap target while ui-conventions requires 44×44 | 13 of 13 |
| Screen-spec §10 component rows that are the same boilerplate sentence | 84 of 85 |
| SYS table (architecture §1) | 17 rows; no rationale, no measurable target, no traceability matrix |
| SD participants that are not architecture components | 17 of 17 files (aliases such as "Routing Engine", "Match Service") |
| Project brief CVCA | AFTER diagram only, no BEFORE diagram |
| `ui-conventions.md` | One light palette, no dark theme, no machine-readable block, no breakpoints table, no icon set |
| `verify_design_docs.py` | Hard-coded counts; checks existence, headings and 5 colour pairs |
| Actor codes | CVCA codes used everywhere in the repo; ACT-G1 appears only in notes describing the old drawing |

(An earlier count of 129 files included two folder entries of the archive.)

## 1. After the revision

Measured on this working copy (Mermaid 11.16.0 through `mmdc`, Python 3.13). `python3 verify_design_docs.py` reproduces every row marked "verifier".

| Measure | Baseline | After |
|---|---|---|
| Files | 127 (74 Markdown, 52 PNG, 1 Python) | 131 (77 Markdown, 52 PNG, 1 Python); new: `system-logic.md`, `assumptions.md`, `uc-change-proposals.md` |
| Mermaid blocks (verifier) | 71 in 43 files; 58 rendered, 13 failed | 54 in 43 files; 54 rendered, 0 failed (one diagram per AD and SD, plus CVCA, architecture, state and screen-transition diagrams) |
| Relative links and anchors (verifier) | 363, 0 broken | 815, 0 broken |
| Decision nodes in the AD diagrams | 21 | 71 |
| Guards over 17 use cases (verifier) | not counted | 28 main, 32 alternative, 68 exception; every use case has at least one alternative and one exception |
| SD and AD guard sets (verifier) | not compared | equal for all 17 use cases and equal to the path table of each AD |
| SD branch arms (`else`, `opt`, `break`, `loop`) | 47 | 98 |
| AD §8 "Submission decision flow" | 17 of 17 from one template | removed; the AD diagram is the flow |
| Undecided-gap markers (verifier) | 133 | 0 |
| Inline assumed tags without an ID | 4 | 0; 23 assumptions A-01 to A-23, each with a reason and the files that use it (verifier) |
| Screen specs with a 24×24 tap target | 13 of 13 | 0 (44×44) |
| Boilerplate component rows in the specs | 84 of 85 | 0; every component has data source, validation, states, interaction, tokens |
| SYS table | no rationale, target or matrix | 17 SYS with rationale, measurable target or assumption, linked SR, FR and UC; matrix SR→SYS→FR→UC→SD/AD→Screen; every SR covered by a SYS and every SYS by a UC (verifier) |
| SD participants that are not components | 17 of 17 files | 0 of 78 participants (verifier) |
| Project brief CVCA | AFTER only | BEFORE and AFTER, identical to `cvca.md` (verifier); 8 stakeholders, flows F01 to F17 with direction, information and money drawn differently, 0.9 routing note |
| `ui-conventions.md` | light palette only | token sheet, light and dark, 25 contrast pairs computed in both themes (50 checks, verifier), typography, spacing, radius, elevation, breakpoints, icons, buttons, forms, formats, machine-readable JSON block |
| `verify_design_docs.py` | hard-coded counts, 5 colour pairs | no hard-coded counts; 15 check groups: structure, links, ID chain, guards, CVCA, contrast, screens, navigation, counts, participants, headings, markers, IDs, actors, Mermaid render |
| Actor codes | CVCA codes everywhere, ACT-G1 only in notes | same; the verifier fails when ACT-G1 is used as a live ID. The clash of the old drawing (G1 for HPC, G2 for LGSP) exists only in the missing `.drawio`, so no live file contradicted the workbook and none was changed |

The verifier was tested with nine deliberate faults on a scratch copy (changed guard in the AD, changed guard in the SD, a UC removed from a SYS, a low-contrast token, an unknown token in a spec, an undecided marker, a broken link, an undefined assumption, a missing target screen). Each fault was reported.

## 2. What changed

| Step | Change | Main files |
|---|---|---|
| 1 CVCA | Before and after diagrams in the brief and in `cvca.md`; zones, 8 stakeholders, flows F01 to F17 with direction; money flows dashed red with the word MONEY, information flows solid blue | `docs/project/project-brief.md`, `docs/context/cvca.md` |
| 2 Requirements | SR table with rationale; SYS table with rationale, target and SR link; traceability matrix and reverse coverage; components CMP-01 to CMP-11; actor table | `docs/architecture/architecture.md` |
| 3 Flows | Every UC has main, alternative and exception paths with a guard and a boundary value; AD and SD generated from one model; cross-UC rules (status lifecycle, timeouts, retries, escalation, empty geofence, duplicates, ownership) | `docs/activity/AD-UC-*.md`, `docs/use-case/SD-UC-*.md`, `docs/architecture/system-logic.md` |
| 4 Sequences | One SD per UC; mapping table SD, UC, FR, SYS, AD, screen, W4; the aggregate sequence is labelled legacy | `docs/use-case/use-case-diagram.md`, `legacy-orchestration-SQ-01-19.md` |
| 5 UI | Token sheet; 13 specs rebuilt with numbered component tables, screen states, exception flows, accessibility notes and an image check | `docs/external-design/ui-conventions.md`, `screens/screen-spec-*.md` |
| 6 Cascade | README, W0, W1, W2, W4, W5 (the seven workbook questions turned into a decision register: D-xx or A-20 to A-22), brief, baseline, screen list, transition diagram (one missing edge S-F01-02 to S-F01-01 added), usage flow, activity index; verifier rewritten | `README.md`, `docs/function-list/*`, `docs/external-design/*`, `verify_design_docs.py` |
| 7 AI readability | One actor register; same H2 sequence in all AD, SD and specs (verifier); `ai-log.md` entries 10 to 16 | `docs/project/ai-log.md` |

No use case, function, screen or existing ID was added, removed or renamed, so the counts of W0, W1, W2 and W4 do not change (17 UC, 19 L2, 31 L3, 13 screens; W4 totals 137.4, 196.8 and 237.4 person-hours; the verifier checks the counts quoted in prose). Worst cases that the flows exposed are carried as flags or queue items, and the gaps are proposals in `uc-change-proposals.md`.

Additions that go beyond the old text, all inside existing screens and decisions: `CaseKindBadge` in S-F01-02 (D-24), `OverdueBadge` and `ReassignButton` in S-F02-01 (D-30, D-03), a queue order rule (A-19), an empty-list answer for the partner API (A-23), and the status selector of S-F01-06 reads "Resolved" or "Handed to Police" with the handoff recorded as an event (D-05).

## 3. Token changes against the old mockups

| Old token | New token | Old value | New value (light) | Reason |
|---|---|---|---|---|
| `color.brand.700` | `color.primary` | #123A68 | #123A68 | renamed only |
| `color.brand.500` | `color.accent` | #1769AA | #1769AA | renamed only |
| `color.brand.100` | `color.info.bg` and `color.surface.selected` | #E8F3FB | #E8F3FB | split by role |
| `color.border` | `color.border.subtle` (decorative) and `color.border.control` (fields, buttons) | #B9C7D5 | #B9C7D5 and #6B7D93 | the old outline is 1.72:1 on white, below 3:1 (A-16) |
| `color.error` | `color.danger` | #B42318 | #B42318 | renamed only |
| `color.text.secondary` | same | #526477 | #475A6E | design choice, the old value already passed (5.72:1 on the canvas); can be reverted |
| `color.warning` | same | #8A5700 | #7A4B00 | design choice, the old value already passed (5.49:1 on its chip); can be reverted |
| (new) `color.info` | | – | #0B4F8A | info text colour; dark theme added for every role |

The raster mockups still draw the old outline, warning and secondary-text values; the token sheet is the source of truth.

## 4. Annotated images

All 26 annotated images (13 ENG, 13 VIE) were regenerated on 28/11/2026 from the plain mockups: every drawn component carries the number of its row in the spec table. The VIE images before the change used other numbers (for example S-F04-01 numbered the info icon 4 and left Refresh unnumbered; S-F01-06 used 4, 5 and 6 for the modal; S-F01-01 put 8 on the error banner). Stale texts in the frames were replaced (numbered gaps of the old draft, the "assumed" tags, the receipt sentence of S-F03-02, the confirmation sentence of S-F01-01).

Components that the mockup frames do not show (C-04 of S-F01-01, C-07 of S-F01-02, C-03 and C-04 of S-F02-01, C-08 of S-F02-02) are marked as follows: C-04 of S-F01-01 by marker 4 on the tile row it replaces; the other four as numbered samples in a strip under the frames, drawn from the token values. These samples are illustrations, not part of the original mockup. C-12 and C-13 of S-F01-01 are numbered on the Success and Duplicate frames. The confirm modal of S-F01-06 is not numbered.

## 5. Not decided here (human layer)

- HD-01 to HD-07 in `uc-change-proposals.md`: adding, removing or merging use cases changes scope and cost, so the team and the lecturer decide. None is applied.
- A-01 to A-23 are labelled assumptions with a reason. A real value (a threshold, a role list, a price) replaces an assumption without changing any structure.

## 6. Limits of this revision

- The review that gives the score below was done by the same author as the edits, with the verifier and with the rubric. It is a self-check, not an independent review.
- The task prompt ends in the middle of step 7 ("ai-log.md updated with what AI"). It was read as: log what the AI suggested wrongly in this revision (ai-log entries 10 to 16).
- The `.drawio` sources named in the old README are not in the repository, so the drawings could not be compared with the text.
- Plain mockups are not redrawn; annotated images are regenerated (section 4).

## 7. Scoring

An independent reviewer scored the previous revision at 79/100. The earlier self-checks (89.5, then 91.5) were too high and are withdrawn. The reviewer's AI-layer defects have since been fixed:

- Sequence diagrams: the steps after an alt now sit only inside the branches that continue, at any nesting depth. An exception that ends the flow no longer falls through to the next step (for example, "Cannot verify" in SD-UC-08 no longer sends the report to Hanoi Portal).
- Wrong section reference in `ui-conventions.md` (0.13 changed to 0.12) and the contrast-pair count (25 pairs, 50 checks).
- Screen-spec section 10 no longer says the images were not regenerated.

Further AI-layer fixes after that: S-F01-01 now lists the Success and Duplicate buttons (C-12, C-13) and C-08 uses info tokens and says no new report was created; the tab-order statement follows the visual order; AD-UC-08 node trace has no repeated or generic references; D-31 is reconciled with SYS-09; the W2 threshold row says which value is used; SR-10 states that FR-05-03 has no use case. The verifier checks that no step follows an Outcome note in a sequence diagram.

Verifier after these fixes: 54 of 54 Mermaid blocks render, 0 problems. This is a script result, not a new independent score. No new independent review has been done, so no score above 79 is claimed.

Blockers that keep the revision below 9.0:

1. HD-01 to HD-07 (add, remove or merge use cases) are not applied. They belong to the team and lecturer.
2. Five components are not in the original mockup frames. They are shown as markers or drawn samples (section 4); the team's designer should replace the samples with real frames.
3. The plain mockups still carry the old colour values.
4. The `.drawio` source of the CVCA diagram is absent.

## 8. Follow-up review (04/12/2026)

The submission keeps the source 17 UC, 19 L2 functions, 31 L3 work items and 13 module screens. It adds [OC-01 to OC-05](../architecture/operational-closures.md) for approval, operator-queue closure, core-platform role and preference inputs, and versioned configuration. HD-01 to HD-05 in the proposal register are now **specified** design contracts, while external client availability and adapter estimates remain unverified. No historical workbook total was silently changed; baseline §E marks the 206.8-hour subtotal as excluding those adapters.

The public-alert and operator-queue contracts were linked from architecture, system logic, W0, screen list, UC-04/17 sequences and activities, and relevant screen specs. D-31 now distinguishes auto-route agency acknowledgement from manual-path Portal queue acknowledgement. The contradictory S-F01-01 statement that C-12/C-13 were both marked and not drawn was removed. The screen images remain historical mockups plus annotations; OC-01/02 external HPC clients have no module mockup in this set.

This follow-up is a documentation repair, not a new independent 9/10 grade. The missing `.drawio`/workbook/report source files and the external client/effort confirmations remain submission risks.

## 9. Editable drawings and workbook reconciliation (04/12/2026)

The user supplied `FL-Cost Workshop Group G.xlsx` and specified that the current Markdown design is authoritative. The workbook now contains `Submission_Alignment`, `Design_Decisions` (D-01…D-32) and `Assumptions_Current` (A-01…A-23). The alignment tab links its historical 19 L2/31 L3 W0–W5 model to the 10-hour five-screen addition and explicitly leaves OC-01/02 adapters unestimated. W5 rows 151–157 now contain the seven resolved design/scenario decisions. The original cost formulas and historical NPV scenario remain intact; Excel recalculates them on open. This update flows from the Markdown to the workbook, not the reverse.

`generate_drawio.py` produced 21 editable diagrams.net files from the current Mermaid: two-page CVCA, Context, Use Case, two-page legacy sequence and 17 current SD-UC files. These are **reconstructions**, not the unavailable original drawings. XML parsing passed for every file. [External evidence](external-evidence.md) separates verified public iHanoi context from proposed module behaviour.

## 10. Improvements after the grading review (06/12/2026)

Five changes, made after a review against two criteria: design documents readable by AI, and a correct path from requirement to document. No UC, FR, L3 row, W2 hour or W4 priority was changed.

| # | Change | Files |
|---|---|---|
| 1 | FR-02-03 EARS criterion rewritten to match the submitted flow (agency match, LGSP cross-check, human verification, Hanoi Portal acknowledgement). The old text is kept in a note | W1 markdown, workbook `W1_FunctionList` rows for FR-02-03 |
| 2 | Traceability matrix FR to UC to SD to AD to screen to test, generated; it lists the gaps it finds | `architecture/traceability-matrix.md`, `tools/build_traceability.py` |
| 3 | `__pycache__` deleted; the three scripts moved to `tools/` and their root paths fixed; text descriptions of the 21 `.drawio` files and of the 52 PNG mockups | `tools/`, `diagram-text/`, `screens/img/image-index.md` |
| 4 | One parameter register: 40 curated values plus D-01 to D-32 and A-01 to A-23 copied verbatim | `architecture/parameter-register.md`, `tools/build_parameter_register.py` |
| 5 | FR-03-03 and FR-04-01 documented as deliberate deferrals with the conditions to enable them; OC-01/02 adapters estimated with the W2 method (42.8 person-hours) and the capacity and NPV effect shown | `function-list/w7-deferred-scope-and-adapter-estimate.md`, workbook sheet `W2_Addendum_OC`, baseline section E, screen list, brief, W0, W2 |
| 6 | `link-design.md` rewritten: columns Frames / States / Variant frames (the old "States" column was the frame count, which differs from section 4 of the specs); links to the image index and the matrix; lists the screens deliberately absent from Figma. `image-index.md` corrected to use the frame counts instead of "one frame per state" | `external-design/link-design.md`, `screens/img/image-index.md`, `tools/build_image_index.py` |

Findings that need a team decision (not applied): with the HPC clients built by the team, Release 1 is 249.6 hours against a 240-hour capacity. FR-02-02 (UC-07) and UC-12 have no AT acceptance row; their AD path tables are the test basis for now.

Checks run after the changes: `tools/verify_design_docs.py` passes every group except the Mermaid render, which needs `mmdc` with a Chrome install and was not available in the environment used for this revision (0 of 54 blocks rendered there, as before the changes).

