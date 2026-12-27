---
name: system-design-tiktok
description: Use when creating or revising this project's short educational TikTok videos about system design, backend engineering, or technical interview scenarios.
---

# System design TikTok videos

Create clear, engaging explanations for junior engineers growing toward senior level. The user prefers concise English and a suggested next step. Preserve the existing project and create separate output files.

## What the user likes

- Explain an advanced idea through one concrete, relatable example. Prefer an interesting failure and its solution over a list of components.
- Use a dark background, simple outlined drawings, selective color, and diagrams that build step by step as the narration explains them. The user liked the supplied TikTok reference's visual approach. Do not copy its exact visuals or script.
- Center the main composition horizontally. Keep diagrams and captions readable on a phone and away from TikTok's controls and post description. Check a TikTok preview: safe areas vary by device, caption, and post. TikTok's in-feed **ad** template is only a guide, not a guarantee for organic posts.
- Use the locally generated male **Echo** voice (`am_echo` in Kokoro ONNX), which the user chose. Do not claim a voice sounds natural without listening or user feedback.
- Use a free workflow. Do not add paid subscriptions or APIs. Do not add music by default.

## Script

Use this six-part structure, adapted to the topic:

1. Hook with a punchy question, misconception, or relatable scenario. No greeting.
2. Show the naive approach and why it fails.
3. Keep one specific running example throughout, with concrete numbers where useful.
4. Explain each solution in plain English *before* naming its technical term.
5. Clarify one meaningful mistake, failure mode, or edge case.
6. Finish with a one-line contrast or mental model, then: “If this video helped, hit subscribe and follow.”

Write for the ear: short sentences, conversational transitions, and jargon explained immediately. Present the proposed script as one continuous spoken paragraph, without headings or stage directions. Offer the script for review before making a new video unless the user clearly requests immediate production. When asked, choose an appropriately advanced topic and include a real trade-off or failure mode. Check technical claims; do not invent internal details of actual companies or imply a guarantee beyond the example.

## Production in this project

Project root: the ancestor containing `.opencode/skills/system-design-tiktok/`.
Prefer `system-design-mechanism-video` for the current workflow; this older skill
is retained for reference.

Successful references the user liked:
- `examples/legacy-references/john-upload-echo.mp4`: example-led narration and visuals.
- `examples/legacy-references/rate-limit-echo.mp4`: rate limiting.
- `examples/payment/payment-idempotency-echo.mp4`: an earlier advanced example.

Start from the existing pattern instead of copying old output unchanged:
- `examples/payment/payment_voice.py`: generate separate Kokoro voice clips and a JSON timeline.
- `examples/payment/payment_video.py`: Manim scene reads the timeline and builds diagrams.
- `examples/payment/payment_assemble_audio.py`: assemble voice clips and ASS captions.
- `.kokoro-venv/`, `kokoro-models/kokoro-v1.0.onnx`, and `kokoro-models/voices-v1.0.bin`: local voice environment and models.
- `shared/youtube-story-loop-centered.ass`: existing caption style used by the assembly script.

Check those files and prerequisites before use. Adapt script, file names, and timings to the new topic. The caption assembly code estimates timing from text length; it is **not** word-level alignment. If a reliable local aligner is available, use it; otherwise disclose approximate timing. Sync visual changes to the spoken idea, rather than changing visuals on a fixed timer. Preserve natural pauses.

The established rendering method is Manim in the locally available `manimcommunity/manim:stable` Docker image, with `--disable_caching`, followed by FFmpeg to combine animation, narration, and captions. The existing files show the invocation and encoding conventions. Manim caching previously caused missing narration, so verify audio even when a render succeeds.

## Review before delivery

- Check the script's technical accuracy and that the diagrams show the stated example.
- Review representative frames, including transitions, captions, and any potential overlaps. Make a contact sheet and inspect it.
- Verify dimensions, duration, and an audio stream. Check for unexpected long silence; do not remove natural pauses automatically.
- Listen to the whole narration and check caption/audio/visual timing when listening tools are available. Otherwise state clearly that listening and exact synchronization were not checked.
- A local preview cannot prove the TikTok layout is safe. Ask the user to preview it in TikTok.
- Deliver the final video link, state unverified items, and invite the user's feedback. Do not call timing word-accurate when it is estimated.
