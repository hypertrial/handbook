---
id: counterexample
term: Counterexample
family: standards
see: [oracle, candidate-counterexample]
standard: claims-and-evidence#terms
---
Definition: An input, execution or solver model that violates a property under the stated oracle and correspondence to the artifact.

Example: The input `amount="-0.01"` makes `parse_amount` return -0.01. That violates the non-negative property under the stated oracle, and the failing case is reproduced on the artifact at commit 4b7e1d0c9a2f58e6b3d1a04c7f9e2d8a51c36b07.
