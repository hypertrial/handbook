# Reproducible scientific analysis

This offline case estimates the mean of a finite synthetic population with a seeded sampling procedure and checks it against the analytically known population mean. The observations are an illustrative fixture and do not represent a study population.

## Assumed contract

- **SA1** Repeating the analysis with identical observations, seed, sample size, budget, and Python runtime produces the same estimate.
- **SA2** The estimate is finite and within the predeclared absolute tolerance of the exact finite-population mean.

The reference mean is the arithmetic mean of all four supplied values, 5.0. Each of 1,000 repetitions samples four values independently with replacement. This is a Monte Carlo calculation on a known fixture. The oracle rejects a control whose sampling frame has been restricted to the two lowest values. The tolerance is selected for this educational fixture. This exercise does not establish that a scientific model is valid or that observations generalize to an external population.

## Run

From the handbook root, with Python 3.12 or later:

```sh
python3 -m unittest discover -s examples/scientific-analysis -v
```

The [fixture](fixtures.json) records the seed, sampling budget, reference, and tolerance. Reproducibility across Python implementations or versions requires its own run because random sampling algorithms are part of the trusted environment. [Evidence and decision](report.md).

## Point-in-time analysis and recovery

The independently stated [protocol](protocol.json) splits the [versioned snapshot](snapshot.json) into two training observations and two held-out observations. Its exact reference means are 3.0 and 7.0 in arbitrary fixture units. It requires availability strictly before the observation date and data no later than the cutoff. This is a finite synthetic analysis with no fitted model. The two held-out observations support only the stated fixture mean. They cannot validate a population model or justify a general scientific conclusion. The timestamps are supplied assertions requiring independent provenance for real research.

- **SA3** A valid, nonempty split with declared point-in-time inputs matches both independent exact means within the stated absolute tolerance. Leakage and a faulty numerical value fail. An empty held-out set is inconclusive.
- **SA4** An interruption before the atomic result replacement reports an error. A retry completes the same calculation. Missing inputs and stale receipts are inconclusive, and a changed snapshot or protocol requires reassessment.

The illustrative analyst owns the decision. A successful run supports the numeric fixture claim only when the snapshot, protocol, workflow, and runtime assumptions are current. A stale or missing receipt holds the decision. [Analysis and recovery checks](test_workflow.py) exercise a valid snapshot, wrong value, future availability, empty split, interruption and retry, and changed inputs. Atomic replacement is an in-process filesystem example. It does not demonstrate power-loss durability, concurrent writers, remote storage, or crash recovery for a production pipeline.

For a reproducible interactive run, use a disposable directory and explicit paths:

```sh
python3 -c 'import sys, pathlib, tempfile; sys.path.insert(0, "examples/scientific-analysis"); from workflow import run, current_receipt; d = tempfile.TemporaryDirectory(); p = pathlib.Path(d.name) / "result.json"; s = "examples/scientific-analysis/snapshot.json"; c = "examples/scientific-analysis/protocol.json"; print(run(s, c, p)); print(current_receipt(s, c, p))'
```
