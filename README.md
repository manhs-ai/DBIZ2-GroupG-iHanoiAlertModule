# iHanoi Alert Module: DBIZ2 project documentation

Project documentation for **Group G**, DBIZ2 Digital Business Project II (VJCBI College, Foreign Trade University). It follows one product, the **iHanoi Alert Module**, from the stakeholder analysis through the cost workbook and the activity diagrams to the screens that DBIZ3 will build.

The Alert Module is one module inside the iHanoi city platform. Citizens report incidents (description, photo/video, GPS) or declare missing persons, pets and assets. The module checks for duplicates, classifies each report with AI and routes it to the responsible agency. Police and city agencies handle the cases, and HPC staff monitor SLA performance and the audit trail.

The core routing rule, used in many files: an AI **confidence score above 0.9** is auto-routed to the specialised agency under HPC. A score of **0.9 or below** uses the LGSP cross-check when available, then human verification if unconfirmed, and is routed through Hanoi Portal after an acknowledged handoff. Exactly 0.9 takes the manual branch. [System logic](docs/architecture/system-logic.md) specifies all fallback outcomes for this submission.
For this submission, the team's complete behavioural choices and acceptance examples are in the [design baseline](docs/architecture/design-baseline.md). It separates original FRs from team-chosen values without leaving implementation branches unspecified.

The [operational contracts](docs/architecture/operational-closures.md) specify the supporting approval, operator-queue, role, preference and configuration actions used by the 17 UC flows. The approval and queue adapters are additional implementation work outside the historical W2 estimate; their external HPC clients are design dependencies, not verified existing services. [External evidence](docs/project/external-evidence.md) distinguishes public facts from team design decisions.

## Scope at a glance

| Item | Count / value |
| :---- | :---- |
| Use cases | 17 (UC-01 to UC-17) |
| Features | 5: F-01 Incident & Case Reporting, F-02 AI Classification & Smart Routing, F-03 Alerts & Notifications, F-04 Oversight & Analytics, F-05 Platform Integration & Access |
| Functions (FR-xx-yy) | 19, split into 31 work items (FE, BE, INT) |
| Actors | Citizens (ACT-E1), HPC & Government Agencies (ACT-G2), LGSP (ACT-O3), Technology Partners (ACT-P1), Police (ACT-P2) |
| Report statuses | Submitted, Routed, In Progress, Resolved |
| Currency | VND. Rates, thresholds and AI factors are the class Parameters of the workbook |

Feature owners (W0 Table 2): F-01 Owner A, F-02 Owner B, F-03 Owner C, F-04 Owner D, F-05 Owner E.

## Where each lesson's work goes

Each lesson writes into its own folder. This is the layout of this submission.

```
README.md
Group G's Contibution Evaluation Form.docx   Team contribution table (administrative, not a design document)

tools/                                  Scripts only, not design documents
  verify_design_docs.py                 Checks IDs, links, guards and counts
  generate_drawio.py (optional), update_workbook.py
  build_traceability.py, build_parameter_register.py,
  build_image_index.py                  (generate the files marked "generated")
  drawio_to_text.py                     (optional; its output diagram-text/ is not part of this submission)

docs/
  project/                              project-brief, assumptions, revision-log, uc-change-proposals, external-evidence
  context/              Lesson 3      cvca.md, context-diagram.md (Mermaid, authoritative)
                                      and the two editable .drawio files
  use-case/             Lesson 4      use-case-diagram.md, SD-UC-01 to SD-UC-17 (Mermaid, one per UC),
                                      legacy-orchestration-SQ-01-19.md, and the editable
                                      Use Case and legacy Sequence .drawio files
  function-list/        Lessons 5-6   FL-Cost Workshop Group G.xlsx
                                      (W0 to W5, Cash flow and NPV, Capital review)
                                      w7-deferred-scope-and-adapter-estimate.md (addendum)
  architecture/         Lesson 7-8    system-logic, design-baseline, operational-closures,
                                      traceability-matrix.md and parameter-register.md (generated)
  activity/             Lesson 7      activity-index.md, AD-<UC-ID>.md
  external-design/      Lesson 8      screen-list.md, screen-transition.md, link-design.md (link to the Figma design)
    screens/                          screen-spec-<Screen ID>.md
      img/                            image-index.md (generated text description of every PNG)
        ENG/                          <Screen ID>-en.png (every state of the screen, English)
        VIE/                          <Screen ID>-vi.png (same states, Vietnamese)
```

## Read it in this order

