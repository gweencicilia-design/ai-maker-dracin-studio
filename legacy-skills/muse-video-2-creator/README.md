# Muse Video 2 Creator Skill

A ready-to-install Muse AI Agent skill for planning and prompting videos with Meta Muse Video 2.

## What's included

- `SKILL.md` — main skill instructions.
- `prompts/` — reusable prompt templates.
- `workflows/` — production workflow for stories and multi-clip projects.
- `examples/` — sample prompts.

## Install

1. Download and extract `muse-video-2-creator.zip`.
2. Copy the folder `muse-video-2-creator` into your Muse AI Agent Skills directory.
3. Refresh/reload skills or restart Muse AI Agent.
4. Ask Muse: **"Use the muse-video-2-creator skill to make a 20-second vertical product video."**

The exact Skills directory can vary by Muse AI Agent version and operating system. If your version has a Skills manager, use its **Import/Add skill** option and select this folder or ZIP.

## What the model supports

- Model ID: `muse-video-2.0`
- 4–30 seconds per generated clip
- 720p output
- Ratios: 21:9, 16:9, 4:3, 3:4, 1:1, 9:16
- Text, image, video and audio references
- Video creation, editing/restyling and continuation

This package prepares instructions and prompts. It does not include an API key and does not itself execute video generation. Actual generation must happen in a Muse interface or an authorized integration.

## Official references

- Model overview: https://dev.meta.ai/models/muse-video
- API documentation: https://dev.meta.ai/docs/muse-video
- Prompting guide: https://dev.meta.ai/docs/skills/muse-video-2-guide.md
- Meta announcement: https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/

## Security

Never store API keys in `SKILL.md`, prompts, examples, source control, or shared ZIP files. Use a secure environment variable or secret manager when building API integrations.


## 3-minute video mode

Ask the skill:

`Use LONG_VIDEO_MODE. Create a complete 3-minute story, split it into six 30-second Muse Video 2 clips, maintain character continuity, then give me the prompts and an assembly plan.`

The model generates up to 30 seconds per request. The skill plans six clips and instructs the workflow to assemble them into one 180-second MP4. It does not imply that one model request can generate a 3-minute clip. For continuous music, add a single soundtrack during final editing because audio may not remain seamless across continuations.
