---
id: symbolic-execution
term: Symbolic execution
family: assurance
see: [path-condition, sat]
---
Definition: A program analysis that runs code on symbolic inputs and tracks each path as a path condition over those inputs, so one run covers many concrete inputs.

Example: For "if x * 2 == 10: error()", symbolic execution finds the error path with path condition x * 2 == 10. A solver returns x = 5, and replaying x = 5 on the real program reproduces the error.
