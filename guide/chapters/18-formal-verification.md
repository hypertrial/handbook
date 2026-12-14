# 18 · Formal Verification

[Handbook index](../index.md)

## Objective and scope

This chapter guides engineers using mathematical models, solvers or proof assistants. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH18-R01 MUST.** State the formula or theorem, assumptions, trusted base and relation between model and implementation.
- **CH18-R02 MUST.** Record solver outcome and bounds separately and keep unknown or timeout obligations open.
- **CH18-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

For SMT, report sat, unsat, unknown or timeout and describe how the formula encodes the property. For proof checking, identify admitted lemmas, axioms and the trusted kernel. Separate bounded from unbounded results.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Define the model and property.
2. Check premises have witnesses.
3. Run the checker.
4. Inspect counterexamples or proof dependencies.
5. Establish correspondence evidence.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A theorem about a sequential model is presented as a proof of concurrent implementation behavior.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The FIFO case checks a theorem about the Lean sequential model and compares the Python implementation on 121 fixed traces. A newest-first control challenges the trace oracle. The model theorem and finite conformance observations support separate, scoped claims. See the [case](../../examples/queue-fifo-proof/README.md) and [evidence report](../../examples/queue-fifo-proof/report.md).

## References

[Related guidance](../06-deductive-verification.md) · [Assurance report template](../../templates/assurance-report.md)

[Lean documentation](https://lean-lang.org/documentation/) describes the named technology or standard. Check the version applicable to the artifact under assessment.
