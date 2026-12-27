from pathlib import Path
import json
import wave
import textwrap
import soundfile as sf
from kokoro_onnx import Kokoro

root = Path("/home/hidayat/Downloads/url-shortener-demo")
here = Path(__file__).resolve().parent
lines = [
    "A worker can finish a queue job, then crash before it says so.",
    "Here is job J forty two. It asks us to reserve one item from inventory.",
    "The queue gives the job to a worker. It hides the message for thirty seconds while the worker processes it.",
    "That hiding period is called the visibility timeout. The message is not deleted yet.",
    "The worker updates the database. Available stock goes from ten to nine.",
    "Then the worker crashes before it sends an acknowledgement. The queue cannot see the database change.",
    "When the visibility timeout expires, the queue makes the same job visible again.",
    "A new worker receives J forty two. With a naive handler, it subtracts one again. Stock wrongly falls to eight.",
    "Let's rewind. How can we make this job safe to repeat?",
    "Give every logical job a stable ID. Keep a completed jobs table with a unique constraint on that ID.",
    "In one database transaction, insert J forty two into that table, and subtract one from stock.",
    "Commit both changes together. If the transaction fails, both roll back. Only acknowledge after a successful commit.",
    "Now suppose the worker crashes after commit, but before acknowledgement. The queue later redelivers the same ID.",
    "The new worker tries the insert. The unique constraint finds J forty two already recorded.",
    "It skips the inventory update, then acknowledges the duplicate. Stock stays at nine.",
    "This works when the job ID stays stable, the database commit is durable, and the record is kept for the full retry window.",
    "A database transaction cannot include an unrelated external API call. Use that service's idempotency key, or an outbox with an idempotent receiver.",
    "A short visibility timeout recovers quickly, but can cause overlapping workers. A long timeout delays recovery after a crash.",
    "For long jobs, extend visibility when supported. Even so, design for duplicate delivery.",
]
voice = Kokoro(
    str(root / "kokoro-models/kokoro-v1.0.onnx"),
    str(root / "kokoro-models/voices-v1.0.bin"),
)
timeline = []
position = 0.4
rate = 24000
for i, line in enumerate(lines):
    audio, rate = voice.create(line, voice="am_echo", speed=0.95, lang="en-us")
    sf.write(here / f"voice-{i:02}.wav", audio, rate, subtype="PCM_16")
    duration = len(audio) / rate
    timeline.append({"start": position, "duration": duration, "text": line})
    position += duration + 0.8
with wave.open(str(here / "narration.wav"), "wb") as out:
    out.setnchannels(1)
    out.setsampwidth(2)
    out.setframerate(rate)
    out.writeframes(bytes(int(rate * 0.4) * 2))
    for i in range(len(lines)):
        with wave.open(str(here / f"voice-{i:02}.wav"), "rb") as src:
            out.writeframes(src.readframes(src.getnframes()))
        out.writeframes(bytes(int(rate * 0.8) * 2))
(here / "timeline.json").write_text(json.dumps(timeline, indent=2))


def stamp(t):
    c = round(t * 100)
    return f"{c // 360000}:{c // 6000 % 60:02}:{c // 100 % 60:02}.{c % 100:02}"


header = """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Safe,DejaVu Sans,27,&H00FFFFFF,&H000000FF,&HAA000000,&HAA000000,-1,0,0,0,100,100,0,0,3,3,0,2,65,65,140,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
events = []
for item in timeline:
    chunks = textwrap.wrap(item["text"], width=35)
    for i in range(0, len(chunks), 2):
        part = chunks[i : i + 2]
        start = item["start"] + item["duration"] * sum(
            len(x) for x in chunks[:i]
        ) / sum(map(len, chunks))
        end = item["start"] + item["duration"] * sum(
            len(x) for x in chunks[: i + 2]
        ) / sum(map(len, chunks))
        caption = r"\N".join(part)
        events.append(f"Dialogue: 0,{stamp(start)},{stamp(end)},Safe,,0,0,0,,{caption}")
(here / "captions.ass").write_text(header + "\n".join(events) + "\n")
print(f"Generated {len(lines)} sections, {position:.1f} seconds.")
