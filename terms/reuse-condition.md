---
id: reuse-condition
term: Reuse condition
family: standards
see: [evidence-record, invalidation-trigger]
standard: evidence-records#terms
---
Definition: The set of matches that must hold before a record may be reused.

Example: A typecheck evidence record for commit 4b7e1d0c9a2f58e6b3d1a04c7f9e2d8a51c36b07 may be reused only for that same commit, and only if mypy 1.11.2, Python 3.12, the linux-x86_64 platform, the `mypy.ini` hash, and the contracts and inputs all match. A later commit gets a rerun.
