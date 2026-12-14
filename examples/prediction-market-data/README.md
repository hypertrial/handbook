# Point-in-time prediction market data

This offline case checks a synthetic resolution dataset against a supplied source-partition inventory, expected identities and resolutions, and an availability cutoff. No records refer to real markets or providers.

## Assumed contract

- **PM1** Every required source partition is present, with no unexpected partition, and each record has a unique identity.
- **PM2** Each resolution was available at or before the declared UTC cutoff. The observed identity-to-resolution map equals the independently supplied expected map.

The data steward owns the source inventory, expected resolutions, and cutoff. A complete inventory is a caller assumption. `available_at` is the time the resolution evidence became available to this consumer. The fixture uses second-precision UTC timestamps and two partitions. Production evidence would need authenticated provider provenance and an independent assessment of inventory completeness.

## Run

From the handbook root, with Python 3.12 or later:

```sh
python3 -m unittest discover -s examples/prediction-market-data -v
```

The same assessment function accepts both fixture partitions and rejects a missing partition, duplicate identity, and a resolution whose availability is one second after the cutoff. [Evidence and decision](report.md).
