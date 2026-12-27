# System design video workspace

Create system design explainers here using the project-local OpenCode skill
`@system-design-mechanism-video`.

## Workflow

1. Create a separate folder for each video, such as `projects/cache-expiry/`.
2. Open a new OpenCode session in that folder, or the workspace root.
3. Ask the agent to use `@system-design-mechanism-video` and name the topic.
4. Keep each project's scripts, narration text, timelines, and other source
   files in its folder. Generated audio, video, and Manim `media/` folders are
   ignored by Git.
5. Review the opening cover, explanation, captions, audio, and platform preview.

## Local tools

This machine has a copied `.kokoro-venv/` and `kokoro-models/` for the
chosen `am_echo` voice. The existing production workflow also uses Docker with
the Manim image and FFmpeg. The examples show how these pieces fit together.

The environment, model weights, and rendered videos are **not in Git**. A clone
will need its own working Python environment, Kokoro models, Docker/Manim,
FFmpeg, and reference videos. See the project-local skill before producing.
Do not assume the copied virtual environment works on a different machine.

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

The earlier workspace remains in `../url-shortener-demo/`; it has not been
deleted or changed by creating this one.
