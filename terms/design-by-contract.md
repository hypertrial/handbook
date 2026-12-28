---
id: design-by-contract
term: Design by contract
family: assurance
see: [precondition, postcondition]
---
Definition: A method that specifies each operation by its preconditions, postconditions and class invariants, and assigns blame for violations to the caller or the callee.

Example: Account.withdraw requires amount > 0. A caller passing -5 breaks the precondition and is blamed, while a withdraw that leaves a larger balance than before breaks the postcondition and is the supplier's fault.
