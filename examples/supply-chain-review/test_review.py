import unittest
from datetime import date
from review import fixture, review


class ReviewTests(unittest.TestCase):
    def test_healthy_release(self):
        self.assertEqual(review(**fixture()), [])

    def test_missing_component(self):
        data = fixture()
        data["inventory"].remove("runtime")
        self.assertIn(("missing component", ["runtime"]), review(**data))

    def test_digest_mismatch(self):
        data = fixture()
        data["artifact"] = b"changed"
        self.assertIn("digest mismatch", [finding[0] for finding in review(**data)])

    def test_expired_exception(self):
        data = fixture()
        data["inventory"].add("extra")
        data["exceptions"]["extra"] = date(2026, 11, 27)
        self.assertIn(("unapproved component", "extra"), review(**data))
        data["exceptions"]["extra"] = date(2026, 11, 28)
        self.assertEqual(review(**data), [])

    def test_retention(self):
        data = fixture()
        data["records"][0]["delete_by"] = date(2026, 11, 27)
        self.assertIn(("over-retained record", "sample"), review(**data))

    def test_missing_provenance(self):
        data = fixture()
        del data["provenance"]["builder"]
        self.assertIn(("incomplete provenance", None), review(**data))
