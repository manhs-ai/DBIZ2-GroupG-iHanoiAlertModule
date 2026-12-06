# Use case change proposals (human layer)

This file records gaps found around the set of 17 use cases. The submission keeps the 17 UC and 17 sequences 1:1 and does not silently add FRs or change W2/W4. HD-01 to HD-05 now have explicit supporting contracts in [operational-closures.md](../architecture/operational-closures.md); those contracts are team design decisions, not proof that the external clients already exist. Adding or merging a UC would change the lecturer-facing scope and still requires a separate team/lecturer decision.

Status values: **specified** means the design gap has an owned contract but its integration and cost remain to be confirmed; **proposed** means no change to the UC set has been applied.

## A. Gaps found while writing the exception flows

| ID | Gap | Evidence | Submission resolution | Status / remaining work |
|---|---|---|---|---|
| HD-01 | Nobody sets `public_alert_approved`. UC-04, UC-09 and UC-11 depend on it. | AD-UC-04, AD-UC-09, AD-UC-11 | OC-01 specifies a scoped HPC operator approval API, audit, revocation and publication guard under FR-03-01. | **Specified**; adapter work estimated in [W7](../function-list/w7-deferred-scope-and-adapter-estimate.md) (OC-01-BE 6.8 h, OC-01-INT 11.2 h); confirm the HPC client. |
| HD-02 | The operator queue receives failures and overdue items but no action was specified. | AD-UC-08, AD-UC-09, AD-UC-10, AD-UC-17 | OC-02 specifies list, retry, reassign, close, version conflict and late-acknowledgement behaviour under the existing FRs. | **Specified**; adapter work estimated in [W7](../function-list/w7-deferred-scope-and-adapter-estimate.md) (OC-02-BE 13.6 h, OC-02-INT 11.2 h); confirm the HPC operations client. |
| HD-03 | A user can turn ordinary alerts off but there is no module preference screen. | AD-UC-04 | OC-04 assigns preference editing to core iHanoi; the module reads consent and safely omits push when absent. | **Specified**; confirm the core-platform interface. |
| HD-04 | A staff user selects an active role but no module screen specifies the switcher. | S-F00-01 | OC-03 assigns switching and the visible active-role label to core iHanoi; S-F00-01 shows only permitted actions. | **Specified**; confirm the identity claim. |
| HD-05 | Versioned directory and SLA settings have no end-user UC. | AD-UC-14, AD-UC-10 | OC-05 assigns configuration to the HPC data owner and defines safe outcomes when it is missing. | **Specified**; confirm the deployment owner and configuration store. |

## B. Merging sequences

| ID | Proposal | Mapping | Effect |
|---|---|---|---|
| HD-06 | Reduce the 17 sequences to 13 by merging closely coupled use cases, if the lecturer prefers 10 to 15 sequences | SD-A = UC-01 + UC-02 (submit with duplicate check) · SD-B = UC-07 + UC-08 + UC-09 (classify and route) · SD-C = UC-13 + UC-17 (cross-check and human verification) · UC-03, 04, 05, 06, 10, 11, 12, 14, 15, 16 keep their own SD | 13 sequences. The UC list and the activity diagrams stay at 17. The mapping table SD ↔ UC ↔ FR/SYS in [use-case-diagram](../use-case/use-case-diagram.md#sequence-index) is rewritten and the three merged files carry both UC IDs. Guards must stay identical in the merged SD and in the AD of each merged UC |
| HD-07 | Keep UC-12 in the diagram but mark it out of release | Already stated in [use-case-diagram](../use-case/use-case-diagram.md) issues | No file change |
| HD-08 | Add UC-18 "Send guidance and service-update notification" for FR-03-03, only if the client defines the trigger, recipient and text owner | FR-03-03 has no UC today; conditions in [W7 section 1](../function-list/w7-deferred-scope-and-adapter-estimate.md#1-deferred-functions) | A new UC, AD-UC-18 and SD-UC-18; no change to the 17 UC while it is Won't |

## C. Decision record

| ID | Decision owner | Decision | Date |
|---|---|---|---|
| HD-01 to HD-05 | Team design for this submission | specified in OC-01 to OC-05; external integration/cost confirmation remains | 04/12/2026 |
| HD-06 to HD-08 | Team with the lecturer | proposed; no UC merge, new UC or new release scope applied | – |
