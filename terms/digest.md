---
id: digest
term: Digest
family: data
see: [reconciliation, snapshot, reproducibility, time-travel]
---
Definition: The fixed-length output of a cryptographic hash function applied to exact bytes, so that altered content yields a different value.

Example: The manifest records `orders_2026-12-27.parquet` with the digest below, and changing one byte of the file produces a different digest.

```
$ sha256sum orders_2026-12-27.parquet
0c973d3ca91065af05f4cc12dfed2f3e3c4f10efe815f09b94e053787c5c97a2  orders_2026-12-27.parquet
```
