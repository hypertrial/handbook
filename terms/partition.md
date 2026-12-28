---
id: partition
term: Partition
family: data
see: [compaction, time-travel, backfill]
---
Definition: A subset of a table's rows stored together by the value or range of a column, such as a load date, so queries and writes can touch one part.

Example: `payments` is partitioned by `load_date`, so a backfill of 2026-12-27 replaces only that partition's 15,902 rows instead of the table's 1,204,551.
