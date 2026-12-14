# FIFO model assurance report

## Component and specification

The artifact is the working tree based on commit `311007de33c02f4730f9cb58410d2d32c721b24d`, identified by these SHA-256 hashes:

| File | SHA-256 |
|---|---|
| [Lean model and proof](lab/Queue.lean) | `08e33c9cc7dd9159888e67cdeaf6e85b3bde71f744fb72a57f907bb478574102` |
| [Lean trace generator](lab/Main.lean) | `bf75a8ea79d40eac8d4e310a66de9375c26da1709f60a88be4bbac49120e6cfc` |
| [Comparison harness](lab/conformance.py) | `e18535b6a3ec7d6205a591c621c6c858d6fd5feb016ca002c51795af5116c255` |
| [Proof runner](lab/run.sh) | `ebd40e57b509a15e6f2165edb3838cc6545ecb30d6671ea91de7f061f50ce760` |
| [Toolchain pin](lab/lean-toolchain.txt) | `582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a` |
| [Python queue](../bounded-queue/work_queue.py) | `f0ac1080e1e7fff34681102193ac8a6ab145dd677ffc5a5c0bf1d15b7e681a51` |
| [Python control](../bounded-queue/test_work_queue.py) | `7b5d9ca4576356840bba692f062d0c43ab3a45201e9fb735201a446dc2b4f4eb` |

The assumed model property is `FIFO (run capacity ops {})` for every natural-number capacity and finite list of puts of strings and takes. `FIFO state` means `state.removed ++ state.pending = state.accepted`. The [case description](README.md#property-and-correspondence) defines these fields and transitions. No premise requires a nonempty trace or accepted item.

## Evidence

On macOS 27.2.1 arm64, Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, compiled the proof with CPython 3.12.16 and 3.13.18 separately running the comparison:

```sh
bash examples/queue-fifo-proof/lab/run.sh
```

| Property | Evidence kind | Outcome and bounds |
|---|---|---|
| FIFO list equality in the Lean model | proved (machine-checked) | Lean accepted `fifo_all_traces` for all finite lists of modeled operations and natural-number capacities. The structural recursion on the finite trace terminates. `#print axioms fifo_all_traces` reported `[propext]`; no `sorryAx` appeared. |
| Python and Lean behavior | tested | Both Python versions matched the Lean evaluator on the returned result and pending order at each step of 121 traces. The traces cover capacities fixed at two, lengths zero through four, puts of `A` or `B`, and takes. |
| Comparison oracle | tested | The same comparison detected the separate newest-first Python control. Its first mismatch in the enumerated order was `put A, put B, take`. |

The hosted Ubuntu amd64 specialist job checked the release archive hash, replayed the proof with Lean 4.36.0, printed `[propext]`, matched all 121 traces, and reported the same first divergence for the control. Hosted proof job (historical run `46183133190/job/141097034552`, unavailable)

The Lean compiler and kernel, the `propext` axiom, the Lean runtime and evaluator, the Python runtime, and the trace and comparison harness are trusted. There is no random seed or filtered trace generation. The trace set includes empty, successful, rejected, and removal operations. The comparison excludes other values, capacities, longer traces, invalid inputs, concurrent calls, persistence, and external systems.

## Decision and limits

The theorem establishes FIFO list equality for the stated model and assumptions. The finite Python comparison supplies evidence only for the 121 observed traces. It does not establish refinement for all Python inputs or concurrent behavior. The illustrative queue maintainer can use both results for the stated model and traces and should reopen the evidence when the model, Python code, toolchain, or correspondence changes. Stronger implementation claims need an argued or checked relation between the Python code and Lean model for the required domain.
