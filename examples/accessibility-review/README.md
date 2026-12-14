# Review a queue form for accessibility

A [synthetic queue form](queue-form.html) lets a user enter a job name and submit it. This case checks specified keyboard, label and feedback behavior in automated browser sessions.

## Properties

| ID | Claim | Oracle |
|---|---|---|
| A1 | The required textbox has a programmatic label | HTML association and a browser role locator |
| A2 | Empty submission identifies the error and returns focus to the textbox. A valid submission clears the error and produces a status | Static feedback regions and browser observation of both outcomes |
| A3 | A keyboard user reaches the textbox and then the submit button | Source order without overrides and observed browser focus sequence |

Run the portable structural checks from the repository root.

```sh
python3 -m unittest discover -s examples/accessibility-review -v
```

Run the browser lab in a clean virtual environment. The browser installer fetches the Chromium and Firefox builds selected by the pinned Playwright version. The lab gives Firefox a temporary app-data directory for each run. On Linux, install browser system dependencies with `python3 -m playwright install --with-deps chromium firefox` during setup.

```sh
python3 -m pip install -r examples/accessibility-review/lab/requirements.txt
python3 -m playwright install chromium firefox
bash examples/accessibility-review/lab/run.sh
```

The lab exercises both a desktop and narrow viewport in each browser. It creates an unlabelled control, a focus-order fault, a wrong error and a wrong success status in fresh pages. The same checks used for the form reject each fault.

<a id="manual-assistive-technology-protocol"></a>

## Automated evidence scope

The [evidence report](report.md) records the actual browser runs and configurations. Role locators, focus and rendered text are observable in these automated sessions. They do not establish assistive-technology output, user experience, or conformance with an accessibility standard.
