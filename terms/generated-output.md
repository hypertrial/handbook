---
id: generated-output
term: Generated output
family: standards
see: [disposable-output, tracked-source]
standard: repository-layout#terms
---
Definition: Files that a command produces from tracked source and that the repository does not treat as source.

Example: `make build` writes the wheel and its checksum file to `dist/`. The layout table lists `dist/` as generated output, `.gitignore` excludes it, and nobody edits it by hand.
