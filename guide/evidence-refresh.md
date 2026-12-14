# Replay after applying the repository source checks

[Handbook index](index.md) · [Review record](review-record.md)

## 1. Component

- **Artifact:** Existing examples in the working tree based on commit `2a862d1a06a2c10bf12492a0aafe31721717af82`. The SHA-256 pairs below identify the base and replayed files.
- **Toolchain:** CPython 3.12.16 and 3.13.18 on macOS arm64. GNU Make 3.81, Ruff 0.14.10, and mypy 1.19.1.
- **Scope:** The existing portable case oracles were replayed after applying the format, lint, and type checks. The historical reports retain their original revisions and evidence.

## 2. Specification

| ID | Property | Kind | Source |
|---|---|---|---|
| REPLAY-1 | The specified observations, known-bad controls, and test outcomes of the existing portable cases survive the source-check adoption. | Functional regression | The contracts in the [worked cases](index.md#worked-evidence) |
| REPLAY-2 | The current Python source passes the declared format, lint, and type rules. | Static quality | The [repository interface](conformance.md#repository-interface) |

The example contracts supply the representation invariants and caller obligations. The existing controls include a full-queue defect, a lost event hidden by equal counts, and an old reader that cannot preserve a stored region.

## 3. Evidence

| Property | Evidence kind | Outcome | Bounds and oracle | Reproduce with |
|---|---|---|---|---|
| REPLAY-1 | tested | Pass | 67 tests across the 12 historical portable cases per interpreter. Each case runs separately with its original declared oracle and fixture bounds. | `make test` and `make verify` in a checkout with either supported interpreter |
| REPLAY-2 | statically analyzed | Pass | Ruff formatting and default lint rules on current Python, plus Bash syntax parsing for shell entry points. | `make format-check lint` |
| REPLAY-2 | type-checked | Pass | Mypy evaluates function bodies using the Python 3.12 type environment. The optional Playwright, Spark, DataFusion, Arrow, and DuckDB imports may lack stubs in portable runs. Two deliberately invalid arguments in the queue controls have local type suppressions and are still tested at runtime. | `make typecheck` |

The replay ran the scripted fixtures and fixed controls. Separate specialist evidence for the changed Lean-comparison harness and browser harness is collected by the corresponding labs. This replay used no new generated cases, fuzz campaign, proof or solver check. No test was skipped in the portable scope.

### Changed example bytes

| Artifact | SHA-256 at base | SHA-256 in this replay |
|---|---|---|
| [accessibility-review/lab/browser_checks.py](../examples/accessibility-review/lab/browser_checks.py) | `e5329795f4440470fb7fe5422236b9f83f03a348906af690ab1f9f12b588e9ce` | `afb460ec3996d07c0417dfcc8ce63d781f7e61ff95b04c665f732daeca47c39f` |
| [accessibility-review/test_structure.py](../examples/accessibility-review/test_structure.py) | `7dd4b330eeb3c8ac75487c0ff44fcad28fd5add72c007315b1f07c886c7f248b` | `98b1ef84eadaa2df5a43f08652d5f9c35d94e78d04113af0058cb11cbf82389b` |
| [agent-assurance/gate.py](../examples/agent-assurance/gate.py) | `a43d6f58198509c0e7906c6cef1c2a0e17de4d6b594d9772073c00eb74c12287` | `4730c580dc0a1262adb9a0509bd411d49e2a8579f771e1896889b05792387896` |
| [agent-assurance/test_gate.py](../examples/agent-assurance/test_gate.py) | `a95f28ecc7c8d5992c6b84722f39d5cd36b538d1c884d0f95840456e51b8deb8` | `119e88af11367d79397fe702e59a6a9dbb7c66528feef888ab05db6558cae0a4` |
| [bounded-queue/test_work_queue.py](../examples/bounded-queue/test_work_queue.py) | `7b5d9ca4576356840bba692f062d0c43ab3a45201e9fb735201a446dc2b4f4eb` | `66765d263983adeb9747567def8020af8cc286253684b00c7553a3602d9271cd` |
| [data-assurance/assurance.py](../examples/data-assurance/assurance.py) | `b14f6a5355ecc0485778d6d7f3a3fbcd3c258698b62dc9f9adf946ee8c404bf0` | `c304fcac807224485317c377e57b899d557d8593bb931fddc1915694d5aac1ef` |
| [data-assurance/test_assurance.py](../examples/data-assurance/test_assurance.py) | `10b2e8815d1b8408f2d7e7e016fb4c92672a2d7c9cf4f089597bb4f49e0f38b3` | `ca63f82ae10b2f92bc47c9b1d7c062437f9067d94c9ffcca78af551bbd49d1e8` |
| [data-retirement/retirement.py](../examples/data-retirement/retirement.py) | `574c95b328e440baa04899b4a99e547fe7f4a7f513f32d7ab872e63ffd66e812` | `7feaad1fca126be0e0225e1ed102447ca9eb8f8684551b64aabaf322fd2b3ce7` |
| [data-retirement/test_retirement.py](../examples/data-retirement/test_retirement.py) | `c947fc981cba4c03db668ad253dc53e78942a2c5405d258798bb6f3b189b8ec2` | `fe9c1a3188dbb163d779a2d59db72c363e91bd3a2fe602e5dd3cd4d5433f00b4` |
| [formal-concurrency/history.py](../examples/formal-concurrency/history.py) | `41b2ceaac24d37888e28a383c5abea6f549e66212c077ad4da13ffb32d2f7509` | `514e0615f170bf3f4b12fce2e06f9e268b7fe9c524d6c69aae8cbe29270fcdc3` |
| [formal-concurrency/test_history.py](../examples/formal-concurrency/test_history.py) | `3cfb3faca0b2176a9c49cf83b587d97557fc9bd880e509efd6e69470c3fde4c0` | `6c93bb7e0e9fef9456477b876c51b96a7b564e22322191dab422a69e25b341a3` |
| [persistent-migration/migration.py](../examples/persistent-migration/migration.py) | `c31ef1cb7d655ad8b44a44228beb67e1e6c31a1e89cdf7bd085a2070f39302e4` | `dcf13eff9da257bc09c8a9fc3f4b013ad752fd75965eca05655d05e2aff680b5` |
| [persistent-migration/test_migration.py](../examples/persistent-migration/test_migration.py) | `1b68031e1f7df8b1673712ff3ca3158bbc95a0c839899a0777ab9e6aff70fe43` | `ec3c62712bf4e11159742007edc08a87478f1bf083c6dfc78b5e46c551980473` |
| [queue-fifo-proof/lab/conformance.py](../examples/queue-fifo-proof/lab/conformance.py) | `e18535b6a3ec7d6205a591c621c6c858d6fd5feb016ca002c51795af5116c255` | `22e8e104a1feba4261f8fd230ef969eb4a1ee968e56ce728e6b1bee475d21f15` |
| [queue-migration-release/decision.py](../examples/queue-migration-release/decision.py) | `6b082fc36c83a61da643d3917db1d8a214a63f46a504428cdc882bceea0b42be` | `5c2f65f56a1551a348d2e7333e21298d52df170baaaaf9197307f7fc3ed96b28` |
| [queue-migration-release/test_decision.py](../examples/queue-migration-release/test_decision.py) | `d0ad42ae2d10309ea95b2697acddaad1129afb1444b5c919d402f881a52ee336` | `db3f660c50a44c0464d4dfa87af751334882a7b212dee90be5b2a9f8aa4f60b9` |
| [reliability-recovery/benchmark.py](../examples/reliability-recovery/benchmark.py) | `b4dffa6746f52144f8addca56978c6ec185c93febf030bbe13ce15ef6b08effb` | `df27aca8e3064724c2e2d8614e3dd01db7f8eb2a89e7b1ce3b2941f450f44cb6` |
| [reliability-recovery/recovery.py](../examples/reliability-recovery/recovery.py) | `5c9c0cb8f0c36cc4f7c6ad1e7bf9e3a9cf79aa63cf6ca3b5949eb0a64d1eb98e` | `b679723890de3b38f60347bf5064717885b08d4eae92494dbc2bd01d01e869e0` |
| [reliability-recovery/test_recovery.py](../examples/reliability-recovery/test_recovery.py) | `4e69b3284b7f9fe17fb0a9ea9a10a606ab8124bce8f9464ef5a92c9a66af4a9e` | `386c8bb39bf81aa637950595e588fe58d5848f99507cfc128a74f227a8f320e8` |
| [safety-watchdog/test_watchdog.py](../examples/safety-watchdog/test_watchdog.py) | `2464084ee010e724deadb2d9b1d97a66d8f337ca35c0f2ddfeb1e5cf07d6947f` | `6d0a46821a4f100ec2a143731c7826f7d5495439afac33d8ba142cf9e7a112de` |
| [supply-chain-review/review.py](../examples/supply-chain-review/review.py) | `00400af53f2ecb7cc56101614315ce05b81b94d022ad5436c72e8537b4caf56a` | `b256715ee37ec74dda714cb54de1cf0566f1541e11b23657294c6e34160a1b1b` |
| [supply-chain-review/test_review.py](../examples/supply-chain-review/test_review.py) | `42520acd3ca0323e0d233c1d6cbe5b0ccd1d50d0a421952945e0ef20ad181de1` | `0781ff260101cfc60edf05686d3535d4febefcbbc1eee090cf827c06dd60de64` |
| [tenant-privacy/access.py](../examples/tenant-privacy/access.py) | `00304aa5bb395035732d4149949253990643fd6697c3cca9e0305e25bf3613d9` | `e9fa68ca0de018f19d193bcaa364af39bafbfb772b09f2d57a0a0d485f081cd8` |
| [tenant-privacy/test_access.py](../examples/tenant-privacy/test_access.py) | `5794e33e60166c8892cc41728857eced6b9aff5e21fe03471dfbbe05fe6c612e` | `d713f7a57fe23a40b4ae3e32ba6479255e8d99d2e92c6795f0090179d3472779` |

## 4. Defects found

The static checks required annotations at several heterogeneous result and fixture boundaries. All reported Python lint and type errors in this scope were addressed. The portable replay found no additional mismatch within the fixed suites.

## 5. Trust and residual risk

Trust includes the two CPython runtimes, tool configurations, source snapshot, fixtures, and test assertions. The structural accessibility tests exercise HTML assertions in the portable scope. Browser behavior and Lean model correspondence for the changed harnesses need the specialist runs. The case-by-case limits continue to apply.

## 6. Decision

Accept the recorded portable checks as evidence of retained behavior on their declared fixtures and environments. Use the specialist and distribution checks for their respective release gates. Reopen the affected claims when source, toolchain, fixtures, or their assumptions change.
