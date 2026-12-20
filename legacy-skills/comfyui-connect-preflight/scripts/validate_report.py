#!/usr/bin/env python3
"""Validate a ComfyUI preflight report structure; performs no network activity."""
import json
import sys
from pathlib import Path

STATUSES = {
    "CONNECTED_READY", "CONNECTED_NOT_READY",
    "UNREACHABLE", "CONFIG_MISSING", "UNKNOWN"
}

def main():
    if len(sys.argv) != 2:
        print("Usage: python validate_report.py <report.json>")
        return 2
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"INVALID JSON: {exc}")
        return 2

    errors = []
    for key in ("status", "muse_runtime", "comfyui", "workflow", "security", "blockers", "evidence"):
        if key not in data:
            errors.append(f"Missing field: {key}")
    if data.get("status") not in STATUSES:
        errors.append("Invalid status value")
    if data.get("status") == "CONNECTED_READY":
        c = data.get("comfyui", {})
        w = data.get("workflow", {})
        if c.get("tcp") != "PASS" or c.get("http_api") != "PASS":
            errors.append("CONNECTED_READY requires TCP and HTTP API PASS")
        if w.get("missing_nodes") or w.get("missing_models"):
            errors.append("CONNECTED_READY cannot have missing nodes/models")
    if data.get("workflow", {}).get("queue_submitted"):
        errors.append("Preflight must not submit a generation queue job")
    if errors:
        print("REPORT INVALID")
        for e in errors:
            print("- " + e)
        return 1
    print("REPORT STRUCTURE VALID; this does not prove ComfyUI is reachable.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
