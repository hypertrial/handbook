# Queue form accessibility report

## Component and specification

The [form](queue-form.html), [source harness](test_structure.py), and [browser harness](lab/browser_checks.py) are in the working tree based on `311007de33c02f4730f9cb58410d2d32c721b24d`. The [case requirements](README.md#properties) state A1 label association, A2 error and success feedback, and A3 keyboard focus order.

| Artifact | SHA-256 |
|---|---|
| Form | `0799d422307e869f00ac9fdc35f7caf52f777e23ba3ca73e1201fea98b8c235f` |
| Source harness | `7dd4b330eeb3c8ac75487c0ff44fcad28fd5add72c007315b1f07c886c7f248b` |
| Browser harness | `e5329795f4440470fb7fe5422236b9f83f03a348906af690ab1f9f12b588e9ce` |
| Browser requirements | `e37229bd380e38ece26349cca8a8ab714aeb439090f7c6d9348dc7982a8ea149` |

## Evidence

| Claim | Evidence kind | Result and bounds |
|---|---|---|
| A1 label and A3 source order | tested | Three portable tests passed on CPython 3.14.10 and macOS 27.2.1 arm64, including detection of an unlabelled control and a focus override. |
| A1 accessible name, A2 error and status, A3 focus | tested | Playwright 1.65.2 with Chromium 159.0.8154.6 on macOS 27.2.1 arm64. Both 1280×800 and 390×844 sessions passed the specified checks. The same oracles detected four controls with label, focus, error-text and success-text faults in each viewport. |
| A1 accessible name, A2 error and status, A3 focus | tested | The hosted Ubuntu 24.04 job ran Playwright 1.65.2, Chromium 159.0.8154.6 and Firefox 159.0. A1–A3 passed and all four controls were detected at both viewports in both browsers. Hosted browser job (historical run `46183340016/job/141097679990`, unavailable) |

From the handbook root, run `python3 -m unittest discover -s examples/accessibility-review -v` and, after the [documented installation](README.md#properties), `bash examples/accessibility-review/lab/run.sh`. No random seed or filtered cases were used. The browser runs requested offline contexts and relied on Playwright's role locators, DOM text, and focus observations. A narrow viewport is a browser configuration. The local macOS Firefox attempt stopped before launch because the browser sandbox could not access its profile. The hosted row supplies Firefox evidence on Ubuntu.

## Decision and residual risk

The illustrative maintainer may use the reported Chromium and Firefox runs for the listed behavior on the synthetic form and the named environments. Assistive-technology output, user experience, physical devices and accessibility-standard conformance were outside the observed claim. Reopen the evidence when the form, harness, browser, or supported configuration changes.
