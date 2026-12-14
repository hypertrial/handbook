# Assurance report for reproducible scientific analysis

## 1. Component

- **Artifact:** Working tree based on commit `2a862d1a06a2c10bf12492a0aafe31721717af82`. The source and fixture fingerprints are SHA-256.
  - `case.py`: `7aa5aad08bc58a932060f116cceb1f95beee3ad275a0414cc832766a2045b22d`
  - `fixtures.json`: `2be097d1ea2dbc153b892ed530c30f72d7d097bb86673caa8a2f3db3905c914a`
  - `protocol.json`: `5656e7132b2ed1ac94538ea5f18eb45f36d5a0545b1886a9ede7f951100a9a2c`
  - `snapshot.json`: `91cea799145f00b8209b342aa1fd66a441b7f159d43212f95ef6a6a40f95489f`
  - `test_case.py`: `b49f9bbfaa306e35f54b355d70dc07bac7b4b261902e8a143dffa86d47cd2f40`
  - `test_workflow.py`: `3f2d5659e5465ae9804ef363097f8a5c6446ab14c30a96daf71e32ca61128106`
  - `workflow.py`: `2fdd71d62a922ddb09133c53126a45c01477ff3bac26d1d32a5b54d73c677feb`
- **Language, toolchain, and versions:** CPython 3.14.10, standard library, macOS 27.2.1 arm64. Ruff 0.14.10 and mypy 1.19.1 were used for static checks.
- **What it does:** Reproduces a seeded Monte Carlo estimate of a finite synthetic population mean.
- **Out of scope:** External scientific populations, model calibration and cross-runtime reproducibility.

## 2. Specification

