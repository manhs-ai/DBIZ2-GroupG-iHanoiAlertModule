# W7: deferred functions and the estimate for the OC-01/OC-02 adapters

> 06/12/2026 · Addendum to [W2 cost](w2-cost.md) and [W4 priorities](w4-priorities.md). It does not change a single W2 or W4 figure. It does two things the earlier files left open: it says exactly what "deferred" means for FR-03-03 and FR-04-01, and it estimates the HPC approval and operator-queue adapters that [operational-closures](../architecture/operational-closures.md) added. The same numbers are in the workbook sheet `W2_Addendum_OC`.

## 1. Deferred functions

Both functions are **Won't in W4 (rule R4)**. Their work items stay in W1 and their cost stays in W2, so that nothing is dropped silently ([W0 Table 3](w0-scope.md)). Release 1 does not build them.

| Item | FR-03-03 Guidance and service-update notifications | FR-04-01 Reports and analytics |
|---|---|---|
| Priority | Could → **Won't** | Should → **Won't** |
| Why deferred (W4) | Lowest user impact, only one source (CTX:flow-04), trigger never defined | SLA dashboard (FR-04-02) and audit trail (FR-04-03) already give HPC oversight |
| Use case | none | UC-12 (kept in the use case diagram, marked out of release) |
| Sequence and activity | none | [SD-UC-12](../use-case/SD-UC-12.md), [AD-UC-12](../activity/AD-UC-12.md) exist and are consistent with each other |
| Screen | none | none. **Reserved ID: S-F04-03 "Reports and analytics"**, no spec written |
| Rules already decided | none | [D-28](../architecture/design-baseline.md): default period, counting rules, empty state, Unknown label |
| Cost already in W2 | 4.4 person-hours, 1,320,000 VND (`FR-03-03-BE`) | 14.8 person-hours, 3,840,000 VND (`FR-04-01-FE`, `FR-04-01-BE`) |
| Behaviour in Release 1 | UC-04 sends only approved, redacted public alerts and UC-10 notifies police; no guidance push exists | UC-12 returns "not enabled in this release" ([system-logic section 7](../architecture/system-logic.md)) |
| Open before it can be built | 1. Which events trigger a message. 2. Who receives it (report owner only, or a geofence). 3. Who writes the text. 4. Whether it reuses the approval of [OC-01](../architecture/operational-closures.md). 5. A UC, an AD and an SD (proposal [HD-08](../project/uc-change-proposals.md)) | 1. The S-F04-03 spec and its two mockup sets (ENG, VIE). 2. A feature flag that turns UC-12 on. 3. Capacity: the 14.8 hours must fit section 3 below |
| If it is built later | With a precise EARS criterion the verification factor drops from 0.40 to 0.15 and the row falls from 4.4 to 3.4 person-hours | No re-estimate needed; the FE row (8 base hours) is the screen |
| Where it shows in the matrix | [traceability-matrix](../architecture/traceability-matrix.md) section 1 and 5 | same |

Rule for the reader: **a Won't function has no screen and no test on purpose.** A reviewer should not report FR-03-03 or FR-04-01 as missing from the design; they are recorded as deferred, with the conditions above for enabling them.

## 2. Estimate for the approval and queue adapters (OC-01, OC-02)

Method: the W2 formula `person-hours = base × AI factor + base × verification factor`, cost = person-hours × rate ([W2 section 1](w2-cost.md)). Sizes S/M/L = 4/8/16 base hours. AI factors BE 0.7, INT 1.0. Verification factor 0.15 when the criterion is precise and 0.40 when it is not. Rate: Senior 300,000 VND per hour for BE and INT.

The back-end rows are **precise** because [OC-01 and OC-02](../architecture/operational-closures.md) already fix endpoints, roles, versions, error codes and audit rules. The integration rows are **not precise** because the HPC case-management and operations clients are not verified to exist (the same reason W2 uses 0.40 for every INT row).