| Step | Lesson | File | What it shows |
| :---- | :---- | :---- | :---- |
| 1 | L3 | [Project brief](docs/project/project-brief.md), [CVCA](docs/context/cvca.md) | Stakeholders and editable BEFORE/AFTER Mermaid flows; the brief embeds the value chain |
| 2 | L3 | [Context diagram](docs/context/context-diagram.md) and [editable drawing](docs/context/iHanoi_Alert_Context_reconstructed.drawio) | The module as one black box, external entities and Flow-01 to Flow-11 |
| 3 | L4 | [Use case diagram](docs/use-case/use-case-diagram.md) and [editable drawing](docs/use-case/iHanoi_Alert_Use_Case_reconstructed.drawio) | 17 use cases, five actors and the 0.9 routing branch |
| 4 | L4 | [Sequence index](docs/use-case/use-case-diagram.md) | 17 one-to-one UC sequence files; preserved SQ-01…SQ-19 aggregate diagram in the legacy file |
| 5 | L5 | [Workbook](docs/function-list/FL-Cost%20Workshop%20Group%20G.xlsx), W0_Scope and Submission_Alignment | Use case inventory, features, current design reconciliation and estimate boundary |
| 6 | L5 | W1_FunctionList sheet | Every function with its EARS criterion and work items |
| 7 | L5-L6 | W2 to W5, CashFlow_NPV, Capital_Review | Costing, cross-review, priorities, handover, cash flow and NPV |
| 8 | Midterm | [Revision log](docs/project/revision-log.md) | Corrections, current ID mapping and submission limits; no original `.docx` was supplied |
| 9 | L7 | [System logic](docs/architecture/system-logic.md), [activity index](docs/activity/activity-index.md), then AD-UC-01 to AD-UC-17 | Branch contract and one activity diagram per use case |
| 10 | L8 | [UI conventions](docs/external-design/ui-conventions.md), then [screen list](docs/external-design/screen-list.md) | Exact proposed design tokens and the 13 screens, modals, and UCs with no screen |
| 11 | L8 | screen-transition.md | How each actor moves between screens, one diagram per actor |
| 12 | L8 | screens/screen-spec-<Screen ID>.md, img/ENG/ and img/VIE/ | One Screen Spec per screen (13), each with a sheet of every state; in English and Vietnamese |
| 13 | L7-L8 | [Traceability matrix](docs/architecture/traceability-matrix.md) | One lookup from each FR to its UC, SD, AD, screens and tests; gaps listed at the end |
| 14 | L7-L8 | [Parameter register](docs/architecture/parameter-register.md) | Every threshold, limit and timeout in one table, plus all D-xx and A-xx verbatim |
| 15 | L5-L6 | [W7: deferred scope and adapter estimate](docs/function-list/w7-deferred-scope-and-adapter-estimate.md) | What FR-03-03 and FR-04-01 being deferred means, the estimate for OC-01/02 and its effect on capacity and NPV |
| 16 | L8 | [Mockup image index](docs/external-design/screens/img/image-index.md) | Plain-text version of the 52 PNG mockups (frames, states, numbered components) |

## How the files connect

Every file refers to the others by ID and never retells them:

- **UC-xx** use cases (W0 Table 1) are grouped into **F-xx** features (W0 Table 2).
- **FR-xx-yy** functions (W1) carry the EARS criterion. Work items add a suffix: FR-01-01-FE, -BE, -INT.
- **SD-UC-xx** files are 1:1 with UCs and cite their FRs; **SQ-xx** are preserved historical aggregate-message IDs.
- **AD-UC-xx** activity diagrams cite an FR on every system action. A call step to another use case cites the called use case's FR instead of copying its flow.
- **S-Fxx-nn** screens cite their use cases and FRs, and appear in the screen transitions.

### Activity diagrams (Lesson 7)

One `AD-UC-xx.md` per use case, written by the owner of its feature. Each file has the same sections: header table, diagram, main flow, node trace, path table (main, alternative, exception), object states, screens touched, decisions and assumptions, verification log. Every AD has an SD with the same guards.

| Files | Feature | Lanes |
| :---- | :---- | :---- |
| AD-UC-01, 03, 05, 06, 11 | F-01 | Citizens & Community Users, Police or HPC where they act, iHanoi Alert Module |
| AD-UC-02, 07, 08, 09, 13, 17 | F-02 | iHanoi Alert Module, HPC & Government Agencies, LGSP |
| AD-UC-04, 10 | F-03 | iHanoi Alert Module, Citizens or Police |
| AD-UC-12, 14, 15 | F-04 | HPC & Government Agencies, iHanoi Alert Module |
| AD-UC-16 | F-05 | Technology Partners, iHanoi Alert Module |

Lane names come from the Context Diagram. There is one system lane, "iHanoi Alert Module", and no lane for a web app, API or database.

### External design (Lesson 8)

