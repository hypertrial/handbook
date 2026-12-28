---
id: sat
term: SAT
family: assurance
see: [smt, satisfiability]
---
Definition: The decision problem of whether some assignment of true or false to the Boolean variables of a propositional formula makes the formula true.

Example: The formula (p or q) and (not p or r) and (not q or not r) is satisfied by p true, q false and r true. A SAT solver returns that assignment as its model, which can be checked by evaluating each clause.
