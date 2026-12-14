"""Synthetic data-command demonstration using an explicitly selected work directory."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import tempfile

from model import full_build, incremental


FIXTURE = Path(__file__).parent / "lab/project/seeds/input_events.csv"


def read_events(source):
    import csv

    with source.open(newline="", encoding="utf-8") as handle:
        return [
            {
                "id": row["id"],
                "event_time": int(row["event_time"]),
                "observed": int(row["observed"]),
                "version": int(row["version"]),
                "value": int(row["value"]),
            }
            for row in csv.DictReader(handle)
        ]


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w", dir=path.parent, delete=False, encoding="utf-8"
    ) as handle:
        json.dump(value, handle, sort_keys=True)
        temporary = Path(handle.name)
    temporary.replace(path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "command",
        choices=(
            "ingest",
            "transform",
            "validate-data",
            "reconcile",
            "backfill",
            "lineage",
            "test-data",
            "test-incremental",
            "test-recovery",
        ),
    )
    parser.add_argument("--work-dir", required=True, type=Path)
    parser.add_argument("--source", type=Path, default=FIXTURE)
    parser.add_argument("--cutoff", type=int, default=3)
    parser.add_argument("--start", type=int)
    parser.add_argument("--end", type=int)
    args = parser.parse_args()
    work = args.work_dir.resolve()
    source = work / "events.json"
    target = work / "target.json"
    lineage = work / "lineage.json"
    watermark = work / "watermark.json"
    if args.command == "ingest":
        original = args.source.read_bytes()
        events = read_events(args.source)
        if not events:
            raise ValueError("source is empty")
        if original != args.source.read_bytes():
            raise ValueError("source changed during ingestion")
        save(
            source,
            {
                "source": str(args.source.resolve()),
                "source_sha256": sha256(original).hexdigest(),
                "events": events,
            },
        )
    else:
        staged = json.loads(source.read_text(encoding="utf-8"))
        events = staged["events"]
        if args.command == "transform":
            if (
                staged["source"] != str(args.source.resolve())
                or staged["source_sha256"]
                != sha256(args.source.read_bytes()).hexdigest()
            ):
                raise ValueError("source changed since ingestion")
            save(target, full_build(events, args.cutoff))
            save(watermark, args.cutoff)
            save(
                lineage,
                {
                    "source": staged["source"],
                    "source_sha256": staged["source_sha256"],
                    "staged_sha256": sha256(source.read_bytes()).hexdigest(),
                    "target_sha256": sha256(target.read_bytes()).hexdigest(),
                    "cutoff": args.cutoff,
                },
            )
        elif args.command == "validate-data":
            identities = [
                (row["id"], row["observed"], row["version"]) for row in events
            ]
            if len(identities) != len(set(identities)) or any(
                not row["id"] for row in events
            ):
                raise ValueError("invalid or duplicate event identity")
        elif args.command == "backfill":
            if args.start is None or args.end is None or args.start > args.end:
                raise ValueError("backfill requires START and END with START <= END")
            current = (
                json.loads(target.read_text(encoding="utf-8"))
                if target.exists()
                else {}
            )
            if target.exists() and not watermark.exists():
                raise ValueError("existing target has no cutoff watermark")
            previous_cutoff = (
                json.loads(watermark.read_text(encoding="utf-8"))
                if watermark.exists()
                else 0
            )
            if any(
                previous_cutoff < row["observed"] < args.start
                and row["observed"] <= args.end
                for row in events
            ):
                raise ValueError(
                    "backfill window skips observations after the current cutoff"
                )
            next_target = incremental(current, events, args.end, previous_cutoff)
            save(target, next_target)
            save(watermark, args.end)
        elif args.command == "lineage":
            recorded = json.loads(lineage.read_text(encoding="utf-8"))
            observed = {
                "source": str(args.source.resolve()),
                "source_sha256": sha256(args.source.read_bytes()).hexdigest(),
                "staged_sha256": sha256(source.read_bytes()).hexdigest(),
                "target_sha256": sha256(target.read_bytes()).hexdigest(),
                "cutoff": args.cutoff,
            }
            if (
                observed != recorded
                or staged["source_sha256"] != observed["source_sha256"]
            ):
                raise ValueError("lineage does not match materialized output")
            print(json.dumps(observed, sort_keys=True))
        elif args.command == "test-recovery":
            before = full_build(events, args.cutoff)
            recovered = incremental({}, events, args.cutoff, 0)
            if incremental(recovered, events, args.cutoff, args.cutoff) != before:
                raise ValueError("recovery mismatch")
        else:
            expected = full_build(events, args.cutoff)
            if args.command == "test-data":
                if not expected:
                    raise ValueError("no visible records")
            elif args.command == "test-incremental":
                prior_cutoff = min(1, args.cutoff)
                prior = full_build(events, prior_cutoff)
                if incremental(prior, events, args.cutoff, prior_cutoff) != expected:
                    raise ValueError("incremental mismatch")
            elif json.loads(target.read_text(encoding="utf-8")) != expected:
                raise ValueError("reconciliation mismatch")
    print(args.command, "passed")


if __name__ == "__main__":
    main()
