---
id: dependency-pin
term: Dependency pin
family: standards
see: [declared-platform, invalidation-trigger]
standard: environments#terms
---
Definition: An exact version or a committed lock file that fixes a dependency used by a check.

Example: `uv.lock` is committed and pins ruff to 0.6.9 and mypy to 1.11.2. A pull request that bumps mypy changes the lock file, names the new version and invalidates the typecheck evidence.
