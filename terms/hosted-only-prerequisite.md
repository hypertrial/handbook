---
id: hosted-only-prerequisite
term: Hosted-only prerequisite
family: standards
see: [service-credential, required-check]
standard: continuous-integration#terms
---
Definition: A runner, secret, service, hardware or permission that exists only in hosted CI.

Example: The `integration` job needs a Postgres service container and the secret `WAREHOUSE_TOKEN`. The README lists both under hosted-only prerequisites, and a local run records the `integration` check as `not run`.
