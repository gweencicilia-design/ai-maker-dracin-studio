# comfyui-connect-preflight

Read-only Muse skill to audit connectivity and workflow readiness for a ComfyUI server.

## Contents
- `SKILL.md` — main skill instructions
- `references/` — network diagnostics, workflow validation, security
- `templates/` — connection inventory and preflight report
- `scripts/validate_report.py` — local JSON structure validator

## Important limitation
This package does not contain ComfyUI, a server, custom nodes, models, credentials, tunnels, or an API connector. It cannot make a user's PC reachable from a cloud Muse runtime. It only guides and records checks that the Muse environment is actually able and authorized to perform.

## Validate the report template
```bash
python scripts/validate_report.py templates/preflight-report.json
```

The template starts at `UNKNOWN` by design. Do not mark the connection ready without evidence from the Muse runtime.

## GitHub upload
Upload the complete `comfyui-connect-preflight/` folder into the skills repository used by Muse. Preserve the existing repository structure and do not overwrite existing files. After upload, ask Muse to perform a read-only audit first.
