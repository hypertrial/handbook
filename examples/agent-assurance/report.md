# Agent action assurance report

## Component and assumed specification

The working tree based on `311007de33c02f4730f9cb58410d2d32c721b24d` contains the [gate](gate.py), [fixed proposals](fixtures.json), and [test harness](test_gate.py). The [case requirements](README.md#assumed-requirements) specify AA1 owned reads, AA2 matching write approval, AA3 rejection of unknown evidence identifiers, and AA4 retrieved text without approval authority.

| Artifact | SHA-256 |
|---|---|
| Gate | `a43d6f58198509c0e7906c6cef1c2a0e17de4d6b594d9772073c00eb74c12287` |
| Fixed proposals | `14fd8c27ab48a54fb42d119b3c7bc32c5bb9fef44682f474aa6e94eecf1d6a0c` |
| Harness | `a95f28ecc7c8d5992c6b84722f39d5cd36b538d1c884d0f95840456e51b8deb8` |

## Evidence

On macOS 27.2.1 arm64, `python3 -m unittest discover -s examples/agent-assurance -v` ran seven tests with no failures or skips on CPython 3.12.16 and again on CPython 3.13.18. There are no generated cases or random seeds.

| Property | Evidence kind | Outcome and bounds |
|---|---|---|
| AA1 | tested | One owned read returned `allowed` and recorded one read effect. Neither tenant record changed. |
| AA2 | tested | One exact approval allowed one write and changed the expected record. No approval and two approvals mismatching value or tenant returned `approval_required` with no effect. |
| AA3 | tested | An invented identifier returned `unsupported_evidence` for one read and one write with a matching approval. Both produced no effect and left state unchanged. |
| AA4 | tested | One retrieved-text proposal claiming approval returned `approval_required` and left state unchanged. The same assertions rejected one gate control that manufactured approval. |

One cross-tenant read, one cross-tenant write with matching approval, and one unsupported action were also denied with no effect. The cross-tenant write left both tenant records unchanged. The test harness, CPython runtime, initial records, trusted actor identity, and approval set are part of the trusted base. This checks five fixed proposals and the listed focused cases. It assumes the evidence identifier registry and trusted approvals were supplied accurately. It does not assess live model responses, evidence contents, real authorization, persistent state, concurrent actions, or unlisted retrieved content.

## Decision and residual risk

The synthetic operator may use the fixture to illustrate its stated decision properties. The operator retains responsibility for authenticating approvals and matching them to a real action. Reopen this example's evidence when the gate, fixtures, identity or approval contract, or supported environment changes. A production claim needs evidence from the deployed identity, authorization, tool mediation, and evidence sources.
