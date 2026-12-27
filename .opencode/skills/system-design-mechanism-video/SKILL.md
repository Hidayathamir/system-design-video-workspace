---
name: system-design-mechanism-video
description: Use when creating or revising animated system design, backend architecture, and distributed systems explainer videos, especially to show retries, failures, state changes, and recovery.
---

# System design mechanism videos

Make the mechanism visible. The viewer should see what each system knows, what changes, and why the next action produces its result. Do not substitute motion or decorative graphics for an explanation.

## Approved reference

In this project, `examples/payment/payment-mechanism-test.mp4` is a positively reviewed test. Locate the project root (the ancestor containing `.opencode/skills/system-design-mechanism-video/`) and inspect that video and the accompanying `examples/payment/payment_mechanism_scene.py`, `payment_mechanism_voice.py`, and `payment-mechanism-timeline.json`. The user said “this is sooo much better”; do not assume which individual feature caused that response.

The user also liked `examples/approved-queue/queue-worker-crash.mp4`, which
builds its diagram progressively and explains the problem and solution. Both
reference videos are local files ignored by Git; if either is unavailable, use
its source files and ask the user for the video when visual review is needed.

The test uses a single $50 payment and key 123; a request moves from server to provider; a provider record shows key, amount, status, and charge count; a lost reply leaves the server uncertain; the retry carries the same key; the existing record matches and the charge count remains one. It assumes provider support and a valid key. This is an example of visible cause and effect, not a scene template.

## Give each use case its own layout

Keep the reference's clear, dark visual language and legible step-by-step state changes, but design the staging around the new mechanism. Before coding, identify the information that matters in this topic and choose the visual structure that makes its relationships clear. For example, a queue can use a vertical sequence of jobs; a cache can show expiry and request fan-in; replication can use a timeline of state across nodes.

Vary composition, spatial arrangement, transitions, and close-ups where they help explain the mechanism. Do not default to the payment reference's two top boxes and central record, or copy its scene code as the layout for an unrelated topic. Reuse technical setup, not its geometry. Choose one coherent visual structure for the actual scenario instead of forcing variety for its own sake.

## Design the explanation

1. Select one concrete scenario with stable identifiers and values. Identify each component's responsibility and what it knows.
2. Write the causal sequence: request → state change → failure or decision → recovery → visible outcome. Include the relevant assumption and a meaningful trade-off. Do not compress technical depth merely to shorten a video.
3. For every narrated action or state change, specify the **matching visible action**, the **state before and after**, and what the viewer should learn. Show each action as it is spoken: animate actual requests, records, decisions, and results instead of leaving a static diagram while the narration describes them. Keep important objects and their identities consistent between steps.
4. Explain jargon in plain English. Show why a naive approach fails before the solution, and cover failures and recovery when relevant. Avoid claims stronger than the actual guarantees.
5. Use a neutral dark-gray background close to `#141414`, like the user's screenshot, rather than navy. Use clear technical diagrams, selective accent colors, and step-by-step state changes. Adapt layout and pacing to the idea; do not replace them with a decorative phone shot, static slide deck, or movement without meaning.
6. For a new visual direction, make a short test of a real mechanism and request feedback before expanding it. Even a test must explain one complete problem-and-solution mechanism, including how the solution works and an important limit; it must not stop at the failure. Allow enough time to teach it. The user liked the reference; do not insist on a new style or assume it needs to be more elaborate.

## Build the scene with the narration

Start with a clear, uncluttered frame, not a fully assembled diagram. Introduce each component, label, connection, and record progressively when the narration first explains it. Let the viewer see the diagram being built and keep each addition synchronized with the corresponding spoken idea. Retain earlier elements when useful for following the system; remove or rearrange them only when the explanation calls for it.

## Opening title and profile cover

Start the narration with a concrete question that exposes the problem, before explaining the solution. Put that question, or a short readable version of it, directly in the first video frame as the title, with no preceding blank or fade-in. Hold it long enough to select as a cover, then remove it as the explanation develops; do not keep a title on screen for the whole video. Keep it compatible with a progressively built diagram and the narration.

Design the opening frame to work as the profile cover: use a large, high-contrast title and clear visual focal point. Review it at thumbnail size and with a cropped preview. TikTok allows a video frame to be selected as the cover during posting; tell the user to select and check it in the actual profile grid. Do not assume TikTok always chooses the first frame or accepts a separate image as a cover.

## Local production

- Use the free local workflow already in this project: Kokoro ONNX voice `am_echo`, Manim in Docker, and FFmpeg. Follow the root README for fresh-clone setup and use the image pinned in `manim-image.txt`. Check prerequisites and existing source before use. Resolve shared reference files and model paths from the project root. Write all new scripts, intermediate files, render outputs, and deliverables in the current task's own folder; do not change shared files.
- Generate narration in sections, measure each section, and align relevant visual events to speech. Reserve readable space for captions and likely platform controls; actual safe areas vary.
- Treat voice clarity as the priority, not a loudness number alone. Start from the original voice clips. Level uneven phrases before applying compression; use gentle stages and peak control only as needed. Avoid heavy limiting, harsh EQ, boosted silence, and distorted speech.
- Measure final narration loudness and true peak, not only stream presence. Aim for approximately **-14 LUFS integrated** with a true-peak limit around -1.5 dBTP, as the user's chosen starting level—not a guaranteed TikTok standard. If peaks prevent the target, reassess dynamics rather than crushing the audio.
- Check channel layout, mono playback, and the final encoded audio, since codec conversion can change peaks. Listen to the whole voice on a phone or another available device and compare intelligibility, artifacts, and comfortable volume. If playback is unavailable, ask the user to check and disclose that limitation. Do not claim a listening check that was not performed.
- Existing caption timing is estimated from text length, not word-level alignment. Use a reliable aligner if available; otherwise disclose the limitation.
- No music by default. Keep the spoken explanation as long as needed for understanding.

## Review and delivery

- Verify technical correctness, assumptions, the visible cause-and-effect sequence, legibility, overlaps, and transitions. Compare each spoken action with the matching visual event and timing; inspect frames throughout, not only the start and end.
- Verify dimensions, duration, and audio stream. Listen to the complete narration and check visual/audio/caption sync if tools permit; otherwise say exactly what was not checked. A local preview does not prove platform safe-area compliance.
- Present the output and ask for feedback. Do not call the video polished or synchronized merely because it rendered.
