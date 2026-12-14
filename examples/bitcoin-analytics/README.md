# Synthetic chain reorganization

This offline case replays a reorganization from one declared synthetic chain tip to a higher-work replacement and reconciles event identities and their values. The fixture has no real blockchain data, consensus validation, network, or node.

## Assumed contract

- **BTC1** The replacement path has a common genesis, valid parent links and greater summed positive synthetic work than the previous path.
- **BTC2** Replay removes the detached branch's events and applies the attached branch's events. Its final event map equals a clean rebuild at the same tip.
- **BTC3** Reconciliation checks the complete expected event map and its total, and rejects an orphan event that remains after the reorganization.

The data owner supplies the blocks, selected tips and expected map. Each event ID is unique on the resulting chain. Work is an illustrative positive integer with no relation to Bitcoin proof-of-work calculation. Both selected paths are explicitly supplied. This case does not discover a best tip across competing candidates or validate real blocks.

## Run

From the handbook root, with Python 3.12 or later:

```sh
python3 -m unittest discover -s examples/bitcoin-analytics -v
```

The initial path contains `tx-1` and `orphan`. The replacement retains `tx-1`, detaches `orphan`, and adds `tx-2` and `tx-3`. The expected final total is 12. The same reconciliation function rejects a control with the orphan event still present. [Evidence and decision](report.md).
