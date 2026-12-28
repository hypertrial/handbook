---
id: false-positive
term: False positive
family: assurance
see: [false-negative, oracle]
---
Definition: A check result that reports a violation when the artifact actually satisfies the property.

Example: A secret scanner flags the string "changeme" in a test fixture as a hard-coded password. The value is a placeholder that no system accepts, so the alert is a false positive for the secret-leak property.
