# 02 · Assurance Operating Model

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams coordinating assurance from specification to retirement. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH02-R01 MUST.** Assign an accountable owner and acceptance criterion to every requirement before implementation.
- **CH02-R02 MUST.** Record decision, evidence, unresolved risks and reopening triggers for each lifecycle transition.
- **CH02-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

The lifecycle stages are Specify, Design, Implement, Verify, Decide, Operate and Retire. Record who can change requirements and who can authorize exceptions at every transition.

### Assurance cases, gates and decisions

- **CH02-R04 MUST.** Maintain a versioned [assurance case](../../templates/assurance-case.md), proportionate to risk, for every material claim. Record its stable ID, scope, acceptance criteria and applicable requirement IDs. Include the argument for evidence relevance and sufficiency, attributable evidence, assumptions, counterevidence and uncertainty, and an accountable decision with residual risks and reopening triggers. A passing check is a result requiring an argument, not an automatic acceptance of the claim.

- **CH02-R05 MUST.** Distinguish a check result (`pass`, `fail`, `error`, `inconclusive`, `not run`), a requirement status (`satisfied`, `unsatisfied`, `not applicable` with a scope-based reason), and an operational decision (`proceed`, `hold`, `reject`). Failed, errored, missing, inconclusive or unimplemented required checks keep the automated gate failing and the applicable requirement unsatisfied.

- **CH02-R06 MUST.** Refer an unresolved requirement to the accountable decision owner. An authorized owner may approve a bounded action for a waivable requirement with a [waiver](../../templates/waiver.md) recording the requirement, reason, scope, residual risk, compensating controls, authority, expiry and reopening trigger. The underlying result remains unchanged and the requirement remains unsatisfied. Non-waivable controls block the action. Agents cannot approve exceptions to their own work.

Validate the intended requirement against users' needs separately from checking whether the implementation conforms. Protect approved contracts, gate definitions and retained evidence from unauthorized changes. Document deviations from SHOULD practices.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Version the scope and responsibilities.
2. Create evidence obligations.
3. Review outcomes before deciding.
4. Monitor assumptions and reopen affected decisions.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A release decision has no accountable owner or links to evidence.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The queue migration case compares source and target event identities and content. The equal-count fixture replaces an identity and yields a hold, while the new-region fixture blocks the modeled rollback. The release owner can use these observations for the supplied synthetic snapshots and reader model. See the [case](../../examples/queue-migration-release/README.md) and [evidence report](../../examples/queue-migration-release/report.md).

## References

[Related guidance](../core/assurance-cases.md) · [Assurance report template](../../templates/assurance-report.md)
