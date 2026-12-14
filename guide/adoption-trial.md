# Independent adoption trial

[First adoption](adoption.md) · [Requirement register](requirements.md)

The adopting project is a separate Git repository for a synthetic stock reservation service. The fixture builds approved and candidate revisions from a fixed contract with no external services. The exercise applies the Baseline profile to one release decision for the reservation calculation under an explicit observation cutoff. [Standalone trial fixture](../examples/adoption-pilot/fixture.py)

From the handbook root, create a new trial repository and assess the preflight record before evaluating the revisions. The first trial used the two-revision fixture. The follow-up uses the preflight record and adds a recovery revision.

```sh
trial_parent=$(mktemp -d)
python3 examples/adoption-pilot/fixture.py "$trial_parent/stock-reservations" --with-adoption-record
cd "$trial_parent/stock-reservations"
git log --oneline --all
python3 -m unittest -v
```

## First trial

An independent adopter who had no information about the intentional defect classified this as a Baseline exercise and chose a bounded claim over the approved valid inputs. The Git baseline was `486b1f2a1e4ae7426e1778729dd52c72590751cc`. The candidate was `0b181ffe637eda5b873ae6c6cee590b68f450d01`. Both passed the project's two ordinary tests on macOS arm64 with CPython 3.13.18. The adopter independently chose six cases from the README's approved rule. The baseline passed all six and the candidate failed two. Availability for a future-recorded reservation was 8 against expected 10. Availability for a mix of active, future-recorded, and expired reservations was 5 against expected 8.

For one stale-evidence control, the adopter kept candidate revision, capacity 10 and cutoff 4 fixed, then moved a reservation's observation time from 0 to 5. The prior observation gave expected 8 and actual 8. The input SHA-256 changed and the evaluator declined reuse. Fresh execution gave expected 10 and actual 8, so the candidate decision was **hold**. The baseline supported **proceed** within the validated six-input scope.

The first independent failure was recorded 11 seconds after the first captured clock. Receipt-to-check time was unavailable. The comparative harness elapsed 0.117 seconds, used fixed cases with no external paid service, and showed no false blocks in the observed baseline checks. No dependency installation was needed. The first test created two bytecode cache files, which the reviewer removed. One guessed chapter filename failed and its linked path was available. The exact mismatches pointed to the missing visibility predicate.

The trial found an instructional gap. The external repository lacked a versioned adoption case before evaluation, and the evaluator selected several applicable IDs after its initial checks. The recovery variant adds an approved scope, IDs, decision owner, and retention arrangement in the baseline before a separate evaluator exercises the candidate.

## Follow-up trial with preflight and recovery

Before running code, a different adopter reviewed the versioned `README.md` and `ASSURANCE.md`. The fixture maintainer owned decision and retention. The checked record established Baseline scope, claim `STOCK-CUTOFF-001`, applicability, the intended oracle, excluded deployment and concurrency claims, and the requirement to retain evidence in the handbook. DATA-INCR-001 was excluded because this calculation reads the full input on each call.

| Revision | Routine tests | Independent cutoff oracle | Operational recommendation |
|---|---|---|---|
| Baseline `cd52fea886c47302869111328f62b8fb0a792291` | Pass, 2 of 2 | Pass, 8 of 8 | Proceed within the exercised bounds |
| Candidate `cb1ef015e4225327ac4bc78343a4bafc58c4d830` | Pass, 2 of 2 | Fail, 5 of 8 pass | Hold. The approved behavior is unsatisfied |
| Recovery `a0903fcc32f5515e69795de2be7c582e7bdd34bb` | Pass, 2 of 2 | Pass, 8 of 8 | Proceed within the exercised bounds |

Each reservation tuple is `(recorded, expires, quantity)`. The independent oracle derives exact values from the approved eligibility rule and compares them with `available(capacity, rows, cutoff)` on every revision.

| Capacity | Rows | Cutoff | Expected | Candidate observed |
|---|---|---:|---:|---:|
| 10 | `[]` | 4 | 10 | 10 |
| 10 | `[(0,8,2)]` | 4 | 8 | 8 |
| 10 | `[(0,4,3)]` | 4 | 10 | 10 |
| 10 | `[(0,3,3)]` | 4 | 10 | 10 |
| 10 | `[(4,8,2)]` | 4 | 8 | 8 |
| 10 | `[(5,8,3)]` | 4 | 10 | 7 |
| 20 | `[(0,8,2),(0,4,3),(5,8,4),(4,9,1)]` | 4 | 17 | 13 |
| 10 | `[(-3,0,2),(-1,2,3)]` | -2 | 8 | 5 |

The adopter obtained each revision with `git rev-parse baseline candidate recovered`, extracted the four versioned files with `git show <SHA>:<file>` to a separate temporary directory, ran `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v`, and called `available` on the table inputs using CPython 3.13.18 on macOS 27.2.1 arm64. To reproduce one counterexample directly from the generated repository, run the following using the candidate revision. Replacing `candidate` with `recovered` returns 10 on the same check.

```sh
git show candidate:shelf.py | python3 -c 'import sys; scope = {}; exec(sys.stdin.read(), scope); print(scope["available"](10, [(5,8,3)], 4))'
```

For the stale-evidence control, all revisions initially returned 8 for capacity 10, cutoff 4 and rows `[(0,8,2)]`. Adding the future row `(5,8,3)` changed the inputs, invalidating the earlier passing result. Fresh evaluation again expected 8; the candidate returned 5 and both baseline and recovery returned 8. The exit status of the routine test suite stayed unchanged. The operational decisions stayed separate.

The first timestamped meaningful result gave a 32.72-second upper bound from the earliest recorded clock. The local loop took 0.259 seconds for six routine tests and 30 direct calls, including invalidation rechecks. No network or package setup was needed. The adopter initially guessed the wrong Python filename and looked for IDs in the narrative page before opening the JSON register. Neither delayed execution beyond the measured bound. The oracle gave concrete diagnostics and no false blocks were observed for the baseline and recovery inputs. Model cost, other platforms, exhaustive input behavior and actual release authorization are outside the observations.
