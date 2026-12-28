---
id: ghost-code
term: Ghost code
family: assurance
see: [loop-invariant, specification]
---
Definition: Specification-only variables, functions or assignments added for proofs, erased before execution so that they do not change runtime behavior.

Example: A verified queue keeps a ghost variable holding the abstract sequence of elements, updated alongside the real array on each enqueue. The compiled program omits it, so it costs nothing at runtime, but the proof refers to it.
