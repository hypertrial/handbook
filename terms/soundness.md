---
id: soundness
term: Soundness
family: assurance
see: [completeness-logic, static-analysis]
---
Definition: A property of a proof system or analyzer whose certified results, such as proofs or no-race verdicts, are always true, so it never certifies a violating artifact.

Example: A sound race detector issues a no-race verdict only when its model shows no race exists. An unsound detector that ignores reflective calls can issue that verdict while a race exists, so its silence establishes nothing.
