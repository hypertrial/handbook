---
id: core-target
term: Core target
family: standards
see: [extension, documented-equivalent]
standard: make#terms
---
Definition: One of the twelve command names in the Commands table.

Example: A Makefile at the root of a Python project defines `make test` as pytest and `make format-check` as `ruff format --check`. Both names are core targets, so the project keeps each one under its contract in every release.
