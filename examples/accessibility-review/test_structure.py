from html.parser import HTMLParser
from pathlib import Path
import unittest


FORM = Path(__file__).with_name("queue-form.html")


class Structure(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.elements = []
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))


def check_form(html):
    structure = Structure(html)
    inputs = [attrs for tag, attrs in structure.elements if tag == "input"]
    labels = [attrs for tag, attrs in structure.elements if tag == "label"]
    if (
        len(inputs) != 1
        or len(labels) != 1
        or inputs[0].get("id") != labels[0].get("for")
    ):
        raise AssertionError("A1: one explicit label must identify the job input")
    if not inputs[0].get("id") or "required" not in inputs[0]:
        raise AssertionError("A1: the labelled input must be required")
    roles = [attrs.get("role") for _, attrs in structure.elements]
    if roles.count("alert") != 1 or roles.count("status") != 1:
        raise AssertionError(
            "A2: errors and successful submissions need distinct feedback regions"
        )
    controls = [
        (tag, attrs) for tag, attrs in structure.elements if tag in ("input", "button")
    ]
    if [tag for tag, _ in controls] != ["input", "button"] or any(
        "tabindex" in attrs for _, attrs in controls
    ):
        raise AssertionError(
            "A3: the job input must precede the submit button without overrides"
        )


class StructureTests(unittest.TestCase):
    def test_form_contract(self):
        check_form(FORM.read_text(encoding="utf-8"))

    def test_known_bad_label(self):
        fixture = FORM.read_text(encoding="utf-8")
        with self.assertRaisesRegex(AssertionError, "A1"):
            check_form(fixture.replace('for="job"', 'for="other"'))

    def test_known_bad_focus_override(self):
        fixture = FORM.read_text(encoding="utf-8")
        with self.assertRaisesRegex(AssertionError, "A3"):
            check_form(fixture.replace("<button", '<button tabindex="1"'))
