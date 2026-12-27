<a id="conformance-to-the-notion-standard"></a>

# Handbook conformance

[Handbook index](index.md) · [Coverage and evidence](coverage.md) · [Review record](review-record.md)

This Git revision defines the handbook's operating contract, chapter catalogue and objectives for the nine reference cases. The [operating model](chapters/02-assurance-operating-model.md), [three profiles](chapters/03-risk-and-assurance-levels.md) and [adoption procedure](adoption.md) apply to both people and agents. The [versioned Make standard](make-v0.1.0.md) governs the twelve core commands.

## Source and scope

The original register records the November 29, 2026 baseline (`2026-11-29T17:25:17.687Z`). The December 14 publication review compared the December 11 handbook outline (17:15 UTC) and operating standard (15:04 UTC) with the Git catalogue. The same nine parts, 58 chapter titles and nine reference cases remain in scope. This edition moves authority for the operating contract, outline and case objectives from internal planning documents into Git. Hypertrial Standards owns the twelve command definitions. The handbook retains its data commands, specialist guidance and project-specific decisions.

For a repository adopting the full handbook, shared checks run once per invocation and hosted CI uses the same checks as local verification. The standalone Make standard recommends those practices and allows documented deviations. The stricter handbook rules are recorded in [chapter 06](chapters/06-repository-interface.md). The profile minimums, review independence, claim records, evidence invalidation, decision rules and exceptions are documented in the linked chapters. A check result, requirement status and release decision are separate records.

The first adoption exercise covers a valid change, a faulty change and a change that invalidates evidence. The [financial attribution case](../examples/financial-attribution/README.md) adds an independent calculation, reconciliation and recovery. The scientific and AI-generated change cases extend the exercise to research and delegated work. Product-specific approval screens, tools and audit targets are examples of local workflows. Each project names its own decision owner and chooses evidence for its risks.

## Handbook adoption record

| Field | Disposition |
|---|---|
| Accountable owner | Handbook maintainer, with the release decision and approval authority |
| Boundary | This repository's canonical guidance, synthetic cases, local pre-push verification, and site and source packages |
| Profile | Baseline for instructional material, with independent technical review and all seven specialist labs as gates for a tagged release. A push to `main` runs the labs its change affects |
| Applicable requirements | CH03-R04 for adoption, CH02-R01/R04/R05 for scoped claims and decisions, CH06-R01/R02 for the interface, CH19-R01/R02/R03 for independent review, CH20-R01/R04/R05 for retained evidence, CH23-R01/R02 for release, and CH27-R04 for reopening. The [register](requirements.md) defines the requirements |
| Applicability limits | Live customer data, deployment safety, and technology qualification require evidence from the corresponding adopting system |
| Authority, independence and retention | Reviewers are separate from authors. The maintainer records the release decision. Keep reports and source fingerprints in Git, and retain local packages from the release gate |

The [first-adoption guide](adoption.md) and [independent adoption trial](adoption-trial.md) cover a separate repository and bounded decision. The [assurance case template](../templates/assurance-case.md) connects a stable claim to evidence, counterevidence, and decision authority.

## Operating contract

| Obligation | Canonical guidance | Evidence to inspect in an adopting repository |
|---|---|---|
| Scope | [Operating model](chapters/02-assurance-operating-model.md), [profiles](chapters/03-risk-and-assurance-levels.md), [requirements](chapters/10-requirements-engineering.md), [failure modelling](chapters/13-failure-and-threat-modelling.md) | Approved claims and acceptance criteria, boundaries, selected profile and applicable IDs, invariants, failure modes, and risk owners |
| Traceability | [Repository structure](chapters/05-repository-structure.md), [documentation](chapters/07-documentation-and-knowledge.md), [version control](chapters/09-version-control.md) | Revisioned contracts, code, dependencies, instructions, and architectural decisions |
| Evidence | [Verification planning](chapters/15-verification-planning.md), [independent review](chapters/19-independent-review.md), [evidence management](chapters/20-evidence-management.md) | Requirement IDs, checker and oracle, artifact and contract/data revisions, expected and actual results, counterevidence, configuration, assumptions, bounds and reuse criteria |
| Decision | [Release assurance](chapters/23-release-assurance.md), [decision template](../templates/decision-record.md), [waiver template](../templates/waiver.md) | Independent check result, requirement status, and proceed/hold/reject decision. Required unavailable checks fail the gate and waivers preserve the underlying result |
| Authority | [Human–agent collaboration](chapters/04-humanagent-collaboration.md), [agentic verification](chapters/22-agentic-verification-systems.md) | Delegation, prohibited actions, independent approvals and an escalation path |
| Continuity | [Deployment](chapters/24-deployment-and-rollback.md), [observability](chapters/25-observability.md), [incidents](chapters/26-incident-management.md), [continuous assurance](chapters/27-continuous-assurance.md), [retirement](chapters/28-software-retirement.md) | Monitoring and recovery drills, incident learning, evidence invalidation, migration reconciliation, and scoped retention and deletion |

