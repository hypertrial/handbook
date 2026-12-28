---
id: compaction
term: Compaction
family: data
see: [partition, time-travel]
---
Definition: The rewriting of many small data files into fewer, larger files without changing the logical contents of the table.

Example: After 1,440 minute-level writes left 1,440 files of 2 MB each in `events` for 2026-12-27, `OPTIMIZE events WHERE load_date = '2026-12-27'` rewrites them as 6 files of 480 MB each, and the row count stays at 9,214,006.
