# 05 · Repository Structure

[Handbook index](../index.md)

## Objective and scope

This chapter guides maintainers making repositories discoverable and reproducible. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH05-R01 MUST.** Provide a root README and agent instructions that locate the project contract and validation entry points.
- **CH05-R02 MUST.** Keep code, tests, configurations and generated outputs identifiable and retain stable routes to published material.
- **CH05-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Make the README point to installation, commands, contracts, evidence and contribution instructions. Mark generated artifacts clearly so cleanup and packaging do not remove source or user data.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Inventory root entry points.
2. Document ownership and component boundaries.
3. Place artifacts by lifecycle.
4. Check links and installation instructions.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A fresh reader cannot find the contract or generated files obscure source.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The bounded-queue case checks FIFO order, capacity and rejection on 121 enumerated traces at capacity two and focused boundary cases. Its controls include deliberately defective queues. Read the report for exact observed outcomes and use the result only for the specified sequential model and executions. See the [case](../../examples/bounded-queue/README.md) and [evidence report](../../examples/bounded-queue/report.md).

## References

[Related guidance](../index.md) · [Assurance report template](../../templates/assurance-report.md)
