# 27 · Continuous Assurance

[Handbook index](../index.md)

## Objective and scope

This chapter guides owners maintaining claims as software and its environment change. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH27-R01 MUST.** Identify dependencies and triggers that invalidate each release or assurance decision.
- **CH27-R02 MUST.** Monitor relevant changes and repeat or replace affected evidence before restoring the claim.
- **CH27-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Reassess when source, approved requirement, dependency, data version, verification method, environment or assumption changes. Retain evidence for earlier revisions and identify the replacement evidence.

### Reassessment triggers

- **CH27-R04 MUST.** Reopen affected claims and decisions when requirements, code, data, dependencies, verification methods, environments or assumptions change. Record the impacted scope, invalidated evidence, owner and replacement evidence. Continue a bounded action only under the [decision and exception rules](02-assurance-operating-model.md).

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Map claims to code, data and assumptions.
2. Watch changes and operational signals.
3. Assess impact.
4. Rerun checks and document decision updates.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A toolchain upgrade changes proof semantics while a previous result remains marked current.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The FIFO case checks a theorem about the Lean sequential model and compares the Python implementation on 121 fixed traces. A newest-first control challenges the trace oracle. The model theorem and finite conformance observations support separate, scoped claims. See the [case](../../examples/queue-fifo-proof/README.md) and [evidence report](../../examples/queue-fifo-proof/report.md).

## References

[Related guidance](../core/change-and-retirement.md) · [Assurance report template](../../templates/assurance-report.md)
