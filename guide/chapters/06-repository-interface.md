# 06 · Repository Interface

[Handbook index](../index.md)

## Objective and scope

This chapter guides maintainers exposing a consistent interface to contributors and automation. Apply its requirements to the declared artifact and intended use. The owner records the applicability of each requirement and the rationale for any exception.

## Requirements

- **CH06-R01 SHOULD.** Provide a root Makefile exposing the applicable core targets and document applicability and justified exceptions.
- **CH06-R02 MUST.** Return nonzero for failed, unavailable or inconclusive required checks and explicitly report optional skips.
- **CH06-R03 references CH19-R03.** Apply [independent review](19-independent-review.md#requirements) when material risks make it applicable.

### Core command contracts

[Hypertrial Make v0.1.0](https://github.com/hypertrial/standards/blob/d057f690478ffd72f22b420cf4781a6c7674c8a0948d71969a986bddc3c00a25/standards/make.md) defines the twelve commands. This revision includes a [verbatim offline copy](../make-v0.1.0.md) with the command table, applicability rules and acceptance checks. The [adoption record](../conformance.md#repository-interface) maps those commands to this handbook.

The full handbook requires shared checks to run once per invocation across `test`, `check`, `verify` and `ci`. Use the same checks locally and in hosted CI, with any CI-only prerequisites documented. These two practices are defaults in Make v0.1.0 and obligations for handbook adoption.

Use the native toolchain. For example, an existing test script can serve as the prerequisite of both `check` and `verify`. If the claim concerns a built artifact, make verification depend on the build. In this handbook each portable suite runs once during `make ci`. A later invocation reruns it. Other projects may reuse evidence under the validity rules in [chapter 20](20-evidence-management.md).

Before adopting the interface, try an unavailable required check and inspect the exit status of the combined gate. Record any optional skip separately. Changing an unimplemented check to an empty recipe can mask missing evidence.

The remaining commands in this chapter are handbook extensions for projects with the corresponding capabilities. They fall outside the twelve-command release.

### Data and analytics

Where applicable, provide the commands below and compose the verification checks
into `verify` and `ci`. Use isolated fixtures or authorized snapshots. Record
environment, dataset versions, partitions or windows, cutoffs, thresholds and resource limits. Compare incremental and full rebuilds on the same input snapshot and temporal policy, with an explicit comparator and independently expected business results. Production writes need
explicit scope and authorization.

| Command | Contract |
|---|---|
| `make ingest` | Ingest a declared source scope. |
| `make transform` | Execute transformations. |
| `make validate-data` | Check contracts and quality constraints. |
| `make reconcile` | Compare source and destination against invariants. |
| `make backfill` | Reprocess an explicit historical window. |
| `make lineage` | Generate or validate lineage. |
| `make test-data` | Run data-specific tests. |
| `make test-incremental` | Compare incremental results with a full rebuild. |
| `make test-recovery` | Test interrupted execution and recovery. |

Expose additional commands for supported capabilities, using names such as
`deps`, `dev`, `run`, `serve`, `fix`, `docs`, `test-unit`, `test-integration`,
`test-e2e`, `test-all`, `coverage`, `bench`, `validate`, `audit` and `prove`.
Operations and distribution may use `up`, `down`, `restart`, `logs`, `migrate`,
`seed`, `deploy`, `rollback`, `all`, `install`, `uninstall`, `package`, `release`,
`dist` and `distclean`. Keep deployment and destructive actions explicit and
separate from validation.

The handbook convention complements [GNU standard targets](https://www.gnu.org/prep/standards/html_node/Standard-Targets.html).
Common Make flags include `-jN` for parallel jobs, `-n` for a dry run subject to
Make's documented exceptions, `-B` to rebuild, `-C` to change directory,
`-k` to continue independent work after errors, `-s` to suppress command echo,
and `-f` to select a Makefile.

## Inputs and outputs

Inputs include the approved scope, relevant contract revisions, responsible owners and available evidence. Outputs identify requirements, check results, limitations, the decision owner and reopening conditions. Record check results, requirement statuses and decisions as separate fields under the [operating model](02-assurance-operating-model.md).

## Workflow

1. Describe supported tools and side effects in help.
2. Delegate each target to the native toolchain.
3. Compose check, verify and CI.
4. Exercise fresh and repeated runs.

## Verification

For each requirement, name the artifact and revision, method, oracle or review criteria, environment, assumptions and bounds. Confirm the required inputs and premises are present. Exercise an adverse case when feasible and record the outcome independently of evidence kind. Missing, failed, errored or inconclusive required checks fail the automated gate. The authorized decision owner handles any waivable exception under the [operating model](02-assurance-operating-model.md). Consult the [reporting rules](../../AGENTS.md#2-reporting-rules-must).

## Anti-patterns

- A required unavailable check exits successfully or validation modifies tracked source.
- Treating an example result as evidence about a different revision, deployment or population.

## Worked example

The [incremental dbt case](../../examples/incremental-dbt/README.md) exposes data
commands against a synthetic fixture and a caller-selected work directory. Its
portable tests exercise the commands and check that a backfill without a bounded
window fails. The [report](../../examples/incremental-dbt/report.md) describes
the observed runs and the limits of its modeled recovery. A real pipeline needs
its own data scope, authority and recovery evidence.

## References

[Primary source](https://www.gnu.org/software/make/manual/make.html) · [Assurance report template](../../templates/assurance-report.md)
