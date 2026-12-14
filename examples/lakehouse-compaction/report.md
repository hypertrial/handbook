# Assurance report for Lakehouse compaction

## 1. Component

- **Artifact** · This working tree was based on `2a862d1a06a2c10bf12492a0aafe31721717af82`. The following hashes identify the assessed files. The [case README](README.md) describes the behavior and environment.
- **Language and environment** · CPython 3.12.16 on macOS arm64, with lab tools described below.
- **Out of scope** · Real production systems and independent domain specialist approval.

| Artifact | SHA-256 |
|---|---|
| [model.py](model.py) | `37280001fdf87d1b0a49eb27c7077d4f0a83997a55c930bd608a67e07f43af6c` |
| [test_model.py](test_model.py) | `3469ef3781cd3c15828412a47a075087f70319af0b14a78afab0af7a25a14302` |
| [lab/run.py](lab/run.py) | `fc77d282c57f86e755343a5cd9d91363e83942c067c9cad30ee0f433a35c6265` |
| [lab/run.sh](lab/run.sh) | `33be2ebf6ff035b0c174f06988234b6dda28de04becef447c45f36f884ff63f4` |
| [lab/requirements.txt](lab/requirements.txt) | `99072a855ae6e353bb461d430fa3ee29d801dbb8a99063c9aa7117f15b6ebafd` |

## 2. Specification

The case requirements are assumed for the synthetic inputs and are stated in the [README](README.md).

| ID | Property | Kind | Source |
|---|---|---|---|
| LC1 | A rewrite preserves every typed row and its multiplicity. | Functional | Assumed case requirement |
| LC2 | An append committed after a rewrite has selected files remains visible after a successful rewrite. | Functional | Assumed case requirement |
| LC3 | A rewrite that tries to remove files already replaced by another rewrite fails without changing the table. | Functional | Assumed case requirement |

- **Representation invariants and environmental assumptions** · CPython, Counter, row fixtures and assertions are trusted. The portable model does not simulate a catalog, file operations, or concurrent execution.
- **Vacuity check** · The healthy fixture reaches the claimed behavior. The negative control described below reaches and fails the same comparison oracle.

## 3. Evidence

| Property | Evidence kind | Outcome | Bounds and oracle | Reproduce with |
|---|---|---|---|---|
| LC1, LC2, LC3 | tested | Pass for the fixed fixtures and controls described below | Concrete input values and assertions in the test and lab sources | `python3 -m unittest discover -s examples/lakehouse-compaction -v` and `HANDBOOK_PYTHON=python3.12 bash examples/lakehouse-compaction/lab/run.sh` |

### Tested and fuzzed behavior

LC1 was **tested** on two three-row snapshots with CPython 3.12.16 on macOS arm64. Both portable tests passed. The same multiset oracle detected one replaced duplicate while the total count stayed three. The pinned lab **tested** LC1–LC3 on one local Hadoop-catalog schedule. It staged a same-schema, unpartitioned replacement-file rewrite against the initial snapshot, appended another row, then committed the staged rewrite. Complete row multisets matched, a competing stale rewrite raised `ValidationException`, and a separate compaction reduced the file count while retaining the rows.

The lab used Temurin 17.0.21.1, PySpark 3.5.5, and Iceberg 1.8.1. The runtime JAR SHA-512 was `7445f9b3962d6382f4de8040a51c62950c39649fb204373bc8fabb41ff7127224c04b4dc9c792b696589f26325f60d13c56cd5b25d9b8127972386cf8ed659dd`, checked against Maven metadata. Earlier attempts exposed a JVM shutdown error. The final lab shut down the gateway and exited cleanly. Its append/rewrite ordering represents one schedule. No fuzzing or property-based generator was run. No skips were reported in the portable suite.

### Statically checked behavior

Ruff 0.14.10 ran `.venv/bin/ruff check examples/lakehouse-compaction` and mypy 1.19.1 ran `.venv/bin/mypy --check-untyped-defs --ignore-missing-imports examples/lakehouse-compaction`. Unannotated values and missing dependency types can remain `Any`. These checks do not establish the behavioral properties. No other analyzer was run.

### Proved or model-checked properties

None. No formal proof, solver, or model checker was run. An axiom audit was not applicable to these tests.

## 4. Defects found

The deliberately faulty controls are described in the tested behavior above. They are retained in the case tests. No additional defect claim is made from this bounded run.

## 5. Trust and residual risk

- **Trusted base and unchecked assumptions** · CPython, Counter, row fixtures and assertions are trusted. The portable model does not simulate a catalog, file operations, or concurrent execution.
- **Model boundary and remaining obligations** · The evidence covers the named local tools, fixed fixtures, and executions. Representative production behavior and independent domain review require separate evidence.
- **Decision, owner and reopening trigger** · The illustrative owner accepts these fixed local-table observations for instruction and retains broader concurrency and catalog behavior as open obligations pending independent review. Reopen when an assessed file, input, claim, environment, or assumption changes. Specialist approval is not recorded.

## 6. Summary

The [case requirements](README.md#requirements) were **tested** only on the inputs and configurations above. The tests and controls support the illustrative decision under the stated assumptions and trusted base. A broader decision needs evidence for the actual deployment and its operating conditions.
