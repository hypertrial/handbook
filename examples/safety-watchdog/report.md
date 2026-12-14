# Watchdog assurance report

## Claim and evidence

For [the toy function](watchdog.py) in the working tree based on `0203f29`, property S1 is that the function returns false at 999 ms and true at 1,000 and 1,001 ms. The [tests](test_watchdog.py) use literal expected values. On macOS arm64 with CPython 3.14.10, `python3 -m unittest discover -s examples/safety-watchdog -v` completed two tests with no failures or skips. The late control returned false at 1,000 ms and was caught. No random seed or filtering is used.

## Decision and trust

This is tested evidence for the three concrete inputs, assuming the Python runtime and test assertions. The simulated input must be supplied by a caller. Sensor-loss detection, timer accuracy, scheduling, hardware actuation, and a physical safe state are outside the artifact. The hypothetical system safety owner defers any deployment decision pending representative hardware and system evidence. No certification claim is made.
