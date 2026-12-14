# Assurance report for point-in-time quantitative backtest

## 1. Component

- **Artifact:** Working tree based on commit `2a862d1a06a2c10bf12492a0aafe31721717af82`. The source and fixture fingerprints are SHA-256.
  - `case.py`: `98db3b45f672e9d7f38add94aa7cab33b79034a49256dbfa84a18ec3c80bf627`
  - `fixtures.json`: `98f95a1098adc18b7f9fa78fc0abff67c1a2ffac222d6005b330007305ee7480`
  - `test_case.py`: `938f88c4c1a1491e371e3fcb30e2b0898e8a72df83c5b02149f482700a3195ba`
- **Language, toolchain, and versions:** CPython 3.14.10, standard library, macOS 27.2.1 arm64. Ruff 0.14.10 and mypy 1.19.1 were used for static checks.
- **What it does:** Evaluates a fixed sign rule after checking a synthetic chronological split and feature dates.
- **Out of scope:** Real markets, model fitting, profitability, costs and statistical performance inference.

## 2. Specification

The [case contract](README.md#assumed-contract) is an assumed specification for this illustrative fixture.

| ID | Property | Kind | Source |
|---|---|---|---|
| QB1 | Training observations end before the test period begins, and both partitions are nonempty. Each observation date is unique, and every feature is declared available strictly before its observation date. | functional | Assumed fixture contract |
| QB2 | The reported held-out count and number correct use only test-period rows. The fixed prediction equals the feature sign. | functional | Assumed fixture contract |

- **Representation invariants:** An accepted fixture has unique observation dates, binary signs, and nonempty disjoint training and test partitions.
- **Environmental assumptions:** The evaluator supplies dates, availability dates, binary outcome labels and the split. The fixed sign rule is given, with no learned parameters.
- **Vacuity check:** The healthy fixture has two train and two test observations. A future feature date is rejected by the same assessment.

## 3. Evidence

The following results use `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s examples/quantitative-backtesting -v` on the environment above. Outcome was 3 tests passed, zero skipped. Each row covers the stated concrete executions. All control outcomes below are expected rejections.

| Property | Evidence kind | Outcome | Bounds / budget | Oracle or theorem | Reproduce with |
|---|---|---|---|---|---|
| QB1 | tested | pass | Four dated rows with two training and two held-out observations. | The healthy split passed. A future feature date, overlapping split and empty test partition were rejected. | [Run](README.md#run) |
| QB2 | tested | pass | The fixed sign rule on the two held-out rows. | The fixture reported one correct direction out of two held-out observations. | [Run](README.md#run) |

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
- **Model and relation to code:** Availability dates are declarations, not evidence of the actual feature derivation. The fixed sign rule has no fitted model or real trading returns. No uncertainty is estimated.
- **Axiom and gap audit:** No proof or axiom audit was run. Assumptions and remaining obligations are listed below.

## 4. Defects found

| ID | Found by | Reduced reproducer | Status | Regression test |
|---|---|---|---|---|
| — | Tested controls | See Section 3 for deliberately defective fixture variants. | Controls rejected as expected. No candidate defect found in these executions. | See the named test methods in [test_case.py](test_case.py). |

## 5. Trust and residual risk

- **Trusted computing base:** CPython, standard library, operating system, fixture contents, test assertions and reviewer-supplied expected values.
- **Assumptions not checked:** The evaluator supplies dates, availability dates, binary outcome labels and the split. The fixed sign rule is given, with no learned parameters.
- **Model boundary:** Availability dates are declarations, not evidence of the actual feature derivation. The fixed sign rule has no fitted model or real trading returns. No uncertainty is estimated.
- **Remaining proof obligations:** No proof was attempted. A real backtest needs independently verified point-in-time provenance, a predeclared evaluation protocol, representative out-of-sample data, costs and appropriate uncertainty analysis.
- **Residual risks and owner:** A real backtest needs independently verified point-in-time provenance, a predeclared evaluation protocol, representative out-of-sample data, costs and appropriate uncertainty analysis. The illustrative owner and reopening triggers are stated in the decision below.
- **Decision and owner:** The illustrative evaluator accepts the scoped 1/2 fixture result and holds the future-feature control. Reopen on changes to feature construction, cutoffs, dates, rule or split.

## 6. Summary: what exactly have we established, and under which assumptions?

QB1 and QB2 were tested on a four-row synthetic fixture. One of two held-out predictions was correct, and the future-date control was rejected. The assessment relies on the supplied feature-availability dates. It provides no profitability or real-market performance claim.
