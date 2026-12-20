#!/usr/bin/env python3
"""Offline structural validator for a model license registry JSON file."""
import json
import sys
from pathlib import Path

REQUIRED = {"asset_id", "name", "asset_type", "source_url", "status", "permissions"}
STATUSES = {"APPROVED", "RESTRICTED", "REVIEW_REQUIRED", "UNKNOWN", "PROHIBITED", "ARCHIVED"}
PERMISSIONS = {"private_use", "public_posting", "commercial_use", "modification", "redistribution"}

def main():
    if len(sys.argv) != 2:
        print("Usage: python validate_registry.py path/to/registry-entry.json")
        return 2
    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"ERROR: invalid/unreadable JSON: {exc}")
        return 1
    missing = REQUIRED - data.keys()
    if missing:
        print("ERROR: missing fields:", ", ".join(sorted(missing)))
        return 1
    if data["status"] not in STATUSES:
        print("ERROR: invalid status")
        return 1
    if not isinstance(data["permissions"], dict):
        print("ERROR: permissions must be an object")
        return 1
    for key in PERMISSIONS:
        if key not in data["permissions"]:
            print(f"ERROR: missing permission field: {key}")
            return 1
        if data["permissions"][key] not in (True, False, None):
            print(f"ERROR: {key} must be true, false, or null")
            return 1
    if data["status"] == "APPROVED":
        if not data.get("license_name") or not data.get("license_url") or not data.get("evidence"):
            print("ERROR: APPROVED requires license name, license URL, and evidence")
            return 1
        if any(v is None for v in data["permissions"].values()):
            print("ERROR: APPROVED entry cannot leave permission fields unknown")
            return 1
    print("OK: registry structure is valid. This does not verify legal terms or source evidence.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
