#!/usr/bin/env python3
\"\"\"Read-only check for FFmpeg and FFprobe availability.\"\"\"
import shutil
import subprocess
import sys

def main():
    missing = []
    for binary in ("ffmpeg", "ffprobe"):
        path = shutil.which(binary)
        if not path:
            print(f"{binary}: NOT FOUND")
            missing.append(binary)
            continue
        try:
            result = subprocess.run([path, "-version"], capture_output=True, text=True, timeout=10)
            line = (result.stdout or result.stderr).splitlines()
            print(f"{binary}: {line[0] if line else 'version unavailable'}")
        except Exception as exc:
            print(f"{binary}: ERROR: {exc}")
            missing.append(binary)
    if missing:
        print("PREFLIGHT BLOCKED. Do not install anything without user approval.")
        return 1
    print("TOOLS DETECTED. This does not verify codecs, input files, or rendering.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
