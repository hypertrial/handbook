PYTHON ?= python3
WORK_DIR ?=
CUTOFF ?= 3
START ?=
END ?=
SOURCE ?= lab/project/seeds/input_events.csv
.PHONY: require-work-dir ingest transform validate-data reconcile backfill lineage test-data test-incremental test-recovery

require-work-dir:
	@test -n "$(WORK_DIR)" || { echo 'Set WORK_DIR to a disposable directory' >&2; exit 1; }
ingest: require-work-dir
	$(PYTHON) data.py ingest --work-dir "$(WORK_DIR)" --source "$(SOURCE)"
transform validate-data reconcile lineage test-data test-incremental test-recovery: require-work-dir
	$(PYTHON) data.py $@ --work-dir "$(WORK_DIR)" --source "$(SOURCE)" --cutoff "$(CUTOFF)"
backfill: require-work-dir
	@test -n "$(START)" && test -n "$(END)" || { echo 'Set START and END' >&2; exit 1; }
	$(PYTHON) data.py backfill --work-dir "$(WORK_DIR)" --start "$(START)" --end "$(END)"
