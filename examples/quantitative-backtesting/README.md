# Point-in-time quantitative backtest

This offline case evaluates a fixed sign rule on synthetic dated observations after checking their declared feature-availability dates. The rule uses no fitted parameters and the synthetic outcome is a direction, not a financial return.

## Assumed contract

- **QB1** Training observations end before the test period begins, and both partitions are nonempty. Each observation date is unique, and every feature is declared available strictly before its observation date.
- **QB2** The reported held-out count and number correct use only test-period rows. The fixed prediction equals the feature sign.

An evaluator independently supplies the observation dates, availability dates, and the split. These fields are assertions by the fixture owner. The check cannot establish whether a feature was actually derived from future information. No transaction costs, fitting process, uncertainty estimate, or performance claim for trading is included.

## Run

From the handbook root, with Python 3.12 or later:

```sh
python3 -m unittest discover -s examples/quantitative-backtesting -v
```

Two training and two held-out rows produce one correct prediction out of two. A control moves the last feature's availability beyond its observation date, and the same assessment rejects the run. [Evidence and decision](report.md).
