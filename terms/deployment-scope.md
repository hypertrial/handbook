---
id: deployment-scope
term: Deployment scope
family: standards
see: [health-criterion, rollback-trigger]
standard: release#terms
---
Definition: The environments, regions, tenants or traffic share a deployment covers.

Example: The deployment scope for the v3.1.0 rollout covers the eu-west-1 region and 10 percent of traffic in the tenant group `pilot`. It excludes the US region until the health criteria hold for 48 hours.
