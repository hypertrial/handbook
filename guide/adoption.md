# Adopting the assurance handbook

[Handbook index](index.md) · [Operating model](chapters/02-assurance-operating-model.md) · [Profiles](chapters/03-risk-and-assurance-levels.md)

Before material work, record the repository owner, system boundary, selected
profile, applicable requirement IDs and scope-based exclusions. Select Baseline,
Production or High consequence according to consequences, exposure,
reversibility, sensitive data, complexity, dependency reach and uncertainty.
The profile minima and change rules are defined in
[chapter 03](chapters/03-risk-and-assurance-levels.md). Domain requirements add
to the profile and applicable security, privacy and supply-chain baselines apply
at every profile. Record review independence, authority and evidence retention.

## First adoption

1. Select one bounded decision, an owner and the affected system boundary.
2. Select applicable requirements and justify exclusions. Approve the claim and
   acceptance criteria before evaluation.
3. Link checks, required evidence and the accountable decision in a versioned
   [assurance case](../templates/assurance-case.md). A small experiment may use
   a short case.
4. Exercise a valid change and a plausible faulty change under the same approved
   criterion. Record a proceed and a hold when their evidence supports them.
5. Change an input, contract or assumption, demonstrate the previous evidence is
   invalidated, and reassess the claim with fresh evidence.

Record time to first meaningful verification, undocumented setup steps,
seeded-defect detection, stale-evidence rejection, diagnostic usefulness,
recovery reproducibility, runtime, cost and false blocks where observed. An
independent unfamiliar reader should be able to perform the steps and diagnose
the faulty case. Record missing demonstrations as open obligations. The
[adoption trial](adoption-trial.md) records the repository's trial and its limits.

## Requirement register

Maintain a versioned register of individually assessable requirements. Each row
uses the fields below, and adopting repositories assign the responsible owner and
link actual checks, evidence, gates, exceptions and decisions. The handbook's
[register](requirements.md) is the source of its current IDs and definitions.

| Field | Meaning |
|---|---|
| `id` | Stable requirement identifier. |
| `chapter` | Canonical chapter containing the rule. |
| `level` | MUST, SHOULD or MAY. |
| `behavior` | Independently assessable behavior. |
| `applicability` | Scope in which the rule applies. |
| `owner` | Accountable role or person assigned by the adopter. |
| `evidence` | Required evidence and links to retained results. |
| `gate` | Decision or automated check and the outcome required. |
| `invalidation` | Changes that reopen evidence or the claim. |

For example, [DATA-INCR-001](chapters/33-analytics-engineering.md#incremental-models)
applies when a dataset or model is maintained incrementally. It requires a
full-rebuild comparison using the same versioned inputs, cutoff and temporal
policy, a declared comparator and independently expected results across the named
change and recovery scenarios. The adopting owner links checks and evidence.
Mismatch, missing execution or inconclusive evidence leaves it unsatisfied.
Changes to the transformation, source contract, inputs, temporal policy,
comparator or relevant environment invalidate the associated evidence.

## Results and authority

Record check results as pass, fail, error, inconclusive or not run. Record
requirement status as satisfied, unsatisfied, or not applicable with a
scope-based reason. Record an operational decision separately as proceed, hold
or reject. A required failed, errored, missing, inconclusive or unimplemented
check leaves the automated gate failing and an applicable requirement
unsatisfied. The [waiver record](../templates/waiver.md) documents any authorized
bounded action for a waivable requirement. It preserves the original result and
status, and non-waivable controls stay blocking. Reopen affected claims when
requirements, code, data, dependencies, verification methods, environments or
assumptions change.
