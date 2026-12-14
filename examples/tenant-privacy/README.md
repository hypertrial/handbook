# Tenant read and audit case

This offline case checks a synthetic in-memory store with one record each for two tenants. The actor's tenant is an independently supplied trusted input. The [report](report.md) states the test results and scope.

## Assumed requirements

| ID | Property | Oracle |
|---|---|---|
| TP1 | An actor can read its tenant's existing record. | Compare the returned payload for one owned record per tenant. |
| TP2 | An actor cannot read the other tenant's record, and a missing record yields no payload. | Assert `None` for both cross-tenant directions and one missing record. |
| TP3 | Each read is logged with actor tenant, target tenant, record ID, and outcome, without copying either synthetic payload. | Compare event keys, decisions, and serialized audit records. |

```sh
python3 -m unittest discover -s examples/tenant-privacy -v
```

The same oracle is exercised against deliberate controls that remove the tenant boundary or insert the payload into the audit record. Tenant names and record IDs are included in the audit events and require their own classification in an actual deployment. Authentication, role permissions, record enumeration, storage, other operations, and external log processors are outside this case. The service owner owns access decisions and the privacy owner reviews audit retention and access.
