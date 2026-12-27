from pathlib import Path
import json
import textwrap
import numpy as np
import soundfile as sf

base = Path(__file__).resolve().parent
root = base.parents[1]
timeline = json.loads((base / "payment-timeline.json").read_text())
rate = 24000
length = int((timeline[-1]["start"] + timeline[-1]["duration"] + 0.5) * rate)
audio = np.zeros(length, dtype=np.float32)


def stamp(seconds):
    n = round(seconds * 100)
    return f"{n // 360000}:{n // 6000 % 60:02}:{n // 100 % 60:02}.{n % 100:02}"


header = (
    (root / "shared/youtube-story-loop-centered.ass").read_text().split("[Events]\n")[0]
)
events = [
    "[Events]",
    "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
]
for i, segment in enumerate(timeline):
    samples, actual_rate = sf.read(base / f"payment-voice-{i}.wav", dtype="float32")
    if actual_rate != rate:
        raise ValueError(f"Unexpected sample rate: {actual_rate}")
    start = round(segment["start"] * rate)
    audio[start : start + len(samples)] += samples
    chunks = textwrap.wrap(segment["text"], width=38, break_long_words=False)
    total = sum(len(chunk) for chunk in chunks)
    elapsed = 0
    for chunk in chunks:
        a = segment["start"] + segment["duration"] * elapsed / total
        elapsed += len(chunk)
        b = segment["start"] + segment["duration"] * elapsed / total
        events.append(f"Dialogue: 0,{stamp(a)},{stamp(b)},Safe,,0,0,0,,{chunk}")

sf.write(base / "payment-narration.wav", audio, rate)
(base / "payment-captions.ass").write_text(header + "\n".join(events) + "\n")
print(f"Created narration and {len(events) - 2} approximate captions.")
