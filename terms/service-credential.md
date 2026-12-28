---
id: service-credential
term: Service credential
family: standards
see: [hosted-only-prerequisite, tracked-source]
standard: environments#terms
---
Definition: A secret or access grant that an external service requires, identified by name and never stored in tracked source.

Example: The README lists `WAREHOUSE_TOKEN` as the service credential for the staging warehouse and says to request it from the platform team. The token value itself lives only in the CI secret store.
