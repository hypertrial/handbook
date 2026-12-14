# 22 · Agentic Verification Systems

[Handbook index](../index.md)

## Objective and scope

This chapter guides builders of systems that delegate verification or actions to agents. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH22-R01 MUST.** Bind approved specifications and evidence to the candidate revision and reject stale or unsupported evidence.
- **CH22-R02 MUST.** Enforce the authority and approved-contract rules in [chapter 04](04-humanagent-collaboration.md#requirements) when agent-produced verification is evaluated or acts on evidence.
- **CH22-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

Treat generated specifications, tests and proof artifacts as proposals requiring independent checks. A model proof remains a model claim until correspondence to the candidate is justified.

### Checking agent-produced work

Independently check generated tests, solver results and proofs against the approved contract and candidate revision. Exercise wrong-revision, stale-evidence, weakened-criterion and missing-execution controls as risk warrants. Preserve the result and authority boundaries defined in [chapter 02](02-assurance-operating-model.md) and the evidence-validity rules in [chapter 20](20-evidence-management.md).

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Protect the contract baseline.
2. Constrain tool access.
3. Verify candidate evidence.
4. Route decisions to an authorized owner.
5. Retain the decision and limits.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A fabricated evidence identifier or retrieved instruction authorizes a write.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The AI-generated change case evaluates a candidate revision against an independently supplied contract. Its scenarios exercise stale evidence and unauthorized contract changes. The decision applies to the included synthetic code and contract. See the [case](../../examples/ai-generated-change/README.md) and [evidence report](../../examples/ai-generated-change/report.md).

## References

[Related guidance](../tracks/ai-assurance.md) · [Assurance report template](../../templates/assurance-report.md)
