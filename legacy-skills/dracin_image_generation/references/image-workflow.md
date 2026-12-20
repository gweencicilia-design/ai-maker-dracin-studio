# Image Workflow Reference

## Pipeline
1. Story intake and scene breakdown.
2. Character Bible creation and approval.
3. Backend/model preflight.
4. Prompt and negative-prompt preparation.
5. Single-image test render.
6. User review and correction.
7. Scene keyframe generation.
8. Yan Zheng QC.
9. Manifest update and handoff.

## Suggested SDXL starting point
Use the actual backend workflow defaults where available. Do not hardcode sampler, scheduler, CFG, steps, seed, checkpoint, or IP-Adapter weight as universal values. Record the values used for each render.

## Face-reference guidance
Use a user-approved reference image and a compatible face/image adapter only if the installed workflow supports it. IP-Adapter settings are workflow- and model-dependent. Do not claim exact identity preservation; inspect output and report drift.

## Resolution
Target 720×1280. If the backend does not support that exact size, use a supported portrait size and document any crop/resize. Preserve important subject details inside safe margins.
