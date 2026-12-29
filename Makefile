# Repository interface for the handbook. Each core target follows the contract in
# Hypertrial Make v1.0.0. Runtime and tests are standard library only; ruff and
# mypy live in .venv, created by setup.

.DEFAULT_GOAL := help
.PHONY: help setup build test lint format format-check typecheck check validate verify ci clean serve sync-standards install-pre-push

PYTHON ?= python3
PORT ?= 8000
TAG ?=
COMMIT ?=
VENV := .venv
PY := $(VENV)/bin/python
RUFF := $(VENV)/bin/ruff
MYPY := $(VENV)/bin/mypy
STAMP := $(VENV)/.stamp
override DIST := dist

help:
	@printf '%s\n' \
	  'Hypertrial Handbook: one definition and one example for each Hypertrial term.' \
	  '' \
	  'Prerequisites: Python 3.12+ (set PYTHON= to choose); network for setup and sync-standards;' \
	  '  git for install-pre-push; run setup before check or ci.' \
	  'Side effects: setup writes .venv/; build, verify and serve write dist/; test and check write only ignored caches;' \
	  '  clean removes dist/; format rewrites scripts/*.py; sync-standards rewrites upstream/;' \
	  '  install-pre-push sets git config core.hooksPath.' \
	  '' \
	  'help              List commands and changes nothing' \
	  'setup             Create .venv and install the pinned ruff and mypy (uses network)' \
	  'build             Validate terms/ and write dist/terms.json and dist/site/' \
	  'test              Run the unit tests (standard library only)' \
	  'lint              Run ruff check and syntax-check the pre-push hook, without fixes' \
	  'format            Run ruff format on scripts/ (rewrites files)' \
	  'format-check      Run ruff format --check on scripts/ without edits' \
	  'typecheck         Run mypy --strict on scripts/' \
	  'check             Run format-check, lint, typecheck, test, validate and shared file checks' \
	  'validate          Check terms/ against the pinned standards index (part of check and verify)' \
	  'verify            Validate terms/ and check that two builds are byte-identical' \
	  'ci                Run build, check and verify (also the pre-push gate)' \
	  'clean             Remove dist/ only; keeps .venv' \
	  'serve             Extension: build, then serve dist/site on 127.0.0.1:$(PORT) in the foreground' \
	  'sync-standards    Vendor a release: make sync-standards TAG=v1.0.0 COMMIT=<full commit id>' \
	  'install-pre-push  Point git core.hooksPath at .githooks (changes git config)'

setup: $(STAMP)

$(PY):
	@$(PYTHON) -c 'import sys; sys.exit(0 if sys.version_info >= (3, 12) else 1)' || { echo 'Python 3.12+ is required; set PYTHON=/path/to/python3.12' >&2; exit 1; }
	$(PYTHON) -m venv $(VENV)

$(STAMP): requirements-dev.txt | $(PY)
	$(PY) -m pip install --disable-pip-version-check --requirement requirements-dev.txt
	touch $(STAMP)

build:
	$(PYTHON) scripts/build.py --out $(DIST)

test:
	$(PYTHON) -m unittest discover -s scripts
	$(PYTHON) -m unittest discover -s publication -p 'test_*.py'

lint: $(STAMP)
	$(RUFF) check scripts
	sh -n .githooks/pre-push

format: $(STAMP)
	$(RUFF) format scripts

format-check: $(STAMP)
	$(RUFF) format --check scripts

typecheck: $(STAMP)
	$(MYPY) --strict scripts

check: format-check lint typecheck test validate
	$(PY) publication/sync_shared.py

validate:
	$(PYTHON) scripts/validate.py

verify: validate
	rm -rf $(DIST)/verify
	$(PYTHON) scripts/build.py --out $(DIST)/verify/first
	$(PYTHON) scripts/build.py --out $(DIST)/verify/second
	cmp $(DIST)/verify/first/terms.json $(DIST)/verify/second/terms.json
	cmp $(DIST)/verify/first/site/index.html $(DIST)/verify/second/site/index.html

ci: build check verify

clean:
	rm -rf $(DIST)

serve: build
	$(PYTHON) -m http.server $(PORT) --bind 127.0.0.1 --directory $(DIST)/site

sync-standards:
	@{ test -n "$(TAG)" && test -n "$(COMMIT)"; } || { echo 'usage: make sync-standards TAG=vX.Y.Z COMMIT=<full commit id>' >&2; exit 2; }
	$(PYTHON) scripts/sync_standards.py --tag "$(TAG)" --commit "$(COMMIT)"

install-pre-push:
	git config core.hooksPath .githooks
	@echo 'Git now runs .githooks/pre-push (make ci) before each push.'
