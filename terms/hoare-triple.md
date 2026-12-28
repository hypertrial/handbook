---
id: hoare-triple
term: Hoare triple
family: assurance
see: [partial-correctness, weakest-precondition]
---
Definition: A statement {P} C {Q} that whenever precondition P holds before command C and C terminates, postcondition Q holds afterward.

Example: The triple {x = 3} x := x + 2 {x = 5} is valid. It says nothing about a run of C that never terminates, so it states a partial-correctness claim.
