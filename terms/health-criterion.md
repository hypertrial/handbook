---
id: health-criterion
term: Health criterion
family: standards
see: [rollback-trigger, deployment-scope]
standard: release#terms
---
Definition: A measurable condition that a deployment must meet to continue.

Example: The rollout continues only while 5-minute p95 latency stays under 300 ms and the 5xx rate stays below 0.5 percent of requests. Both figures come from the dashboard named in the release decision record.
