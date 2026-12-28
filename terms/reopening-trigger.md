---
id: reopening-trigger
term: Reopening trigger
family: standards
see: [release-decision-record, invalidation-trigger]
standard: release#terms
---
Definition: A condition named in a decision that requires the decision and its evidence to be reassessed when it occurs.

Example: The release decision for v1.2.0 names one reopening trigger: a change to the `orders` schema contract. When a later commit changes that contract, the decision and its evidence are reassessed before the next release.
