---
id: fuzzing
term: Fuzzing
family: assurance
see: [fuzzing-harness, coverage-guided-fuzzing]
---
Definition: A testing method that runs a program on many generated or mutated inputs and reports crashes, hangs or violations of a stated oracle.

Example: A campaign runs a JSON parser for 24 hours on 8 cores and reports 3 crashes, all on nesting deeper than 512 levels. The report records the seed, the 24-hour budget and the oracle "no crash and no hang over 2 seconds".
