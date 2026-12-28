---
id: weakest-precondition
term: Weakest precondition
family: assurance
see: [hoare-triple, verification-condition]
---
Definition: For a command and a postcondition, the least restrictive condition on the initial state that guarantees the command terminates in a state satisfying the postcondition.

Example: For the command x := x + 2 and postcondition x = 5, the weakest precondition is x + 2 = 5, which is x = 3. Every initial state with x = 3 leads to the postcondition, and no other initial state does.
