# Assurance report for synthetic chain reorganization

## 1. Component

- **Artifact:** Working tree based on commit `2a862d1a06a2c10bf12492a0aafe31721717af82`. The source and fixture fingerprints are SHA-256.
  - `case.py`: `559ba36a10302b92af5e35d4734f307f38638c42c32cdd45745c969b66b5b57f`
  - `fixtures.json`: `ea2d10d277b3b20724ca67866529a8edeede8efc8bc281c771123b674f7d63ed`
  - `test_case.py`: `a5630b1e9987163af4f4ad26801152fb541c6f0ffb82a243015587ffee512829`
- **Language, toolchain, and versions:** CPython 3.14.10, standard library, macOS 27.2.1 arm64. Ruff 0.14.10 and mypy 1.19.1 were used for static checks.
- **What it does:** Replays a synthetic chain fork and checks the final event map.
- **Out of scope:** Real Bitcoin consensus, proof of work, node behavior, persistence, and production inputs.

## 2. Specification

The [case contract](README.md#assumed-contract) is an assumed specification for this illustrative fixture.

| ID | Property | Kind | Source |
|---|---|---|---|
| BTC1 | The replacement path has a common genesis, valid parent links and greater summed positive synthetic work than the previous path. | functional | Assumed fixture contract |
| BTC2 | Replay removes the detached branch’s events and applies the attached branch’s events. Its final event map equals a clean rebuild at the same tip. | functional | Assumed fixture contract |
| BTC3 | Reconciliation checks the complete expected event map and its total, and rejects an orphan event that remains after the reorganization. | functional | Assumed fixture contract |

- **Representation invariants:** Block hashes are unique, event IDs are unique on each selected chain, and work values are positive.
- **Environmental assumptions:** The fixture owner supplies the block records, chosen tips and expected map. Synthetic work is supplied directly.
- **Vacuity check:** Both selected paths contain genesis and events. The healthy fixture reaches reconciliation and the retained-orphan control is rejected.

## 3. Evidence

The following results use `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s examples/bitcoin-analytics -v` on the environment above. Outcome was 3 tests passed, zero skipped. Each row covers the stated concrete executions. All control outcomes below are expected rejections.

| Property | Evidence kind | Outcome | Bounds / budget | Oracle or theorem | Reproduce with |
|---|---|---|---|---|---|
| BTC1 | tested | pass | Declared parent links and positive integer work in one five-block fixture. | The supplied previous and replacement paths have common genesis and summed work 3 and 4 respectively. Missing parent and nonwinning replacement raise errors. | [Run](README.md#run) |
| BTC2 | tested | pass | One reorganization with one detached and two attached blocks. | Replay and final-path rebuild both returned tx-1=5, tx-2=3, tx-3=4. | [Run](README.md#run) |
| BTC3 | tested | pass | One expected three-event map and one known-bad retained-orphan map. | The expected map and total 12 passed. The same reconciliation returned false after adding orphan=7. | [Run](README.md#run) |

### Tested and fuzzed behavior

- **Test suite and oracle:** 3 deterministic unittest methods use the supplied expected values and assertions. Coverage and mutation score were not measured. No random seed is used.
- **Property-based tests:** Not run. No generator, generated-case count, filter, or discard rate applies.
- **Fuzzing:** Not run. No fuzz harness, campaign budget, corpus, coverage, or crash count applies.
- **Skipped, expected-failing, or flaky tests:** None were reported in the recorded run. Flakiness was not investigated through repeated campaigns.

### Statically checked behavior

- **Type system and known holes:** Mypy 1.19.1 with `--check-untyped-defs` passed for this case. The case uses unannotated functions, whose parameters and returns can be treated as `Any`. This check does not establish the case properties.
- **Static analyzers:** Ruff 0.14.10 `check --target-version py312 --no-cache` passed for this case. Ruff is a configurable lint analyzer and provides no soundness guarantee for these functional properties.

### Proved or model-checked properties

- **Tool and version; partial or total correctness:** No proof or model checker was run. Neither partial nor total correctness is established by proof.
- **Exact theorem statements or contracts:** No theorem was checked. The assumed concrete properties are in Section 2.
- **Model and relation to code:** The model handles selected in-memory paths and supplied synthetic work. It neither searches all forks nor validates real Bitcoin proof of work, finality, network delivery, storage or node behavior.
- **Axiom and gap audit:** No proof or axiom audit was run. Assumptions and remaining obligations are listed below.

## 4. Defects found

| ID | Found by | Reduced reproducer | Status | Regression test |
|---|---|---|---|---|
| — | Tested controls | See Section 3 for deliberately defective fixture variants. | Controls rejected as expected. No candidate defect found in these executions. | See the named test methods in [test_case.py](test_case.py). |

## 5. Trust and residual risk

- **Trusted computing base:** CPython, standard library, operating system, fixture contents, test assertions and reviewer-supplied expected values.
- **Assumptions not checked:** The fixture owner supplies the block records, chosen tips and expected map. Synthetic work is supplied directly.
- **Model boundary:** The model handles selected in-memory paths and supplied synthetic work. It neither searches all forks nor validates real Bitcoin proof of work, finality, network delivery, storage or node behavior.
- **Remaining proof obligations:** No proof was attempted. Production use requires real-chain and node provenance, consensus validation, persistent replay and recovery evidence, and representative reorganization coverage.
- **Residual risks and owner:** Production use requires real-chain and node provenance, consensus validation, persistent replay and recovery evidence, and representative reorganization coverage. The illustrative owner and reopening triggers are stated in the decision below.
- **Decision and owner:** The illustrative data owner accepts the healthy synthetic result and holds the retained-orphan control. Reopen when the fork, source events, replay, or reconciliation contract changes.

## 6. Summary: what exactly have we established, and under which assumptions?

BTC1–BTC3 were tested on one five-block synthetic fixture and a retained-orphan control. The final event mapping and total agreed with the supplied expected result. The claim depends on trusted input blocks, the explicitly selected tips, and the fixture oracle. Real Bitcoin consensus, persisted state, and network operation remain outside this evidence.
