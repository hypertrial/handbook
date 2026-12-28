"""Parse and check the handbook's term files and the pinned standards index.

Standard library only. Shared by validate.py, build.py and the tests. Every
rule reported here has a failing-fixture test in test_validate.py.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Final

SCHEMA: Final = 1
REPOSITORY: Final = "hypertrial/standards"
FAMILIES: Final = ("assurance", "data", "standards")
FRONT_MATTER_KEYS: Final = frozenset({"id", "term", "family", "see", "standard"})
REQUIRED_KEYS: Final = ("id", "term", "family")
MAX_SEE: Final = 4
DEFINITION_WORD_LIMIT: Final = 30
EXAMPLE_WORD_LIMIT: Final = 60
EXAMPLE_WORD_LIMIT_WITH_CODE: Final = 30
CODE_LINE_LIMIT: Final = 8
FENCE_MARKERS: Final = ("```", "~~~")
ABBREVIATIONS: Final = frozenset({"e.g.", "i.e.", "etc.", "vs.", "cf.", "approx.", "incl.", "esp."})
UPSTREAM_INDEX: Final = "upstream/standards.json"
UPSTREAM_LOCK: Final = "upstream/standards.lock"
VERSION_FILE: Final = "VERSION"
SITE_TEMPLATE: Final = Path(__file__).resolve().parent.parent / "site" / "template.html"

_ID: Final = r"[a-z0-9]+(?:-[a-z0-9]+)*"
ID_RE: Final = re.compile(_ID)
STANDARD_RE: Final = re.compile(rf"({_ID})#({_ID})")
KEY_RE: Final = re.compile(r"[a-z]+")
TAG_RE: Final = re.compile(r"v\d+\.\d+\.\d+")
VERSION_RE: Final = re.compile(r"\d+\.\d+\.\d+")
COMMIT_RE: Final = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")
SHA256_RE: Final = re.compile(r"[0-9a-f]{64}")
SENTENCE_BREAK_RE: Final = re.compile(r"[.?!]\s+\S")
SITE_ID_RE: Final = re.compile(r'\sid="([^"]+)"')


class ManifestError(ValueError):
    """A JSON document does not have the shape the handbook needs."""


@dataclass(frozen=True, order=True)
class Problem:
    path: str
    line: int
    message: str

    def render(self) -> str:
        return f"{self.path}:{self.line}: {self.message}"


@dataclass(frozen=True)
class StandardRef:
    standard_id: str
    anchor: str


@dataclass(frozen=True)
class Term:
    path: str
    lines: dict[str, int]
    id: str
    term: str
    family: str
    see: tuple[str, ...]
    standard: StandardRef | None
    definition: str
    example: str


@dataclass(frozen=True)
class Block:
    """One part of an example: a prose run or a fenced code block."""

    code: bool
    lines: tuple[str, ...]
    language: str = ""


@dataclass(frozen=True)
class StandardTerm:
    term: str
    id: str
    anchor: str
    definition: str


@dataclass(frozen=True)
class Standard:
    id: str
    title: str
    path: str
    anchors: tuple[str, ...]
    terms: tuple[StandardTerm, ...]


@dataclass(frozen=True)
class Index:
    version: str
    standards: dict[str, Standard]


@dataclass(frozen=True)
class Pin:
    repository: str
    tag: str
    commit: str
    sha256: str


@dataclass(frozen=True)
class Repository:
    root: Path
    version: str | None
    index: Index | None
    pin: Pin | None
    terms: tuple[Term, ...]
    problems: tuple[Problem, ...]


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def site_reserved_ids(template: Path = SITE_TEMPLATE) -> frozenset[str]:
    """Element ids the site template defines; a term may not reuse them."""
    return frozenset(SITE_ID_RE.findall(template.read_text(encoding="utf-8")))


def load_repository(root: Path) -> Repository:
    problems: list[Problem] = []
    index, pin = _load_upstream(root, problems)
    version = _load_version(root, problems)
    terms, stems = _load_terms(root, problems)
    problems.extend(
        check_terms(terms, index, present=frozenset(stems), reserved=site_reserved_ids())
    )
    return Repository(
        root=root,
        version=version,
        index=index,
        pin=pin,
        terms=tuple(terms),
        problems=tuple(sorted(problems)),
    )


def parse_index(data: bytes) -> Index:
    """Parse upstream/standards.json, the vendored copy of the standards index."""
    document = _object(_decode_json(data, "standards.json"), "standards.json")
    if document.get("schema") != SCHEMA:
        raise ManifestError("schema must be 1")
    version = _text(document, "version", "standards.json")
    standards: dict[str, Standard] = {}
    for raw_standard in _items(document, "standards", "standards.json"):
        entry = _object(raw_standard, "standards[]")
        standard_id = _text(entry, "id", "standards[]")
        where = f"standards[{standard_id}]"
        if standard_id in standards:
            raise ManifestError(f"duplicate standard id '{standard_id}'")
        terms: list[StandardTerm] = []
        for raw_term in _items(entry, "terms", where):
            record = _object(raw_term, f"{where}.terms[]")
            terms.append(
                StandardTerm(
                    term=_text(record, "term", where),
                    id=_text(record, "id", where),
                    anchor=_text(record, "anchor", where),
                    definition=_text(record, "definition", where),
                )
            )
        standards[standard_id] = Standard(
            id=standard_id,
            title=_text(entry, "title", where),
            path=_text(entry, "path", where),
            anchors=_texts(entry, "anchors", where),
            terms=tuple(terms),
        )
    return Index(version=version, standards=standards)


def parse_pin(data: bytes) -> Pin:
    """Parse upstream/standards.lock: the release tag, the commit it names and the index digest."""
    record = _object(_decode_json(data, "standards.lock"), "standards.lock")
    repository = _text(record, "repository", "standards.lock")
    tag = _text(record, "tag", "standards.lock")
    commit = _text(record, "commit", "standards.lock")
    sha256 = _text(record, "sha256", "standards.lock")
    if repository != REPOSITORY:
        raise ManifestError(f"repository must be {REPOSITORY}")
    if TAG_RE.fullmatch(tag) is None:
        raise ManifestError("tag must look like vX.Y.Z")
    if COMMIT_RE.fullmatch(commit) is None:
        raise ManifestError("commit must be 40 or 64 lowercase hex digits")
    if SHA256_RE.fullmatch(sha256) is None:
        raise ManifestError("sha256 must be 64 lowercase hex digits")
    return Pin(repository=repository, tag=tag, commit=commit, sha256=sha256)


def split_example(lines: Sequence[str]) -> tuple[list[Block], list[tuple[int, str]]]:
    """Split example lines into prose runs and fenced code blocks.

    The validator and the site renderer both use this function. Returns the
    blocks and (index, message) problems, where index points into lines.
    """
    blocks: list[Block] = []
    problems: list[tuple[int, str]] = []
    prose: list[str] = []
    index = 0
    while index < len(lines):
        stripped = lines[index].strip()
        marker = next((item for item in FENCE_MARKERS if stripped.startswith(item)), None)
        if marker is None:
            prose.append(lines[index])
            index += 1
            continue
        if prose:
            blocks.append(Block(code=False, lines=tuple(prose)))
            prose = []
        info = stripped[len(marker) :].split()
        language = info[0] if info else ""
        close = next(
            (number for number in range(index + 1, len(lines)) if lines[number].strip() == marker),
            None,
        )
        if close is None:
            problems.append((index, f"code block is not closed by a line containing only {marker}"))
            blocks.append(Block(code=True, lines=tuple(lines[index + 1 :]), language=language))
            break
        content = tuple(lines[index + 1 : close])
        if not any(line.strip() for line in content):
            problems.append((index, "code block is empty"))
        blocks.append(Block(code=True, lines=content, language=language))
        index = close + 1
    if prose:
        blocks.append(Block(code=False, lines=tuple(prose)))
    return blocks, problems


def parse_term(path: str, text: str) -> tuple[Term | None, list[Problem]]:
    """Parse one terms/<id>.md file. Returns the term when its required keys exist."""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return None, [Problem(path, 1, "file must start with a '---' front matter line")]
    if "---" not in lines[1:]:
        return None, [Problem(path, 1, "front matter is not closed by '---'")]
    close = lines.index("---", 1)

    problems: list[Problem] = []
    values: dict[str, str] = {}
    key_lines: dict[str, int] = {}
    for number, line in enumerate(lines[1:close], start=2):
        key, separator, value = line.partition(":")
        if not separator or KEY_RE.fullmatch(key) is None:
            problems.append(Problem(path, number, "front matter lines must look like 'key: value'"))
        elif key not in FRONT_MATTER_KEYS:
            problems.append(Problem(path, number, f"unknown front matter key '{key}'"))
        elif key in values:
            problems.append(Problem(path, number, f"duplicate front matter key '{key}'"))
        else:
            values[key] = value.strip()
            key_lines[key] = number

    missing = [key for key in REQUIRED_KEYS if not values.get(key)]
    for key in missing:
        problems.append(Problem(path, 1, f"front matter key '{key}' is required"))
    if missing:
        return None, problems

    def line_of(key: str) -> int:
        return key_lines.get(key, 1)

    term_id = values["id"]
    family = values["family"]
    stem = PurePosixPath(path).stem
    if ID_RE.fullmatch(term_id) is None:
        problems.append(Problem(path, line_of("id"), f"id must match {_ID}"))
    elif term_id != stem:
        problems.append(Problem(path, line_of("id"), f"id must equal the file name '{stem}'"))
    if family not in FAMILIES:
        problems.append(
            Problem(path, line_of("family"), "family must be assurance, data or standards")
        )

    see: tuple[str, ...] = ()
    if "see" in values:
        items = _parse_see(values["see"])
        if items is None:
            problems.append(
                Problem(
                    path, line_of("see"), "see must be an inline list such as [gate, upstream-pin]"
                )
            )
        else:
            see = tuple(items)
            if len(see) > MAX_SEE:
                problems.append(
                    Problem(
                        path, line_of("see"), f"see lists {len(see)} ids; the limit is {MAX_SEE}"
                    )
                )
            for item in see:
                if ID_RE.fullmatch(item) is None:
                    problems.append(
                        Problem(path, line_of("see"), f"see id '{item}' is not a valid id")
                    )
            if len(set(see)) != len(see):
                problems.append(Problem(path, line_of("see"), "see repeats an id"))

    standard: StandardRef | None = None
    if family == "standards" and "standard" not in values:
        problems.append(Problem(path, 1, "standard is required when family is standards"))
    if "standard" in values and family != "standards":
        problems.append(
            Problem(path, line_of("standard"), "standard is only allowed when family is standards")
        )
    if "standard" in values:
        match = STANDARD_RE.fullmatch(values["standard"])
        if match is None:
            problems.append(
                Problem(path, line_of("standard"), "standard must look like <standard-id>#<anchor>")
            )
        else:
            standard = StandardRef(standard_id=match.group(1), anchor=match.group(2))

    definition, example, body_problems = _parse_body(path, lines[close + 1 :], close + 2)
    problems.extend(body_problems)

    term = Term(
        path=path,
        lines=key_lines,
        id=term_id,
        term=values["term"],
        family=family,
        see=see,
        standard=standard,
        definition=definition,
        example=example,
    )
    return term, problems


def check_terms(
    terms: Sequence[Term],
    index: Index | None,
    present: frozenset[str] | None = None,
    reserved: frozenset[str] = frozenset(),
) -> list[Problem]:
    """Cross-file rules: unique ids and titles, reserved ids, see targets, standards coverage.

    present holds the id of every terms/*.md file on disk, including files that
    failed to parse, so a broken file is reported once rather than as missing.
    """
    problems: list[Problem] = []
    by_id: dict[str, Term] = {}
    by_title: dict[str, Term] = {}
    for term in terms:
        if term.id in by_id:
            problems.append(
                Problem(
                    term.path,
                    term.lines.get("id", 1),
                    f"id '{term.id}' is already used by {by_id[term.id].path}",
                )
            )
        else:
            by_id[term.id] = term
        if term.id in reserved:
            problems.append(
                Problem(
                    term.path,
                    term.lines.get("id", 1),
                    f"id '{term.id}' is reserved by the site template",
                )
            )
        key = term.term.casefold()
        if key in by_title:
            problems.append(
                Problem(
                    term.path,
                    term.lines.get("term", 1),
                    f"term '{term.term}' repeats {by_title[key].path}; "
                    "titles are unique case-insensitively",
                )
            )
        else:
            by_title[key] = term

    for term in terms:
        for see in term.see:
            if see == term.id:
                problems.append(
                    Problem(
                        term.path, term.lines.get("see", 1), "see must not name the term itself"
                    )
                )
            elif see not in by_id:
                problems.append(
                    Problem(term.path, term.lines.get("see", 1), f"see names unknown id '{see}'")
                )
        if index is not None and term.family == "standards" and term.standard is not None:
            problems.extend(_check_standard_ref(term, index))

    if index is not None:
        problems.extend(_check_coverage(by_id, index, present))
    return problems


def _check_standard_ref(term: Term, index: Index) -> list[Problem]:
    assert term.standard is not None
    ref = term.standard
    line = term.lines.get("standard", 1)
    standard = index.standards.get(ref.standard_id)
    if standard is None:
        return [
            Problem(term.path, line, f"standard '{ref.standard_id}' is not in {UPSTREAM_INDEX}")
        ]
    entry = next((item for item in standard.terms if item.id == term.id), None)
    if entry is None:
        return [
            Problem(
                term.path,
                term.lines.get("id", 1),
                f"id '{term.id}' is not a term listed under standard '{ref.standard_id}'",
            )
        ]
    if ref.anchor != entry.anchor:
        return [
            Problem(
                term.path,
                line,
                f"standard anchor must be '{entry.anchor}', the anchor upstream gives "
                f"'{term.id}' in standard '{ref.standard_id}'",
            )
        ]
    return []


def _check_coverage(
    by_id: dict[str, Term], index: Index, present: frozenset[str] | None
) -> list[Problem]:
    problems: list[Problem] = []
    owners: dict[str, str] = {}
    for standard in sorted(index.standards.values(), key=lambda item: item.id):
        for entry in standard.terms:
            if entry.id in owners:
                problems.append(
                    Problem(
                        UPSTREAM_INDEX,
                        1,
                        f"standards term '{entry.id}' is listed under both "
                        f"'{owners[entry.id]}' and '{standard.id}'",
                    )
                )
                continue
            owners[entry.id] = standard.id
            term = by_id.get(entry.id)
            if term is None:
                if present is not None and entry.id in present:
                    continue  # the file exists; its parse problems are already reported
                problems.append(
                    Problem(
                        f"terms/{entry.id}.md",
                        1,
                        f"missing file for standards term '{entry.id}' "
                        f"from standard '{standard.id}'",
                    )
                )
            elif term.family != "standards":
                problems.append(
                    Problem(
                        term.path,
                        term.lines.get("family", 1),
                        f"family must be standards for '{entry.id}', "
                        f"which standard '{standard.id}' defines",
                    )
                )
    return problems


def _parse_see(value: str) -> list[str] | None:
    if not (value.startswith("[") and value.endswith("]")):
        return None
    inner = value[1:-1].strip()
    if not inner:
        return []
    items = [item.strip() for item in inner.split(",")]
    if any(not item for item in items):
        return None
    return items


def _parse_body(path: str, body: list[str], first_line: int) -> tuple[str, str, list[Problem]]:
    """Split the body into one Definition paragraph and one Example block."""
    problems: list[Problem] = []
    example_at = next(
        (index for index, line in enumerate(body) if line.startswith("Example:")), None
    )
    if example_at is None:
        return (
            "",
            "",
            [
                Problem(
                    path, first_line, "body must contain an 'Example:' block after the definition"
                )
            ],
        )

    head = [
        (number, line.strip())
        for number, line in enumerate(body[:example_at], start=first_line)
        if line.strip()
    ]
    definition = ""
    if not head or not head[0][1].startswith("Definition:"):
        problems.append(Problem(path, first_line, "body must start with a 'Definition:' paragraph"))
    else:
        if head[-1][0] - head[0][0] + 1 != len(head):
            problems.append(Problem(path, head[0][0], "definition must be a single paragraph"))
        definition = " ".join(text for _, text in head)[len("Definition:") :].strip()
        problems.extend(_definition_problems(path, head[0][0], definition))
        if example_at == 0 or body[example_at - 1].strip():
            problems.append(
                Problem(
                    path,
                    first_line + example_at,
                    "'Example:' must follow the definition after a blank line",
                )
            )

    example_line = first_line + example_at
    raw = [body[example_at][len("Example:") :].strip(), *body[example_at + 1 :]]
    start = 0
    while start < len(raw) and not raw[start].strip():
        start += 1
    end = len(raw)
    while end > start and not raw[end - 1].strip():
        end -= 1
    lines = raw[start:end]

    blocks, fence_problems = split_example(lines)
    for index, message in fence_problems:
        problems.append(Problem(path, example_line + start + index, message))
    code_blocks = [block for block in blocks if block.code]
    prose_words = sum(
        len(line.split()) for block in blocks if not block.code for line in block.lines
    )
    if len(code_blocks) > 1:
        problems.append(
            Problem(path, example_line, "example may contain at most one fenced code block")
        )
    for block in code_blocks:
        if len(block.lines) > CODE_LINE_LIMIT:
            problems.append(
                Problem(
                    path,
                    example_line,
                    f"code block has {len(block.lines)} lines; the limit is {CODE_LINE_LIMIT}",
                )
            )
    limit = EXAMPLE_WORD_LIMIT_WITH_CODE if code_blocks else EXAMPLE_WORD_LIMIT
    if prose_words > limit:
        suffix = " when it includes a code block" if code_blocks else ""
        problems.append(
            Problem(
                path,
                example_line,
                f"example prose has {prose_words} words; the limit is {limit}{suffix}",
            )
        )
    if prose_words == 0 and not code_blocks:
        problems.append(Problem(path, example_line, "example is empty"))
    return definition, "\n".join(lines), problems


def _definition_problems(path: str, line: int, definition: str) -> list[Problem]:
    if not definition:
        return [Problem(path, line, "definition is empty")]
    problems: list[Problem] = []
    words = len(definition.split())
    if words > DEFINITION_WORD_LIMIT:
        problems.append(
            Problem(
                path, line, f"definition has {words} words; the limit is {DEFINITION_WORD_LIMIT}"
            )
        )
    if not definition.endswith("."):
        problems.append(Problem(path, line, "definition must end with a period"))
    elif _has_sentence_break(definition[:-1]):
        problems.append(Problem(path, line, "definition must be one sentence"))
    return problems


def _has_sentence_break(text: str) -> bool:
    """True when [.?!] is followed by whitespace and more text, except after an abbreviation."""
    for match in SENTENCE_BREAK_RE.finditer(text):
        if match.group(0)[0] == "." and _ends_abbreviation(text[: match.start() + 1]):
            continue
        return True
    return False


def _ends_abbreviation(prefix: str) -> bool:
    word = prefix.split()[-1].lower().lstrip("([\"'")
    return word in ABBREVIATIONS


def _load_upstream(root: Path, problems: list[Problem]) -> tuple[Index | None, Pin | None]:
    index_bytes = _read(root, UPSTREAM_INDEX, problems)
    lock_bytes = _read(root, UPSTREAM_LOCK, problems)
    index: Index | None = None
    if index_bytes is not None:
        try:
            index = parse_index(index_bytes)
        except ManifestError as exc:
            problems.append(Problem(UPSTREAM_INDEX, 1, str(exc)))
    pin: Pin | None = None
    if lock_bytes is not None:
        try:
            pin = parse_pin(lock_bytes)
        except ManifestError as exc:
            problems.append(Problem(UPSTREAM_LOCK, 1, str(exc)))
    if index_bytes is not None and pin is not None:
        digest = sha256_hex(index_bytes)
        if digest != pin.sha256:
            problems.append(
                Problem(
                    UPSTREAM_LOCK,
                    1,
                    f"sha256 {pin.sha256} does not match {UPSTREAM_INDEX} ({digest})",
                )
            )
    if index is not None and pin is not None and pin.tag.removeprefix("v") != index.version:
        problems.append(
            Problem(
                UPSTREAM_LOCK,
                1,
                f"tag {pin.tag} does not match standards.json version {index.version}",
            )
        )
    return index, pin


def _load_version(root: Path, problems: list[Problem]) -> str | None:
    data = _read(root, VERSION_FILE, problems)
    if data is None:
        return None
    value = data.decode("utf-8", errors="replace").strip()
    if VERSION_RE.fullmatch(value) is None:
        problems.append(Problem(VERSION_FILE, 1, "must contain a version such as 1.0.0"))
        return None
    return value


def _load_terms(root: Path, problems: list[Problem]) -> tuple[list[Term], list[str]]:
    """Parse terms/. Returns the parsed terms and the ids of every <id>.md file present."""
    directory = root / "terms"
    if not directory.is_dir():
        problems.append(Problem("terms", 1, "directory is missing"))
        return [], []
    terms: list[Term] = []
    stems: list[str] = []
    for path in sorted(directory.iterdir()):
        if path.name.startswith("."):
            continue  # hidden files such as .DS_Store are not terms
        rel = f"terms/{path.name}"
        if path.is_dir() or path.suffix != ".md":
            problems.append(Problem(rel, 1, "only <id>.md files may live in terms/"))
            continue
        stems.append(path.stem)
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            problems.append(Problem(rel, 1, "file is unreadable or not UTF-8"))
            continue
        term, file_problems = parse_term(rel, text)
        problems.extend(file_problems)
        if term is not None:
            terms.append(term)
    return terms, stems


def _read(root: Path, rel: str, problems: list[Problem]) -> bytes | None:
    try:
        return (root / rel).read_bytes()
    except OSError:
        problems.append(Problem(rel, 1, "file is missing or unreadable"))
        return None


def _decode_json(data: bytes, where: str) -> object:
    try:
        return json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ManifestError(f"{where} is not valid UTF-8 JSON: {exc}") from exc


def _object(value: object, where: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise ManifestError(f"{where} must be a JSON object")
    return value


def _items(record: dict[str, object], key: str, where: str) -> list[object]:
    value = record.get(key)
    if not isinstance(value, list):
        raise ManifestError(f"{where}.{key} must be a list")
    return value


def _text(record: dict[str, object], key: str, where: str) -> str:
    value = record.get(key)
    if not isinstance(value, str) or not value:
        raise ManifestError(f"{where}.{key} must be a non-empty string")
    return value


def _texts(record: dict[str, object], key: str, where: str) -> tuple[str, ...]:
    texts: list[str] = []
    for item in _items(record, key, where):
        if not isinstance(item, str) or not item:
            raise ManifestError(f"{where}.{key} must contain only non-empty strings")
        texts.append(item)
    return tuple(texts)
