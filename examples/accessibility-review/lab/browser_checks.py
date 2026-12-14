"""Exercise two viewports of the local form in Chromium and Firefox."""

from importlib.metadata import version
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright


FORM = Path(__file__).resolve().parents[1] / "queue-form.html"
VIEWPORTS = [(1280, 800), (390, 844)]


def check_label(page):
    if page.get_by_role("textbox", name="Job name", exact=True).count() != 1:
        raise AssertionError("A1: the job input needs the accessible name Job name")


def check_first_focus(page):
    page.keyboard.press("Tab")
    if page.locator(":focus").get_attribute("id") != "job":
        raise AssertionError("A3: the job input must receive keyboard focus first")


def check_feedback(page):
    job = page.get_by_role("textbox", name="Job name", exact=True)
    button = page.get_by_role("button", name="Add job", exact=True)
    page.keyboard.press("Tab")
    page.keyboard.press("Tab")
    if page.locator(":focus").get_attribute("type") != "submit":
        raise AssertionError("A3: the submit button must receive keyboard focus second")
    page.keyboard.press("Enter")
    if not job.evaluate("element => element === document.activeElement"):
        raise AssertionError("A2: invalid submission must return focus to the input")
    if job.get_attribute("aria-invalid") != "true":
        raise AssertionError(
            "A2: invalid submission must identify the input as invalid"
        )
    alert = page.get_by_role("alert")
    if (
        alert.count() != 1
        or not alert.is_visible()
        or alert.text_content() != "Enter a job name."
    ):
        raise AssertionError("A2: invalid submission must expose the error")
    job.fill("Daily export")
    page.keyboard.press("Tab")
    if not button.evaluate("element => element === document.activeElement"):
        raise AssertionError("A3: the submit button must be reachable after correction")
    page.keyboard.press("Enter")
    if not page.get_by_role("alert", include_hidden=True).is_hidden():
        raise AssertionError("A2: valid submission must hide the error")
    if page.get_by_role("status").text_content() != "Added Daily export to the queue.":
        raise AssertionError("A2: valid submission must expose the status")


def catches(check, page, property_id):
    try:
        check(page)
    except AssertionError as exc:
        if str(exc).startswith(property_id):
            return
        raise
    raise AssertionError(f"{property_id}: broken control passed")


def main():
    markup = FORM.read_text(encoding="utf-8")
    with (
        TemporaryDirectory(prefix="handbook-firefox-") as firefox_data,
        sync_playwright() as playwright,
    ):
        for name in ("chromium", "firefox"):
            env = (
                {**os.environ, "MOZ_APP_DATA": firefox_data}
                if name == "firefox"
                else None
            )
            browser = getattr(playwright, name).launch(env=env)
            try:
                print(f"Playwright {version('playwright')}, {name} {browser.version}")
                for width, height in VIEWPORTS:
                    context = browser.new_context(
                        viewport={"width": width, "height": height}, offline=True
                    )
                    try:
                        page = context.new_page()
                        page.set_content(markup)
                        check_label(page)
                        check_first_focus(page)
                        feedback = context.new_page()
                        feedback.set_content(markup)
                        check_feedback(feedback)

                        controls = (
                            (check_label, 'for="job"', 'for="other"', "A1"),
                            (
                                check_first_focus,
                                "<button",
                                '<button tabindex="1"',
                                "A3",
                            ),
                            (
                                check_feedback,
                                'error.textContent = "Enter a job name."',
                                'error.textContent = "Wrong error."',
                                "A2",
                            ),
                            (
                                check_feedback,
                                "status.textContent = `Added ${name} to the queue.`",
                                'status.textContent = "Wrong status."',
                                "A2",
                            ),
                        )
                        for check, original, replacement, property_id in controls:
                            if markup.count(original) != 1:
                                raise AssertionError(
                                    f"{property_id}: control did not identify one source location"
                                )
                            control = context.new_page()
                            control.set_content(
                                markup.replace(original, replacement, 1)
                            )
                            catches(check, control, property_id)
                        print(
                            f"{width}×{height}: A1–A3 passed, four negative controls detected"
                        )
                    finally:
                        context.close()
            finally:
                browser.close()


if __name__ == "__main__":
    main()
