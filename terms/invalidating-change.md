---
id: invalidating-change
term: Invalidating change
family: standards
see: [invalidation-trigger, reuse-condition]
standard: version-control#terms
---
Definition: A change that stops one or more evidence records from matching their artifact revision, contract, dependency, configuration or tool versions.

Example: Bumping ruff from 0.6.9 to 0.7.0 in `uv.lock` is an invalidating change. Each evidence record that cites 0.6.9 no longer matches its tool version, so the lint evidence must be rerun before reuse.
