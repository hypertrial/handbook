import threading
import unittest

from history import Call, RecordingQueue, linearizable


class HistoryTests(unittest.TestCase):
    def test_sequential_and_invalid_fifo(self):
        history = [Call(1, 1, 2, "put", "a", None), Call(2, 3, 4, "take", None, "a")]
        self.assertTrue(linearizable(history))
        self.assertFalse(linearizable([history[0], Call(2, 3, 4, "take", None, None)]))

    def test_overlapping_history_may_order_put_first(self):
        self.assertTrue(
            linearizable(
                [Call(1, 1, 4, "put", "a", None), Call(2, 2, 3, "take", None, "a")]
            )
        )

    def test_bounds_and_invalid_histories_are_not_results(self):
        with self.assertRaises(ValueError):
            linearizable(
                [Call(1, 2 * i + 1, 2 * i + 2, "put", "a", None) for i in range(7)]
            )
        with self.assertRaises(ValueError):
            linearizable(
                [Call(1, 1, 4, "put", "a", None), Call(1, 2, 3, "take", None, "a")]
            )
        with self.assertRaises(ValueError):
            linearizable([Call(1, 1, 2, "unknown", None, None)])

    def test_recorded_two_clients(self):
        queue = RecordingQueue()
        threads = [
            threading.Thread(
                target=lambda n=n: (queue.call(n, "put", str(n)), queue.call(n, "take"))
            )
            for n in (1, 2)
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        self.assertEqual(len(queue.calls), 4)
        self.assertTrue(linearizable(queue.calls))


if __name__ == "__main__":
    unittest.main()
