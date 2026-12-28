---
id: reader
term: Reader
family: standards
see: [source, record, field, snapshot]
standard: terminology#setting-up
---
Definition: A program that turns one source file into rows.

Example: The reader `read_boardings.py` turns `boardings_2026-03.csv` into 59,520 rows, one per stop and hour (80 stops × 744 hours), with the fields `stop_id`, `hour` and `boardings`.
