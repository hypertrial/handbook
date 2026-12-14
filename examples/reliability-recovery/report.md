# Recovery and performance report

The [worker and migration](recovery.py) and [harness](test_recovery.py) in the working tree based on `0203f29` were **tested** on CPython 3.14.10, macOS arm64, with `python3 -m unittest discover -s examples/reliability-recovery -v`. Five tests passed.

| Property | Observed outcome | Bounds and oracle |
|---|---|---|
| R1 and R2 | One effect and one acknowledgment after restart and replay. Both separate defective workers rejected by the same assertions | One job, one simulated interruption after its effect, one JSON checkpoint restored into a fresh worker, then retry and duplicate delivery |
| R3 | Backfill replay returns the same record. Legacy read reconstructs the original record for the default region and rejects a non-default region | One legacy and one upgraded record, exact equality and a data-loss check |
| R4 | Sampled endpoints within 0.25 of the exact endpoints | Four artificial pairs with differences 0, 1, 2 and 3. The statistic is their mean difference. A two-sided 95% percentile interval uses sorted resample means at zero-based indices `int(N * .025)` and `int(N * .975)`. CPython 3.14.10 `random.Random`, seed 17, samples 2,000 resamples with replacement. The test independently enumerates all 256 resamples and compares the same indices within 0.25. |

The harness, assumed checkpoint semantics, simulated effect sink, and Python runtime are trusted. The example exercises file serialization and a fresh instance. It uses a complete, valid checkpoint and a deterministic clock. A production recovery decision needs evidence about crash consistency, concurrent workers, integration, and the operating environment.

The separate local benchmark was **tested** with `python3 examples/reliability-recovery/benchmark.py` on that same runtime and host. After three warmups, ten measurements of a 1,000-record in-memory migration gave a median near 0.100 ms. This observation applies to that workload and host, and the artificial paired bootstrap sample cannot estimate production latency.

**Illustrative decision.** Accept the example as evidence for the listed scenarios. Hold a proposed rollback after storing a non-default region. Reopen the decision if checkpoint semantics, downstream acknowledgment, schema compatibility, or workload assumptions change.
