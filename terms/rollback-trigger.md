---
id: rollback-trigger
term: Rollback trigger
family: standards
see: [health-criterion, reopening-trigger]
standard: release#terms
---
Definition: A measurable condition that starts a rollback.

Example: When the 5xx rate exceeds 1 percent for 10 consecutive minutes, the release owner starts the rollback to v3.0.4 and records the time in the release decision record.
