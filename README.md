# System design video workspace

Create system design explainers here using the project-local OpenCode skill
`@system-design-mechanism-video`.

## Workflow

1. Create a separate folder for each video, such as `projects/cache-expiry/`.
2. Open a new OpenCode session in that folder, or the workspace root.
3. Ask the agent to use `@system-design-mechanism-video` and name the topic.
4. Keep each project's scripts, narration text, timelines, and other files in
   its folder. Individual project folders and generated media are ignored by
   Git; back them up separately if you want to keep or move them. Agent-generated
   task plans and specs under `docs/superpowers/` are also local-only.
5. Review the opening cover, explanation, captions, audio, and platform preview.

## Set up a fresh clone

The tested baseline is Linux x86_64 with Python 3.14.4, `uv`, Docker, and
FFmpeg. Install Docker, FFmpeg, and [uv](https://docs.astral.sh/uv/) first.
From the repository root on a **fresh clone**:

```sh
uv venv --python 3.14.4 .kokoro-venv
uv pip install --python .kokoro-venv/bin/python -r requirements.lock
python3 scripts/download_models.py
docker pull "$(cat manim-image.txt)"
python3 -m unittest discover -s tests -v
```

The download script retrieves approximately 353 MB of model files from the
official Kokoro ONNX release and verifies their SHA-256 checksums. It leaves a
valid existing file unchanged and refuses to overwrite an invalid one.
**Do not run `uv venv` on an existing environment you want to keep.**

Check the voice installation with:

```sh
.kokoro-venv/bin/python -c 'from kokoro_onnx import Kokoro; m = Kokoro("kokoro-models/kokoro-v1.0.onnx", "kokoro-models/voices-v1.0.bin"); audio, rate = m.create("This is a voice test.", voice="am_echo", speed=1.0, lang="en-us"); print(len(audio), "samples at", rate, "Hz")'
```

`requirements.lock` records the packages in the working environment;
`manim-image.txt` pins the image used for the reference examples. Different OS,
CPU architecture, fonts, FFmpeg versions, or libraries can still change the
result. This does not guarantee a bit-for-bit identical video. The environment,
model weights, and rendered videos are **not in Git**.

## Try the queue example

Generate its narration, timeline, and captions:

```sh
.kokoro-venv/bin/python examples/approved-queue/voice.py
```

This rewrites that example's `timeline.json` and `captions.ass`; copy the
example into a separate project folder first if you want to preserve them.
From the repository root, render with the pinned Manim image:

```sh
docker run --rm -u "$(id -u):$(id -g)" -v "$PWD:/manim" -w /manim/examples/approved-queue "$(cat manim-image.txt)" manim --disable_caching -qm --resolution 720,1280 scene.py QueueMechanism
```

Combine the animation with narration and captions:

```sh
cd examples/approved-queue
ffmpeg -i media/videos/scene/1280p30/QueueMechanism.mp4 -i narration.wav -vf 'ass=captions.ass' -af 'loudnorm=I=-14:TP=-1.5:LRA=9' -map 0:v -map 1:a -c:v libx264 -crf 19 -preset medium -c:a aac -b:a 192k -movflags +faststart queue-explainer.mp4
```

The requested loudness is a target, not a guarantee; measure the encoded
output and review it as the skill describes. Rendering is not a substitute for
checking playback.

## References

- `examples/payment/payment-mechanism-test.mp4` and the accompanying scene:
  a mechanism
  test the user liked. Its video is local and ignored by Git.
- `examples/approved-queue/`: source and a local video for a queue explainer
  the user liked. The rendered video is ignored by Git.
- `examples/legacy-references/`: earlier local reference videos, ignored by Git.
- `shared/`: reusable diagram helpers and a caption style.
- `system-design-tiktok` is an older project-local skill retained for reference;
  prefer `system-design-mechanism-video` for the current workflow.

Reference videos are ignored by Git and will be absent from a fresh clone. Copy
them from an authorized backup if you need to inspect them. The earlier
workspace on the original device is `../url-shortener-demo/`.
