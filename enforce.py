import json
import sys

ALLOWED_DECISIONS = ["ALLOW"]

required_fields = [
    "version",
    "decision",
    "record_hash"
]

with open("../mira/blessed/pass_v1.json", "r") as f:
    receipt = json.load(f)

for field in required_fields:
    if field not in receipt:
        print("POLICY_BLOCK")
        sys.exit(1)
decision = receipt.get("decision")

if decision not in ALLOWED_DECISIONS:
    print("POLICY_BLOCK")
    sys.exit(1)

print("POLICY_ALLOW")