## Repository interface

[Chapter 06](chapters/06-repository-interface.md) applies [Hypertrial Make v0.1.0](make-v0.1.0.md) and describes additional capabilities. The handbook checkout and full standalone bundle demonstrate it with GNU Make, a POSIX shell, Bash for lab runners, and CPython 3.12 or 3.13 on macOS and Linux. In a Git checkout, `make install-pre-push` installs the local gate. See the [Python and environment guidance](chapters/08-development-environments.md) and each lab's README for further prerequisites and tool versions.

| Contract | Handbook entry point and acceptance evidence |
|---|---|
| Help | `make` and `make help` list the same targets. A fresh checkout can display help before installing dependencies |
| Environment and build | `make setup` uses `.venv`. `make build` runs the strict searchable-site build. Both can be repeated |
| Routine quality | `make test`, `make lint`, `make format`, `make format-check`, `make typecheck`, and `make check` cover the portable cases, Python tooling, shell syntax, formatting, and types. Native labs exercise Lean, litmus, SQL, and browser artifacts within their configurations |
| Claim checks | `make verify` checks documentation and portable claims. `VERIFY_SCOPE=lab LAB=<name>` selects one lab and `VERIFY_SCOPE=all` includes all seven labs. The results specify the scope. Required failures and unavailable checks exit nonzero |
| Combined gate | `make ci` builds, checks, and verifies. The shared portable prerequisite runs once per Make invocation. Pre-push runs both Python versions and the required specialist labs on the outgoing commits, then checks the packages |
| Cleanup and preview | `make clean` removes the managed site. Retain assurance artifacts outside that disposable output. `make serve PORT=8000` builds a temporary preview on loopback |
| Data and analytics | The [incremental dbt case](../examples/incremental-dbt/README.md) exercises all nine data targets with synthetic inputs, a declared cutoff or window, and isolated state |

The pre-push gate runs on the contributor's machine. Provisioning may fetch packages, containers, browser binaries, or other lab dependencies. Required unavailable resources keep the gate failing. Runtime depends on local platform, tool installation, and network conditions. Earlier hosted runs are recorded for context in the [review history](review-record.md). Their logs and artifacts are unavailable here. Use the local gate on the revision under review.

## Domain and case coverage

| Scope | Canonical guidance | Reference evidence |
|---|---|---|
| Data contracts, analytics, infrastructure, streaming and provenance | [Part VI](index.md#part-vi-data-assurance) | Compaction, SQL, attribution, dbt, Bitcoin, and prediction-market cases in the [case index](index.md#reference-cases-from-the-operating-standard) |
| Numerical computation, statistical research, and science | [Part VII](index.md#part-vii-computational-assurance) | [Backtesting](../examples/quantitative-backtesting/report.md) and [scientific analysis](../examples/scientific-analysis/report.md) |
| Agentic verification | [Human–agent collaboration](chapters/04-humanagent-collaboration.md) and [agentic verification](chapters/22-agentic-verification-systems.md) | [AI-generated change](../examples/ai-generated-change/report.md) and the separately scoped [agent action gate](../examples/agent-assurance/report.md) |

The [technology map](chapters/55-reference-repositories.md) records real-tool lab scope and evidence still open. Case results describe fixed fixtures and declared configurations. An adopting project establishes its own workload, operational, and domain evidence.

The [delivery sequence](index.md#reference-cases-from-the-operating-standard) starts with the financial attribution pipeline, continues with the computational research case, and applies an independently checked candidate change to that computation. Case reports record domain-specific controls. The common portable gate reports empty, skipped, errored, or timed-out required runs and returns nonzero. A retry uses a new case process. The current report fingerprints are checked independently of test exit status.

## Chapter and release acceptance

Each numbered chapter has an objective and scope, assessable MUST/SHOULD/MAY requirements with stable identifiers, inputs and outputs, workflow, verification, anti-patterns, a worked example, and references. The [register](requirements.md) supplies behavior, ownership, applicability, evidence, gate, and invalidation. A chapter's worked example names the applicable case, fixture, control, evidence limits, and decision. The relevant [coverage row](coverage.md) records its depth, evidence, review state, and open gap.

The maintainer records the handbook commit, pinned Make release, evidence, independent reviewers and qualifications, any unresolved scope limits, and the release decision. Review covers every chapter and reference case. Independent reviewers repeat the new examples and recheck material fixes. Pre-push checks and readback of both packages apply to the outgoing commit. The [release chapter](chapters/23-release-assurance.md) defines the disposition of failed, exceptional, or missing evidence.

When a change affects the operating contract, outline or case objectives, compare it with the last accepted Git revision. Identify affected requirements, assign an owner and reopen claims whose evidence changed. Changes in planning documents take effect only after review and incorporation into Git.
