# ffmpeg-vertical-assembly

Muse skill package for assembling vertical 9:16 MP4 videos with FFmpeg.

## Contents
- `SKILL.md`: main skill instructions.
- `references/`: command recipes and QC checklist.
- `templates/`: output manifest and concat-list template.
- `scripts/check_ffmpeg.py`: read-only FFmpeg/FFprobe availability check.

## Install
Copy this folder into the skill directory supported by your Muse installation. Confirm the exact folder path and loading method for your Muse version. Do not overwrite existing files or configuration.

## Preflight
Run:
```bash
python scripts/check_ffmpeg.py
```
This only checks whether FFmpeg and FFprobe are on PATH. It does not install them or verify codecs.

## Important
This package does not include FFmpeg binaries, codecs, fonts, source media, or a rendering server. Rendering requires FFmpeg installed in the environment where the media files are accessible.
