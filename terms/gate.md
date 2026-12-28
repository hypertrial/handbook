---
id: gate
term: Gate
family: standards
see: [required-check, check-result]
standard: make#terms
---
Definition: An automated aggregate, such as `make ci`, that passes only when every required check it runs passes.

Example: `make ci` runs build, check and verify; the type checker cannot start, so its result is `not run`, the gate exits 2 and the push is refused.
