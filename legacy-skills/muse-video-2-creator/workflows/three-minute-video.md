# Three-minute video workflow (180 seconds)

## Recommended default
Six clips, each 30 seconds, assembled into one 180-second video.

## Story structure
| Segment | Timecode | Story purpose |
|---|---:|---|
| 1 | 00:00–00:30 | Hook, introduce character and setting |
| 2 | 00:30–01:00 | Establish goal and stakes |
| 3 | 01:00–01:30 | First obstacle or complication |
| 4 | 01:30–02:00 | Escalation and turning point |
| 5 | 02:00–02:30 | Climax |
| 6 | 02:30–03:00 | Resolution and final image |

## Generation instructions
- Generate each segment as its own 30-second clip.
- Use `previous_video` when segment N+1 directly continues segment N.
- For a different location/time/scene, generate a new clip but reuse character, wardrobe and style references.
- Keep the same ratio and resolution for all six clips.
- Pass the same voice reference to every segment when supported.
- Avoid generating background music separately in every clip; add one continuous score in post-production.
- Review and approve every clip before assembling.

## Assembly
Place clips in order on a 180-second timeline. Use straight cuts for continuous action or intentional transitions for scene changes. Trim only after checking that the story and dialogue still make sense. Add a continuous music bed, balance dialogue and effects, then export one MP4.

## Example FFmpeg concat
Create `clips.txt`:
```
file 'segment-01.mp4'
file 'segment-02.mp4'
file 'segment-03.mp4'
file 'segment-04.mp4'
file 'segment-05.mp4'
file 'segment-06.mp4'
```
If all clips have matching codec, resolution, frame rate and audio format:
```
ffmpeg -f concat -safe 0 -i clips.txt -c copy final-3-minute-video.mp4
```
If direct stream copy fails or clips differ, re-encode:
```
ffmpeg -f concat -safe 0 -i clips.txt -c:v libx264 -pix_fmt yuv420p -r 24 -c:a aac -b:a 192k final-3-minute-video.mp4
```
Check final duration and audio sync. The concat example assumes the clips are already downloaded and named as shown.
