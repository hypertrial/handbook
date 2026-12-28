---
id: static-analysis
term: Static analysis
family: assurance
see: [abstract-interpretation, type-soundness]
---
Definition: Analysis of code, bytecode or a model without executing it, to detect defects or establish properties under a stated abstraction.

Example: A null-dereference analyzer reports that billing.py line 88 may read user.email after a lookup that can return None. The result is a finding under the analyzer's abstraction, and no test was run.
