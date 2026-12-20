# dracin_image_generation — Hua Mei 华美

Reusable Muse skill package for cinematic dracin image planning and production.

## Install
Copy this folder into the skill directory supported by your Muse installation. Confirm Muse's expected skill format and folder path before activating it. Do not overwrite existing files or configuration.

## Use
Ask Muse to load `dracin_image_generation`, then provide a project brief, character references, and scene description.

## Important
This package defines workflow instructions and templates. It does not bundle SDXL weights, IP-Adapter weights, ComfyUI, Kaggle credentials, or a hosted rendering service. Rendering requires a separately configured and authorized backend.

## Validation
Run:
```bash
python scripts/validate_manifest.py templates/production-manifest-template.json
```
A successful validation checks JSON structure only; it does not prove that image generation works.
