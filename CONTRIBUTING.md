# Contributing

## Write for people and agents

Use one canonical Markdown page per numbered chapter. Follow the [chapter catalogue](guide/index.md#chapter-catalogue) and the format in the [repository conformance map](guide/conformance.md). Define terms in one place and link to the definition. Use descriptive headings, meaningful link text, and text equivalents for diagrams. Keep the lifecycle, method, and specialist entry points available.

Update the [coverage map](guide/coverage.md) when topic depth, linked evidence, review status, or an open gap changes. Keep each topic ID stable. With the documentation requirements installed, `python3 scripts/export_coverage.py` emits the machine-readable index from the Markdown table.

When requirements change, review the normative chapter text and regenerate the [versioned register](guide/requirements.md) with `.venv/bin/python scripts/requirements.py --write` after `make setup`. Tie CI and case observations to the requirement IDs. Keep check result, requirement status, and release decision distinct.

When a claim depends on a source, cite the primary source, edition and section when available. Identify the source's domain, whether the passage is a requirement or guidance, and whether you consulted a public summary. Mark hypothetical examples clearly. For runnable examples give commands, expected outcomes, prerequisites, and evidence bounds. Avoid copying standards text.

## Maintain the Make reference

[Hypertrial Standards](https://github.com/hypertrial/standards) owns the command definitions. Propose wording changes upstream. For an upgrade, review the tagged release and its impact on claims, then copy the exact `standards/make.md` bytes from that revision into a versioned file under `guide/`. Keep the MIT notice. Update chapter 06, the navigation links, the license map and the pinned SHA-256 in `scripts/check_chapters.py` together. The offline check rejects an edited or missing copy.

With a separate standards checkout available, verify the current snapshot from the handbook root. Replace the path below with that checkout's location.

```sh
git -C /path/to/standards show d057f690478ffd72f22b420cf4781a6c7674c8a0948d71969a986bddc3c00a25:standards/make.md | cmp - guide/make-v0.1.0.md
```

## Review and maintain evidence

- Give each change an author and an independent reviewer. The reviewer checks technical claims, source scope, and interpretations of evidence, and repeats any executable example. Record the revision, reviewer, outcome, open findings, and whether a human domain specialist participated.
- Label unresolved claims or unreviewed chapters as drafts. Mark introductory depth in the index even after technical review.
- Preserve existing public paths and heading anchors. If an existing heading must change, keep its old anchor and exercise it in review.
- Reopen affected evidence when a requirement, oracle, artifact, toolchain, environment, or source edition changes. Retain the prior evidence with its original revision.
- Treat remote reference availability as advisory. The pre-push gate checks navigation and runnable examples before Git sends a branch or tag.

## Run repository checks

With Make, Bash, and Python 3.12 or later with `venv`, from the repository root or the extracted standalone bundle run:

```sh
make setup
make check
make verify
```

`make` lists the commands and their effects. `make setup` installs pinned tools into `.venv`. `make format` is the source-writing format command. `make check` reads source and performs formatting, lint, type and routine test checks. `make verify` checks documentation and the portable claims. All portable examples use the standard library. The case runner lists each registered case, runs it in a separate process and reports any case that fails, times out, or lacks a test module. Run `git diff --check` separately in a checkout.

`make ci CI_VERIFY_SCOPE=portable` also builds the site. `make ci` uses the full lab scope. For one lab run `make verify VERIFY_SCOPE=lab LAB=sql-optimizer-rewrite`. Labs require network access to provision their isolated toolchains. Check each case README for recorded versions and reproduction commands. Required lab installation errors and inconclusive results fail the selected scope.

## Install the pre-push gate

Run `make install-pre-push` once per Git clone. It installs only the pre-push hook and preserves any existing custom hook. If your clone already owns that hook, integrate the versioned `.githooks/pre-push` launcher through your hook manager. Git runs installed hooks on the client, so every contributor who pushes must install it in their own clone.

The push gate needs Make, Bash, Git, and CPython 3.12 and 3.13 with `venv`. It looks up `python3.12` and `python3.13` on `PATH`. Set `HANDBOOK_PYTHON_312` and `HANDBOOK_PYTHON_313` for a push, or set the local Git keys `handbook.python312` and `handbook.python313` to the interpreter paths. The gate checks each outgoing commit in detached temporary checkouts with pinned tooling for both interpreters. Those checks use their own Python environments and ignore caller `PYTHONHOME` and `PYTHONPATH`. It runs affected specialist labs on branch pushes, including pushes to `main`, and all seven when pushing a tag. Unavailable comparison bases select every lab. Branch or tag deletions have no source to check.

For the full scope, have Docker available for the pinned Ubuntu 24.04 formal lab, which takes about an hour in a fully emulated x86_64 virtual machine on an arm64 host. Also have `zstd` for Lean, JDK 17 for Spark, and Playwright’s Chromium and Firefox system dependencies. The gate uses Python 3.12 for Iceberg, SQL, and dbt and Python 3.13 for the other labs. Install browser system dependencies separately on Linux. Lab provisioning and execution failures block the push. `make pre-push` runs the full gate for committed `HEAD` before a push.

Use an authenticated HTTPS push URL if the SSH connection closes while the local checks are running. The full gate can take several minutes, even when all dependencies are available.

Package readback runs for each outgoing revision. Pushes to `main` and tags also require completed chapter review and retain the validated archives under `.handbook-build/packages/<commit>/`. `make clean` preserves these archives.

## Add a case or specialist lab

Give each case a README with stable property identifiers and reproduction commands, small synthetic fixtures, portable tests, and a filled report. Use the same oracle for the healthy fixture and the deliberately failing control. State the artifact revision or fingerprint, concrete inputs, assumptions, and decision that follows from the evidence. Register the case in the example runner and link its README from its chapter and the [case index](guide/index.md#worked-evidence).

For a specialist lab, pin the tool and record where it comes from, its integrity check, and any dependencies resolved at install time. Keep installed tools, browser binaries, captured outputs, and secrets outside the example tree. The site stages Markdown, code, and fixture formats from that tree and omits local caches and generated artifacts directories.

The local push gate runs a pinned lab when its case tree changes, and all of them for a tag. Changes to prose or shared tooling alone select none, so run `make pre-push` or `make verify VERIFY_SCOPE=all` after changing how labs are installed or run. An empty selection is valid. A selected lab that fails or cannot run blocks the push.

## Build the searchable site

On macOS or Linux, use Make and Python 3.12 or later with `venv` support.

```sh
make serve
```

Open `http://127.0.0.1:8000`. Search for “condition coverage”, “rollback”, and “FIFO” to exercise method, lifecycle, and example discovery. The target installs the pinned documentation requirements into `.venv`, builds with MkDocs strict mode, and serves the temporary site on loopback. Press Ctrl+C and rerun `make serve` after an edit. Use `make serve PORT=8080` if port 8000 is occupied.

Use `make build` to build or refresh `.handbook-build/site`. `make clean` removes that site from the owned build directory. For a separate output location, install the documentation requirements and run `python3 scripts/build_site.py --output <fresh-directory>`.

## Use a versioned package

Find the verified ZIPs for a release in `.handbook-build/packages/<commit>/` on the checkout that ran the gate. Check the two ZIPs with `shasum -a 256 -c SHA256SUMS` or `sha256sum -c SHA256SUMS`. Each ZIP contains a `manifest.json` with the full commit and hashes of its payload files, and `coverage.json` with the topic index.

Extract the site ZIP and serve its directory on loopback with `python3 -m http.server 8000 --bind 127.0.0.1`. Extract the portable ZIP to use it as a standalone bundle. To install it inside an existing project, copy `AGENTS.md`, `guide/`, `templates/`, `examples/`, `LICENSE.md` and the complete `LICENSES/` directory into `docs/verification/` and route readers from the project's root agent instructions. Run example commands from the directory containing `examples/`.

To regenerate a package, install the documentation requirements and run `python3 scripts/package_handbook.py --ref <commit> --output <fresh-directory>` from a checkout that contains that commit. The packager reads committed files for the selected revision. Keep the interpreter, dependencies, and platform fixed when reproducing archive bytes.

The local gate reads back both archives before Git sends the commit. To repeat the readback use `python3 scripts/check_package.py <package-directory> --commit <commit>`. The command checks ZIP checksums, manifest payloads, exact commit, coverage exports, site routes, and the migration decisions in both installation layouts.
