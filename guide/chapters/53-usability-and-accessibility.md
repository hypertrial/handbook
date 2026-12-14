# 53 · Usability and Accessibility

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams assessing whether people can complete important tasks. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH53-R01 MUST.** Specify users, tasks, contexts and applicable accessibility criteria for the intended interface.
- **CH53-R02 MUST.** Exercise keyboard operation, semantics and feedback and record browser and assistive technology boundaries.
- **CH53-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Automated semantics checks cover only their rules and observed browser configurations. Include task-based human and assistive-technology evaluation when needed for the intended audience.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Choose representative tasks and users.
2. Inspect structure and controls.
3. Execute keyboard and assistive scenarios.
4. Resolve barriers.
5. Repeat relevant checks.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A control is visually present but its label is not programmatically associated.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The accessibility case checks a synthetic queue form for labels, focus and feedback. Deliberately broken labels or focus behavior exercise the oracle. The report states the particular browsers, viewports and actions checked. See the [case](../../examples/accessibility-review/README.md) and [evidence report](../../examples/accessibility-review/report.md).

## References

[Related guidance](../tracks/usability-and-accessibility.md) · [Assurance report template](../../templates/assurance-report.md)

[W3C Web Content Accessibility Guidelines](https://www.w3.org/TR/WCAG22/) describes the named technology or standard. Check the version applicable to the artifact under assessment.
