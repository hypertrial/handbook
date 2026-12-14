import unittest

from attribution import allocate, reconcile


class AttributionTests(unittest.TestCase):
    def test_remainder_ties_and_refunds(self):
        weights = {"east": 1, "west": 1, "north": 1}
        self.assertEqual(allocate(100, weights), {"east": 34, "west": 33, "north": 33})
        self.assertEqual(
            allocate(-100, weights), {"east": -34, "west": -33, "north": -33}
        )
        with self.assertRaises(ValueError):
            allocate(1, {"east": 0})
        for amount, invalid_weights in (
            (1.0, {"east": 1}),
            (1, {"east": 0.5}),
            (1, {"": 1}),
            (True, {"east": 1}),
        ):
            with (
                self.subTest(amount=amount, weights=invalid_weights),
                self.assertRaises(ValueError),
            ):
                allocate(amount, invalid_weights)

    def test_same_total_wrong_transaction_is_detected(self):
        expected = [("t1", "east", 50), ("t1", "west", 51), ("t2", "east", 20)]
        faulty = [("t1", "east", 49), ("t1", "west", 52), ("t2", "east", 20)]
        self.assertEqual(sum(row[2] for row in expected), sum(row[2] for row in faulty))
        self.assertTrue(reconcile(expected, expected))
        self.assertFalse(reconcile(expected, faulty))


if __name__ == "__main__":
    unittest.main()
