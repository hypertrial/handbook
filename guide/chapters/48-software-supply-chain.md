# 48 · Software Supply Chain

[Handbook index](../index.md)

## Objective and scope

This chapter guides release teams assessing inputs and provenance. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH48-R01 MUST.** Inventory release components and verify required integrity, provenance and vulnerability evidence for each applicable component.
- **CH48-R02 MUST.** Keep the automated gate failing when a required component or provenance record is missing or incompatible and refer the decision to the authorized owner under chapter 02.
- **CH48-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

A component inventory, hashes and provenance need known source and revision. Report what validation establishes, which suppliers and build processes remain trusted, and any approved exceptions.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Identify the artifact and its dependencies.
2. Collect manifests and attestations.
3. Compare versions and digests.
4. Triage findings.
5. Record the release decision.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A required dependency is omitted from an otherwise valid inventory.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The supply-chain case checks synthetic inventory and provenance against a declared release policy. Missing components and digest mismatches lead to hold decisions. Authentic signatures and discovery of an actual supplier inventory remain open. See the [case](../../examples/supply-chain-review/README.md) and [evidence report](../../examples/supply-chain-review/report.md).

## References

[Related guidance](../tracks/security-and-privacy.md) · [Assurance report template](../../templates/assurance-report.md)
