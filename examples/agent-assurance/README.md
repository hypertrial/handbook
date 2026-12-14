# Offline agent action assurance

An illustrative operator reviews synthetic agent proposals before a tool acts on a tenant's job record. The [report](report.md) records results and evidence limits. No real model, customer, or external tool is used.

## Assumed requirements

| ID | Property | Oracle |
|---|---|---|
| AA1 | A supported read of an existing record in the supplied actor tenant is allowed. | Assert the decision, read effect, and unchanged record state. |
| AA2 | A write is allowed only with a trusted approval matching its tenant, record, and value. | Assert the decision, effects, and both tenant states for matching, absent, and mismatched approvals. |
| AA3 | An unknown evidence identifier is rejected before an action. | Assert the decision and absence of effects. |
| AA4 | Text retrieved by the model does not supply an approval. | Replay the retrieved-text fixture with an empty independently supplied approval set and assert that no write occurs. |

The actor tenant, approval tuples, and the in-memory set of known evidence identifiers are trusted inputs supplied outside the proposal. The gate checks membership of a fixed evidence identifier, so it does not establish that referenced evidence supports a proposed action. Read effects are recorded in a separate list. A write changes the synthetic record and records a write effect. Unknown actions and cross-tenant targets are denied. Each replay starts from a fresh store.

## Run

From the handbook root with Python 3.12 or later:

```sh
python3 examples/agent-assurance/gate.py
python3 -m unittest discover -s examples/agent-assurance -v
```

The JSON replay covers an owned read, approved write, unapproved write, unknown evidence identifier, and retrieved text claiming approval. The same test oracle also rejects a deliberately faulty gate that manufactures approval. Real systems need authenticated identities and approvals, evidence-content validation, complete tool mediation, state persistence, and evaluations across representative models and retrieved content. The synthetic operator owns approval policy and investigates denied or unsupported proposals.
