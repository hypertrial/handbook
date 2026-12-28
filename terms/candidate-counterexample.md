---
id: candidate-counterexample
term: Candidate counterexample
family: standards
see: [counterexample, sat]
standard: reporting#terms
---
Definition: A satisfying model or trace that has not yet been reproduced on the claimed artifact.

Example: An SMT encoding of `apply_discount` over integers returns `sat` with a model in which `discount` exceeds `price`. Until that model is replayed through the shipped `apply_discount` function, the result is recorded as `inconclusive` and the verification claim stays open.
