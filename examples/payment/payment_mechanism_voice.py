from pathlib import Path
import json
import textwrap
import wave
import soundfile as sf
from kokoro_onnx import Kokoro

base = Path(__file__).resolve().parent
root = base.parents[1]
lines = [
    "The server sends a fifty dollar payment to the provider, with idempotency key one two three.",
    "The provider saves the key, charges fifty dollars, and stores the result.",
    "But the success response is lost, so the server doesn't know if the payment worked.",
    "The server retries the same payment with the same key, one two three.",
    "The provider finds the saved result and returns it, without making another charge. This assumes the provider supports idempotency for this operation.",
]
voice = Kokoro(
    str(root / "kokoro-models/kokoro-v1.0.onnx"),
    str(root / "kokoro-models/voices-v1.0.bin"),
)
timeline = []
position = 0.25
for i, line in enumerate(lines):
    audio, rate = voice.create(line, voice="am_echo", speed=1.0, lang="en-us")
    sf.write(base / f"payment-mechanism-voice-{i}.wav", audio, rate, subtype="PCM_16")
    duration = len(audio) / rate
    timeline.append({"start": position, "duration": duration, "text": line})
    position += duration + 0.4

with wave.open(str(base / "payment-mechanism-narration.wav"), "wb") as out:
    out.setnchannels(1)
    out.setsampwidth(2)
    out.setframerate(rate)
    out.writeframes(bytes(int(rate * 0.25) * 2))
    for i in range(len(lines)):
        with wave.open(str(base / f"payment-mechanism-voice-{i}.wav"), "rb") as src:
            out.writeframes(src.readframes(src.getnframes()))
        out.writeframes(bytes(int(rate * 0.4) * 2))

(base / "payment-mechanism-timeline.json").write_text(json.dumps(timeline, indent=2))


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
Style: Safe,DejaVu Sans,29,&H00FFFFFF,&H000000FF,&HAA000000,&HAA000000,-1,0,0,0,100,100,0,0,3,3,0,2,90,90,175,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
events = []
for item in timeline:
    parts = textwrap.wrap(item["text"], width=38)
    total = sum(len(p) for p in parts)
    elapsed = 0
    for part in parts:
        start = item["start"] + item["duration"] * elapsed / total
        elapsed += len(part)
        end = item["start"] + item["duration"] * elapsed / total
        events.append(f"Dialogue: 0,{stamp(start)},{stamp(end)},Safe,,0,0,0,,{part}")
(base / "payment-mechanism-captions.ass").write_text(header + "\n".join(events) + "\n")
print(f"Generated {len(lines)} segments, total {position:.1f} seconds.")
