---
id: oracle
term: Oracle
family: standards
see: [counterexample, known-bad-control]
standard: claims-and-evidence#terms
---
Definition: The stated rule that decides whether an observed behavior is correct.

Example: The oracle for the `sort_rows` tests states that output is non-decreasing on `key` and is a permutation of the input. A run that returns rows out of order fails the test.
