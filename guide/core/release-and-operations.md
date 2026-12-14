# Release and operational assurance

← [Handbook index](../index.md)

## Summary and when to use

A release decision connects the evidence to a specific build, configuration, environment, and operating plan. Use this workflow for deployments, dependency upgrades, configuration changes, and changes to traffic or capacity.

## Workflow

1. Identify the artifact revision, build and dependency provenance, target environment, configuration, migration, and evidence relevant to the change. Identify gaps in that chain.
2. Confirm acceptance criteria with the decision owner. Review test outcomes, outstanding defects, security findings, and assumptions. Assign residual risks with owners and review dates.
3. Define rollout and rollback steps, prerequisites, and observations that trigger a pause or rollback. Include data migration compatibility and recovery exercises when relevant.
4. Record the decision, approver, scope, and time. Monitor the actual deployment for the agreed outcomes and operational signals. Investigate deviations and preserve evidence.
5. Reopen the decision when the artifact, workload, environment, or an assumption changes. Feed incidents and new requirements into [change control](change-and-retirement.md).

## Worked example

For hypothetical R1, a release owner links the capacity-three integration results and configuration to the build intended for deployment. A staged rollout watches rejected submissions and queue depth. If rejections exceed an agreed threshold or ordering errors occur, the owner pauses rollout and follows the documented rollback procedure after checking whether the previous version accepts the current data. The threshold is a local decision requiring a measured baseline, and this example does not assert a deployment took place.

The [queue migration release case](../../examples/queue-migration-release/README.md) exercises a rollout decision and a later rollback request on concrete snapshots. Compare the evidence recorded for the original candidate with the evidence collected after a version 2 write.

## Evidence limits

A successful check on one build or environment does not establish behavior of another. Monitoring can detect observed incidents but cannot establish that none will occur. Identify missing provenance, sample periods, deployment differences, and unchecked recovery paths in the [assurance report](../../templates/assurance-report.md).

## References

[NIST SP 800-218, SSDF v1.1](https://csrc.nist.gov/pubs/sp/800/218/final) recommends secure development practices for the software lifecycle. [NASA-STD-8739.8B](https://standards.nasa.gov/standard/nasa/nasa-std-87398) describes NASA lifecycle assurance scope. This workflow is illustrative and does not establish compliance.
