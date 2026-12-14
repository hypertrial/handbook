# Assurance report for the bounded work queue

## 1. Component

- **Artifact:** [work_queue.py](work_queue.py) and [test_work_queue.py](test_work_queue.py), measured in the working tree based on commit `89754ce`. SHA-256 for the implementation is `f0ac1080e1e7fff34681102193ac8a6ab145dd677ffc5a5c0bf1d15b7e681a51` and for the harness is `7b5d9ca4576356840bba692f062d0c43ab3a45201e9fb735201a446dc2b4f4eb`.
- **Environment:** macOS 27.2.1 arm64, CPython 3.12.16 and 3.13.18, standard-library `unittest`.
- **Behavior:** In-memory queue that accepts an item while it has space and removes the oldest accepted item.
- **Scope:** Sequential, deterministic calls on a new queue. Concurrency, persistence, and production integration are outside this report.

## 2. Specification

The [case study contract](README.md#contract) defines Q1 FIFO, Q2 capacity, Q3 rejection and state preservation, and Q4 input validation. The state contains at most the configured number of strings. A tuple snapshot exposes their removal order.

The trace set includes witnesses for successful insertion, ordered removal, full rejection, and an empty removal. The negative controls exercise three ways the same oracle can fail.

## 3. Evidence

From the repository root:

```sh
python3 --version
python3 -m unittest discover -s examples/bounded-queue -v
```

| Property | Evidence kind | Outcome on both versions | Oracle and bounds |
|---|---|---|---|
| Q1, Q2, Q3 | tested | All 121 concrete traces passed | Check operation results and snapshots against an independent tuple model. Capacity two, initially empty, all sequences of zero through four operations from `put("A")`, `put("B")`, and `take()` |
| Q1, Q2, Q3, Q4 | tested | Focused tests passed | Capacity one, including empty string, full and empty behavior. Check eight invalid capacities and six invalid items in each of two queue states |
| Q1, Q2, Q3 | tested | The shared checker rejected all three deliberately defective controls | Expected property and first failing trace checked for each control |

Both runs completed five tests with zero skips. Traces are enumerated in length order. There is no random seed and no input filtering. The trace generator excludes capacities other than two, other strings, and sequences longer than four. Focused cases add only the specified inputs.

No proof, static analyzer, or model checker contributed evidence to this report.

## 4. Defects found

These failures are controls injected into separate test fixtures. No production implementation mismatch was found within the cases above.

| Known-bad control | Reported property | First failing trace |
|---|---|---|
| Remove newest item first | Q1 | `put("A"), put("B"), take()` |
| Accept an item when full | Q2 | `put("A"), put("A"), put("A")` |
| Drop an existing item when rejecting a full put | Q3 | `put("A"), put("A"), put("A")` |

## 5. Trust and residual risk

- **Trusted base:** CPython and its standard library, the tuple oracle, and the harness's comparisons and enumeration. The controls show three detectable faults within the chosen examples.
- **Assumptions:** Calls are sequential. The observer exposes the removal-order state expected by the contract.
- **Model boundary:** The reference model is a test oracle for this API. Its agreement on the finite traces establishes only those concrete comparisons.
- **Residual risk:** Longer traces, other capacities and values, and behaviors beyond the sequential API have limited or no evidence here.

## 6. Summary

The FIFO, capacity, and rejection properties were **tested** for 121 enumerated traces at capacity two and for focused capacity-one cases on the two recorded Python versions. Input validation was **tested** on the listed invalid-value contexts. The known-bad controls give concrete evidence that the checker can reject the three specified faults. In this illustrative decision, the example maintainer can use the candidate as a teaching example for those claims. Reopen the decision if the contract, implementation, oracle, or supported environment changes.
