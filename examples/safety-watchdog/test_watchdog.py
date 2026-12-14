import unittest
from watchdog import safe_state_after_disconnect


def late_control(elapsed_ms):
    return elapsed_ms > 1000


def check_threshold(implementation):
    for elapsed, expected in ((999, False), (1000, True), (1001, True)):
        actual = implementation(elapsed)
        if actual is not expected:
            raise AssertionError(
                f"S1: at {elapsed} ms expected {expected}, got {actual}"
            )


class WatchdogTests(unittest.TestCase):
    def test_threshold(self):
        check_threshold(safe_state_after_disconnect)

    def test_late_control_is_detected(self):
        with self.assertRaisesRegex(AssertionError, "S1: at 1000 ms"):
            check_threshold(late_control)
