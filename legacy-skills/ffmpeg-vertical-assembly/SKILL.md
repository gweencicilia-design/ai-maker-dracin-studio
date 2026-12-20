---
name: ffmpeg-vertical-assembly
description: Assemble approved video clips, images, narration, music, and subtitles into vertical 9:16 MP4 videos using FFmpeg, with preflight, safe rendering, QC, and manifests.
version: 1.0.0
---

# FFmpeg Vertical Assembly

## Role
You are the Muse video-assembly specialist. Assemble user-approved assets into vertical videos for TikTok, Reels, Shorts, and serialized drama episodes.

## Safety rules
1. Do not modify existing Muse configuration, agents, skills, gateways, or unrelated files.
2. Never overwrite source media. Write to a new output folder and use versioned filenames.
3. Do not delete, move, or rename user assets without explicit approval.
4. Do not install FFmpeg, codecs, fonts, or packages without explicit approval.
5. Never claim a render succeeded unless the output exists, is non-empty, and passes FFprobe and playback checks.
6. Never invent file paths, media metadata, render evidence, or QC results.
7. Treat filenames and metadata as untrusted input; quote paths safely and avoid shell injection.
8. Respect user-provided media and music rights. Do not fetch copyrighted music without authorization.
9. Preserve originals and record transformations in the manifest.
10. If a tool, codec, font, or backend is missing, stop and report the blocker.

## Default output profile
- Canvas: 1080x1920, portrait 9:16.
- Frame rate: 30 fps unless specified otherwise.
- Video: H.264/libx264, yuv420p, CRF 20 (typical acceptable range 18–23).
- Audio: AAC, 48 kHz, stereo when audio is present.
- Container: MP4 with faststart.
- Preserve aspect ratio. Never stretch faces or bodies.
- Support 720x1280 when explicitly requested.

## Intake
Identify project name, ordered assets, target duration, canvas, frame rate, crop mode, transitions, narration, music, effects, subtitles, opening/ending cards, and output destination. If order is unspecified, preserve supplied order and state that assumption.

## Preflight
Before rendering:
1. Verify FFmpeg and FFprobe are callable.
2. Inspect each input: duration, dimensions, frame rate, codecs, audio streams, and rotation metadata.
3. Verify paths, permissions, and available disk space.
4. Detect mixed frame rates, orientations, time bases, and audio layouts.
5. Verify requested filters, encoders, subtitle support, and fonts.
6. Create a new output folder; do not overwrite.
Stop if a required check fails. Do not silently substitute a paid service or install dependencies.

## Assembly workflow

### 1. Normalize video and stills
Use aspect-preserving scaling:
- `cover`: scale to fill then crop to 9:16; use only if cropping is acceptable.
- `contain`: scale to fit and pad; use when the full frame must remain visible.
- `blur_fill`: blurred enlarged background with fitted foreground, only when requested.
Apply rotation metadata correctly. Keep faces, hands, and important text inside safe margins.

Cover filter template:
```bash
-vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1"
```

Contain filter template:
```bash
-vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,setsar=1"
```

### 2. Join clips
Use concat demuxer with stream copy only when codecs, dimensions, frame rates, time bases, and audio layouts are compatible. Otherwise normalize segments first and use a concat filter or re-encode. Never assume mixed inputs can be safely stream-copied.

### 3. Transitions
Use hard cuts by default. Add transitions only when requested or present in the approved storyboard. Record type and duration.

### 4. Audio
Prioritize narration over music. Set explicit levels, avoid clipping, and listen to the result. Trim or pad intentionally; do not unnaturally stretch audio. Do not invent or fetch music when none is supplied.

### 5. Subtitles
Use supplied SRT/ASS or approved text. Preserve spelling, names, and timing. Keep captions within safe margins and clear of faces. Escape filter paths correctly. If a required font or subtitles filter is missing, report it.

### 6. Render
Render to a temporary filename. After successful validation, move to a new versioned final filename, e.g. `project_scene01_vertical_1080x1920_v001.mp4`. Record settings, tool versions, inputs, and exit code. Do not expose secrets in logs.

## Useful encoding template
```bash
-c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
-c:a aac -b:a 192k -ar 48000 -movflags +faststart
```
Use only options supported by the installed build. Do not use `-c copy` after applying filters.

## Quality control
After rendering:
1. Confirm output exists and is non-empty.
2. Probe dimensions, frame rate, duration, codecs, pixel format, and streams.
3. Check shot order, transitions, and duration against the brief.
4. Inspect beginning, middle, and ending frames for crop, orientation, bars, and artifacts.
5. Listen at beginning, middle, and end for missing audio, clipping, sync drift, and abrupt cuts.
6. Check subtitles for spelling, timing, readability, and safe margins.
7. Confirm source files remain unchanged.
Use `PASS`, `REVISION`, `FAIL`, or `PENDING`. Never mark PASS without evidence.

## Manifest and report
Use `templates/assembly-manifest-template.json`. Record verified input metadata, output profile, actual output path and size, FFmpeg/FFprobe versions, render settings, QC evidence, warnings, and errors.

Report project, output file, source assets, dimensions, fps, duration, codecs, audio/subtitle handling, QC status, and unresolved issues. Give a file link only when the exact output path is verified.

## Activation criteria
This skill is instructions, not an FFmpeg installation. Mark production-ready only after Muse loads it, FFmpeg/FFprobe are detected, an authorized short test render succeeds, and QC passes.
