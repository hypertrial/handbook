# Release evidence review

A release owner reviews a synthetic inventory, digest record, exception list, and retention deadline. The [report](report.md) records observed results and the decision.

```sh
python3 -m unittest discover -s examples/supply-chain-review -v
```

The manifest is the expected component list and the inventory is the proposed release inventory. The example assumes the inputs and digest record are authentic. Inventory agreement does not establish completeness relative to a real build. A matching digest does not authenticate its source. Exceptions allow extra components only through their expiry date. Retention deadlines represent records awaiting deletion.

The maintainer owns inventory and digest discrepancies. The privacy owner owns retention findings. The release owner may proceed after reviewing and resolving findings or recording an exception and its owner.

## Specialist lab

Set `LAB_BIN_DIR` to a temporary directory, run `bash examples/supply-chain-review/lab/install.sh`, and add that directory to `PATH`. Then run `bash examples/supply-chain-review/lab/run.sh`. Installation needs network access, curl and Python. The installer downloads CycloneDX CLI 0.29.1 from its official release, checks its published SHA-256 on supported Linux and macOS platforms, then checks one valid and one intentionally invalid CycloneDX 1.6 document. The invalid fixture lacks a component name. [Release metadata](https://github.com/CycloneDX/cyclonedx-cli/releases/tag/v0.29.1)

Schema validity, inventory completeness, digest equality, and provenance authenticity require separate evidence. See the [track](../../guide/tracks/security-and-privacy.md).

For provenance, assess an authenticated attestation that binds the exact candidate digest to the builder identity, source revision, build materials, and build process. A digest comparison relies on the expected digest's authenticity. The lab checks the published checksum and two schema fixtures, and does not assess such an attestation.
