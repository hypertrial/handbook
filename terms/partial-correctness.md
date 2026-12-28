---
id: partial-correctness
term: Partial correctness
family: assurance
see: [total-correctness, termination]
---
Definition: The property that if a program starts in a state satisfying its precondition and terminates, its final state satisfies its postcondition.

Example: A binary search proved partially correct returns a correct index whenever it returns. A version that loops forever on some input still satisfies this property, so termination needs a separate proof.
