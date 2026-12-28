---
id: fuzzing-harness
term: Fuzzing harness
family: assurance
see: [fuzzing, oracle]
---
Definition: The code that connects a fuzzer to a target, turning raw input bytes into calls on the target and checking results against an oracle.

Example: A URL parser harness takes the fuzzer's byte array, decodes it as UTF-8, calls parse_url, and asserts that the only exception raised on bad input is ValueError. Any other exception is reported as a crash.
