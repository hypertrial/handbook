---
id: tracked-source
term: Tracked source
family: standards
see: [generated-output, root-entry-point]
standard: repository-layout#terms
---
Definition: Files under version control that a build, check or reader needs to reproduce the artifact.

Example: `src/`, `tests/`, `pyproject.toml` and `uv.lock` are tracked source for the pricing package, because a fresh clone needs each one to rebuild and check the wheel. `dist/` is not tracked source.
