# Handbook audit findings

Five independent GPT-6 Luna High agents reviewed `311007de33c02f4730f9cb58410d2d32c721b24d`. Each read the method, lifecycle and specialist pages, and all eight case READMEs and reports. Individual reviewers also inspected execution, publication, toolchain, authorization, and accessibility details. They returned 23 observations and proposals. The two accessibility observations about the manual workflow and the scope of browser evidence are tracked together as A18.

This record is **reviewed** evidence about the cited paths and claims. The acceptance column gives the check for each change. The delivery column assigns the finding to a staged change. An installation failure in one review environment was traced to missing declared MkDocs and Markdown dependencies. The reproducibility finding below concerns the specialist lab dependency resolution.

| ID | Finding at the audited revision | Impact | Delivery | Acceptance |
|---|---|---|---|---|
| A01 | The nested installation section of `README.md` left the working directory implicit | Commands can fail from the host repository root | Navigation | Reproduce the documented command from each bundle root |
| A02 | [Specialist index](index.md#specialist-tracks) defined depth labels without applying them consistently | Readers cannot infer depth or outstanding gaps | Navigation | Coverage map and export report both fields |
| A03 | The `README.md` entry point lacked a short learning sequence | New readers had to assemble a route | Navigation | Follow requirement, execution and report in one route |
| A04 | [Concurrency terminology](07-temporal-concurrent-certified.md) needed a clearer Rust boundary | Data races, race conditions and unsafe code could be conflated | Audit fixes | State behavior and the conditions of the safe Rust guarantee |
| A05 | [MC/DC](02-testing.md) used a broad avionics mandate | Source and applicability were unclear | Audit fixes | Cite primary guidance and state the software level and context |
| A06 | [Observable MC/DC](02-testing.md) lacked a source and status | The extension could be mistaken for a standard objective | Audit fixes | Link the original proposal and distinguish it from ordinary MC/DC |
| A07 | [AI recall example](tracks/data-and-ai.md#hypothetical-example) omitted its interval decision rule | Two readers could reach different decisions | Navigation | State the level, interval method and required bound |
| A08 | [Advanced topics](09-advanced-topics.md) lacked primary sources for specific method and tool claims | Readers cannot re-examine assurance boundaries | Audit fixes | Link sources supporting the advanced claims |
| A09 | [Sound analysis](04-logic-semantics-types.md) wording implied false positives always occur | The guarantee could be misinterpreted | Audit fixes | State that false positives are possible |
| A10 | [Recovery evidence](../examples/reliability-recovery/report.md) omitted bootstrap interpretation details | Exact intervals were harder to reproduce | Audit fixes | State statistic, interval level, resampling and endpoint convention |
| A11 | [Weak-memory lab](../examples/formal-concurrency/README.md#weak-memory-lab) had floating transitive and OS dependencies | Clean hosted runs can resolve different inputs | Formal labs | Replay both models from a locked snapshot |
| A12 | [Tenant example](tracks/security-and-privacy.md#hypothetical-example) stated a broader claim than its proposed matrix | Planned evidence could be applied outside its scope | Audit fixes | Name the endpoints, operations and remaining obligations |
| A13 | [Watchdog](../examples/safety-watchdog/README.md) left its Boolean action implicit | A simulated command could be read as a physical result | Audit fixes | Define the signal and state the physical evidence boundary |
| A14 | [Drift example](../examples/data-assurance/README.md) could alert on very small windows | A screening signal could be attributed to a population change | Audit fixes | Document sample counts and give a bounded follow-up decision |
| A15 | [AI workflow](tracks/data-and-ai.md) needed explicit authority and disclosure checks | Generic benchmark scores miss system-level outcomes | AI and tenant cases | Run offline permission, effect and evidence-reference checks |
| A16 | [Supply-chain case](../examples/supply-chain-review/README.md) could describe stronger provenance evidence more concretely | Digest matching and authenticated origin can be conflated | Audit fixes | Describe candidate digest, builder, source and materials binding |
| A17 | [Retirement guidance](core/change-and-retirement.md) had no executable closure example | The lifecycle ended with hypothetical evidence | Persistent data | Test revocation, scoped deletion and retention disposition |
| A18 | The audited [accessibility case](../examples/accessibility-review/README.md) and [report](../examples/accessibility-review/report.md) mixed automated evidence with pending manual work | Automated observations could be read too broadly | Automated accessibility | Remove the active manual task and document actual browser oracles |
| A19 | [Reader checks](review-record.md#reader-and-installation-checks) used a heading that could imply human participation | The reported evidence kind could be misread | Audit fixes | Identify the walkthroughs as agent work |
| A20 | [Evidence definition](08-assurance-and-reporting.md) implied every check must be rerunnable | Documented judgment did not fit the definition | Audit fixes | Set distinct reproducibility and re-examination expectations |
| A21 | [Traceability definition](08-assurance-and-reporting.md) equated an absent link with absent evidence | Existing evidence could be misreported | Audit fixes | Require traceability before crediting evidence to a claim |
| A22 | [Model-checker traces](07-temporal-concurrent-certified.md) described replay without stating the correspondence boundary | Abstract traces could be treated as implementation failures | Audit fixes | Identify the trace scope and require correspondence for transfer |

## Disposition

All 22 tracked items were resolved. A18 covers two overlapping audit observations. The delivery changes and evidence below retain the distinction between a book correction and an executable claim.

| Items | Delivery | Closure evidence |
|---|---|---|
| A04–A06, A08–A10, A12–A14, A16, A19–A22 | Audit fixes (original PR #1, private) | Independent source and claim review, re-review of the edited passages, and document checks |
| A01–A03, A07 | Navigation and coverage (original PR #2, private) | Five cold agent walkthroughs, scoped recall rule, both documented bundle routes, and the Markdown-to-JSON export checks. [Walkthrough record](review-record.md#five-cold-agent-walkthroughs) |
| A11 | Formal labs (original PR #5, private) | Trusted CA bootstrap, pinned graph with rejected controls, and the actual Ubuntu litmus results. [Weak-memory report](../examples/formal-concurrency/report.md#weak-memory-litmus) |
| A15 | Offline agent and tenant cases (original PR #4, private) | Denied writes with otherwise matching approvals had no effects. Independent review repeated the corrected authority and audit oracles. [Agent evidence](../examples/agent-assurance/report.md) · [Tenant evidence](../examples/tenant-privacy/report.md) |
| A17 | Persistent data and retirement (original PR #3, private) | Scoped deletion, retained exception, and exact rollback state identified by the strengthened controls. [Retirement report](../examples/data-retirement/report.md) |
| A18 | Automated accessibility and packaging (original PR #6, private) | Removed the active manual workflow. Browser checks and four fault controls passed in each hosted browser and viewport. [Accessibility report](../examples/accessibility-review/report.md) |
