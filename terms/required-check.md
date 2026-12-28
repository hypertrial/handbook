---
id: required-check
term: Required check
family: standards
see: [gate, check-result]
standard: continuous-integration#terms
---
Definition: A check that the project's gate must run and that must pass for the gate to pass.

Example: The gate runs `make lint`, `make typecheck` and `make test` as required checks. When `make typecheck` finds no mypy binary, its check result is `not run` and `make ci` exits nonzero, naming the check.
