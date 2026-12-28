---
id: assertion
term: Assertion
family: assurance
see: [runtime-assertion, invariant]
---
Definition: A boolean condition stated at a point in a program or specification, which must hold whenever execution reaches that point, however it is checked.

Example: After a batch load, `if len(batch) != expected_rows: raise LoadError(...)` stops the job when a truncated file loads, before it publishes a partial table. A bare `assert` is stripped under `python -O`.
