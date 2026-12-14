# Assurance report for financial attribution

## 1. Component

**Assumptions.** The contract and owner approval are illustrative. The source events are complete for the synthetic cutoffs. The hand-authored expected values represent the intended allocation policy. No human domain specialist reviewed this case.

- **Artifact** · The working tree is based on `2a862d1a06a2c10bf12492a0aafe31721717af82`. The retained JSON records identify the assessed case, tests, input, contract and expected values by SHA-256. They also bind the cutoff and Python and SQLite versions.
- **Behavior** · Allocate a versioned synthetic event stream and decide whether the fixed incremental result meets the stated requirements.
- **Environment** · macOS arm64, CPython 3.12.16 and 3.13.18. The [Python 3.12 evidence](evidence-python312-v2.json) and [Python 3.13 evidence](evidence-python313-v2.json) include SQLite versions and actual results.
- **Out of scope** · Production data, real accounting approval, concurrent connections, operational durability and external storage.

| Artifact | SHA-256 |
|---|---|
| [case.py](case.py) | `f89f7c91fa0a88e0d7f369dbe6ed927b579e2c339c55ebfa541d81bf428e80dc` |
| [attribution.py](attribution.py) | `c4c86c2c69fd84469077e8845cbb7b210fc440430083ae7166bb85c240c76fe8` |
| [test_case.py](test_case.py) | `62e2d9f45b981d502083e88a9b3e8df219e4d8a2812d78f4286612bdd33fd89b` |
| [test_attribution.py](test_attribution.py) | `a074bf84a08af7b9f6cf1cf3d314a8d8bf4b562e82aef9207e5d195f05ba7f50` |
| [contract.json](contract.json) | `3d4edeb2fdf73c9c3522cc6bd34a124cbb61e02e88d3630f0f74ce6e34764276` |
| [events.json](events.json) | `f22c3e5026ca8a783eab620835cdae59be5d4de90bcc95c19716f904b4def30d` |
| [expected.json](expected.json) | `a84d86b6d13ef23988fba5a7d166df8d4cc6d8d21918086aabe1d2c57f09bd24` |
| [evidence-python312.json](evidence-python312.json) | `3008fff30c0f244ea79466f4ff13c7886957ea717026844235a732a8bcfa6737` |
| [evidence-python313.json](evidence-python313.json) | `417550f5474e75112b3d408a74fb00f8398050813a4825daaaa2a449dcdcdd5c` |
| [evidence-python312-v2.json](evidence-python312-v2.json) | `0fbe9796c1297562877b12e24fd454d1e43b7725cade9992c03085c4d31348ec` |
| [evidence-python313-v2.json](evidence-python313-v2.json) | `bd5b1e71b1f82979b7a22d5e53e5ba17eb723f41abc11e31f2402a91b982d66e` |

## 2. Specification and assurance case

