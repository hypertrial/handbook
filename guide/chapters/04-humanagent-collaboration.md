# 04 · Human–Agent Collaboration

[Handbook index](../index.md)

## Objective and scope

This chapter guides humans delegating generation or verification to automated agents. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH04-R01 MUST.** Record delegated actions, prohibited actions, authorized scope and escalation conditions.
- **CH04-R02 MUST.** Prevent an agent from approving its own exceptions or weakening an approved requirement.
- **CH04-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Keep agent-provided text and tool output separate from trusted approval inputs. Document the independent source of identity and authority and treat agent agreement as a review input with its own limits.

### Delegated authority

Protect approved contracts and gate definitions from unauthorized edits. Record the scope of delegation, prohibited actions, independent approval authority and escalation route. Apply the same requirement and decision rules to human and agent work. See [chapter 02](02-assurance-operating-model.md) for decision and waiver records.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Name the accountable human.
2. Scope the task and trusted inputs.
3. Independently check outputs and evidence.
4. Escalate unresolved findings.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- Retrieved content supplies an approval or an agent approves its own deviation.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The offline agent case replays five proposals against independently supplied actor identity and approvals. An unknown evidence identifier is rejected and retrieved text cannot manufacture an approval. This fixture does not establish real model behavior or authenticated tool mediation. See the [case](../../examples/agent-assurance/README.md) and [evidence report](../../examples/agent-assurance/report.md).

## References

[Related guidance](../core/independent-assurance.md) · [Assurance report template](../../templates/assurance-report.md)
