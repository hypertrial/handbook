# 35 · Data Pipeline Orchestration

[Handbook index](../index.md)

## Objective and scope

This chapter guides operators scheduling dependent data tasks. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH35-R01 MUST.** Record task dependencies, idempotency keys, retry policy, state transitions and recovery owner.
- **CH35-R02 MUST.** Exercise interrupted runs, duplicate triggers and partial failure against an independently stated final-state oracle.
- **CH35-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Define retry and idempotency behavior for each side effect, including operations outside the scheduler. Record the run identity, checkpoint boundary and condition for safely resuming.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Define the task graph and run identity.
2. Isolate side effects.
3. Persist checkpoints.
4. Inject interruption.
5. Resume and reconcile.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A retry repeats an external effect even though the final task state appears successful.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The incremental dbt case compares incremental results with a clean rebuild using identical input versions and cutoffs. Examine the late and corrected records and the defective incremental control. The comparison covers the supplied rows and configured engine. See the [case](../../examples/incremental-dbt/README.md) and [evidence report](../../examples/incremental-dbt/report.md).

## References

[Related guidance](../tracks/reliability-and-performance.md) · [Assurance report template](../../templates/assurance-report.md)

[Dagster documentation](https://docs.dagster.io/) describes the named technology or standard. Check the version applicable to the artifact under assessment.
