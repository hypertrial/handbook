---
id: linearizability
term: Linearizability
family: assurance
see: [safety-property, data-race]
---
Definition: A correctness condition for concurrent objects requiring each operation to appear to take effect atomically at one point between its invocation and response, consistent with a sequential specification.

Example: If push(1) completes before pop() is invoked, a pop that returns empty is not linearizable, because pop must return 1 unless another operation removed it first.
