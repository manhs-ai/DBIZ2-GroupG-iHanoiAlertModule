# ADR-001 — Route by AI confidence threshold of 0.9

- **Status:** Team design baseline v1.0 (D-09 in [design-baseline](../design-baseline.md)); source requirement reconstructed from FR-02-03, FR-02-05, UC-08/09, SQ-11/16
- **Context:** Manual classification caused unclear routes and slow responses (CVCA before state). The AI returns a category and a confidence score.
- **Decision:** Confidence **> 0.9** → auto-route to the specialised agency under HPC. **0.9 or below** → cross-check with LGSP; if the category is not confirmed, flag for human verification, then route via Hanoi Portal.
- **Consequences:** Needs a routing rule engine (FR-02-03-BE, 16 h) and a human-review queue (FR-02-05-BE). The boundary is inclusive on the manual side; FR-02-05 was corrected in W3 to match. No reviewer screen is costed.
- **Resolved for submission:** 0.90 is the team's versioned routing-policy parameter, not a model default. Exactly 0.90 uses the manual/reviewer path. An invalid AI result cannot auto-route.