The [case contract](README.md#assumed-contract) is an assumed specification for this illustrative fixture.

| ID | Property | Kind | Source |
|---|---|---|---|
| SA1 | Repeating the analysis with identical observations, seed, sample size, budget, and Python runtime produces the same estimate. | functional | Assumed fixture contract |
| SA3 | Point-in-time split means match independent expectations and leakage is rejected. | functional | Assumed fixture protocol |
| SA4 | Missing, interrupted and stale executions cannot satisfy the decision, and retry can recover. | functional | Assumed fixture protocol |
| SA2 | The estimate is finite and within the predeclared absolute tolerance of the exact finite-population mean. | functional | Assumed fixture contract |

- **Representation invariants:** The sample frame is nonempty and finite, with positive draw count and repetition budget.
- **Environmental assumptions:** The four values form the entire synthetic finite population. Each draw uses CPython random choice with replacement. The fixture owner supplies the tolerance and reference.
- **Vacuity check:** The population contains four finite values and the sampler performs 4,000 draws per run. The restricted sampling frame fails the same acceptance oracle.

## 3. Evidence

The following results use `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s examples/scientific-analysis -v` on the environment above. Outcome was 8 tests passed, zero skipped. Each row covers the stated concrete executions. All control outcomes below are expected rejections.

| Property | Evidence kind | Outcome | Bounds / budget | Oracle or theorem | Reproduce with |
|---|---|---|---|---|---|
| SA1 | tested | pass | Seed 1129, 1,000 repetitions and four draws per repetition on CPython 3.14.10. | Two runs returned the same value, 5.0605. | [Run](README.md#run) |
| SA2 | tested | pass | One four-value population and one biased two-value sampling frame. | 5.0605 was within 0.15 of reference 5.0. The restricted-frame control returned 3.0295 and was rejected. | [Run](README.md#run) |
| SA3 | tested | pass | Four dated synthetic observations and exact expected means 3.0 and 7.0. | The healthy split matched; wrong value and future availability failed; empty held-out data was inconclusive. | [Run](README.md#run) |
| SA4 | tested | pass | One simulated interruption, two retry runs, missing input, and changed snapshot, protocol and runtime. | Interruption returned error with no receipt, retry passed, and missing or stale evidence returned inconclusive. | [Run](README.md#run) |

### Tested and fuzzed behavior

- **Test suite and oracle:** 8 deterministic unittest methods use the supplied expected values and assertions. Coverage and mutation score were not measured. Seed 1129 is used for the fixed 1,000-repetition sampling experiment.
- **Property-based tests:** Not run. No generator, generated-case count, filter, or discard rate applies.
- **Fuzzing:** Not run. No fuzz harness, campaign budget, corpus, coverage, or crash count applies.
- **Skipped, expected-failing, or flaky tests:** None were reported in the recorded run. Flakiness was not investigated through repeated campaigns.

### Statically checked behavior

- **Type system and known holes:** Mypy 1.19.1 with `--check-untyped-defs` passed for this case. The case uses unannotated functions, whose parameters and returns can be treated as `Any`. This check does not establish the case properties.
- **Static analyzers:** Ruff 0.14.10 `check --target-version py312 --no-cache` passed for this case. Ruff is a configurable lint analyzer and provides no soundness guarantee for these functional properties.

### Proved or model-checked properties

- **Tool and version; partial or total correctness:** No proof or model checker was run. Neither partial nor total correctness is established by proof.
- **Exact theorem statements or contracts:** No theorem was checked. The assumed concrete properties are in Section 2.
- **Model and relation to code:** The reference is the arithmetic mean of the declared finite population. This is a numerical reproduction example rather than a validation of a real study or its statistical assumptions.
- **Axiom and gap audit:** No proof or axiom audit was run. Assumptions and remaining obligations are listed below.

## 4. Defects found

| ID | Found by | Reduced reproducer | Status | Regression test |
|---|---|---|---|---|
| — | Tested controls | See Section 3 for deliberately defective fixture variants. | Controls rejected as expected. No candidate defect found in these executions. | See the named test methods in [test_case.py](test_case.py). |

## 5. Trust and residual risk

- **Trusted computing base:** CPython, standard library, operating system, fixture contents, test assertions and reviewer-supplied expected values.
- **Assumptions not checked:** The four values form the entire synthetic finite population. Each draw uses CPython random choice with replacement. The fixture owner supplies the tolerance and reference.
- **Model boundary:** The reference is the arithmetic mean of the declared finite population. This is a numerical reproduction example rather than a validation of a real study or its statistical assumptions.
- **Remaining proof obligations:** No proof was attempted. External use needs evidence of sampling design, data quality, calibration, applicable uncertainty, scientific model validity and reproducibility on target runtimes.
- **Residual risks and owner:** External use needs evidence of sampling design, data quality, calibration, applicable uncertainty, scientific model validity and reproducibility on target runtimes. The illustrative owner and reopening triggers are stated in the decision below.
- **Decision and owner:** The illustrative analyst accepts the healthy estimate within the fixture tolerance and holds the biased sampling control. Reopen on changes to observations, seed, budget, interpreter, reference or tolerance.

## 6. Summary: what exactly have we established, and under which assumptions?

SA1 and SA2 were tested with seed 1129 and 1,000 repetitions. The repeated healthy estimate was 5.0605 against reference 5.0, and a biased sampling-frame control was rejected. The observation relies on CPython 3.14.10 and the synthetic finite population. It does not validate scientific conclusions for an external population.

## Assurance case for the computational workflow

**Claim and scope.** SA3 and SA4 concern a versioned four-row synthetic snapshot, the checked-in protocol, and the workflow bytes fingerprinted above. The intended decision is whether the two split means equal their independently supplied values under the stated cutoff and availability rules.

**Argument and evidence.** The fixed references 3.0 and 7.0 are arithmetic means calculated from the supplied 2, 4 and 6, 8 observations. Comparing the implementation outputs with those independent values checks the computation for this fixture. Tests also exercise leakage, a changed value, an empty held-out set, interruption, repeat retry, missing inputs and stale receipts. The eight recorded tests, expected and observed outcomes, and bounds are listed in Section 3.

**Assumptions and counterevidence.** The fixture owner supplies correct timestamps, split, expected values, and an appropriate protocol. The model has no fitted parameters and no evidence that these artificial observations represent any scientific population. One held-out datum with a future availability date and a modified numerical value are rejected. The missing and empty cases are inconclusive and do not satisfy SA3. The test simulates interruption immediately before replacement; it does not establish power-loss durability or concurrent-writer safety.

**Decision.** The illustrative analyst may proceed with a statement about these two fixture means after current checks pass. Hold for stale, missing, failed or inconclusive evidence. Reopen when the snapshot, protocol, workflow, runtime, intended population or availability assumptions change. Model validity, uncertainty, and conclusions about external data require separately collected evidence.

The handbook maintainer approved the case for this instructional scope on 2026-11-29. Under the assumed model of 4,000 independent uniform draws from the four fixture values, the exact probability of a mean more than `0.15` away from `5.0` is about `0.00213%`. The calculation writes each draw as `2 + 2(B₁ + 2B₂)`, with two independent fair bits, and sums the tails of the resulting weighted sum of two binomial counts. The biased control returned `3.0295`, outside the tolerance. The [review record](../../guide/review-record.md#maintainer-decisions-on-the-priority-cases) records the assessed revision and replay.
