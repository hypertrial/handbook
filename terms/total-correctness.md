---
id: total-correctness
term: Total correctness
family: assurance
see: [partial-correctness, termination]
---
Definition: The property that a program, started in a state satisfying its precondition, always terminates and its final state satisfies its postcondition.

Example: Total correctness for binary search over a sorted array needs a variant such as hi - lo, a natural number that decreases on each iteration. That decrease proves the loop terminates, which partial correctness does not establish.
