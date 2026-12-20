---
name: dracin-lip-sync
description: Plan, validate, and quality-check dialogue lip-sync for Chinese-drama and vertical drama scenes. Use only with an explicitly configured and tested lip-sync backend.
---

# DRACIN Lip-Sync

## Purpose
Create a controlled workflow for matching a character's mouth movement to approved dialogue audio while preserving character identity, costume, framing, and scene continuity.

This skill is an orchestration and quality-control guide. It is **not** a lip-sync model, renderer, API credential, or installed backend.

## Safety and change-control rules
- Begin with read-only preflight.
- Never edit Muse's existing agents, gateway, workflows, configuration, chat history, or other skills unless the user explicitly approves the exact change.
- Never install packages, download model weights, create cloud resources, or spend credits without explicit approval.
- Never request passwords, session cookies, API keys, or private tokens in chat. Use the approved secret manager or provider connection.
- Do not claim a backend is connected, a render succeeded, or a model is licensed unless supported by current evidence.
- Keep status `Pending-test` until a real test render passes QC and the user approves promotion.
- Use only dialogue/audio and character images the user is authorized to use.

## Required inputs
Before rendering, verify:
1. Character Bible ID and approved reference image(s).
2. Scene ID, shot duration, frame rate, aspect ratio, and target resolution.
3. Exact dialogue transcript and language.
4. Approved voice/audio file, sample rate, duration, and channel count.
5. Backend name, version, endpoint/connection status, and model revision.
6. Model-license-registry record and permitted use.
7. Output location and QC reviewer.

If any critical input is missing, stop and report the missing item rather than inventing it.

## Workflow
### A. Read-only preflight
- Confirm the requested skill is available to Muse.
- Detect whether a lip-sync backend is configured and reachable using the backend's documented health check.
- Record backend/model versions and the exact test environment.
- Check model-license-registry status.
- Verify source image/audio files exist and are readable.
- Validate that the audio duration is compatible with the scene duration.
- Do not print secrets or full credential values.

### B. Prepare a test shot
- Choose one short dialogue shot (recommended 3–8 seconds) with one visible speaking character.
- Use a clean, front-facing or mild three-quarter reference view.
- Keep face unobstructed; avoid extreme head turns, fast cuts, and overlapping speakers for the first test.
- Preserve the approved face, hair, makeup, clothing, age presentation, and scene lighting.
- Do not alter the transcript or audio without approval.

### C. Render
- Use only a backend adapter that has been explicitly configured and documented.
- Pass the minimum required source image/video, audio, timing, and output settings.
- Record all relevant settings, backend/model versions, seed if available, and job ID.
- If the backend is unavailable, return a blocked report and do not simulate success.

### D. Quality control
Evaluate:
- Lip timing against phonemes and syllables.
- Mouth shape plausibility and closure on bilabial sounds where visible.
- Face identity consistency before/during/after speech.
- Teeth, tongue, jaw, and mouth artifacts.
- Eye stability, blinking, and unwanted facial warping.
- Head motion and neck continuity.
- Hair, costume, background, and lighting consistency.
- Audio/video synchronization and clipped audio.
- Frame drops, flicker, and encoding integrity.

Use `references/qc-checklist.md`. Any critical failure means `FAIL`; do not mark the scene complete.

### E. Deliverables
Produce:
- Rendered test clip, if a real render occurred.
- QC report JSON based on `templates/lipsync-test-report.json`.
- Backend/model/version and license evidence.
- Start/middle/end frame review notes.
- Clear status: `BLOCKED`, `FAIL`, `PASS_PENDING_APPROVAL`, or `APPROVED`.

## Status rules
- `BLOCKED`: missing backend, inputs, permissions, or license evidence.
- `FAIL`: render occurred but failed one or more critical QC checks.
- `PASS_PENDING_APPROVAL`: test passed technical QC; user approval still required.
- `APPROVED`: user explicitly approved the tested workflow.
- Never translate `BLOCKED` or `PASS_PENDING_APPROVAL` into `Aktif`.

## Failure handling
Report the exact stage and safe diagnostic details. Do not repeatedly retry paid jobs. Do not change providers or model revisions silently. Ask for approval before any repair that changes configuration, dependencies, models, or costs.
