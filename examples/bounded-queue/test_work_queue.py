"""Concrete queue conformance checks and deliberately defective controls."""

import itertools
import unittest

from work_queue import BoundedQueue


OPERATIONS = ("put A", "put B", "take")


def traces():
    """Enumerate all 121 traces of up to four operations, shortest first."""
    for length in range(5):
        yield from itertools.product(OPERATIONS, repeat=length)


def check_trace(factory, trace):
    """Compare observable return values and snapshots against a tuple model."""
    queue = factory(2)
    expected: tuple[str, ...] = ()
    if queue.snapshot() != expected:
        raise AssertionError(f"initial state: {queue.snapshot()!r} != {expected!r}")
    for step, operation in enumerate(trace, 1):
        before = expected
        if operation == "take":
            result = queue.take()
            expected_result: str | bool | None = before[0] if before else None
            expected = before[1:] if before else before
        else:
            item = operation[-1]
            result = queue.put(item)
            expected_result = len(before) < 2
            expected = before + (item,) if expected_result else before
        if result != expected_result or type(result) is not type(expected_result):
            property_id = "Q1 FIFO" if operation == "take" else "Q2 capacity/acceptance"
            raise AssertionError(
                f"{property_id}: trace {trace[:step]!r}: "
                f"result {result!r} != {expected_result!r}"
            )
        actual = queue.snapshot()
        if actual != expected or type(actual) is not tuple:
            if (operation == "take" and not before) or (
                operation != "take" and not expected_result
            ):
                property_id = "Q3 rejection"
            elif operation == "take":
                property_id = "Q1 FIFO"
            else:
                property_id = "Q2 capacity/acceptance"
            raise AssertionError(
                f"{property_id}: trace {trace[:step]!r}: state {actual!r} != {expected!r}"
            )


class ListQueueControl:
    """Minimal public-interface controls with one deliberate defect each."""

    def __init__(self, capacity, defect):
        self.capacity = capacity
        self.items = []
        self.defect = defect

    def put(self, item):
        if len(self.items) >= self.capacity:
            if self.defect == "bypass capacity":
                self.items.append(item)
                return True
            if self.defect == "mutate on rejection":
                self.items.pop(0)
            return False
        self.items.append(item)
        return True

    def take(self):
        if not self.items:
            return None
        if self.defect == "LIFO":
            return self.items.pop()
        return self.items.pop(0)

    def snapshot(self):
        return tuple(self.items)


class QueueTests(unittest.TestCase):
    def test_all_121_traces(self):
        count = 0
        for trace in traces():
            with self.subTest(trace=trace):
                check_trace(BoundedQueue, trace)
            count += 1
        self.assertEqual(count, 121)

    def test_known_bad_controls(self):
        shortest = {
            "LIFO": (("put A", "put B", "take"), "Q1 FIFO"),
            "bypass capacity": (("put A", "put A", "put A"), "Q2 capacity/acceptance"),
            "mutate on rejection": (("put A", "put A", "put A"), "Q3 rejection"),
        }
        for defect, (expected_trace, expected_property) in shortest.items():
            with self.subTest(defect=defect):
                failure = None
                for trace in traces():
                    try:
                        check_trace(
                            lambda capacity: ListQueueControl(capacity, defect), trace
                        )
                    except AssertionError as exc:
                        failure = (trace, str(exc))
                        break
                if failure is None:
                    self.fail(f"control {defect} escaped detection")
                self.assertEqual(failure[0], expected_trace, failure[1])
                self.assertIn(expected_property, failure[1])
                self.assertIn("trace", failure[1])

    def test_capacity_one_and_empty_string(self):
        queue = BoundedQueue(1)
        self.assertIsNone(queue.take())
        self.assertEqual(queue.snapshot(), ())
        self.assertIs(queue.put(""), True)
        self.assertIs(queue.put("B"), False)
        self.assertEqual(queue.snapshot(), ("",))
        self.assertEqual(queue.take(), "")
        self.assertIsNone(queue.take())
        self.assertEqual(queue.snapshot(), ())

    def test_invalid_capacities(self):
        for capacity in (True, False, 1.0, "1", None):
            with self.subTest(capacity=capacity):
                with self.assertRaises(TypeError):
                    BoundedQueue(capacity)  # type: ignore[arg-type]  # Deliberately invalid runtime input.
        for capacity in (0, -1, -100):
            with self.subTest(capacity=capacity):
                with self.assertRaises(ValueError):
                    BoundedQueue(capacity)

    def test_invalid_items_do_not_mutate_empty_or_full_queue(self):
        for occupied in (False, True):
            for item in (None, 1, True, b"A", [], object()):
                with self.subTest(occupied=occupied, item=item):
                    queue = BoundedQueue(1)
                    if occupied:
                        self.assertTrue(queue.put("A"))
                    before = queue.snapshot()
                    with self.assertRaises(TypeError):
                        queue.put(item)  # type: ignore[arg-type]  # Deliberately invalid runtime input.
                    self.assertEqual(queue.snapshot(), before)


if __name__ == "__main__":
    unittest.main()
