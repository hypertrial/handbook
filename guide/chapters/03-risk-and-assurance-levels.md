# 03 · Risk and Assurance Levels

[Handbook index](../index.md)

## Objective and scope

This chapter guides owners selecting assurance effort for impacts and uncertainties. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH03-R01 MUST.** Record failure consequences, affected populations, likelihood basis and uncertainties for each material risk.
- **CH03-R02 MUST.** Define required independence, methods and gates for each project assurance level before evaluation.
- **CH03-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Use impact to people, security, data loss and recoverability alongside uncertainty and likelihood. Make thresholds and escalation rules explicit rather than inferring a level from a score alone.

### Adoption profiles

- **CH03-R04 MUST.** Record the repository owner, system boundary, profile, applicable requirement IDs and justified scope exclusions before material work. Select a profile using consequences, exposure, reversibility, sensitive data, complexity, dependency reach and uncertainty.

| Profile | Applies to | Minimum evidence and controls |
|---|---|---|
| Baseline | Every repository, including experiments | Approved claims and acceptance criteria, reproducible setup and checks, a versioned assurance case and an accountable decision. |
| Production | Software, data or analyses relied on operationally | Baseline plus integration and dependency checks, relevant security and privacy controls, review outside implementation, monitoring and demonstrated recovery. |
| High consequence | Failure could cause serious or irreversible harm | Production plus independent domain review, stronger justification of methods and assumptions, and exercised failure and recovery scenarios. |

Domain requirements supplement the chosen profile. Security, privacy and supply-chain baselines apply wherever relevant, including Baseline. Record independence, authority and evidence retention. A small experiment may use a short case. Reassess after material change and record the rationale and appropriate authority for any profile change. A failed check never justifies silently lowering the profile. Profiles are handbook policies, not certifications. See [first adoption](../adoption.md).

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Identify hazards and exposures.
2. Assess severity and likelihood with stakeholders.
3. Select level and evidence.
4. Review the level when assumptions change.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A high-impact risk is assigned a level with no rationale or necessary evidence.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The watchdog case compares elapsed time against the declared threshold and includes a deliberately late control. Its simulated timing evidence covers the supplied execution model, with hardware timing and a real deployment remaining open. See the [case](../../examples/safety-watchdog/README.md) and [evidence report](../../examples/safety-watchdog/report.md).

## References

[Related guidance](../core/quality-and-design.md) · [Assurance report template](../../templates/assurance-report.md)
