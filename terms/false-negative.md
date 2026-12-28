---
id: false-negative
term: False negative
family: assurance
see: [false-positive, oracle]
---
Definition: A check result that reports no violation when the artifact actually violates the property.

Example: A secret scanner passes a commit that builds an access key from two concatenated string literals, so the key reaches the repository. The miss is a false negative for the secret-leak property.
