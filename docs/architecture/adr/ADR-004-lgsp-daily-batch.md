# ADR-004 — LGSP data through daily batch sync

- **Status:** Team design baseline v1.0 (D-10 in [design-baseline](../design-baseline.md)); FR-02-04, UC-13, Flow-07/08, SQ-13/14
- **Context:** Cross-verification needs government data from LGSP using a RAG-based lookup. Whether LGSP is read in real time or synchronised is unknown.
- **Decision:** Use a **daily batch sync** when the Could enhancement ships. Queries run against a versioned snapshot no older than 26 hours. Missing, stale or failed data returns `unconfirmed` to UC-17.
- **Consequences:** Cheaper and less coupled than a real-time call, but cross-checks use data up to a day old. FR-02-04 is a Could after W4, so this affects only the full-scope scenario.
- **Release boundary:** Release 1 does not depend on LGSP; UC-17 handles uncertainty directly. Integration remains optional under W4.
