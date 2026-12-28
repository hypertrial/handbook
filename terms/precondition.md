---
id: precondition
term: Precondition
family: assurance
see: [postcondition, design-by-contract]
---
Definition: A condition the caller must establish before an operation runs, so that the operation's postcondition is guaranteed.

Example: The function withdraw(amount) requires 0 < amount <= balance. A call with amount 0 violates the precondition, so the guarantee about the new balance does not apply to that call.
