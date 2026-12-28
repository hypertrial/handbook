---
id: refinement
term: Refinement
family: assurance
see: [formal-verification, trusted-base]
---
Definition: A relation showing that every behavior of a concrete implementation or model corresponds to a behavior the abstract specification allows, so the specification's properties hold for it.

Example: A proof shows that every response of a Go key-value store, which uses a hash map and a write-ahead log, matches some behavior the set-of-pairs model allows. Because each store behavior corresponds to an allowed model behavior, the model's read-after-write property holds for the store under the stated simulation relation.
