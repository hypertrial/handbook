---
id: noninterference
term: Noninterference
family: assurance
see: [property, specification]
---
Definition: An information-flow property stating that changes to high-security inputs never change the low-security outputs an observer can see.

Example: A program that returns low_out = f(low_in) and writes a secret only to high_out satisfies noninterference. A program that returns low_out = low_in + secret does not, because an observer can detect changes to the secret.
