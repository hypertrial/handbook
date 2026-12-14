# 17 · Static and Dynamic Analysis

[Handbook index](../index.md)

## Objective and scope

This chapter guides teams checking code under analyzer models and runtime instrumentation. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH17-R01 MUST.** Record analyzer version, configuration, property class, exclusions and findings.
- **CH17-R02 MUST.** Triage relevant reports and distinguish instrumented executions from properties of all executions.
- **CH17-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

State whether an analyzer is sound for a specified class or uses heuristics. Describe suppressed diagnostics and whether the instrumentation can observe the relevant execution paths.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Select tools based on defect classes.
2. Configure the build and runtime.
3. Investigate reports and suppressions.
4. Replay a known-bad control where feasible.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A race detector run covers only a serialized path but is reported as race freedom.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The following temporary files contain one incompatible addition and one integer
addition. From the handbook root, install the documented tooling with
`make setup`, then run the commands in a POSIX-compatible shell.

```sh
analysis_dir=$(mktemp -d)
printf 'def next_id(value: int) -> int:\n    return value + "1"\n' > "$analysis_dir/bad.py"
printf 'def next_id(value: int) -> int:\n    return value + 1\n' > "$analysis_dir/good.py"
.venv/bin/python -m mypy --no-incremental --cache-dir /dev/null "$analysis_dir/bad.py"
.venv/bin/python -m mypy --no-incremental --cache-dir /dev/null "$analysis_dir/good.py"
rm -r "$analysis_dir"
```

On macOS arm64 with CPython 3.14.10 and mypy 1.19.1, the bad file was
**type-checked** and produced one `operator` diagnostic for adding `int` and
`str`. The good file was **type-checked** with no issues. The files' SHA-256
hashes were `5543d0c6b4cc9aae75c2d657041cf0e67d3480330436ef74cf5563e4aa59c142`
and `9680dd6e531dd01a03e6e4d4b3c0cceebc3998d6b8e0fc51b1e51e52783aa388`,
respectively. These observations cover the two files, checker configuration and
annotations. The Python runtime, mypy and installed type information are trusted.
An absent checker or execution error makes the control inconclusive. The
handbook's `make typecheck` describes a separate configured check in the
[conformance map](../conformance.md).

## References

[Related guidance](../04-logic-semantics-types.md) · [Assurance report template](../../templates/assurance-report.md)