| Work item | Layer | What it covers | Size | Base h | AI factor | Verif. factor | Person-h | Cost (VND) |
|---|---|---|---|---|---|---|---|---|
| OC-01-BE | BE | `POST /public-alerts/{caseId}/approval`: approve, revoke, approval record and version, redacted preview, atomic audit, dispatch guard for UC-04 | M | 8 | 0.7 | 0.15 | 6.8 | 2,040,000 |
| OC-01-INT | INT | Authenticated HPC case-management client: token, scope, preview display, error mapping | M | 8 | 1.0 | 0.40 | 11.2 | 3,360,000 |
| OC-02-BE | BE | `GET /operator-queue`, `POST /operator-queue/{itemId}/actions`: item model with 5 reasons, retry, reassign, close with reason, item version and 409, late-acknowledgement rule | L | 16 | 0.7 | 0.15 | 13.6 | 4,080,000 |
| OC-02-INT | INT | Authenticated HPC operations client: list, actions, role and scope checks | M | 8 | 1.0 | 0.40 | 11.2 | 3,360,000 |
| **Module side (BE)** | | OC-01-BE + OC-02-BE | | 24 | | | **20.4** | **6,120,000** |
| **Client side (INT)** | | OC-01-INT + OC-02-INT | | 16 | | | **22.4** | **6,720,000** |
| **Total** | | all four | | 40 | | | **42.8** | **12,840,000** |

Not estimated here, because they belong to core iHanoi or to the HPC data owner and the module only consumes them: OC-03 active-role claim, OC-04 alert preference, OC-05 versioned configuration. They stay open dependencies in [uc-change-proposals](../project/uc-change-proposals.md) (HD-03 to HD-05).

These are team estimates made with the class method; they are not validated by HPC. Like every INT row in W2 they carry the largest uncertainty.

## 3. Effect on Release 1 capacity

Capacity is 240 person-hours (4 builders × 12 weeks × 5 h). The Release 1 plan before the adapters is 206.8 ([design-baseline section E](../architecture/design-baseline.md)).

| Scenario | Who builds the HPC clients | Added hours | Release 1 plan | Headroom against 240 | Verdict |
|---|---|---|---|---|---|
| Before OC-01/02 (historical) | n/a | 0 | 206.8 | 33.2 | not complete: adapters missing |
| **A: module side only** | HPC supplies the two clients | +20.4 | **227.2** | **12.8** | fits, thin buffer |
| **B: module and clients** | the team | +42.8 | **249.6** | **-9.6** | **over capacity** |

Options for scenario B, **proposed and not applied** (the team and the lecturer decide):

1. Agree with HPC that it supplies the clients, which is scenario A. The module then owns the endpoints and the contracts, which is what OC-01/02 already specify.
2. Defer FR-03-01 (public alerts, 18.0 person-hours in W2) together with OC-01 (18.0 here). Release 1 becomes 249.6 − 36.0 = 213.6, headroom 26.4. UC-04 and S-F03-01 would then move out of Release 1; this needs a change request and is **not** done in this submission.
3. Keep scenario B and move work to the Could pool until the plan is at most 240; this needs at least 9.6 hours removed.

Until one option is chosen, the design is reviewable but **Release 1 is not committed**, as design-baseline section E already says.

## 4. Effect on the business case (sensitivity only)

W6 is not recalculated. This table reuses its inputs (discount rate 4.362%, 5 years, running cost 20% of build per year, base benefit 34,420,398 VND per year, Year 0 −61,662,000) and adds the adapter cost to the build. Reproducing the W6 base gives IRR 24.9% and payback 2.7 years, so the method matches.

| Case | Build added (VND) | NPV (VND) | IRR | Simple payback |
|---|---|---|---|---|
| W6 base (Must + Should) | 0 | 39,222,738 | 24.9% | 2.7 years |
| A: module side only | 6,120,000 | about 27,700,000 | about 18.0% | about 3.1 years |
| B: module and clients | 12,840,000 | about 15,100,000 | about 11.3% | about 3.7 years |

The business case stays positive in both cases but loses 29% (A) or 62% (B) of its NPV. This supports option 1 above. The 10% contingency line is left unchanged because it is defined on the Must tier only.
