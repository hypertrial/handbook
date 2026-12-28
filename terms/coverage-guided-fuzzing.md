---
id: coverage-guided-fuzzing
term: Coverage-guided fuzzing
family: assurance
see: [fuzzing, seed-corpus]
---
Definition: Fuzzing that keeps and mutates inputs reaching new code coverage, steering the search toward program behavior not yet exercised.

Example: An input that is the first to reach the error branch of a checksum function is saved to the corpus and mutated further. An input that reaches only already-seen branches is discarded.
