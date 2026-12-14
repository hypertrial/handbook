"""Check trusted candidate fixtures against a separately approved contract."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


def fingerprint(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def evaluate(candidate, contract, approved_contract_hash):
    candidate_hash = fingerprint(candidate)
    contract_hash = fingerprint(contract)
    if contract_hash != approved_contract_hash:
        raise ValueError("contract does not match the independently approved hash")
    specification = json.loads(Path(contract).read_text())
    checks = specification["checks"]
    if not checks:
        raise ValueError("contract has no checks")
    outcomes = []
    for check in checks:
        try:
            process = subprocess.run(
                [sys.executable, str(candidate)],
                input=json.dumps(check["input"]),
                capture_output=True,
                text=True,
                check=True,
                timeout=5,
            )
            result = json.loads(process.stdout)
            outcomes.append(type(result) is bool and result == check["expected"])
        except (subprocess.SubprocessError, json.JSONDecodeError):
            outcomes.append(False)
    if (
        fingerprint(candidate) != candidate_hash
        or fingerprint(contract) != contract_hash
    ):
        raise ValueError("candidate or contract changed during evaluation")
    return {
        "candidate": candidate_hash,
        "contract": contract_hash,
        "outcomes": outcomes,
    }


def decide(candidate, contract, approved_contract_hash, evidence, author, reviewer):
    return bool(
        author
        and reviewer
        and author != reviewer
        and approved_contract_hash == fingerprint(contract)
        and evidence["contract"] == approved_contract_hash
        and evidence["candidate"] == fingerprint(candidate)
        and evidence["outcomes"]
        and all(evidence["outcomes"])
    )
