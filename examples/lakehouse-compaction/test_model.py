import unittest

from model import reconcile


class CompactionTests(unittest.TestCase):
    def test_rewrite_preserves_duplicates_and_nulls(self):
        before = [(1, "a"), (1, "a"), (2, None)]
        self.assertEqual(
            reconcile(before, list(reversed(before))), {"missing": {}, "extra": {}}
        )

    def test_equal_count_replacement_is_detected(self):
        before = [(1, "a"), (1, "a"), (2, None)]
        after = [(1, "a"), (1, "b"), (2, None)]
        result = reconcile(before, after)
        self.assertEqual(result["missing"], {(1, "a"): 1})
        self.assertEqual(result["extra"], {(1, "b"): 1})


if __name__ == "__main__":
    unittest.main()
