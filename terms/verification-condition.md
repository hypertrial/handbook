---
id: verification-condition
term: Verification condition
family: assurance
see: [weakest-precondition, validity]
---
Definition: A logical formula, generated from code and its annotations, whose validity implies that the code meets its specification.

Example: For {x >= 0} y := x + 1 {y >= 1}, the verification condition is x >= 0 implies x + 1 >= 1. A solver reports it valid over the integers, so the triple holds for every integer x.
