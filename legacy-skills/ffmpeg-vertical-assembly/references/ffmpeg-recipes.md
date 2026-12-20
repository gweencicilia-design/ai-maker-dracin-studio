# FFmpeg Recipes

Templates only. Inspect inputs, replace placeholders with verified values, and quote paths safely.

## Still image to 5-second vertical MP4
```bash
ffmpeg -loop 1 -framerate 30 -i INPUT_IMAGE -t 5 \
-vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,format=yuv420p" \
-c:v libx264 -preset medium -crf 20 -an -movflags +faststart OUTPUT.mp4
```

## Video to vertical cover crop
```bash
ffmpeg -i INPUT_VIDEO \
-vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1" \
-c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
-c:a aac -b:a 192k -ar 48000 -movflags +faststart OUTPUT.mp4
```

## Video to vertical contain/pad
```bash
ffmpeg -i INPUT_VIDEO \
-vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,setsar=1" \
-c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
-c:a aac -b:a 192k -ar 48000 -movflags +faststart OUTPUT.mp4
```

## Mix narration and music
```bash
ffmpeg -i VIDEO.mp4 -i NARRATION.wav -i MUSIC.wav \
-filter_complex "[1:a]volume=1.0[narr];[2:a]volume=0.18[music];[narr][music]amix=inputs=2:duration=first:dropout_transition=2,alimiter=limit=0.95[a]" \
-map 0:v:0 -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 \
-movflags +faststart OUTPUT.mp4
```
Adjust levels after listening. This example assumes narration duration defines mix duration.

## Concat list
Create a text file with verified normalized segment paths:
```text
file 'segment_001.mp4'
file 'segment_002.mp4'
```
Use concat demuxer with `-c copy` only when all streams are compatible. Otherwise normalize/re-encode first.

Do not leave placeholders in executable commands. Escape special characters in FFmpeg filter paths.
