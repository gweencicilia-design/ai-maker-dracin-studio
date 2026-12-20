# model-license-registry

Muse skill package for tracking model provenance, license terms, usage permissions, attribution, restrictions, and review status.

## Contents
- `SKILL.md`: main Muse skill instructions.
- `references/`: review checklist and status definitions.
- `templates/`: individual model entry and registry index templates.
- `scripts/validate_registry.py`: offline JSON structure validator.

## Install
Copy this folder into the skill directory supported by your Muse installation. Confirm the exact path and loading method for your Muse version. Do not overwrite existing files or configuration.

## Validate
```bash
python scripts/validate_registry.py templates/model-registry-entry-template.json
```

## Important
This package is not a legal opinion and does not contain a pre-approved model catalog. Each exact model revision must be checked against authoritative terms before use. Unknown means unknown, not permission.
