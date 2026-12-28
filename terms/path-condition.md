---
id: path-condition
term: Path condition
family: assurance
see: [symbolic-execution, satisfiability]
---
Definition: The conjunction of branch conditions collected along one execution path in symbolic execution, satisfiable exactly when that path is feasible.

Example: After taking "if x > 0" and then not taking "if y == x", the path condition is x > 0 and y != x. A solver returns x = 1 and y = 2 as an input that drives execution down this path.
