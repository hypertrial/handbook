# Make command standard

**Hypertrial Standards · v0.1.0**

This document defines a repository interface for people, agents and continuous integration (CI). The same target has the same purpose across projects. The implementation can use any native toolchain.

## Applicability

**MUST** indicates a requirement within scope. **SHOULD** indicates the default, with a documented reason for any deviation. **MAY** indicates an option.

- A project SHOULD provide a root Makefile. Projects using an equivalent interface MUST document the reason and map each applicable command to its equivalent.
- A project MUST identify which capabilities apply. A capability is applicable when the project depends on it for its declared work. Document the reason for each exclusion. For example, a project with no typed sources may exclude type checking.
- An applicable command MUST meet its contract. A missing implementation is a gap. A required check that cannot run MUST fail its automated gate.
- A Makefile MUST default to help and declare action targets `.PHONY` so that a file with the same name cannot suppress execution.

## Commands

These twelve contracts apply within the scope declared above. Bare `make` is an alias for the default goal.

| Command | Contract |
| --- | --- |
| `make`, `make help` | List available commands, prerequisites and side effects. Work before setup without installing dependencies or changing the project. |
| `make setup` | Prepare the environment and dependencies. Repeating setup with the same inputs leaves an equivalent usable environment. |
| `make build` | Produce the project's primary artifacts in documented locations. |
| `make test` | Run the standard test suite. Identify any suites with separate prerequisites. |
| `make lint` | Check code quality and style without applying fixes. |
| `make format` | Apply the configured formatter to the documented source scope. This command intentionally changes files. |
| `make format-check` | Check the same formatting rules without rewriting source. Fail on a difference. |
| `make typecheck` | Check types for the applicable sources using the project's configured checker. |
| `make check` | Combine applicable formatting checks, linting, type checks and routine tests. Use `format-check` here. |
| `make verify` | Evaluate the project's declared claims against the candidate. Run the required checks or validate that matching evidence can be reused. |
| `make ci` | Compose the applicable build, check, verify and other required automated gates for the candidate. |
| `make clean` | Remove only documented disposable outputs. Preserve source, user data and retained verification evidence. |

## Execution and results

1. **Describe the environment.** Document the supported platforms, shell and tool versions, required services or credentials, expected cost and runtime, and which capabilities exist only in CI. For each command identify dependencies, inputs, outputs, side effects and where results are retained.
2. **Keep validation safe.** Checks MUST preserve tracked source. They MAY use isolated fixtures and write designated evidence or build outputs. Keep formatting, deployment, production writes and destructive operations separate from validation. Cleanup MUST stay within its declared scope.
3. **Share work.** Local and hosted checks SHOULD use the same native commands. A single invocation SHOULD run a shared check once. Express dependencies between targets explicitly, including any artifacts a check reads. Separate invocations may repeat work.
4. **Verify the right claim.** Document each claim, its acceptance criterion and the check that evaluates it. Reuse a prior result only when its revision, contract, inputs, configuration, relevant tool versions, execution environment (including platform and architecture) and assumptions still match. Otherwise rerun the affected check. A passing command alone does not authorize a release.
5. **Preserve failures.** A failed check or execution error MUST return a nonzero exit status. An unavailable, unimplemented, unrun or inconclusive required check MUST also return nonzero through every gate that requires it. A required suite that discovers no tests has not established a pass. Optional skips MUST be reported explicitly with a reason. Keep the original result when recording an exception.

## Acceptance checks

Use an isolated checkout with disposable data. Record the revision, environment, command, expected behavior and observed result.

- Compare `make` and `make help` before setup, then run setup twice.
- Trace a successful `make ci`. Check that the build precedes its consumers and each shared check runs once.
- Introduce a formatting difference. Confirm that `format-check` fails without changing source and that an explicit `format` fixes it.
- Exercise a known defect, a missing required tool and an inconclusive required result. Check each affected command and aggregate exit status. Inspect the output for any optional skip.
- Put a file named `test` in the fixture and confirm that the test action still runs. Check that validation preserves source and that cleanup preserves user files and retained results.
