import unittest

from requirements import parse_markers


class RequirementParsingTests(unittest.TestCase):
    def test_wrapped_normative_text_and_reference_are_retained(self):
        source = """- **CH02-R06 MUST.** Record the authority, expiry and reopening trigger.
  Non-waivable controls block the action. Agents cannot approve their own exceptions.
- **CH02-R07 references CH19-R03.** Apply the shared decision criteria.
"""
        requirements, aliases = parse_markers(source)
        self.assertEqual(
            requirements,
            [
                (
                    "CH02-R06",
                    "MUST",
                    "Record the authority, expiry and reopening trigger. Non-waivable controls block the action. Agents cannot approve their own exceptions.",
                )
            ],
        )
        self.assertEqual(aliases, [("CH02-R07", "CH19-R03")])
