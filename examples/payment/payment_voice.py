from pathlib import Path
import json
import soundfile as sf
from kokoro_onnx import Kokoro

base = Path(__file__).resolve().parent
root = base.parents[1]
lines = [
    "John taps pay. His bank charges him, but the response gets lost. Should his app try again?",
    "If it sends a new payment request, John could pay twice. But if it doesn't retry, the app may never learn whether the payment worked.",
    "Here's a safer approach. Before sending the payment, the app creates a unique ID for John's purchase.",
    "If the response gets lost, it retries with the same ID.",
    "The payment system uses that ID to recognize the retry and return the original result instead of making a new charge.",
    "That ID is called an idempotency key.",
    "One important detail: your server and payment provider must both handle retries safely.",
    "Saving the key only in your database doesn't guarantee the provider won't charge twice.",
    "The idea isn't to avoid retries. It's to make retries safe. If this video helped, hit subscribe and follow.",
]
model = Kokoro(
    str(root / "kokoro-models/kokoro-v1.0.onnx"),
    str(root / "kokoro-models/voices-v1.0.bin"),
)
timeline = []
time = 0.2
for i, text in enumerate(lines):
    samples, rate = model.create(text, voice="am_echo", speed=1.0, lang="en-us")
    sf.write(base / f"payment-voice-{i}.wav", samples, rate)
    duration = len(samples) / rate
    timeline.append({"text": text, "start": time, "duration": duration})
    print(f"{i}: {time:.2f}s + {duration:.2f}s", flush=True)
    time += duration + 0.32
(base / "payment-timeline.json").write_text(json.dumps(timeline, indent=2))
