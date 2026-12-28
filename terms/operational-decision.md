---
id: operational-decision
term: Operational decision
family: standards
see: [release-decision-record, decision-owner]
standard: release#terms
---
Definition: The decision to proceed, hold or reject a release or deployment, taken by the decision owner.

Example: The decision owner for the pricing service records `hold` for the v2.3.0 rollout after the p95 latency health criterion fails in the canary. The gate was green, but the decision follows the recorded results, not the gate alone.
