# Troubleshooting

| Symptom | Likely areas to inspect | Safe next action |
|---|---|---|
| Backend unreachable | Service stopped, wrong endpoint, network restriction | Capture status/error; ask before changing endpoint or service |
| Model missing | Model not downloaded, wrong revision, storage path | Confirm exact model and license; ask before download |
| Audio rejected | Unsupported codec, sample rate, channel layout, duration | Inspect metadata; propose conversion, do not overwrite source |
| Face identity drifts | Weak reference, extreme pose, incompatible model/settings | Use approved clean reference; run a short test |
| Mouth timing off | Audio/video duration mismatch, timing offset, frame rate | Measure offsets and report; do not alter original audio |
| Artifacts/flicker | Model limitations, resolution, motion complexity | Reduce test complexity with approval; retain failed sample |
| Cost unexpectedly high | Provider billing or retries | Stop jobs immediately; report usage and require approval |
