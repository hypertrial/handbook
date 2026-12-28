---
id: seed-corpus
term: Seed corpus
family: assurance
see: [fuzzing, coverage-guided-fuzzing]
---
Definition: A set of initial valid or representative inputs given to a fuzzer, which it mutates to reach new behavior faster than starting from random bytes.

Example: A PNG decoder fuzzer starts from 40 small PNG files covering chunk types such as IHDR, IDAT and tEXt. Mutating valid files gets past the header check, which random bytes rarely pass.
