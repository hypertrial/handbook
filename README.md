<a id="software-verification"></a>
<a id="software-assurance-handbook"></a>

# Assurance Engineering Handbook

An engineer and an AI agent can both run a test. Deciding what the result means takes a precise claim, a reason to trust the check and a clear account of what remains uncertain. This handbook shows how to put those pieces together, from requirements to retirement.

[Read the handbook](guide/index.md) · [Adopt it in a project](guide/adoption.md) · [Agent instructions](AGENTS.md) · [Make command standard](guide/make-v0.1.0.md)

<a id="layout"></a>

## Start here

Start with a queue that must reject an item when full. From the repository root, run the following with Python 3.12 or later. The example uses only the standard library.

```sh
python3 -m unittest discover -s examples/bounded-queue -v
```

Read [the capacity rule](examples/bounded-queue/README.md#contract) and [the report](examples/bounded-queue/report.md). The suite checks the expected behavior and deliberately faulty variants. Passing those checks supports the sequential examples exercised here. Concurrent use needs its own evidence. Continue with the [first assurance walkthrough](guide/index.md#first-assurance-walkthrough).

| If you need to… | Start with |
|---|---|
| Decide what to ask of the software | [Requirements validation](guide/core/requirements-validation.md) |
| Choose a check for a specific claim | [Evidence method finder](guide/index.md#choose-an-evidence-method) |
| Understand a passing, failing, or inconclusive result | [Evidence vocabulary](AGENTS.md#11-evidence-kinds) and [assurance cases](guide/core/assurance-cases.md) |
| Decide whether to release or reopen a decision | [Release and operations](guide/core/release-and-operations.md) |
| Run an assurance case | [Queue migration release case](examples/queue-migration-release/README.md) · [All worked cases](guide/index.md#worked-evidence) |
| Find a chapter or specialist topic | [Chapter catalogue](guide/index.md#chapter-catalogue) · [Specialist tracks](guide/index.md#specialist-tracks) |
| Check what evidence is available for a topic | [Coverage and evidence map](guide/coverage.md) |

AI agents start at [AGENTS.md](AGENTS.md) and load the pages relevant to the task. Use the [assurance report template](templates/assurance-report.md) when reporting evidence. See [Contributing](CONTRIBUTING.md) for chapter and review conventions.

The [conformance map](guide/conformance.md) connects the operating contract, chapters and cases in this Git revision. [Hypertrial Standards](https://github.com/hypertrial/standards/blob/v0.1.0/standards/make.md) defines the twelve core Make commands. The handbook explains how to use them. All essential guidance is available in this checkout.

For a first adoption, select a profile and one bounded release decision. Record the applicable requirements and run a healthy change, a seeded fault, and an evidence-invalidation control. [Adoption guide](guide/adoption.md) · [Requirement register](guide/requirements.md)

## Run locally

On macOS or Linux, use Make and Python 3.12 or later with `venv` support. Run this from the repository root or an extracted portable bundle that includes the Makefile.

```sh
make serve
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). The first run installs the documentation dependencies in `.venv`. Press Ctrl+C to stop, or use `make serve PORT=8080` to choose another port.

## Using it in another project

Use a clean Git checkout or [prepare a versioned package](CONTRIBUTING.md#use-a-versioned-package). Record the full commit from `git rev-parse HEAD` in the checkout or from the verified package manifest. Keep that pin in the adopting project with the scope and selected requirements. Review changes to those requirements and rerun affected checks before updating the pin.

1. For a project without root agent instructions or conflicting paths, copy `AGENTS.md`, `guide/`, `templates/`, `examples/`, `LICENSE.md` and the complete `LICENSES/` directory into its root. Keep their relative paths.
2. If the project already has root instructions or conflicting paths, copy the same bundle into `docs/verification/`. Add the following instruction to the existing or new root `AGENTS.md` so a session started at the root can find the nested file.

   ```markdown
   For software assurance tasks, read [the assurance instructions](docs/verification/AGENTS.md) and follow the relevant topic links.
   ```
3. For Claude Code, retain the existing `CLAUDE.md` content and add the corresponding import, `@AGENTS.md` for the root layout or `@docs/verification/AGENTS.md` for the nested layout.

Run the case commands from the bundle root, the directory containing `examples/`. For a nested installation, run `cd docs/verification` from the host repository root before running those commands.

The handbook is readable directly on GitHub and as a [local searchable preview](#run-locally).

In a Git checkout, run `make install-pre-push` to enable the versioned push gate. Pushes to `main` retain verified site and source ZIPs locally. See the [pre-push prerequisites and commands](CONTRIBUTING.md#install-the-pre-push-gate) and [package instructions](CONTRIBUTING.md#use-a-versioned-package).

<a id="conventions"></a>

## Licensing

The [licensing guide](LICENSE.md) covers attribution, the CC BY 4.0 handbook text, MIT software and templates, and third-party notices. Preserve the licenses when copying material into another project.

## Coverage and sources

The [handbook index](guide/index.md) lists lifecycle chapters, method references, specialist tracks, and runnable cases. The [reference list](guide/references.md) records the original courses and sources for expanding lifecycle and specialist coverage.
