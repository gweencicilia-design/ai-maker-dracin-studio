#!/usr/bin/env python3
"""Validate a DRACIN lip-sync test report without contacting any service."""
import json
import sys
from pathlib import Path

ALLOWED = {"BLOCKED", "FAIL", "PASS_PENDING_APPROVAL", "APPROVED"}
REQUIRED = ["project", "scene_id", "status", "backend", "inputs", "render", "qc", "evidence", "blockers"]

def main():
    if len(sys.argv) != 2:
        print("Usage: python validate_report.py <report.json>")
        return 2
    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"INVALID JSON: {exc}")
        return 2

    errors = [f"Missing field: {key}" for key in REQUIRED if key not in data]
    if data.get("status") not in ALLOWED:
        errors.append("Invalid status")
    if data.get("status") == "APPROVED" and not data.get("user_approval", {}).get("approved"):
        errors.append("APPROVED requires explicit user_approval.approved=true")
    if data.get("status") == "PASS_PENDING_APPROVAL" and not data.get("render", {}).get("completed"):
        errors.append("PASS_PENDING_APPROVAL requires a completed real render")
    if data.get("render", {}).get("completed") and not data.get("render", {}).get("output_file"):
        errors.append("Completed render requires output_file")
    if errors:
        print("REPORT INVALID")
        for err in errors:
            print(f"- {err}")
        return 1
    print("REPORT STRUCTURE VALID (this does not prove a render or QC passed)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
