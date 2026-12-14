# Assurance report for the queue migration release case

## 1. Component

- **Artifact** · The files identified by the fingerprints below were assessed in a working tree based on `99b1f6b5112a18c13bee4f2febbc954d7131d3af`. The same files were published in handbook commit `311007de33c02f4730f9cb58410d2d32c721b24d`. Use the fingerprints to identify the assessed files in a later checkout.
- **Environment** · CPython 3.12.16 and 3.13.18 on macOS 27.2.1 arm64. The case and its tests use the Python standard library.
- **Behavior** · Assess a synthetic queue migration from two supplied snapshots and a rollout or rollback request.
- **Scope** · In-memory canonical queue events and the small recovery model. Database migration, operational rollback, and backward-compatible service reads are outside this case.

| Artifact | SHA-256 |
|---|---|
| [Evaluator](decision.py) | `6b082fc36c83a61da643d3917db1d8a214a63f46a504428cdc882bceea0b42be` |
| [Fixtures](fixtures.json) | `67a677cf642e61ddf51d1339bcad111636c36dc719769814778ea90abbfc0f18` |
| [Test harness](test_decision.py) | `d0ad42ae2d10309ea95b2697acddaad1129afb1444b5c919d402f881a52ee336` |
| [Ingestion and reconciliation model](../data-assurance/assurance.py) | `b14f6a5355ecc0485778d6d7f3a3fbcd3c258698b62dc9f9adf946ee8c404bf0` |
| [Migration and recovery model](../reliability-recovery/recovery.py) | `5c9c0cb8f0c36cc4f7c6ad1e7bf9e3a9cf79aa63cf6ca3b5949eb0a64d1eb98e` |

## 2. Specification

The [case requirements](README.md#requirements) state the assumed functional properties QM-1 (snapshot reconciliation), QM-2 (rollback preservation), and QM-3 (decision on current evidence). Canonical maps key events by identity. The rollback adapter preserves the event ID and the job ID, event type and timestamp payload. It carries the normalized source region separately. The source is assumed to represent the intended event set for the same decision point as the target.

The reconciled case witnesses both pass conditions. The equal-count replacement exercises an identity failure with job states and rollback preservation intact. The new-region case exercises a rollback failure with reconciliation intact. Two empty snapshots leave both checks inconclusive.

## 3. Evidence

From the handbook root, run these commands with each listed Python version:

```sh
python3 --version
python3 examples/queue-migration-release/decision.py
python3 -m unittest discover -s examples/queue-migration-release -v
```

| Property | Evidence kind | Observed outcome on both versions | Oracle and bounds |
|---|---|---|---|
| QM-1, QM-2, QM-3 | tested | `proceed` for `reconciled-candidate`. Both checks passed. The same fixture returned `rollback_eligible` when evaluated for rollback. | Two accepted events per side with the default region. Assert the expected decisions and compare the modeled prior read with the canonical target. |
| QM-1, QM-3 | tested | `hold` for `equal-count-replacement`. Reconciliation reported missing `e1` and extra `e3`, with no state mismatch. Rollback preservation passed. | Two events per side, one substituted ID. Assert both counts, exact ID diagnostics, and the decision. |
| QM-2, QM-3 | tested | `block_rollback` for `new-data-after-rollout`. Reconciliation passed and the prior reader rejected the non-default region. | Three events per side, including `e4` with `east`. Assert the reader diagnostic and the decision. |
| QM-1, QM-3 | tested | The evaluator held rollout for a changed timestamp, a quarantined record on either side, and an empty-to-nonempty comparison in either direction. Both actions were disallowed on two empty snapshots. | Amend the two-event fixture or use empty snapshots. Assert the specific mismatch, quarantine, or inconclusive result. |
| QM-2, QM-3 | tested | A reader control that silently changed a timestamp blocked rollback. Extra payload keys did not replace the mapped event identity or schema version. | Run the same evaluator against the two-event fixture with each reader control. Assert the round-trip result and decision. |
| QM-3 | tested | The CLI emitted byte-identical JSON on repeat execution per interpreter. Missing input and injected evaluator and reader errors yielded no decision output. An unsupported action was rejected. | Compare both CLI outputs and the ordered scenario decisions. Exercise one missing fixture, a `RuntimeError` on the second evaluation, a separate unexpected `ValueError` on the second prior-reader call, and one unsupported action. |

Each interpreter ran 15 tests with zero skips. The tests use fixed inputs and standard-library assertions, with no random seed or filtered generator. Evidence comes from those executions. Static analysis, fuzzing, and proof obligations were outside this check.

## 4. Defects found

The deliberate controls exposed a missing and replaced event ID, a rollback-incompatible region, and a silent change in a modeled prior-reader output. Each is retained in the fixtures or tests. Review also reproduced an unexpected prior-reader error being recorded as modeled data loss while the CLI still emitted a report. The regression checks that the error propagates before any output. No unexpected failure was observed within the final 15-test suite on either interpreter.

## 5. Trust and residual risk

- **Trusted computing base** · CPython and its standard library, the fixture setup and assertions, and the two small reused models where the harness relies on their interpretation of event ordering, normalization, and prior reads.
- **Unchecked assumptions** · The expected source snapshot is authoritative and both snapshots represent the same point in time. Only the fields in the canonical event schema are part of the equality claim. The region `unknown` denotes the default value under the assumed contract.
- **Model boundary** · The decision depends on the supplied snapshots and the modeled read. Persistence, concurrent writes, crash behavior, downstream reconciliation, and backup restoration need evidence from a representative deployment.
- **Decision and owners** · The illustrative release owner can proceed on the two-event reconciled candidate, holds the equal-count replacement for the data steward, and blocks rollback after `e4` while the recovery owner evaluates remediation. Reopen when the snapshots, schema, migration, prior reader, or evidence change. The recovery owner needs a separately exercised recovery path before accepting a restore or forward fix.

## 6. Summary

QM-1, QM-2, and QM-3 were **tested** on three synthetic snapshot pairs and the listed focused controls on CPython 3.12.16 and 3.13.18. The rollout and rollback decisions depend on the canonical event fields, the assumed authority of the source snapshot, and the recovery model. The two adverse fixtures show why equal counts and an earlier rollout approval are insufficient for the later decisions. Deployment behavior remains an open evidence obligation for the release owner.
