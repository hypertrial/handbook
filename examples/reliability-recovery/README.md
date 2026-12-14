# Retry, migration and measurement case

A synthetic worker must apply a job effect once even if delivery repeats after an interruption. Simulated time counts deliveries. Write a JSON checkpoint to a temporary file and read it into a fresh worker that uses the same simulated downstream effect sink. The interruption is injected between application of the effect and acknowledgment.

| Claim | Evidence to collect |
|---|---|
| R1 — Repeated delivery applies one effect | Count effects at the independent simulated sink across the restart |
| R2 — Retries eventually acknowledge this job | Check acknowledgment and the clock after retry and duplicate delivery |
| R3 — Backfill is replayable and rollback preserves data | Compare the new records before and after replay, and compare the compatible legacy read against its original record |
| R4 — The performance comparison exposes sampling variation | Compare seeded bootstrap endpoints with exact resampling on four nonconstant pairs |

Run from the repository root.

```sh
python3 -m unittest discover -s examples/reliability-recovery -v
```

The same recovery assertions catch a worker that forgets deduplication state and a worker that loses acknowledgments. The example allows a legacy read only while the added region field is `unknown`. Once a non-default region is stored, a rollback would lose it and the policy rejects that read with `RollbackDataLoss`, a `ValueError` subclass.

For a local timing sample run `python3 examples/reliability-recovery/benchmark.py`. It prints the runtime, host, workload, warmups, and individual observations. Capture paired observations under comparable conditions before applying the bootstrap. CI checks the statistical calculation and migration outcomes, so a host-specific timing observation cannot block a change.

The supplied checkpoint is valid and fully written. Assess incomplete writes, corruption, atomic persistence, and process or machine failures separately for a real service. See the [evidence report](report.md).
