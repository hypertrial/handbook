---
id: separation-logic
term: Separation logic
family: assurance
see: [hoare-triple, weakest-precondition]
---
Definition: A program logic that describes heap memory with a separating conjunction, so assertions about disjoint memory regions combine without interfering.

Example: The assertion "p |-> 1 * q |-> 2" says that p and q are distinct cells holding 1 and 2. The frame rule lets a proof that a write to p leaves q unchanged reuse q's contents without reproving them.
