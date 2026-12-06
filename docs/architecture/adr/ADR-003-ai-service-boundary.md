# ADR-003 — AI classification as a separate service behind the backend

- **Status:** Team design baseline v1.0 (D-09); SQ-08, SQ-09, FR-02-02
- **Context:** Classification and confidence scoring need an AI model whose behaviour changes independently of the business logic.
- **Decision:** The Alert Service calls an AI Service (Classification) and stores the returned category and confidence (SQ-08…10). The model is integrated, not built.
- **Consequences:** Integration is the most expensive row in F-02 (FR-02-02-INT, 22.4 p-h) and carries the highest risk order. The backend accepts any provider that returns category, 0–1 score and model version in the D-09 contract. A 10 s timeout gets one immediate retry; failure sends the Submitted report to UC-17 and never auto-routes it.
