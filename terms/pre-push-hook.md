---
id: pre-push-hook
term: Pre-push hook
family: standards
see: [gate, required-check]
standard: continuous-integration#terms
---
Definition: A versioned repository hook that runs the documented local gate before a push is accepted.

Example: After `git config core.hooksPath .githooks`, the versioned `.githooks/pre-push` runs `make ci` before every push. A commit that fails lint is refused, and `git push` reports the failing check by name.
