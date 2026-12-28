---
id: schema-drift
term: Schema drift
family: data
see: [schema-evolution, data-contract, schema]
---
Definition: An unplanned change in an upstream feed's schema, such as a renamed, retyped or removed column, that breaks or silently alters downstream loads.

Example: The vendor's nightly CSV renames `cust_id` to `customer_id` and changes `txn_date` from `20261201` to `01/12/2026`; the loader's `TRY_CAST` silently reads 3,120 of these dates as 12 January or as NULL, and the run does not fail.
