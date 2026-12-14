PYTHON ?= python3
PORT ?= 8000
MENTAT ?= mentat
VERIFY_SCOPE ?= portable
CI_VERIFY_SCOPE ?= all
ifneq ($(filter ci,$(MAKECMDGOALS)),)
ACTIVE_VERIFY_SCOPE := $(CI_VERIFY_SCOPE)
else
ACTIVE_VERIFY_SCOPE := $(VERIFY_SCOPE)
endif
VENV_PYTHON := .venv/bin/python
DOCS_READY := .venv/handbook-docs-ready
DEV_READY := .venv/handbook-dev-ready

.DEFAULT_GOAL := help
.PHONY: help setup build test lint format format-check typecheck check verify ci install-pre-push pre-push clean serve mentat tooling-tests portable-cases

help:
	@echo 'Assurance Engineering Handbook (Make, POSIX shell, Python 3.12+ with venv)'
	@echo '  setup          Install pinned tooling into .venv (network on first run)'
	@echo '  build          Build the searchable site in .handbook-build/site'
	@echo '  test           Run tooling tests and portable case tests'
	@echo '  lint           Check Python lint and shell syntax'
	@echo '  format         Apply formatting to Python source'
	@echo '  format-check   Check Python formatting without writing source'
	@echo '  typecheck      Check Python code against the Python 3.12 type environment'
	@echo '  check          Run format-check, lint, typecheck and test'
	@echo '  verify         Check handbook structure and portable evidence (default)'
	@echo '                 VERIFY_SCOPE=all runs all labs, VERIFY_SCOPE=lab LAB=<name> runs one'
	@echo '  ci             Run build, check and verify (CI_VERIFY_SCOPE=all by default)'
	@echo '  install-pre-push  Install the push gate in this Git checkout'
	@echo '  pre-push       Run the full push gate for the committed HEAD'
	@echo '  clean          Remove the managed build output; preserve .venv and source'
	@echo '  serve          Preview on 127.0.0.1 (PORT=8000); build in a temporary directory'
	@echo '  mentat         Run Mentat local analysis on this repo (spends OpenAI API credit; not part of ci)'
	@echo 'Run make setup before quality and portable verification checks.'

setup: $(DEV_READY)

build: $(DOCS_READY)
	$(VENV_PYTHON) scripts/build_site.py --managed

test: tooling-tests portable-cases

tooling-tests:
	PYTHONDONTWRITEBYTECODE=1 $(VENV_PYTHON) -m unittest discover -s scripts -v

portable-cases:
	PYTHONDONTWRITEBYTECODE=1 $(VENV_PYTHON) scripts/check_examples.py

lint:
	$(VENV_PYTHON) -m ruff check --target-version py312 --no-cache scripts examples
	sh -n .githooks/pre-push
	find examples -name '*.sh' -type f -exec bash -c 'for script do bash -n "$$script" || exit; done' handbook-lint {} +

format:
	$(VENV_PYTHON) -m ruff format --target-version py312 --no-cache scripts examples

format-check:
	$(VENV_PYTHON) -m ruff format --check --target-version py312 --no-cache scripts examples

typecheck:
	@set -eu; \
	for directory in scripts examples/*; do \
		if test -d "$$directory"; then \
			$(VENV_PYTHON) -m mypy --config-file mypy.ini --no-incremental --cache-dir /dev/null "$$directory"; \
		fi; \
	done

check: format-check lint typecheck test

ifneq ($(ACTIVE_VERIFY_SCOPE),lab)
verify: portable-cases
endif
verify:
	PYTHONDONTWRITEBYTECODE=1 $(VENV_PYTHON) scripts/verify.py --scope "$(ACTIVE_VERIFY_SCOPE)" $(if $(LAB),--lab "$(LAB)")

ci: build check verify

install-pre-push:
	PYTHONDONTWRITEBYTECODE=1 $(PYTHON) scripts/pre_push.py --install

pre-push:
	PYTHONDONTWRITEBYTECODE=1 $(PYTHON) scripts/pre_push.py --ref HEAD

clean:
	$(PYTHON) scripts/build_site.py --clean-managed

serve: $(DOCS_READY)
	@set -eu; \
	preview_dir=$$(mktemp -d); \
	trap 'rm -rf "$$preview_dir"' EXIT; \
	$(VENV_PYTHON) scripts/build_site.py --output "$$preview_dir/site"; \
	$(VENV_PYTHON) -u -m http.server "$(PORT)" --bind 127.0.0.1 --directory "$$preview_dir/site"

mentat:
	@command -v "$(MENTAT)" >/dev/null 2>&1 || { echo 'mentat not found; install with: uv tool install <path-to-pinned-mentat-wheel>' >&2; exit 127; }
	"$(MENTAT)" $(MENTAT_ARGS)

$(VENV_PYTHON):
	$(PYTHON) -m venv .venv

$(DOCS_READY): requirements-docs.txt $(VENV_PYTHON)
	$(VENV_PYTHON) -m pip install -r requirements-docs.txt
	touch "$@"

$(DEV_READY): requirements-dev.txt $(DOCS_READY)
	$(VENV_PYTHON) -m pip install -r requirements-dev.txt
	touch "$@"
