# AI-generated software change

This offline case evaluates a trusted synthetic Python candidate against an independently supplied queue-capacity contract and binds the resulting evidence to the candidate and approved contract file hashes. The example models evidence handling and role separation. It invokes no model and has no integration with a live review or authorization service.

## Assumed contract

- **AC1** The evaluator runs each of three approved concrete capacity checks against the candidate. Approval requires all checks to return the expected Boolean value.
- **AC2** The decision requires evidence for the current candidate bytes and the independently supplied approved contract hash. Changing either file makes earlier evidence unacceptable.
- **AC3** An independently supplied nonempty reviewer identity differs from the author identity. Self-approval is rejected.

The fixture evaluator and the code creating its evidence are trusted. The decision function receives trusted author, reviewer, approved hash and evaluator evidence as inputs. Identity authentication, tamper-proof evidence, isolation from an adversarial candidate and approval workflow enforcement are external obligations. The evaluator launches Python candidate code directly without a sandbox. Run only the checked-in trusted fixtures and locally authored test controls. The check covers three sequential integer inputs, not the candidate's behavior for all inputs.

## Run

From the handbook root, with Python 3.12 or later:

```sh
python3 -m unittest discover -s examples/ai-generated-change -v
```

Controls change the candidate after evidence is recorded, alter the approved contract, request self-approval, and use a candidate that always allows. All face the same decision rule. [Evidence and decision](report.md).

The contract and evidence workflow can be compared with tools such as Mentat. This case runs independently of any such tool. Deployment controls require separate evaluation.

## Scientific workflow change

A second, separate gate evaluates the actual [scientific workflow](../scientific-analysis/workflow.py) using the independently maintained [approved scientific contract](scientific-contract.json) and [checker](scientific_oracle.py). Its three scenarios exercise the exact training and held-out expected means, a future-availability defect, and an empty held-out partition. The test simulates an agent-proposed broken replacement, a held decision, a repair, and a fresh successful evaluation. It also exercises a missing checker, retry, stale candidate evidence, altered contract, checker and gate files, and an empty test suite.

- **AC4** Required checks exercise the candidate bytes with independent expected outputs. An incorrect check result causes a hold; a missing, failed, malformed, or empty execution cannot proceed.
- **AC5** A decision proceeds only with passing evidence bound to the current candidate, approved contract, approved checker and actual gate file, and interpreter version. A separate protected approval identifies the author and a distinct reviewer, states `approve`, and binds the full evidence receipt by its canonical JSON SHA-256. Changes to an evaluated artifact or the interpreter require fresh evidence and reviewer approval. A change of reviewer requires that reviewer's approval of the current receipt. Changes to protected criteria also require the decision authority's approval.

The decision authority authenticates the actors and supplies and protects the approved hashes, evidence receipt and reviewer decision. `reviewer_approval(evidence, author, reviewer, decision)` formats the record for that explicit decision. `decide` holds when the record is absent, rejected, stale, or attributed to different actors. Tests calculate the protected values from copies of the checked-in files to simulate that boundary. The evaluator runs trusted candidate code with the invoking user's authority. The oracle covers the three synthetic scientific scenarios.
