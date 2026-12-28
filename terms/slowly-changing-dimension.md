---
id: slowly-changing-dimension
term: Slowly changing dimension
family: data
see: [grain, primary-key, change-data-capture, incremental-model]
---
Definition: A dimension whose attribute values change over time, with each change handled by a policy that overwrites or versions history.

Example: In type 2 handling, `dim_customer` keeps `customer_sk` 101 with `city` 'Leeds' valid from 2025-03-01 to 2026-06-14 and adds `customer_sk` 4402 with `city` 'York' valid from 2026-06-14 with no end date, so 2025 orders still join to Leeds.
