# Assurance report for SQL optimizer rewrite

## 1. Component

- **Artifact** · This working tree was based on `2a862d1a06a2c10bf12492a0aafe31721717af82`. The following hashes identify the assessed files. The [case README](README.md) describes the behavior and environment.
- **Language and environment** · CPython 3.12.16 on macOS arm64, with lab tools described below.
- **Out of scope** · Real production systems and independent domain specialist approval.

| Artifact | SHA-256 |
|---|---|
| [model.py](model.py) | `844cdea4139dbb07f5d8fdb737e7cc1cf4ef2ec5bc15dc3d8c8611f483890b00` |
| [test_model.py](test_model.py) | `b3adf9f0e292b378e440f8d9ae26cbe44be7aabc62170042bcbf11adfb951ae6` |
| [lab/run.py](lab/run.py) | `863b38b0ec424d89b9b1807811f04bce9e30d1533b48915863959b92f06623a6` |
| [lab/run.sh](lab/run.sh) | `de789f67d5688486654c6cdd2b33dbfe645d590176f5a04b603fb417d8812c8a` |
| [lab/requirements.txt](lab/requirements.txt) | `c790ab81a41e668e07415a2bd6e5769ca1c870dc0333d6e4ac3c7ff89589c299` |

## 2. Specification

The case requirements are assumed for the synthetic inputs and are stated in the [README](README.md).

| ID | Property | Kind | Source |
|---|---|---|---|
| SQL1 | Both queries return the expected groups and integer sums with explicit output order. | Functional | Assumed case requirement |
| SQL2 | Duplicate rows retain their multiplicity, null keys are excluded, and null amounts do not contribute. | Functional | Assumed case requirement |
| SQL3 | The same expected-result oracle rejects a rewrite that drops duplicates. | Functional | Assumed case requirement |

- **Representation invariants and environmental assumptions** · The hand-authored expected rows, DataFusion, DuckDB, PyArrow, CPython, and the query harness are trusted. Matching results alone cannot rule out correlated engine errors.
- **Vacuity check** · The healthy fixture reaches the claimed behavior. The negative control described below reaches and fails the same comparison oracle.

## 3. Evidence

| Property | Evidence kind | Outcome | Bounds and oracle | Reproduce with |
|---|---|---|---|---|
| SQL1, SQL2, SQL3 | tested | Pass for the fixed fixtures and controls described below | Concrete input values and assertions in the test and lab sources | `python3 -m unittest discover -s examples/sql-optimizer-rewrite -v` and `HANDBOOK_PYTHON=python3.12 bash examples/sql-optimizer-rewrite/lab/run.sh` |

### Tested and fuzzed behavior

SQL1–SQL3 were **tested** on CPython 3.12.16 on macOS arm64. Two portable tests passed. DataFusion 43.1.0 and DuckDB 1.2.2 each returned the expected two groups for the two equivalent queries and both rejected the DISTINCT control on the five-row input. PyArrow 19.0.1 built the input. No random generation or skips were used.

Run `HANDBOOK_PYTHON=python3.12 bash examples/sql-optimizer-rewrite/lab/run.sh`. Direct dependencies are pinned, while pip resolves transitive packages. The observed input contains integer values, duplicates, a null value, a null key and explicit ordering. It covers no decimal, floating-point, locale, or arbitrary query equivalence. No fuzzing or property-based generator was run. No skips were reported in the portable suite.

### Statically checked behavior

Ruff 0.14.10 ran `.venv/bin/ruff check examples/sql-optimizer-rewrite` and mypy 1.19.1 ran `.venv/bin/mypy --check-untyped-defs --ignore-missing-imports examples/sql-optimizer-rewrite`. Unannotated values and missing dependency types can remain `Any`. These checks do not establish the behavioral properties. No other analyzer was run.

### Proved or model-checked properties

None. No formal proof, solver, or model checker was run. An axiom audit was not applicable to these tests.

## 4. Defects found

The deliberately faulty controls are described in the tested behavior above. They are retained in the case tests. No additional defect claim is made from this bounded run.

## 5. Trust and residual risk

- **Trusted base and unchecked assumptions** · The hand-authored expected rows, DataFusion, DuckDB, PyArrow, CPython, and the query harness are trusted. Matching results alone cannot rule out correlated engine errors.
- **Model boundary and remaining obligations** · The evidence covers the named local tools, fixed fixtures, and executions. Representative production behavior and independent domain review require separate evidence.
- **Decision, owner and reopening trigger** · The illustrative query owner accepts the fixed-query teaching evidence and retains broader SQL equivalence as an open obligation. Reopen when an assessed file, input, claim, environment, or assumption changes. Specialist approval is not recorded.

## 6. Summary

The [case requirements](README.md#requirements) were **tested** only on the inputs and configurations above. The tests and controls support the illustrative decision under the stated assumptions and trusted base. A broader decision needs evidence for the actual deployment and its operating conditions.
