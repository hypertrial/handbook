# Machine-checked FIFO model and Python comparison

This case uses Lean 4.36.0 to check a property of a sequential queue model. It then compares observed behavior of the handbook's [Python bounded queue](../bounded-queue/README.md) with that model for a finite set of traces.

## Property and correspondence

The Lean state records accepted items, removed items, and pending items. A successful put appends to accepted and pending. A put to a full queue changes neither. A nonempty take moves the oldest pending item to removed. An empty take leaves the state unchanged. From the empty state, the theorem states that for every finite operation trace and every natural-number capacity:

```text
removed ++ pending = accepted
```

This is an ordered list equality. Repeated payloads remain repeated entries. The theorem applies to the Lean model with sequential operations and string values. It includes termination of the model's structurally recursive traversal of each finite trace. The proof does not check the Python implementation.

The separate conformance program enumerates the same 121 traces of length zero through four used by the [bounded queue tests](../bounded-queue/test_work_queue.py), with capacity two and operations `put A`, `put B`, and `take`. For each step it compares the Lean model's returned result and pending order with the Python queue. It also compares a deliberately defective newest-first queue. Its first mismatch must be `put A, put B, take`.

## Run

Install a Bash shell, `curl`, `tar`, Python 3.12 or later, and either `zstd` or Python 3.14 with `compression.zstd`. Use a fresh directory for the lab binaries, from the handbook root:

```sh
fifo_bin_dir="$(mktemp -d)"
export LAB_BIN_DIR="$fifo_bin_dir"
export PATH="$fifo_bin_dir:$PATH"
bash examples/queue-fifo-proof/lab/install.sh
bash examples/queue-fifo-proof/lab/run.sh
```

The [toolchain pin](lab/lean-toolchain.txt) is `leanprover/lean4:v4.36.0`. The installer downloads the official [Lean 4.36.0 release](https://github.com/leanprover/lean4/releases/tag/v4.36.0) archive, checks its pinned SHA-256, extracts it into a new temporary directory, and links `lean` in `LAB_BIN_DIR`. Supported archive targets are macOS arm64, Linux x86-64, and Linux arm64. The archive remains trusted through the expected digest and its source. The installer leaves the extracted toolchain in its temporary directory for the lifetime of the link. The proof runner checks the pin and Lean version, compiles the model, checks the exact axiom output, evaluates the model traces, and runs the Python comparison. Run the commands from the copied handbook directory in a nested installation.

The expected output includes `fifo_all_traces` depending on `[propext]`, 121 matching traces, and the LIFO control mismatch. See the [report](report.md) for artifact fingerprints, the actual environment, and evidence limits.
