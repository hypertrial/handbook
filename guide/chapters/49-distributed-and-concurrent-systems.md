# 49 · Distributed and Concurrent Systems

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams reasoning about overlapping operations and failures. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH49-R01 MUST.** Name the concurrency property, memory and failure model, fairness assumptions and observable boundary.
- **CH49-R02 MUST.** Distinguish observed histories, bounded model checks and unbounded proofs and identify their relationship to the implementation.
- **CH49-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Identify safety, liveness, deadlock freedom, race freedom or functional correctness as separate properties. State scheduling, failure, memory and fairness assumptions for every analysis.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Define operations and legal ordering.
2. Collect concurrent histories.
3. Check against a reference model.
4. Explore failure schedules.
5. Document what remains untested.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- Two overlapping operations violate FIFO even though every sequential test passes.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The concurrency case checks bounded completed histories against a FIFO model and includes a separate weak-memory litmus. Its evidence applies to the listed histories and model semantics, with broader schedules and implementation correspondence remaining open. See the [case](../../examples/formal-concurrency/README.md) and [evidence report](../../examples/formal-concurrency/report.md).

## References

[Related guidance](../tracks/formal-methods.md) · [Assurance report template](../../templates/assurance-report.md)

[Lean documentation](https://lean-lang.org/documentation/) describes the named technology or standard. Check the version applicable to the artifact under assessment.
