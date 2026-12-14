"""Compare 121 observations from the Lean model with the existing Python queue."""

import itertools
from pathlib import Path
import runpy
import sys


EXAMPLES = Path(__file__).resolve().parents[2]
queue_module = runpy.run_path(str(EXAMPLES / "bounded-queue" / "work_queue.py"))
sys.path.insert(0, str(EXAMPLES / "bounded-queue"))
try:
    from test_work_queue import ListQueueControl
finally:
    sys.path.pop(0)

BoundedQueue = queue_module["BoundedQueue"]
OPERATIONS = ("put A", "put B", "take")


def observations(factory, trace):
    queue = factory(2)
    pieces = ["start"]
    for operation in trace:
        if operation == "take":
            value = queue.take()
            if value is not None and type(value) is not str:
                raise AssertionError(f"unexpected take result type: {type(value)}")
            result = "none" if value is None else value
        else:
            accepted = queue.put(operation[-1])
            if type(accepted) is not bool:
                raise AssertionError(f"unexpected put result type: {type(accepted)}")
            result = "true" if accepted else "false"
        snapshot = queue.snapshot()
        if type(snapshot) is not tuple:
            raise AssertionError(f"unexpected snapshot type: {type(snapshot)}")
        pieces.append(result + ":" + "".join(snapshot))
    return "|".join(pieces)


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: conformance.py MODEL_OUTPUT")
    lean_lines = Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
    traces = [
        trace for n in range(5) for trace in itertools.product(OPERATIONS, repeat=n)
    ]
    if len(lean_lines) != len(traces) or len(traces) != 121:
        raise AssertionError(
            f"expected 121 traces, got {len(lean_lines)} model results"
        )
    first_control = None
    for trace, model_line in zip(traces, lean_lines):
        actual = observations(BoundedQueue, trace)
        if actual != model_line:
            raise AssertionError(
                f"Python mismatch for {trace}: {actual} != {model_line}"
            )
        mutant = observations(
            lambda capacity: ListQueueControl(capacity, "LIFO"), trace
        )
        if first_control is None and mutant != model_line:
            first_control = trace
    expected = ("put A", "put B", "take")
    if first_control != expected:
        raise AssertionError(
            f"LIFO control first mismatch {first_control!r}, expected {expected!r}"
        )
    print(f"121 traces matched; LIFO control detected at {first_control!r}")


if __name__ == "__main__":
    main()
