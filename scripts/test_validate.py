"""Failing-fixture tests for every rule in validate.py and handbook_lib.py."""

from __future__ import annotations

import contextlib
import io
import json
import re
import shutil
import tempfile
import unittest
from pathlib import Path

import validate
from handbook_fixture import (
    CORE_TARGET,
    EVIDENCE_REUSE,
    GATE,
    INDEX,
    make_repo,
    sha256_of_index,
    write_upstream,
)
from handbook_lib import REPOSITORY, check_terms, load_repository, parse_term, site_reserved_ids

FRONT: str = "---\nid: gate\nterm: Gate\nfamily: standards\nstandard: make#terms\n---\n"
REPO_ROOT = Path(__file__).resolve().parent.parent


def write_lock(root: Path, lock: dict[str, str]) -> None:
    (root / "upstream" / "standards.lock").write_text(
        json.dumps(lock, indent=2) + "\n", encoding="utf-8"
    )


class ValidateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.reset()

    def reset(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        make_repo(self.root)

    def write_term(self, term_id: str, text: str) -> None:
        (self.root / "terms" / f"{term_id}.md").write_text(text, encoding="utf-8")

    def rendered(self) -> list[str]:
        return [problem.render() for problem in load_repository(self.root).problems]

    def assertReports(self, fragment: str, location: str | None = None) -> None:
        """Assert a problem contains fragment, at 'path:line' when location is given."""
        messages = self.rendered()
        matches = [
            message
            for message in messages
            if fragment in message and (location is None or message.startswith(location + ": "))
        ]
        self.assertTrue(
            matches, f"expected {location or 'any location'} to report {fragment!r}; got {messages}"
        )

    def test_valid_fixture_has_no_problems(self) -> None:
        self.assertEqual(self.rendered(), [])
        self.assertEqual(len(load_repository(self.root).terms), 4)

    def test_front_matter_rules(self) -> None:
        cases: list[tuple[str, str, str, str]] = [
            ("no front matter", "Definition: x.\n", "terms/gate.md:1", "must start with a '---'"),
            (
                "front matter not closed",
                "---\nid: gate\nterm: Gate\nfamily: standards\n",
                "terms/gate.md:1",
                "not closed by '---'",
            ),
            (
                "unknown key",
                GATE.replace("see: [core-target]", "colour: red"),
                "terms/gate.md:5",
                "unknown front matter key 'colour'",
            ),
            (
                "duplicate key",
                GATE.replace("see: [core-target]", "see: [core-target]\nsee: [core-target]"),
                "terms/gate.md:6",
                "duplicate front matter key 'see'",
            ),
            (
                "missing required term",
                GATE.replace("term: Gate\n", ""),
                "terms/gate.md:1",
                "key 'term' is required",
            ),
            (
                "line without colon",
                GATE.replace("term: Gate", "Gate"),
                "terms/gate.md:3",
                "must look like 'key: value'",
            ),
            (
                "id has invalid form",
                GATE.replace("id: gate", "id: gate_x"),
                "terms/gate.md:2",
                "id must match",
            ),
            (
                "id differs from file name",
                GATE.replace("id: gate", "id: other"),
                "terms/gate.md:2",
                "must equal the file name 'gate'",
            ),
            (
                "family not allowed",
                GATE.replace("family: standards", "family: finance"),
                "terms/gate.md:4",
                "family must be assurance, data or standards",
            ),
            (
                "see is not a list",
                GATE.replace("see: [core-target]", "see: core-target"),
                "terms/gate.md:5",
                "see must be an inline list",
            ),
            (
                "see has five ids",
                GATE.replace("see: [core-target]", "see: [a, b, c, d, e]"),
                "terms/gate.md:5",
                "see lists 5 ids; the limit is 4",
            ),
            (
                "see names itself",
                EVIDENCE_REUSE.replace("see: [gate]", "see: [evidence-reuse]"),
                "terms/evidence-reuse.md:5",
                "must not name the term itself",
            ),
            (
                "see names unknown id",
                GATE.replace("see: [core-target]", "see: [nowhere]"),
                "terms/gate.md:5",
                "see names unknown id 'nowhere'",
            ),
            (
                "see id is malformed",
                GATE.replace("see: [core-target]", "see: [Core_Target]"),
                "terms/gate.md:5",
                "see id 'Core_Target' is not a valid id",
            ),
            (
                "see repeats an id",
                GATE.replace("see: [core-target]", "see: [core-target, core-target]"),
                "terms/gate.md:5",
                "see repeats an id",
            ),
            (
                "standard missing on standards term",
                GATE.replace("standard: make#terms\n", ""),
                "terms/gate.md:1",
                "standard is required when family is standards",
            ),
            (
                "standard on assurance term",
                EVIDENCE_REUSE.replace("see: [gate]", "see: [gate]\nstandard: make#terms"),
                "terms/evidence-reuse.md:6",
                "standard is only allowed when family is standards",
            ),
            (
                "standard malformed",
                GATE.replace("standard: make#terms", "standard: make"),
                "terms/gate.md:6",
                "standard must look like <standard-id>#<anchor>",
            ),
            (
                "standard id unknown",
                GATE.replace("standard: make#", "standard: nope#"),
                "terms/gate.md:6",
                "standard 'nope' is not in upstream/standards.json",
            ),
            (
                "standard anchor unknown",
                GATE.replace("make#terms", "make#nowhere"),
                "terms/gate.md:6",
                "standard anchor must be 'terms', the anchor upstream gives 'gate'",
            ),
            (
                "standard anchor is a real anchor but not the term's",
                GATE.replace("make#terms", "make#execution-and-results"),
                "terms/gate.md:6",
                "standard anchor must be 'terms', the anchor upstream gives 'gate'",
            ),
            (
                "standards term not listed under its standard",
                EVIDENCE_REUSE.replace("family: assurance", "family: standards").replace(
                    "see: [gate]", "standard: make#terms"
                ),
                "terms/evidence-reuse.md:2",
                "is not a term listed under standard 'make'",
            ),
            (
                "standards term has wrong family",
                CORE_TARGET.replace("family: standards", "family: assurance").replace(
                    "standard: make#terms\n", ""
                ),
                "terms/core-target.md:4",
                "family must be standards for 'core-target'",
            ),
            (
                "title repeats another title",
                GATE.replace("term: Gate", "term: EVIDENCE REUSE"),
                "terms/gate.md:3",
                "repeats terms/evidence-reuse.md",
            ),
        ]
        for name, text, location, fragment in cases:
            with self.subTest(name):
                self.reset()
                self.write_term(location.split("/")[1].split(".md")[0], text)
                self.assertReports(fragment, location)

    def test_body_rules(self) -> None:
        long_definition = "Definition: " + " ".join(["word"] * 31) + "."
        long_example = "Example: " + " ".join(["word"] * 61) + "."
        long_code_prose = "Example: " + " ".join(["word"] * 31) + "\n\n```\nx = 1\n```\n"
        nine_lines = "Definition: One thing.\n\nExample: Run it.\n\n```\n" + "x = 1\n" * 9 + "```\n"
        cases: list[tuple[str, str, str, str | None]] = [
            (
                "body must start with Definition",
                "Summary: One thing.\n\nExample: Use it.\n",
                "body must start with a 'Definition:' paragraph",
                "terms/gate.md:7",
            ),
            (
                "Example must follow a blank line",
                "Definition: One thing.\nExample: Use it.\n",
                "'Example:' must follow the definition after a blank line",
                "terms/gate.md:8",
            ),
            (
                "definition is two paragraphs",
                "Definition: One thing.\n\nExtra sentence.\n\nExample: Use it.\n",
                "definition must be a single paragraph",
                "terms/gate.md:7",
            ),
            (
                "definition over 30 words",
                long_definition + "\n\nExample: Use it.\n",
                "definition has 31 words; the limit is 30",
                "terms/gate.md:7",
            ),
            (
                "definition has two sentences",
                "Definition: One thing. Another thing.\n\nExample: Use it.\n",
                "definition must be one sentence",
                "terms/gate.md:7",
            ),
            (
                "definition lacks a period",
                "Definition: No final period\n\nExample: Use it.\n",
                "definition must end with a period",
                "terms/gate.md:7",
            ),
            (
                "body has no Example",
                "Definition: One thing.\n",
                "body must contain an 'Example:' block",
                "terms/gate.md:7",
            ),
            (
                "example is empty",
                "Definition: One thing.\n\nExample:\n",
                "example is empty",
                "terms/gate.md:9",
            ),
            (
                "example prose over 60 words",
                "Definition: One thing.\n\n" + long_example + "\n",
                "example prose has 61 words; the limit is 60",
                "terms/gate.md:9",
            ),
            (
                "example with code has prose over 30 words",
                "Definition: One thing.\n\n" + long_code_prose,
                "limit is 30 when it includes a code block",
                "terms/gate.md:9",
            ),
            (
                "code block over 8 lines",
                nine_lines,
                "code block has 9 lines; the limit is 8",
                "terms/gate.md:9",
            ),
            (
                "empty code block",
                "Definition: One thing.\n\nExample: Run it.\n\n```\n```\n",
                "code block is empty",
                "terms/gate.md:11",
            ),
            (
                "unclosed tilde fence",
                "Definition: One thing.\n\nExample: Run it.\n\n~~~\na = 1\n",
                "code block is not closed by a line containing only ~~~",
                "terms/gate.md:11",
            ),
            (
                "lower-case word after a period is a second sentence",
                "Definition: One thing. another thing.\n\nExample: Use it.\n",
                "definition must be one sentence",
                "terms/gate.md:7",
            ),
            (
                "question mark followed by text is a second sentence",
                "Definition: Is it done? Yes.\n\nExample: Use it.\n",
                "definition must be one sentence",
                "terms/gate.md:7",
            ),
            (
                "prose after a code block counts toward the 30-word limit",
                "Definition: One thing.\n\nExample: Run it.\n\n```\nx\n```\n\n"
                + " ".join(["word"] * 29)
                + "\n",
                "example prose has 31 words; the limit is 30 when it includes a code block",
                "terms/gate.md:9",
            ),
            (
                "second code block after prose",
                "Definition: One thing.\n\nExample: Run it.\n\n```\na\n```\n\nMiddle.\n\n"
                "```\nb\n```\n",
                "example may contain at most one fenced code block",
                "terms/gate.md:9",
            ),
            (
                "two code blocks",
                "Definition: One thing.\n\nExample: Run it.\n\n```\na\n```\n\n```\nb\n```\n",
                "example may contain at most one fenced code block",
                "terms/gate.md:9",
            ),
            (
                "unclosed code block",
                "Definition: One thing.\n\nExample: Run it.\n\n```\na = 1\n",
                "code block is not closed",
                "terms/gate.md:11",
            ),
        ]
        for name, body, fragment, location in cases:
            with self.subTest(name):
                self.reset()
                self.write_term("gate", FRONT + body)
                self.assertReports(fragment, location)

    def test_accepted_forms(self) -> None:
        accepted = {
            "tilde fence": "Definition: One thing.\n\nExample: Run it.\n\n~~~\nx = 1\n~~~\n",
            "abbreviations do not end a sentence": (
                "Definition: Use tools, e.g. make, and i.e. ci, daily.\n\nExample: Run it.\n"
            ),
            "prose after a code block within 30 words": (
                "Definition: One thing.\n\nExample: Run it.\n\n```\nx\n```\n\n"
                + " ".join(["word"] * 25)
                + "\n"
            ),
        }
        for name, body in accepted.items():
            with self.subTest(name):
                self.reset()
                self.write_term("gate", FRONT + body)
                self.assertEqual(self.rendered(), [])

    def test_body_limits_are_inclusive(self) -> None:
        definition_30 = "Definition: " + " ".join(["word"] * 29) + "."
        example_60 = "Example: " + " ".join(["word"] * 59) + "."
        self.write_term("gate", FRONT + definition_30 + "\n\n" + example_60 + "\n")
        self.assertEqual(self.rendered(), [])

    def test_missing_and_unreadable_upstream(self) -> None:
        cases: list[tuple[str, str, str]] = [
            ("upstream/standards.json", "upstream/standards.json:1", "missing or unreadable"),
            ("upstream/standards.lock", "upstream/standards.lock:1", "missing or unreadable"),
        ]
        for name, location, fragment in cases:
            with self.subTest(name):
                self.reset()
                (self.root / name).unlink()
                self.assertReports(fragment, location)

    def test_upstream_pin_rules(self) -> None:
        with self.subTest("lock digest does not match vendored index"):
            self.reset()
            index = self.root / "upstream" / "standards.json"
            index.write_bytes(index.read_bytes() + b"\n")
            self.assertReports(
                "does not match upstream/standards.json", "upstream/standards.lock:1"
            )
        with self.subTest("index schema is not 1"):
            self.reset()
            write_upstream(self.root, {**INDEX, "schema": 2})
            self.assertReports("schema must be 1", "upstream/standards.json:1")
        with self.subTest("lock tag differs from index version"):
            self.reset()
            write_upstream(self.root, tag="v2.0.0")
            self.assertReports(
                "does not match standards.json version 1.0.0", "upstream/standards.lock:1"
            )
        with self.subTest("lock tag is malformed"):
            self.reset()
            write_upstream(self.root, tag="1.0.0")
            self.assertReports("tag must look like vX.Y.Z", "upstream/standards.lock:1")
        with self.subTest("lock omits the commit"):
            self.reset()
            write_lock(
                self.root, {"repository": REPOSITORY, "tag": "v1.0.0", "sha256": sha256_of_index()}
            )
            self.assertReports(
                "standards.lock.commit must be a non-empty string", "upstream/standards.lock:1"
            )
        with self.subTest("lock commit is not a full object id"):
            self.reset()
            write_upstream(self.root, commit="abc123")
            self.assertReports(
                "commit must be 40 or 64 lowercase hex digits", "upstream/standards.lock:1"
            )
        with self.subTest("lock commit is uppercase"):
            self.reset()
            write_upstream(self.root, commit="A" * 40)
            self.assertReports(
                "commit must be 40 or 64 lowercase hex digits", "upstream/standards.lock:1"
            )
        with self.subTest("lock repository is another project"):
            self.reset()
            write_lock(
                self.root,
                {
                    "repository": "example/other",
                    "tag": "v1.0.0",
                    "commit": "a" * 40,
                    "sha256": sha256_of_index(),
                },
            )
            self.assertReports(
                "repository must be hypertrial/standards", "upstream/standards.lock:1"
            )
        with self.subTest("lock digest is not lower-case hex"):
            self.reset()
            write_lock(
                self.root,
                {"repository": REPOSITORY, "tag": "v1.0.0", "commit": "a" * 40, "sha256": "F" * 64},
            )
            self.assertReports(
                "sha256 must be 64 lowercase hex digits", "upstream/standards.lock:1"
            )
        with self.subTest("40-character and 64-character commits are both accepted"):
            for commit in ("a" * 40, "b" * 64):
                self.reset()
                write_upstream(self.root, commit=commit)
                self.assertEqual(self.rendered(), [])
        with self.subTest("index has a standard without terms list"):
            self.reset()
            broken = {**INDEX, "standards": [{**INDEX["standards"][0], "terms": "gate"}]}
            write_upstream(self.root, broken)
            self.assertReports("terms must be a list", "upstream/standards.json:1")

    def test_broken_standards_term_file_is_not_reported_as_missing(self) -> None:
        broken = CORE_TARGET.replace("Definition: One of", "Summary: One of")
        self.write_term("core-target", broken)
        messages = self.rendered()
        self.assertIn(
            "terms/core-target.md:7: body must start with a 'Definition:' paragraph", messages
        )
        self.assertFalse(
            any("missing file for standards term 'core-target'" in m for m in messages)
        )

    def test_reserved_site_ids_are_rejected(self) -> None:
        for name in ("top", "search", "count", "empty"):
            with self.subTest(name):
                self.reset()
                self.write_term(
                    name,
                    f"---\nid: {name}\nterm: Reserved {name}\nfamily: assurance\n---\n"
                    "Definition: A term whose id collides with the page.\n\n"
                    "Example: Not a real term.\n",
                )
                self.assertReports(
                    f"id '{name}' is reserved by the site template", f"terms/{name}.md:2"
                )

    def test_site_reserved_ids_come_from_the_template(self) -> None:
        reserved = site_reserved_ids()
        for name in ("top", "search", "count", "empty"):
            self.assertIn(name, reserved)
        self.assertNotIn("gate", reserved)

    def test_coverage_requires_a_file_for_each_standards_term(self) -> None:
        (self.root / "terms" / "core-target.md").unlink()
        self.assertReports(
            "missing file for standards term 'core-target'", "terms/core-target.md:1"
        )

    def test_terms_directory_and_files(self) -> None:
        with self.subTest("terms directory missing"):
            self.reset()
            shutil.rmtree(self.root / "terms")
            self.assertReports("directory is missing", "terms:1")
        with self.subTest("stray file in terms"):
            self.reset()
            (self.root / "terms" / "notes.txt").write_text("hello\n", encoding="utf-8")
            self.assertReports("only <id>.md files may live in terms/", "terms/notes.txt:1")

    def test_version_file(self) -> None:
        (self.root / "VERSION").write_text("one\n", encoding="utf-8")
        self.assertReports("must contain a version such as 1.0.0", "VERSION:1")

    def test_hidden_files_in_terms_are_ignored(self) -> None:
        (self.root / "terms" / ".DS_Store").write_bytes(b"\x00")
        self.assertEqual(self.rendered(), [])

    def test_duplicate_ids_are_reported(self) -> None:
        # File names make ids unique on disk, so exercise the cross-file rule directly.
        first, _ = parse_term("terms/gate.md", GATE)
        second, _ = parse_term("terms/gate.md", GATE)
        assert first is not None and second is not None
        messages = [problem.render() for problem in check_terms([first, second], None)]
        self.assertIn("terms/gate.md:2: id 'gate' is already used by terms/gate.md", messages)

    def test_cli_prints_path_line_message_and_exits_nonzero(self) -> None:
        self.write_term("gate", FRONT + "Definition: One thing.\n")
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            status = validate.main(["--root", str(self.root)])
        self.assertEqual(status, 1)
        lines = stderr.getvalue().splitlines()
        self.assertTrue(lines)
        for line in lines:
            self.assertRegex(line, r"^[^ ]+:\d+: .+$")

    def test_cli_succeeds_on_valid_repository(self) -> None:
        stdout = io.StringIO()
        stderr = io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            status = validate.main(["--root", str(self.root)])
        self.assertEqual(status, 0, stderr.getvalue())
        self.assertEqual(stdout.getvalue(), "ok: 4 terms validated\n")
        self.assertEqual(stderr.getvalue(), "")

    def test_problem_output_is_deterministic_and_formatted(self) -> None:
        self.write_term("gate", GATE.replace("see: [core-target]", "see: [nowhere]"))
        first = self.rendered()
        second = self.rendered()
        self.assertEqual(first, second)
        self.assertTrue(all(re.match(r"^[^ ]+:\d+: ", message) for message in first))


class RealRepositoryTests(unittest.TestCase):
    def test_real_repository_loads_with_zero_problems(self) -> None:
        repo = load_repository(REPO_ROOT)
        self.assertEqual([problem.render() for problem in repo.problems], [])
        self.assertGreater(len(repo.terms), 0)


if __name__ == "__main__":
    unittest.main()
