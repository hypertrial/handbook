# Assurance report for point-in-time prediction market data

## 1. Component

- **Artifact:** Working tree based on commit `2a862d1a06a2c10bf12492a0aafe31721717af82`. The source and fixture fingerprints are SHA-256.
  - `case.py`: `d75a4ebcd950a4cb5a72a0f363f44cbc2e64c6cc8e6799c4c391cac1e4442d81`
  - `fixtures.json`: `b13c895fb87c928afdbd765f915eacb7144a65ec7086ac39785c89a9693f6563`
  - `test_case.py`: `4188c86b62bdac66d63a29fea5afcaeed5c8ab823fcc2b6730d2df45a98c428d`
- **Language, toolchain, and versions:** CPython 3.14.10, standard library, macOS 27.2.1 arm64. Ruff 0.14.10 and mypy 1.19.1 were used for static checks.
- **What it does:** Checks synthetic resolution records for expected partitions, identities and cutoff.
- **Out of scope:** Real providers, authenticated lineage, and independent inventory discovery.

## 2. Specification

The [case contract](README.md#assumed-contract) is an assumed specification for this illustrative fixture.

| ID | Property | Kind | Source |
|---|---|---|---|
| PM1 | Every required source partition is present, with no unexpected partition, and each record has a unique identity. | functional | Assumed fixture contract |
| PM2 | Each resolution was available at or before the declared UTC cutoff. The observed identity-to-resolution map equals the independently supplied expected map. | functional | Assumed fixture contract |

- **Representation invariants:** Partition names are unique and an accepted snapshot contains each expected identity exactly once.
- **Environmental assumptions:** The data steward supplies the source inventory, expected identity-to-resolution map, timestamps and cutoff.
- **Vacuity check:** The accepted fixture has two partitions with one record each. The same assessment rejects missing, duplicate, late and empty-expected controls.

## 3. Evidence

The following results use `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s examples/prediction-market-data -v` on the environment above. Outcome was 4 tests passed, zero skipped. Each row covers the stated concrete executions. All control outcomes below are expected rejections.

| Property | Evidence kind | Outcome | Bounds / budget | Oracle or theorem | Reproduce with |
|---|---|---|---|---|---|
| PM1 | tested | pass | Two required fixture partitions and two expected IDs. | Both required partitions passed. Missing partition and duplicate identity controls were rejected. | [Run](README.md#run) |
| PM2 | tested | pass | Two UTC timestamps and a single cutoff. | The healthy map passed. A resolution one second after the cutoff and an empty expected set were rejected. | [Run](README.md#run) |

### Tested and fuzzed behavior

- **Test suite and oracle:** 4 deterministic unittest methods use the supplied expected values and assertions. Coverage and mutation score were not measured. No random seed is used.
- **Property-based tests:** Not run. No generator, generated-case count, filter, or discard rate applies.
- **Fuzzing:** Not run. No fuzz harness, campaign budget, corpus, coverage, or crash count applies.
- **Skipped, expected-failing, or flaky tests:** None were reported in the recorded run. Flakiness was not investigated through repeated campaigns.

### Statically checked behavior

- **Type system and known holes:** Mypy 1.19.1 with `--check-untyped-defs` passed for this case. The case uses unannotated functions, whose parameters and returns can be treated as `Any`. This check does not establish the case properties.
- **Static analyzers:** Ruff 0.14.10 `check --target-version py312 --no-cache` passed for this case. Ruff is a configurable lint analyzer and provides no soundness guarantee for these functional properties.

### Proved or model-checked properties

- **Tool and version; partial or total correctness:** No proof or model checker was run. Neither partial nor total correctness is established by proof.
- **Exact theorem statements or contracts:** No theorem was checked. The assumed concrete properties are in Section 2.
- **Model and relation to code:** The case uses a supplied partition inventory and second-precision synthetic timestamps. It cannot discover undisclosed partitions, authenticate provider records or reconstruct real availability history.
- **Axiom and gap audit:** No proof or axiom audit was run. Assumptions and remaining obligations are listed below.

## 4. Defects found

| ID | Found by | Reduced reproducer | Status | Regression test |
|---|---|---|---|---|
| — | Tested controls | See Section 3 for deliberately defective fixture variants. | Controls rejected as expected. No candidate defect found in these executions. | See the named test methods in [test_case.py](test_case.py). |

## 5. Trust and residual risk

- **Trusted computing base:** CPython, standard library, operating system, fixture contents, test assertions and reviewer-supplied expected values.
- **Assumptions not checked:** The data steward supplies the source inventory, expected identity-to-resolution map, timestamps and cutoff.
- **Model boundary:** The case uses a supplied partition inventory and second-precision synthetic timestamps. It cannot discover undisclosed partitions, authenticate provider records or reconstruct real availability history.
- **Remaining proof obligations:** No proof was attempted. A real dataset needs independent source-inventory completeness evidence, authenticated provenance, resolution authority and historical availability evidence.
- **Residual risks and owner:** A real dataset needs independent source-inventory completeness evidence, authenticated provenance, resolution authority and historical availability evidence. The illustrative owner and reopening triggers are stated in the decision below.
- **Decision and owner:** The illustrative steward accepts the complete synthetic snapshot and holds the controls. Reopen when inventory, cutoff, source data or resolution semantics change.

## 6. Summary: what exactly have we established, and under which assumptions?

PM1 and PM2 were tested on two synthetic partitions with missing, duplicate and late controls. The healthy fixture passed the supplied expected map and cutoff check. The result depends on the inventory and availability dates supplied by the steward. Completeness and provenance for real markets remain open.
