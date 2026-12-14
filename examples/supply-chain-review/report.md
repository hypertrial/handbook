# Release evidence report

## Component and specification

The working-tree [review](review.py) and [tests](test_review.py), based on commit `0203f29`, examine a synthetic release. The properties are findings for missing manifest components, a digest mismatch, expired exceptions, missing provenance fields, and a record past its retention deadline. A healthy input produces no findings.

## Evidence

On macOS arm64 with CPython 3.14.10, `python3 -m unittest discover -s examples/supply-chain-review -v` completed six tests with no failures or skips. Each of the five bad fixtures produced its expected finding. The healthy fixture and an exception valid through the current date passed. The checks rely on the fixture manifest, digest, clock date and Python runtime. Results cover the concrete fixtures only. No random seed or filtering is used.

The equivalent combined install and validation command downloaded CycloneDX CLI 0.29.1 and checked its SHA-256 against release metadata. The tool accepted the valid CycloneDX 1.6 fixture and rejected the fixture missing a required name. This is tested schema validation for those two inputs. The CLI, its schema and release channel are trusted.

## Decision and residual risk

The hypothetical release owner accepts the healthy fixture as an instructional example and sends each failure to the maintainer or privacy owner. Authentic signatures, real dependency discovery, backups and deletion operations remain outside this case. Reopen the decision when the inputs, implementation, tool, or governing policy changes.
