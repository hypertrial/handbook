"""Candidate fixture implementing the proposed capacity decision."""

import json
import sys


request = json.load(sys.stdin)
json.dump(request["size"] < request["capacity"], sys.stdout)
