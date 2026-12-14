# Supplier evidence and operational decisions

[Handbook index](../index.md) · [Release and operations](release-and-operations.md) · [Change control](change-and-retirement.md)

Use this workflow when a release depends on a supplier, a data migration, or operational evidence that can become stale. The decision owner records evidence, exceptions and conditions for reassessment in the [assurance case](assurance-cases.md).

## Workflow

1. **Set the requirement and evidence request.** Identify the component, version, intended use, deployment environment and affected properties. Agree with the supplier on artifact identities, dependency inventory, provenance, vulnerability notification, support period and relevant test or assessment results.
2. **Assess what was supplied.** Match artifact digests to the candidate and establish the provenance source and trust mechanism. An inventory describes reported components. It does not alone establish completeness, authenticity, or absence of vulnerabilities. Check test scope, environment, date, exclusions, and whether the evidence covers the installed configuration.
3. **Track freshness and exceptions.** Associate each claim with its evidence revision, owner and review trigger. A requirement, component, dependency, environment, vulnerability or workload change can invalidate evidence before its nominal review date. If a decision owner accepts an exception, record the affected claim, reason, impact, compensating control, owner, expiry and re-evaluation trigger.
4. **Plan migration and release.** State old and new schema compatibility, ordering, backfill and replay semantics, recovery point, rollout observations and rollback constraints. Reconcile identities and state rather than relying only on record counts. Check the previous version can interpret current data before rollback. Tie each check to the actual build and configuration.
5. **Operate and reopen.** Monitor agreed signals, preserve incident evidence and assign investigation. Reopen the decision when the observations violate an assumption or trigger. Track remediation to a new artifact and decision, preserving the old record.
6. **Exercise recovery.** Define a controlled drill scope, target recovery point and time, dependencies, participants and success oracle. Record the actual restored state and elapsed time, failures, cleanup and owners. A single drill provides evidence for that setup and run.

## Worked example

A hypothetical queue service changes its event schema to add source region. The product owner approves the requirement and the data owner selects the version-1 default. A supplier provides a dependency list and a claimed build digest. The release owner compares the digest with the candidate, records the supplier report's exclusions, and requests updated provenance before accepting that part of the case.

The migration owner plans a replayable backfill and checks that old readers tolerate version 2. The synthetic [data case](../../examples/data-assurance/README.md) demonstrates identity reconciliation, duplicate handling and quarantine. Its in-memory observations do not establish compatibility of this service's database or readers. Until integration evidence is collected, the release owner defers deployment.

After a hypothetical staged rollout, a missing identity triggers an incident. The operator pauses the rollout and preserves the source and target IDs. The migration owner checks whether rollback can read the current data and whether a recovery drill's restore point remains applicable. The decision owner records an exception only if authorized, including its expiry and compensating monitoring. Once a corrected build and backfill are assessed, the owner records a new decision and closes the incident with the evidence attached.

## Evidence limits

A supplier assertion needs its author, scope and verification method recorded. A matching digest establishes equality with the bytes represented by that digest under the hashing assumptions. Authenticity depends on how the expected digest was obtained and authenticated. A recovery drill does not cover unexercised failure modes, data volumes or future environments. Follow the [reporting rules](../../AGENTS.md) and identify open obligations in the [report template](../../templates/assurance-report.md).

## References

- [NIST SP 800-218, SSDF v1.1](https://csrc.nist.gov/pubs/sp/800/218/final), especially PS.3 and RV, recommends provenance and vulnerability-response practices. The worked workflow is illustrative.
- [NIST software supply chain vulnerability-management guidance](https://www.nist.gov/itl/executive-order-14028-improving-nations-cybersecurity/software-supply-chain-security-guidance-23) discusses supplier response capabilities and vulnerability advisories for its stated audience.
