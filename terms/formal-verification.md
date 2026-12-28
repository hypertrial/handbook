---
id: formal-verification
term: Formal verification
family: standards
see: [bounded-model-checking, proof-certificate, model-checking]
standard: claims-and-evidence#terms
---
Definition: Evidence from a solver, model checker or proof checker that evaluates a formally stated property under stated semantics and assumptions, and bounds where the method is bounded.

Example: A bounded model checker run of the `queue` module at depth 12 shows that the queue never holds more items than its capacity. The verification claim is recorded as bounded model-checked to depth 12, not as a proof for all executions.
