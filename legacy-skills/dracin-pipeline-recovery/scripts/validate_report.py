#!/usr/bin/env python3
import json, sys
from pathlib import Path

REQUIRED = {
    "dracin_image_generation",
    "comfyui-connect-preflight",
    "wan22-video",
    "dracin-lip-sync",
    "whisperx-subtitles",
}
ALLOWED = {"PENDING_TEST", "BLOCKED", "PASS_PENDING_APPROVAL", "ACTIVE_APPROVED"}

def main():
    if len(sys.argv) != 2:
        print("Usage: python validate_report.py recovery-report.json")
        return 2
    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"ERROR: cannot read valid JSON: {exc}")
        return 2
    skills = data.get("skills", {})
    missing = REQUIRED - set(skills)
    if missing:
        print("ERROR: missing skills:", ", ".join(sorted(missing)))
        return 1
    errors = []
    for name in sorted(REQUIRED):
        item = skills[name]
        result = item.get("result")
        if result not in ALLOWED:
            errors.append(f"{name}: invalid result {result!r}")
        if result == "ACTIVE_APPROVED":
            if not data.get("dashboard_status_updated") or not item.get("approval_record"):
                errors.append(f"{name}: ACTIVE_APPROVED requires dashboard_status_updated=true and approval_record")
        if result in {"PASS_PENDING_APPROVAL", "ACTIVE_APPROVED"} and not item.get("evidence"):
            errors.append(f"{name}: passing status requires evidence")
    if errors:
        print("ERROR:")
        for e in errors:
            print("-", e)
        return 1
    print("OK: report structure and status gates are valid.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
