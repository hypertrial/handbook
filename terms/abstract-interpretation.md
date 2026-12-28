---
id: abstract-interpretation
term: Abstract interpretation
family: assurance
see: [static-analysis, soundness]
---
Definition: A theory for static analysis that computes over-approximations of program behavior by running the program over abstract values, such as intervals, instead of concrete ones.

Example: Interval analysis of "i = 0; while i < n: i = i + 1" with n in [1, 10] concludes that i lies in [0, 10] at the loop head. The real values are a subset of that interval, so a bound that holds on [0, 10] holds for every run.
