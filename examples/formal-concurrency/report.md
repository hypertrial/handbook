# Formal concurrency case report

## Completed histories

**Property.** A recorded history admits a sequential FIFO ordering that respects real-time precedence.

The working-tree [checker and adapter](history.py), based on `0203f29`, were **tested** on CPython 3.12.16 and 3.13.18 (macOS arm64) with `python3 -m unittest discover -s examples/formal-concurrency -v`. Four tests passed on each runtime. The tuple oracle enumerates candidate orders for completed histories of at most six calls from two clients. It accepts the legal overlap and a completed four-call adapter history, rejects an empty result after a completed put, and identifies malformed or out-of-scope inputs.

The checks assume faithful operation-event recording and an initially empty FIFO. Results apply to the concrete histories and observed adapter executions. Race freedom, deadlock freedom, and progress are separate claims. The Python runtime, harness, and tuple model are trusted.

## Weak-memory litmus

The condition that both loads read zero was **model-checked** for the single [x86 store-buffering litmus](lab/SB.litmus) using herd7 7.58, OCaml 4.14.2, and the release's bundled `sc.cat` and `x86tso.cat`. The litmus starts with two zero-valued locations and uses two threads with one store and one load each. SHA-256 of the litmus begins `8a082c624fd9dfc4`.

| Model | Observed outcome | Witnesses |
|---|---|---|
| Sequential consistency | `Observation SB Never 0 3` | 0 positive, 3 negative |
| x86-TSO | `Observation SB Sometimes 1 3` | 1 positive, 3 negative |

The recorded local run used macOS arm64 and a private opam switch supplied with temporary GMP and pkg-config builds. Its package metadata was resolved at installation time. The later [pinned setup](README.md#weak-memory-lab) fixes opam package versions, repository metadata and the Ubuntu container's package snapshot. The result above predates that pinned setup. Reproduce the litmus with herd7 7.58 on `PATH` and `sh examples/formal-concurrency/lab/run.sh`, or run the pinned Ubuntu container command in the setup instructions. Trust the model definitions, herd event enumeration, compiler and runtime. The result establishes the distinction for this litmus and these model semantics.

On macOS 27.2.1 arm64, the pinned installer was **tested** with opam 2.5.1, Python 3.14.10, Apple clang 21.0.0, two build jobs, locally built GMP 6.3.0 and pkgconf 3.0.11. Its package comparison accepted the 19 versions in the switch export. The resulting herd7 7.58 returned `Never 0 3` for SC and `Sometimes 1 3` for x86-TSO on the same litmus. The local command set `PATH=/tmp/handbook-herd-tools/bin:$PATH`, `PKG_CONFIG_PATH=/tmp/handbook-herd-tools/gmp/lib/pkgconfig`, `CPPFLAGS=-I/tmp/handbook-herd-tools/gmp/include`, `LDFLAGS=-L/tmp/handbook-herd-tools/gmp/lib`, and `OPAMJOBS=2`, then ran `install.sh` and `run.sh` as documented. Those local tool directories are temporary and must be recreated for a new run.

`sh examples/formal-concurrency/lab/test-install.sh` **tested** two additional cases on the same host. A corrupt repository archive and, separately, a mocked unexpected installed package were rejected before a herd link was created. The second control mocks a successful checksum check to reach the package comparison.

The hosted amd64 job **tested** the pinned Ubuntu container setup with the specified system snapshot and read-only host CA bootstrap. It rejected both installer controls, installed herdtools7 7.58 with the locked graph, and **model-checked** the same litmus with the two named models. The observations were SC `Never 0 3` and x86-TSO `Sometimes 1 3`. Reproduce with `sh examples/formal-concurrency/lab/run-ubuntu.sh` and the [documented prerequisites](README.md#weak-memory-lab). Hosted locked-herd job (historical run `46183133190/job/141097034524`, unavailable)

**Illustrative decision.** Treat the observed histories as evidence for the checked FIFO scenarios. Reject any portability argument that assumes this store-buffering outcome is impossible under x86-TSO. Reopen the decision for a different implementation, model, or workload.
