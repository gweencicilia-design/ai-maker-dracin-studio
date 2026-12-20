#!/usr/bin/env python3
"""Basic offline validator for a Hua Mei production manifest."""
import json
import sys
from pathlib import Path

REQUIRED = {"project_id", "skill_version", "status", "scenes"}
VALID_STATUSES = {"draft", "preflight", "rendering", "qc_pending", "approved", "blocked"}

def main():
    if len(sys.argv) != 2:
        print("Usage: python validate_manifest.py path/to/manifest.json")
        return 2
    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"ERROR: cannot read valid JSON: {exc}")
        return 1
    missing = REQUIRED - data.keys()
    if missing:
        print("ERROR: missing required keys:", ", ".join(sorted(missing)))
        return 1
    if data["status"] not in VALID_STATUSES:
        print("ERROR: invalid project status")
        return 1
    if not isinstance(data["scenes"], list):
        print("ERROR: scenes must be a list")
        return 1
    for scene in data["scenes"]:
        if not isinstance(scene, dict) or not scene.get("scene_id") or not isinstance(scene.get("keyframes"), list):
            print("ERROR: each scene needs scene_id and a keyframes list")
            return 1
    print("OK: manifest structure is valid. This does not verify rendered assets or QC.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
