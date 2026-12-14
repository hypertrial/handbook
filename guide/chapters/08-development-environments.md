# 08 · Development Environments

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams reproducing builds and evidence across supported environments. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH08-R01 MUST.** Document platform, shell, toolchain versions, setup commands and required external services.
- **CH08-R02 MUST.** Separate generated files and credentials from tracked source and record any environment-dependent assumptions.
- **CH08-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Record differences between a local setup and hosted CI, including required services and access. Recreate checks from a clean environment when dependency, platform or interpreter versions change.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Declare supported configurations.
2. Pin dependencies.
3. Bootstrap an isolated environment.
4. Run checks and record versions.
5. Investigate differences.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- An undeclared local tool makes a clean installation fail.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The persistence case interrupts a SQLite backfill, reopens the database, replays it, and restores a declared backup point. Its equal-count substitution control tests the restore oracle. The scenario excludes representative production concurrency and external storage. See the [case](../../examples/persistent-migration/README.md) and [evidence report](../../examples/persistent-migration/report.md).

## References

[Related guidance](../core/evidence-quality.md) · [Assurance report template](../../templates/assurance-report.md)
