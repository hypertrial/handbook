# Concurrent FIFO history case

The property is that a completed history admits a FIFO sequential order respecting real-time precedence. [history.py](history.py) records invocation and completion times around a lock-protected queue and checks histories by enumerating permutations against a separate tuple model. The checker accepts at most six calls from two clients and rejects malformed or overlapping calls by one client.

```sh
python3 -m unittest discover -s examples/formal-concurrency -v
```

The cases include an overlap that can be ordered legally, a non-overlapping wrong removal that cannot, bounds, and a four-call adapter history. [Report](report.md)

## Weak-memory lab

On an amd64 host with Docker, run from the handbook root:

```sh
sh examples/formal-concurrency/lab/run-ubuntu.sh
```

This runs the installer and litmus inside a container using the Ubuntu 24.04 amd64 image digest `sha256:9a04f13b3f80ef056361e30868593b1cfd2279fe19e4081cb93a90bf56819d6a`. The container installs its system packages from the Ubuntu archive snapshot at `2026-11-28T19:00:00Z`. The source tree is mounted read-only. The host needs network access to the image registry, Ubuntu snapshot, and opam package sources. Container packages and installed tools are discarded when the command exits.

For the initial HTTPS package downloads, the command mounts the host CA bundle read-only and configures apt to use it. It selects `/etc/ssl/certs/ca-certificates.crt` when present, then `/etc/ssl/cert.pem`. Set `LAB_CA_BUNDLE` to an absolute path to select a different nonempty bundle. The bundle and host certificate authorities are part of the download's trust base. Ubuntu's signed package metadata is also checked by apt.

The [installer](lab/install.sh) also runs directly on macOS or Linux with `opam`, `curl`, `python3`, `tar`, a C compiler, `m4`, `pkg-config`, and GMP development headers and libraries already available. Create an empty directory, set `LAB_BIN_DIR` to its absolute path, add it to `PATH`, run `sh examples/formal-concurrency/lab/install.sh`, then run `sh examples/formal-concurrency/lab/run.sh`. The installer creates a private temporary opam root, keeps it after a successful installation for the `herd7` link, and removes it if installation fails. Direct installation uses the host's system tools and libraries.

The [opam switch export](lab/herd-switch.export) records OCaml 4.14.2, herdtools7 7.58, and all 17 other installed package versions. The installer downloads opam repository commit `6ad1cd428ee10f2308a4ee6cfc30f9de4dffd8a6`, checks the archive SHA-256 `8b740a6589ab4b3fcd3d9e0de61622413cbcc04ea9e69aed6f6bba1df5e007f6`, and compares the installed switch against the export. It configures the official Opam content-addressed archive cache as the first package-source mirror after checking the repository snapshot. Opam checks source archives against the pinned metadata, including when a source comes from that cache. The herdtools7 source has SHA-512 `a8acfafe1b95867f50cfac41ec5f5d46f10a14babe3c6a34fcb412b89cbeb163de539f19a7f35690cf4ba1420480b0aaa17a7f4429f8482a810b1405bc224f94`. See the [package metadata](https://opam.ocaml.org/packages/herdtools7/herdtools7.7.58/) and [upstream instructions](https://github.com/herd/herdtools7/blob/7.58/INSTALL.md).

Run `sh examples/formal-concurrency/lab/test-install.sh` to exercise the installer's rejection of a corrupt archive and an unexpected package, and check that it configures the archive mirror. This test uses temporary mocked commands and needs Python 3.

The store-buffering test asks whether both loads can observe zero under the bundled SC and x86-TSO models. The script requires the SC result `Never` and the TSO result `Sometimes`. Sequential consistency rules that outcome out because it would require a cycle in the total order. The lab analyzes a model, and its output does not establish hardware behavior. Check the installed version and raw output before making a claim.
