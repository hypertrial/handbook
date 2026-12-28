---
id: disposable-output
term: Disposable output
family: standards
see: [generated-output, core-target]
standard: make#terms
---
Definition: A file or directory that a command may create and that `make clean` may remove, as documented.

Example: `make build` writes a wheel to `dist/` and a coverage report to `htmlcov/`. The README lists both as disposable outputs, so `make clean` removes them and leaves `src/` and the committed `evidence/` directory untouched.
