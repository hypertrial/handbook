# Bounded queue case study

This example connects a queue specification to concrete implementation tests and an [assurance report](report.md). The queue is single-threaded and in memory. The specification describes sequential calls on a fresh queue.

## Contract

`BoundedQueue(capacity)` accepts a positive integer capacity. The type must be exactly `int`, so booleans and other types raise `TypeError`. Zero and negative integers raise `ValueError`.

- **Q1 — FIFO:** `take()` returns and removes the oldest accepted string. It returns `None` when the queue is empty.
- **Q2 — Capacity:** `put(item)` accepts a string and returns `True` whenever space is available. It returns `False` when full. The number of items never exceeds capacity.
- **Q3 — Rejection:** A `put` rejected because the queue is full and a `take` on an empty queue leave the queue unchanged.
- **Q4 — Inputs:** `put` accepts strings, including the empty string. Other values raise `TypeError` before any state change. The constructor enforces the capacity input rules above.

`snapshot()` returns a tuple of the queued strings in removal order. `None` is reserved for an empty queue and cannot be enqueued.

## Run the tests

From the repository root, using Python 3.12 or later:

```sh
python3 -m unittest discover -s examples/bounded-queue -v
```

The suite compares the implementation with an independent tuple-based reference model after each operation in all 121 traces of length zero through four at capacity two. Its operations are `put("A")`, `put("B")`, and `take()`. Focused cases exercise capacity one and invalid inputs. Deliberately defective variants serve as controls for whether the checks detect the specified failures.

The [assurance report](report.md) records the actual run, oracle, assumptions, and bounds. The trace set covers only the two values and sequence lengths described above. It does not establish a concurrency or production deployment claim.
