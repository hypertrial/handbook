---
id: invariant
term: Invariant
family: standards
see: [property, model-checking]
standard: claims-and-evidence#terms
---
Definition: A property that must hold in every reachable state or at every step of an execution.

Example: The ledger invariant that total debits equal total credits must hold after every transaction. A bounded model checker run explores each reachable balance state up to depth 12 and reports any state that breaks it.
