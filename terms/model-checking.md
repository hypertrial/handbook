---
id: model-checking
term: Model checking
family: assurance
see: [bounded-model-checking, state-space-explosion]
---
Definition: An automated method that exhaustively explores all reachable states of a finite model of a system to decide whether a temporal property holds.

Example: A TLC run on a TLA+ model of two-phase commit with three nodes finds no reachable state with two nodes committed to different values. That result concerns the model, not the Java implementation.
