---
id: waiver
term: Waiver
family: standards
see: [check-result, decision-owner]
standard: evidence-records#terms
---
Definition: A bounded, time-limited exception approved by an authorized owner for a waivable requirement, without changing its check result.

Example: The release owner approves a waiver for the `hosted-integration` check on v1.4.0. It is bounded to the staging tenant and expires on 2027-01-31. The check result stays `not run`, and the gate still exits nonzero.
