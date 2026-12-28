---
id: validity
term: Validity
family: assurance
see: [satisfiability, sat]
---
Definition: The property of a formula that it is true under every assignment of values to its variables, equivalently that its negation is unsatisfiable.

Example: The formula p or not p is valid, since it holds for both values of p. To check that a property P is valid, a solver checks not P: an unsat answer establishes P under the encoding.
