---
id: applicable-capability
term: Applicable capability
family: standards
see: [core-target, documented-equivalent]
standard: make#terms
---
Definition: A capability the project depends on for its declared work, so its command is required.

Example: A project with typed Python sources declares type checking as an applicable capability, so `make typecheck` is required and a missing mypy binary fails `make ci`. A project with no typed sources records that exclusion and its reason in the README.
