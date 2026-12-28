---
id: breaking-change
term: Breaking change
family: standards
see: [upstream-pin, immutable-tag]
standard: release#terms
---
Definition: A change after which a previously conforming consumer may stop conforming.

Example: Renaming the make target `format-check` to `fmt-check` removes a core target, so the project publishes it as 2.0.0 rather than 1.4.0. Consumers pinned to v1.4.0 keep working until they choose to move.
