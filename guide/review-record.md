# Handbook review record

This is a historical record of the source project. Earlier commit identifiers, pull request numbers and hosted run IDs identify observations in the original environment. Its Git history, discussions, hosted logs and expired artifacts are unavailable in this edition. Use the [verification commands](conformance.md#repository-interface) and the package manifest to evaluate a new revision. Prior approvals apply only to the stated instructional examples and their bounds.

Reviewed on 2026-11-28 for the handbook working tree based on `89754ce`.

| Material | Independent review | Disposition |
|---|---|---|
| Entry points, lifecycle chapters, and report template | Architecture and reader review | Clarified the boundary between stakeholder acceptance and conformance evidence, and restored legacy navigation anchors |
| Evidence vocabulary and original method guides | Technical review | Addressed findings on method and outcome, symbolic execution and proof claims, condition coverage, invariant obligations, Lean axioms, and failure vocabulary |
| Six specialist tracks | Technical content and selected primary-source review | Cleared at introductory depth. Clarified that the formal-methods example tracks item identities, which can carry equal payloads |
| Bounded work queue and documentation tooling | Code review and independent acceptance | See the [queue report](../examples/bounded-queue/report.md) for executable evidence and reproduction commands |

The specialist reviews were agent reviews. A human domain specialist did not participate. The specialist examples are hypothetical. Deeper material is listed in the [coverage map](index.md#specialist-tracks). The ISO source is used at public-overview scope. The review did not attempt a conformance assessment or an exhaustive audit of external references.

<a id="reader-and-installation-checks"></a>

## Agent navigation and installation checks

An independent agent exercised the three tasks from the GitHub landing page in one or two links. A separate acceptance agent followed equivalent routes from the agent entry point.

| Task | Landing-page route | Agent route |
|---|---|---|
| Choose a method for a property | Start here → method finder | Index → method finder |
| Interpret a failing or inconclusive result | Start here → evidence vocabulary | Evidence kinds and the solver outcome distinction |
| Assemble release evidence | Start here → release and operations → report template | Index → release and operations → report template |

Agents exercised both routes. After the legacy README anchors were restored, they completed the listed tasks. The acceptance checker compared anchors with the base revision and exercised both bundle layouts in disposable Git repositories. The installation check examined relative destinations and ran the examples in each layout. The evidence concerns agent navigation and installation.

## Working-tree follow-up

The follow-up review found two repository-only links in the portable bundle after this record was added. The record now uses destinations from the documented bundle. Regression fixtures exercise both installation layouts, repeated heading suffixes, links that escape the handbook, and retrying a strict site build after correcting a missing page. An independent reviewer examined the fixes and reran the bundle check.

## Specialist case expansion

The expansion is based on `0203f29`. Independent agent reviews returned findings on event-time ordering, quarantine retention, subgroup decision scope, and whether recovery and timing controls exercised the same oracle as healthy inputs. Revised cases passed re-review for those properties. The governance and evidence-quality chapters were reviewed against the shared reporting rules.

On macOS arm64, Python 3.12.16 and 3.13.18 ran `python3 scripts/check_examples.py` and `python3 -m unittest discover -s scripts -v`. Each run passed 31 portable tests across seven cases and 12 tooling tests. An independent acceptance agent exercised Markdown links, strict site generation and rendered navigation on Python 3.13.18. Results concern the checked-in fixtures, controls, and configurations. Commands and specialist results are recorded in the [case reports](index.md#worked-evidence).

The reviewers were agents. The evidence was local at that point. See the later hosted baseline for the checks run on the published revision.

The follow-up review reproduced date-only timestamps entering the event map and exact threshold values producing alerts due to floating-point rounding. The revised case validates full UTC timestamps and integer schema versions and compares exact fractions at both alert boundaries. The added regressions increase the portable suite to 33 tests. The [data case report](../examples/data-assurance/report.md) records the artifact hashes and concrete bounds.

## Queue migration release case

On 2026-11-28, an independent agent reviewed the decision evaluator, fixtures, tests, handbook links, and report in the working tree based on `99b1f6b`. The review found no issue in the two-check gate, canonical round-trip comparison, or stated evidence limits. The agent reran the 14 case tests on CPython 3.14.10 and matched the report's five file fingerprints. [Case report](../examples/queue-migration-release/report.md)

On macOS 27.2.1 arm64, CPython 3.12.16 and 3.13.18 each passed all 47 portable tests across eight cases and all 12 tooling tests with zero skips. Both environments passed `python3 scripts/check_docs.py` and `python3 scripts/build_site.py --output <fresh-path>` with MkDocs 1.6.1. The suites were run with `python3 scripts/check_examples.py` and `python3 -m unittest discover -s scripts -v`. [Case report](../examples/queue-migration-release/report.md)

A separate acceptance agent repeated those checks on both interpreters. In both documented bundle layouts, the case CLI matched the repository output byte for byte and all 14 case tests passed. The agent followed the rendered reader, agent and index routes to the case and its report.

The hosted baseline passed both Python jobs, all three specialist labs, and the specialist gate at `99b1f6b`. A later run supplies hosted evidence for the queue migration revision. Baseline GitHub Actions run (historical run `46178299234`, unavailable)

### Queue migration follow-up review

The initial evaluator at SHA-256 `4649268381a77224e3e16ea6beeee9a25be00854a4469bb77e7c616e4d54e6b3` treated a generic prior-reader `ValueError` as data loss and still reported earlier decisions. The revised recovery model raises a dedicated `ValueError` subclass for modeled data loss. An independent reviewer reproduced the revised CLI in a subprocess with a reader error on the second fixture, observed a nonzero exit with empty standard output, and reran 15 migration tests and five recovery tests on CPython 3.14.10 with zero skips.

On macOS 27.2.1 arm64, the revised tree passed 48 portable tests across eight cases and 12 tooling tests on both CPython 3.12.16 and 3.13.18 with zero skips. The Markdown checks and strict MkDocs builds passed in both environments. The [case report](../examples/queue-migration-release/report.md) records the revised file fingerprints and the error control.

## Release assessment for the handbook itself

On 2026-11-28 the repository maintainer requested publication of `311007de33c02f4730f9cb58410d2d32c721b24d` to the private `main` branch. The release scope was the handbook, the offline migration case, and the documentation and test runner changes in that revision. The actual decision was to publish that revision as handbook material.

| Claim | Evidence on the published change | Limit |
|---|---|---|
| The worked scenario reports three scoped decisions, and unexpected reader errors abort the report | **tested** using the three fixtures and injected error control on CPython 3.12.16 and 3.13.18. The report records exact observed results and fingerprints. [Case report](../examples/queue-migration-release/report.md) | Synthetic snapshots and a modeled previous reader |
| The handbook changes meet the contribution checks and affected specialist checks | **tested** on GitHub Actions for the exact `main` revision. Both Python jobs, lab selection, formal concurrency, accessibility, supply chain, and the specialist gate completed with success. Hosted run (historical run `46180076600`, unavailable) | The job environments, fixtures, and pinned lab tools named in the run |
| The decision and its scope agree with the written evidence | **reviewed** by an independent agent against the evaluator, reports, and navigation. The follow-up review reproduced the unexpected reader error case. | Agent judgment about the checked artifacts and requirements |

The maintainer owns the release decision. Reopen it when evidence inputs, package contents, test selection, or toolchain expectations change. Keep the earlier run linked to its revision when later exercises add different evidence. The [audit ledger](audit-findings.md) tracks the independent book audit that followed this release.

## Five cold agent walkthroughs

Five independent GPT-6 Luna High agents used clean archives of `4c41d96c8158d1ee35807bf194d3595a4bc80f45`. They began at the README, the beginner route, or the agent instructions, including installed nested bundles. Each found the migration case, observed `proceed`, `hold`, and `block_rollback`, and identified persistence, crash, concurrency, downstream, or restore evidence still needed for a real deployment.

| Route | Interpreter | Targeted result |
|---|---|---|
| README direct link | CPython 3.14.10 | All three decisions and 15 tests passed under this extra configuration |
| Agent instructions and coverage map | CPython 3.13.18 | All three decisions and 15 tests passed, plus 8 data and 5 recovery tests |
| README beginner route | CPython 3.12.16 | All three decisions and 15 tests passed, plus 5 bounded queue tests |
| Nested host instructions | CPython 3.13.18 | All three decisions and 15 tests passed |
| Nested installation from README | CPython 3.12.16 | All three decisions and 15 tests passed |

The walkthroughs exposed uncertainty about which interpreter to invoke and whether the report's original working-tree base was the commit under review. The case now gives an interpreter substitution and identifies the published revision with matching fingerprints. The observations concern agent navigation and fixed synthetic test inputs. [Migration case](../examples/queue-migration-release/README.md) · [Evidence report](../examples/queue-migration-release/report.md)

## Hosted specialist follow-up

The formal lab and browser jobs ran against the staged PR revisions. After the initial Ubuntu base image failed to establish TLS for the package snapshot, a read-only host CA bundle was added for the bootstrap. HTTPS certificate and Ubuntu package metadata verification remained part of the trust base. The corrected run passed the locked installer controls and produced the expected observations for the single litmus. Locked herd job (historical run `46183133190/job/141097034524`, unavailable)

The Lean job applied the pinned release compiler to the stated theorem and printed `[propext]`. The separate Python comparison matched 121 traces and rejected the newest-first control. The browser job used Playwright 1.65.2, Chromium 159.0.8154.6 and Firefox 159.0 on Ubuntu 24.04. The four browser and viewport combinations each passed A1–A3 and detected the four fixture faults. Lean job (historical run `46183133190/job/141097034552`, unavailable) · Browser job (historical run `46183340016/job/141097679990`, unavailable)

On macOS arm64 the stage-six revision passed 67 portable tests across 12 cases and 18 tooling tests on both CPython 3.12.16 and 3.13.18, with no skips. Both interpreters passed Markdown checks and strict MkDocs. Two local package builds of the exact staged commit were byte-identical. The site and bundle manifests matched their payloads, and both installation layouts reproduced the three migration decisions. [Audit disposition](audit-findings.md#disposition)

## Published package readback

The private workflow published the preview and bundle for `7395333114570799e22edec58bdc2fe24b922753` after both Python jobs and the four specialist labs passed. Using an authenticated `gh run download`, `shasum -a 256 -c SHA256SUMS` matched both downloaded ZIPs. A CPython 3.13.18 check on macOS arm64 matched the revision and SHA-256 of every listed payload file, 138 in the site and 123 in the bundle. It found the case through the generated site routes and search index and matched the 24-topic coverage export in both archives. Each downloaded bundle layout ran the three migration decisions and 15 targeted tests with zero skips. Hosted workflow (historical run `46184500916`, unavailable)

GitHub reported an expiration date of 2026-12-05 for this artifact. That artifact is no longer available. Build a new package from the revision being assessed. The download comparison relies on GitHub's authenticated artifact delivery, SHA-256, and the Python and Git toolchains used by the checks. Private artifact (historical run `46184500916/artifacts/15279452727`, unavailable)

## Notion alignment candidate

An earlier version of the [conformance map](conformance.md) recorded the draft baseline `2026-11-29T17:04:12.089Z`. The candidate applies it to the 58 chapters, nine reference cases, and the Make interface. Historical example changes and the portable replay are identified separately by the [refreshed fingerprints](evidence-refresh.md).

| Scope | Independent evidence and disposition | Bounds |
|---|---|---|
| 58 chapters and four supporting templates | **Reviewed** independently for outline parity, requirements, workflow, examples, and strength of claims. Findings on target contracts, technology coverage, and example relevance were corrected and re-reviewed. The reviewed snapshot SHA-256 is `1511c831269ec16bd2c29d8ed7ce7c481111ab0a7a7244348f9317e5d8aa1f68` over ordered chapter paths and bytes followed by the four template paths and bytes, each delimited as `path\0bytes\0`. | Handbook content and coherence. |
| Portable cases for Bitcoin, prediction markets, backtesting, scientific analysis, and AI-generated changes | **Reviewed** and **tested** independently. Seventeen tests passed on CPython 3.14.10, macOS arm64, and 16 source and fixture fingerprints matched. Report format and evidence wording were corrected on follow-up. | Fixed synthetic fixtures, approved assumptions, and trusted evaluation inputs. |
| Cases for compaction, SQL, attribution, and dbt | **Reviewed** and **tested** by an independent data-review agent. Findings on append interleaving, cutoff regression, late arrival, lineage, source history, and backfill windows were corrected and re-reviewed. Twelve portable tests passed on CPython 3.14.10, macOS arm64, and 24 fingerprints matched. | The independent replay covers the portable cases. Each lab report identifies the implementer's real-tool run. |
| Shared Make, chapter, CI and package tooling | **Reviewed** independently. Strict site and catalogue findings were corrected and rechecked. The reviewer exercised exact-source strict MkDocs and per-case mypy and used an isolated copy for package readback. | macOS arm64, CPython 3.14.10. Hosted jobs provide separate execution evidence. |

The reviewers were independent agents. Human domain-specialist validation remains open. The maintainer owns the release decision once the candidate's hosted jobs and package readback supply evidence. Reopen affected findings when the Notion contract, chapter text, case fingerprints, toolchain, or workflow changes.

The first integration candidate `dff0332c53a206039984e46f33350b711c407647` passed the two hosted Python jobs, all seven specialist labs, and package readback. Notion added material operational requirements during implementation, reopening this candidate's alignment claim under CH27-R04. Those passing results remain evidence for the original candidate. Hosted comparison run (historical run `46290177189`, unavailable)

## Revised standard release assurance case

**Claim HB-ALIGN-002.** The candidate delivers the [revision pinned in the conformance record](conformance.md), including the profiles, canonical requirement register, decision and evidence controls, nine reference cases, and an independent adoption exercise. The maintainer is the decision owner. The boundary and applicable IDs are in the repository adoption record.

**Argument.** The canonical catalogue and register show correspondence to the specification. The portable and specialist checks supply separate evidence for the implementation, including same-oracle negative controls. The adoption trial tests whether a fresh reader can apply the handbook to a separate project. Package readback checks that both distributions retain the chapters, requirement register, and reproducible examples.

**Evidence and assumptions.** The chapter and template re-review covered the revised requirements and the single canonical home for each shared rule. Its SHA-256 is `60f063b17f62d11c78152844195b360eb49c4e93772c1da2c7ded0d203742feb` under the ordered path and bytes convention above, using all six new templates. [Register](requirements.md) · [Adoption trial](adoption-trial.md) · [Financial case](../examples/financial-attribution/report.md) · [Scientific case](../examples/scientific-analysis/report.md) · [AI change case](../examples/ai-generated-change/report.md)

An independent reviewer replayed eight financial, eight scientific and nine AI change tests on CPython 3.13.18, macOS arm64. An initial financial control that ignored a deletion escaped detection at the final cutoff because a later event restored the row. The case now checks intermediate independently expected results and holds the control at cutoff 4. The reviewer repeated all eight financial tests on the revised files and matched their report and retained-record fingerprints. This evidence concerns synthetic events, SQLite and the exercised model and evaluator boundaries.

**Counterevidence and decision.** Fixture oracles, toolchains, exact revisions, and the independent readers' documented context bound the claims. The first adoption attempt exposed missing preflight and retention records, which the follow-up trial exercises. Human domain-specialist validation remains open. Hold publication until hosted results and package readback cover the release candidate and the maintainer authorizes publication. Changes to the source standard, repository code, test inputs, contracts, or significant tool versions reopen affected gates.

### Formal-concurrency prerequisite failure

The revised candidate `26a5432e0cf781847a3ae2f9ee739346c35e51d1` passed both hosted portable jobs and six specialist lab jobs. Its formal-concurrency job failed twice during installation. Opam rejected the Menhir 20260209 source from the publisher URL with expected checksum `md5=e993231085db95ab011ffe0cd606d9dd`. The litmus check was not run and the specialist and package gates remained closed. A local comparison with `curl` found that the publisher response was HTML and the official Opam cache returned 1,612,814 bytes matching the locked checksum. The corrective scope is the download transport for the bytes required by the existing lock. Hosted attempts (historical run `46291558728`, unavailable) · [Official cached source](https://opam.ocaml.org/cache/md5/e9/e993231085db95ab011ffe0cd606d9dd)

### Maintainer decisions on the priority cases

On 2026-11-29, the handbook maintainer approved the financial attribution and scientific analysis cases for their stated instructional use at `39c123456b3ff4f8bdd8ea9ae7f9bd9b43d00b9c`. Codex replayed each case with `python -m unittest discover -s examples/<case> -v` on CPython 3.12.16 and 3.13.18, macOS 27.2.1 arm64. Each of these two suites passed eight tests per interpreter. The decisions apply under the fixture assumptions and reopening conditions in the case reports.

| Case | Maintainer decision | Evidence and bounds |
|---|---|---|
| [Financial attribution](../examples/financial-attribution/report.md) | Approved | Exact rows matched across cutoffs 3, 4, 5, and 7. The delete-ignoring control was held at cutoff 4, and replay recovered the expected state after one injected interruption on SQLite 3.53.1. Both current retained records matched their evidence bindings. |
| [Scientific analysis](../examples/scientific-analysis/report.md) | Approved | The seed reproduced `5.0605` with an exact reference of `5.0` and tolerance of `0.15` for the four-value fixture. Both split means matched, a future or same-day availability date failed, and changed inputs held the stale receipt. |
| [AI-generated change](../examples/ai-generated-change/report.md) | Approved on 2026-11-29 | The original gate accepted the same passing receipt with two distinct reviewer names. The revised gate at `c6916d59c274d5b09972ae7f3d40e7f43c0ea714` requires an explicit approval for the named actors and exact current evidence. Independent review and 11 tests on each of CPython 3.12.16 and 3.13.18 supported approval for the synthetic scenarios under the trusted authority assumptions. |
