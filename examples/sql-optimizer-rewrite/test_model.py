import unittest

from model import reference


class QueryTests(unittest.TestCase):
    def test_null_and_duplicate_semantics(self):
        rows = [("a", 2), ("a", 2), ("b", None), (None, 3), ("b", -1)]
        self.assertEqual(reference(rows), [("a", 4), ("b", -1)])

    def test_distinct_control_changes_result(self):
        rows = [("a", 2), ("a", 2), ("b", None)]
        self.assertNotEqual(reference(rows), reference(set(rows)))


if __name__ == "__main__":
    unittest.main()
