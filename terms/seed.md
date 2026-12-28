---
id: seed
term: Seed
family: assurance
see: [reproducibility, property-based-testing]
---
Definition: The initial value of a pseudorandom number generator, which fixes the sequence it produces so that a random run can be repeated.

Example: Calling `random.seed(42)` before generating 1,000 test orders yields the same orders on every run. A failure reported with seed 42 can be replayed exactly on another machine running the same Python version.
