---
id: check-result
term: Check result
family: standards
see: [requirement-status, gate]
standard: claims-and-evidence#terms
---
Definition: The outcome of one run of a check: pass, fail, error, inconclusive or not run.

Example: The run of `make typecheck` at commit 4b7e1d0c9a2f58e6b3d1a04c7f9e2d8a51c36b07 ends with the check result `inconclusive`, because mypy hit its 600-second timeout. The requirement stays unsatisfied and the gate exits nonzero.
