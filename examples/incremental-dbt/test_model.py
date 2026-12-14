import unittest

from model import full_build, incremental


EVENTS = [
    {"id": "a", "event_time": 1, "observed": 1, "version": 1, "value": 5},
    {"id": "b", "event_time": 2, "observed": 2, "version": 1, "value": 3},
    {"id": "a", "event_time": 1, "observed": 3, "version": 2, "value": 8},
    {"id": "c", "event_time": 1, "observed": 3, "version": 1, "value": 9},
]


class IncrementalTests(unittest.TestCase):
    def test_correction_late_arrival_and_retry(self):
        initial = incremental({}, EVENTS, 1, 0)
        updated = incremental(initial, EVENTS, 3, 1)
        self.assertEqual(updated, full_build(EVENTS, 3))
        self.assertEqual(incremental(updated, EVENTS, 3, 3), updated)
        self.assertEqual(updated["a"]["value"], 8)
        self.assertEqual(updated["c"]["event_time"], 1)
        self.assertEqual(updated["c"]["observed"], 3)
        with self.assertRaises(TypeError):
            incremental(updated, EVENTS, 1)  # type: ignore[call-arg]
        with self.assertRaisesRegex(ValueError, "must not decrease"):
            incremental(updated, EVENTS, 1, 3)
        with self.assertRaisesRegex(ValueError, "source version is missing"):
            incremental(updated, [row for row in EVENTS if row["id"] != "c"], 3, 3)

    def test_stale_control_is_detected(self):
        initial = full_build(EVENTS, 1)
        stale = dict(initial)
        stale.update(
            {key: row for key, row in full_build(EVENTS, 3).items() if key not in stale}
        )
        self.assertNotEqual(stale, full_build(EVENTS, 3))


if __name__ == "__main__":
    unittest.main()
