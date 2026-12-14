"""Optional local timing sample for the synthetic migration."""

import platform
import statistics
import time

from recovery import migrate


def main():
    records = [{"id": str(i), "value": i} for i in range(1000)]
    for _ in range(3):
        migrate(records)
    samples = []
    for _ in range(10):
        start = time.perf_counter()
        migrate(records)
        samples.append((time.perf_counter() - start) * 1000)
    print(f"Python {platform.python_version()} on {platform.platform()}")
    print(
        f"1000 records, 3 warmups, 10 measured runs, median {statistics.median(samples):.3f} ms"
    )
    print("Individual ms:", ", ".join(f"{sample:.3f}" for sample in samples))


if __name__ == "__main__":
    main()
