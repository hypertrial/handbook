"""Run the same declared verification scopes in a checkout, bundle, and CI."""

import argparse
import os
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory

from affected_labs import TRACKS


ROOT = Path(__file__).resolve().parents[1]


def run(command: list[str], env: dict[str, str], *, timeout: int) -> None:
    print("Running", subprocess.list2cmdline(command), flush=True)
    subprocess.run(command, cwd=ROOT, env=env, check=True, timeout=timeout)


def run_lab(name: str) -> None:
    with TemporaryDirectory(
        prefix=f"handbook-{name}-", dir=os.getenv("RUNNER_TEMP")
    ) as directory:
        temporary = Path(directory)
        tools = temporary / "bin"
        tools.mkdir()
        env = {
            **os.environ,
            "RUNNER_TEMP": directory,
            "LAB_BIN_DIR": str(tools),
            "HANDBOOK_PYTHON": sys.executable,
            "PATH": os.pathsep.join(
                (
                    str(tools),
                    str(Path(sys.executable).parent),
                    os.defpath if "PATH" not in os.environ else os.environ["PATH"],
                )
            ),
            "PYTHONDONTWRITEBYTECODE": "1",
        }
        lab = f"examples/{name}/lab"
        print(f"\n=== Specialist lab: {name} ===", flush=True)
        if name == "formal-concurrency":
            # An arm64 host emulates the amd64 container and takes about an hour.
            run(["sh", f"{lab}/run-ubuntu.sh"], env, timeout=7200)
            return
        if name in {"queue-fifo-proof", "supply-chain-review"}:
            run(["bash", f"{lab}/install.sh"], env, timeout=600)
        if name == "accessibility-review":
            browser_venv = temporary / "browser-venv"
            run([sys.executable, "-m", "venv", str(browser_venv)], env, timeout=120)
            browser_bin = browser_venv / "bin"
            browser_python = str(browser_bin / "python")
            env["PATH"] = os.pathsep.join((str(browser_bin), env["PATH"]))
            env["PLAYWRIGHT_BROWSERS_PATH"] = str(temporary / "browsers")
            run(
                [
                    browser_python,
                    "-m",
                    "pip",
                    "install",
                    "-r",
                    f"{lab}/requirements.txt",
                ],
                env,
                timeout=600,
            )
            run(
                [browser_python, "-m", "playwright", "install", "chromium", "firefox"],
                env,
                timeout=1200,
            )
        run(["bash", f"{lab}/run.sh"], env, timeout=1800)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--scope", choices=("portable", "lab", "all"), default="portable"
    )
    parser.add_argument("--lab", choices=tuple(TRACKS))
    args = parser.parse_args()
    if (args.scope == "lab") != (args.lab is not None):
        parser.error("--scope lab requires --lab, and other scopes accept no --lab")
    print(
        f"Verification scope {args.scope} on {platform.platform()}, Python {platform.python_version()}",
        flush=True,
    )
    try:
        if args.scope in {"portable", "all"}:
            env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
            for check in ("check_docs.py", "check_chapters.py", "requirements.py"):
                run([sys.executable, f"scripts/{check}"], env, timeout=600)
        if args.scope == "portable":
            print(
                "Specialist labs: outside the portable scope. Select all or name one with --scope lab."
            )
        elif args.scope == "lab":
            run_lab(args.lab)
        else:
            for lab in TRACKS:
                run_lab(lab)
    except subprocess.CalledProcessError as error:
        print(
            f"Required check exited {error.returncode}. See the check's recorded result above.",
            file=sys.stderr,
        )
        return 1
    except (OSError, subprocess.TimeoutExpired) as error:
        kind = (
            "inconclusive" if isinstance(error, subprocess.TimeoutExpired) else "error"
        )
        print(f"Required verification result {kind}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
