# Notes for AI coding tools

This project was specified and built by Kaizen Dhara's spec engine. Before you change how it behaves, read
[docs/SPEC_CONTEXT.md](docs/SPEC_CONTEXT.md): it holds the confirmed modules, rules, permissions, lifecycles and
decisions, every story with its acceptance criteria and where each one comes from, the API and database contract,
and which stories are built in which commit.

- Keep to the contract there: the endpoints' paths, request and response shapes, error statuses and who may call them,
  and the tables and their columns. Each endpoint and table belongs to one story; the others only use it.
- Do not invent a field, a role, a rule or a status the spec does not have. If a change needs one, change the spec
  (or record the decision in docs/SPEC_CONTEXT.md) first.
- The other documents in docs/ (PRD, SRS, HLD, LLD, database, test plan, traceability) give each part in full.
