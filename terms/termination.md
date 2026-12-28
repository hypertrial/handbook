---
id: termination
term: Termination
family: assurance
see: [total-correctness, liveness-property]
---
Definition: The property that every execution, started from a state meeting the precondition, reaches its end after finitely many steps.

Example: The loop "while hi - lo > 1" that sets hi or lo to the midpoint must terminate, because hi - lo is a natural number that strictly decreases each step. This is a termination proof by a decreasing variant.
