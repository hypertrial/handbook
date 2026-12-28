---
id: reproducibility
term: Reproducibility
family: assurance
see: [seed, flaky-test]
---
Definition: The property that rerunning a stated procedure on the same artifact, inputs, configuration, seeds and environment gives the same results.

Example: A report lists commit a1b2c3d, Python 3.12.4, the locked dependency file, seed 42 and the command make test. A second engineer reruns that command on the commit and gets the same 1,204 passing tests.