- Screen IDs follow `S-<feature>-<nn>`, for example S-F01-01 Report an Incident.
- There is no sign-in screen: sign-in belongs to the core iHanoi platform, which is outside the module.
- Some use cases deliberately have no screen: UC-16 (API only), the system-only use cases, UC-12 (deferred). UC-04 has an alert-detail screen, S-F03-01. `screen-list.md` gives the reason for each.
- Every screen in the list has a Screen Spec with a numbered component table (data source, validation, states, interaction, design tokens), screen states, the exception flows of its use cases and an annotated-image check (section 10). Tokens, colours and contrast results are in [ui-conventions](docs/external-design/ui-conventions.md).

## Tools (run from the repository root)

| Script | What it does |
| :---- | :---- |
| `python3 tools/verify_design_docs.py` | Checks IDs, links, guards, counts and renders Mermaid when `mmdc` is installed |
| `python3 tools/generate_drawio.py` | Optional. Regenerates the `.drawio` files from the Markdown. This submission ships only 4 of them (CVCA, Context, Use Case, legacy Sequence); the 17 per-UC files it can also write to `docs/use-case/drawio/` are not included |
| `python3 tools/drawio_to_text.py` | Optional. Writes `docs/diagram-text/` from the `.drawio` files. That folder is not included: every diagram already exists as Mermaid text in the Markdown files |
| `python3 tools/build_traceability.py` | Writes `docs/architecture/traceability-matrix.md` |
| `python3 tools/build_parameter_register.py` | Writes `docs/architecture/parameter-register.md` |
| `python3 tools/build_image_index.py` | Writes `docs/external-design/screens/img/image-index.md` |
| `python3 tools/update_workbook.py` | Aligns the workbook with the Markdown (historical; the W7 sheet and the FR-02-03 text were added on 06/12/2026) |

The three `build_*` files are generated: change the source file, then run the script, rather than editing them by hand.

## Notation

- Diagrams are Mermaid code blocks (Mermaid 11 or later). Activity diagrams are `flowchart` with one lane per subgraph. If a diagram does not render in your viewer, paste the block into [mermaid.live](https://mermaid.live). `python3 tools/verify_design_docs.py` renders all of them when `mmdc` is installed.
- The Markdown/Mermaid text is the authoritative version of every diagram. Four editable reconstructed `.drawio` files are included (CVCA before/after, Context, Use Case, legacy Sequence); open them in diagrams.net. The 17 per-UC sequence diagrams exist only as Markdown (`SD-UC-xx.md`). The historical original drawing files were unavailable.
- Final nodes may have several incoming flows. Every other node with two or more incoming flows goes through an explicit merge `{" "}`. Every fork has a matching join.
- Every value that the lecturer's material does not give is a labelled assumption A-xx in [assumptions](docs/project/assumptions.md), with its reason. Every behavioural choice is a D-xx in the [design baseline](docs/architecture/design-baseline.md). Changes that add, remove or merge a use case are only proposed, in [uc-change-proposals](docs/project/uc-change-proposals.md).

## Historical source-diagram gaps and submitted resolution

The bullets below record discrepancies in the uploaded source diagrams. The [design baseline](docs/architecture/design-baseline.md), current UC sequences and activity §8 flows resolve the implementation behaviour for this submission.

These are recorded in the diagrams and in `activity-index.md`, so that nobody has to rediscover them:

- Context Diagram v3 has no entity for the AI Service, the push-notification service or Hanoi Portal, although the sequence diagram uses them. Hanoi Portal is treated as part of HPC & Government Agencies.
- The Use Case Diagram names the actor "Citizens", the Context Diagram "Citizens & Community Users". The lane uses the Context Diagram name.
- The sequence diagram calls the first report status "Received". W1 FR-01-02 says Submitted, and the activity diagrams follow W1.
- Each UC now has its own `SD-UC-xx.md` sequence file. The original aggregate diagram remains in [legacy orchestration](docs/use-case/legacy-orchestration-SQ-01-19.md), with both Mermaid diagrams intact.

## Priorities and money

W1 holds the initial priorities and W4 the effective ones after the cost review. Where they differ, the AD header shows both (for example UC-03: Must in W1, Should in W4). Deferred items are recorded, not dropped: FR-03-03 (guidance and service-update notifications) and FR-04-01 (reports and analytics, UC-12).

The base NPV is 39,222,738 VND (sheet `CashFlow_NPV`, [W6](docs/function-list/w6-cash-flow.md)); the original midterm report was not supplied. It is conditional on the team's coverage assumption of 2,000 reports a year (1.8% of the iHanoi city-wide flow). Capital inputs are sourced in the `Sources` and `Capital_Review` sheets.
