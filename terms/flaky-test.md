---
id: flaky-test
term: Flaky test
family: assurance
see: [reproducibility, seed]
---
Definition: A test whose result varies across runs on the same code and inputs, because of timing, test ordering, shared state or other uncontrolled factors.

Example: A test waits for a background worker with time.sleep(0.1) and then asserts the job is done. It passes on a laptop and fails on a loaded CI runner, so it is flaky until the sleep is replaced by a condition check.
