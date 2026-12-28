---
id: proof-certificate
term: Proof certificate
family: assurance
see: [proof-assistant, trusted-base]
---
Definition: A machine-readable proof artifact, such as a proof term or resolution trace, that an independent checker replays to confirm a result without repeating the search.

Example: A SAT solver that reports unsat also emits a DRAT proof of learned clauses. A separate checker replays it and confirms the formula is unsatisfiable, so trust rests on the checker rather than the solver.
