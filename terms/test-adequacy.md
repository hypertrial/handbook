---
id: test-adequacy
term: Test adequacy
family: assurance
see: [mutation-score, statement-coverage]
---
Definition: The degree to which a test suite can detect the faults that matter for an artifact, which coverage alone does not measure.

Example: A parser module has 95 percent statement coverage, yet its suite kills only 40 percent of injected mutants. Coverage is high while adequacy is low, so the suite would miss most of the injected faults.