**Claim `FIN-ATTR-CASE-1`.** The fixed implementation satisfies FA1–FA3 and DATA-INCR-001 for the supplied contract and fixtures at cutoffs 3, 4, 5 and 7. [Requirements and comparator](README.md#scope-and-requirements)

**Argument.** The expected cents in [expected.json](expected.json) were stated independently from the transformation. Exact identity-and-value comparison connects the results to the claim. The full rebuild and SQLite incremental path use the same immutable source and cutoff. The interrupted transaction and replay exercise one recovery point. A same-count, same-total faulty output gives the comparator a known-bad witness.

**Assumptions and boundaries.** Versions resolve transaction state, source history is complete for the selected cutoffs, timestamps are ordinal integers, and all amounts use the stated currency and rounding rule. The model does not validate whether these assumptions or the illustrative allocation meet a real stakeholder's need.

**Counterevidence and uncertainty.** The seeded swapped-cent fixture fails the comparison. An injected inconclusive check and changed input and contract bindings hold the decision. These controls do not establish coverage of all defects or deployment failures.

## 3. Evidence

| Property or control | Evidence kind | Outcome | Oracle and bounds |
|---|---|---|---|
| FA1–FA3, DATA-INCR-001 | tested | Pass | Eight tests per interpreter and the fixed expected rows at cutoffs 3, 4, 5 and 7. Includes duplicate, update, delete, late event, correction and signed allocation. |
| Identity and value control | tested | Fail as intended | A faulty fixture swaps one cent between two `t1` recipients while keeping row count and total unchanged. The same comparator rejects it. |
| Delete-ignoring incremental control | tested | Fail as intended | At cutoff 4, the control retains `t2` and the same expected and full-rebuild comparisons reject it. It matches the final cutoff after the later correction, so that final check alone would miss the defect. |
| Recovery | tested | Pass | One exception after the SQLite event and state writes and before commit, followed by close, reopen and replay. Seven unique event IDs remain after replay. |
| Missing or inconclusive check | tested | Inconclusive control held | The record injects an inconclusive required result and the decision function returns `unsatisfied` and `hold`. An actual timeout was not run. |
| Input and contract changes | tested | Stale records held | Tests modify each file in an isolated copied case and `--check-evidence` rejects the retained record. A wrong cutoff and an omitted or failed required check are also held. A new run rejects unapproved contract and expected-result digests. |

From the handbook root run `python3 -m unittest discover -s examples/financial-attribution -v` and `python3 examples/financial-attribution/case.py --output <new-evidence-path>`. Each interpreter ran eight tests with no skips. These are fixed cases with no random seeds. The case did not run fuzzing, property-based testing, a solver, model checker or proof. Ruff 0.14.10 and mypy 1.19.1 checked the case directory. Mypy used `--check-untyped-defs --ignore-missing-imports`, so missing types and unannotated values may be `Any`.

## 4. Defects and controls

The intentionally faulty output and delete-ignoring incremental control remain in [case.py](case.py) as controls. The check compares the faulty and fixed outputs to the same expected values. The output mutation illustrates a defective fixture and subsequent corrected run. It is not evidence of an actual historical defect or commit. Conflicting event identity and transaction-version inputs are rejected.

The earlier [Python 3.12 record](evidence-python312.json) and [Python 3.13 record](evidence-python313.json) predate the deletion checkpoint. They remain historical and their fingerprints no longer match the current case. Independent review exposed that a delete-ignoring implementation could pass its final-only comparison.

The earlier allocation-only exercise was **tested** on CPython 3.12.16 with two tests. It accepted a 100-cent allocation and refund, and rejected an equal-total wrong-recipient control. Its assessed `attribution.py` SHA-256 was `5b39777344e3475f5e705823cd14413332db263c565f951a3323634ba51994ab` and `test_attribution.py` was `9edc44f0dccc01d38a1749c17d987dcfd3740e6e0f0baf3de8fcdead3a728277`. That historical result applies to those files and inputs.

## 5. Trust, decision and residual risk

- **Trusted base** · CPython, SQLite, SHA-256, filesystem behavior, assertions, expected business values and the shared allocation routine. The full and incremental paths share the allocator, so their agreement alone cannot detect a shared allocation defect. The independent expected cents supply the separate oracle for the fixed fixture.
- **Result and requirement status** · The valid fixed fixture has six `pass` results and a `satisfied` illustrative requirement status. The faulty fixture has `fail` results and is `unsatisfied`. The inconclusive and stale-evidence controls remain `unsatisfied`. These are distinct from the operational decisions below.
- **Decision** · The hypothetical finance owner proceeds with the valid fixed instructional case and holds the faulty, inconclusive and stale cases. This is an illustrative decision, with no recorded real-world approval or exception.
- **Reopening** · Reassess on changed code, tests, contract, expected results, input, cutoff, relevant environment, assumptions or intended use. A real release needs validated requirements and representative business, concurrency, operational recovery and dependency evidence.

## 6. Summary

FA1–FA3 and DATA-INCR-001 were **tested** against the named synthetic inputs and one SQLite interruption point on the two recorded Python configurations. The oracle detected the seeded allocation error and the gate held incomplete or stale evidence. The evidence supports the named illustrative decision under the stated source and business assumptions.

The handbook maintainer approved the case for this instructional scope on 2026-11-29. The [review record](../../guide/review-record.md#maintainer-decisions-on-the-priority-cases) identifies the assessed revision and replay evidence.
