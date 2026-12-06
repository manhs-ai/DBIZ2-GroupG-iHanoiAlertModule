# W5 — Baseline and handover

> **Submission resolution (28/11/2026):** The question table below records the historical workbook state. The team's final implementation choices are D-01…D-32 in [design-baseline.md](../architecture/design-baseline.md). Its release plan includes the five screen-cost omissions and supersedes the historical “blocking” labels for design purposes. The cash-flow scenario inputs remain labelled assumptions, not verified market facts.

> Lesson 5 · Source: `W5_Handover`, `W2_Rollup`, `Parameters`. Outputs: git tag `fl-v1.0`, the business case (sections 1–2), `tasks.md` seed (section 3, risk-first) and one decision register for the former open points (section 4). The commit message should record that six of seven thresholds pass and the seventh (estimate variance) is REVIEW with the reason given in decision 6 ([w2-cost.md](w2-cost.md) §6).

## 1. Three scenarios

The three MoSCoW tiers **are** the three scenarios; no invented ±20%. The labels describe scope, not financial outcome: adding the Should tier costs 17.4M VND more and adds only the duplicate-avoidance benefit, so NPV falls ([w6-cash-flow.md](w6-cash-flow.md) §9).

| Scenario | Person-hours | Cost (VND) | Role in the sensitivity analysis |
|---|---|---|---|
| Pessimistic — Must only | 137.4 | 40,220,000 | Lowest investment and lowest benefit, yet the **highest NPV (46.7M) and shortest payback (2.1 years)** in [w6-cash-flow.md](w6-cash-flow.md) |
| Base — Must + Should | 196.8 | 57,640,000 | The client figure; base cash flow for NPV (39.2M, payback 2.7 years) |
| Optimistic — full scope | 237.4 | 69,020,000 | If the Could pool is never consumed; lowest NPV (17.8M, payback 3.5 years) |

## 2. Assumptions

| Assumption | Value | Source |
|---|---|---|
| Junior rate | 200,000 | ITviec 2025-26 salary report |
| Senior rate | 300,000 | ITviec 2025-26 salary report |
| Expert rate | 400,000 | ITviec 2025-26 salary report |
| AI leverage — FE / BE / INT | 0.35 / 0.7 / 1 | Class parameter, recalibrated each cohort |
| Verification factor — precise / vague | 0.15 / 0.4 | Class parameter |
| Hours per function point | 3 | Class parameter — used only for the cross-check |
| Team capacity (person-hours) | 240 | 4 people x 12 weeks x 5 h |
| Money contingency on the Must set | 0.1 | Covers estimation error only. Do NOT add 20% on top of the Could pool — same buffer twice. |

Money contingency is 10% on the Must tier only. It covers estimation error; do not add a further 20% on top of the Could pool (same buffer counted twice).

## 3. tasks.md seed: Must items, riskiest first

Risk order 1 = integration (unknowns touched early), 2 = back end, 3 = front end. 15 Must L3 items, 137.4 person-hours. Should and Could items follow in the same order once the Must set is green.

| L3 ID | Layer | Priority | Person-h | Risk order |
|---|---|---|---|---|
| FR-02-02-INT | INT | Must | 22.4 | 1 |
| FR-02-03-INT | INT | Must | 11.2 | 1 |
| FR-05-01-INT | INT | Must | 22.4 | 1 |
| FR-01-01-BE | BE | Must | 6.8 | 2 |
| FR-01-03-BE | BE | Must | 6.8 | 2 |
| FR-02-02-BE | BE | Must | 3.4 | 2 |
| FR-02-03-BE | BE | Must | 13.6 | 2 |
| FR-02-05-BE | BE | Must | 6.8 | 2 |
| FR-03-02-BE | BE | Must | 6.8 | 2 |
| FR-04-03-BE | BE | Must | 6.8 | 2 |
| FR-05-01-BE | BE | Must | 6.8 | 2 |
| FR-05-02-BE | BE | Must | 13.6 | 2 |
| FR-01-01-FE | FE | Must | 4 | 3 |
| FR-01-03-FE | FE | Must | 4 | 3 |
| FR-04-03-FE | FE | Must | 2 | 3 |

Risk order puts integrations first: the unknowns must be touched early, not at the end of DBIZ3.

## 4. Decision register for the former workbook questions

All seven questions of the workbook are closed for this submission. Behavioural decisions are D-xx in the [design baseline](../architecture/design-baseline.md); scenario inputs are labelled assumptions A-xx in [assumptions](../project/assumptions.md).

| # | Former workbook question | Decision | Source | Owning feature |
|---|---|---|---|---|
| 1 | Where does the 0.9 confidence threshold come from? | A team routing-policy parameter, versioned; exactly 0.90 takes the manual branch | D-09 | F-02 |
| 2 | Is LGSP data read as a daily batch or in real time? | Daily versioned snapshot, at most 26 h old, only when the Could scope ships; absent or stale data goes to the reviewer | D-10 | F-02 |
| 3 | Who reviews uncertain reports and is there a reviewer screen? | HPC_REVIEWER, assigned by HPC_OPERATOR; two screens (S-F02-01, S-F02-02) are included and costed in Release 1 | D-01, D-03 | F-02 |
| 4 | Is police notified for every routed report or only for missing cases? | All missing cases; ordinary incidents only when `police_required` is set | D-14 | F-03 |
| 5 | What is the yearly report volume? | 2,000 a year, the business-case scenario (about 1.8% of the iHanoi flow); it drives NPV (CashFlow_NPV!B10) and is not a capacity limit | A-20 | F-01 |
| 6 | Why do bottom-up (268 h) and function-point (443 h) differ by −39.5%? | The bottom-up 268 base hours stay the sizing method (`Parameters` §9); the five screens are added to the release plan and the variance is recorded as an estimate limit | A-21 | all |
| 7 | Is running cost 20% of build a year or the bottom-up 16.8M VND? | 20% of build (11.5M VND) in the base cash flow; the 16.8M VND bottom-up case is the sensitivity and cuts base NPV to about 16.0M VND | A-22 | F-05 |

FR-02-05 (Must) depends on the LGSP result of FR-02-04 (Could). When FR-02-04 is not built or its data is stale, the report goes to the reviewer queue (D-10, UC-17). Decisions 1 to 3 sit in F-02, the AI routing feature (38% of in-scope cost).

## 5. Risks to carry into DBIZ3

- **Capacity:** the Ceiling (237.4 p-h) leaves 2.6 p-h (1.1%) of the 240 p-h capacity. Any Could item that grows, or any rejected Won't deferral, must be paid for by lowering another priority.
- **Estimate credibility:** the variance check is REVIEW (question #6).
- **Cash-flow inputs:** volume (2,000 reports a year), time saved per report and running cost are unverified; break-even volume is about 1,483 reports a year.
