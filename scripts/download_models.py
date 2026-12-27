"""Download the exact Kokoro model files used by this workspace."""

import hashlib
import os
from pathlib import Path
import shutil
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "kokoro-models"
RELEASE = (
    "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1"
)
MODELS = {
    "kokoro-v1.0.onnx": "beb0d1848dee9a49da392cc3df26958d46cfa35d321edf434f52949153f0df3a",
    "voices-v1.0.bin": "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d",
}


def checksum(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def ensure_file(target, url, expected):
    if target.exists():
        if checksum(target) != expected:
            raise ValueError(
                f"Existing file has an incorrect checksum: {target}. It was not changed."
            )
        print(f"Verified: {target.name}")
        return

    target.parent.mkdir(parents=True, exist_ok=True)
    temp = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=target.parent, prefix=".download-", delete=False
        ) as dest:
            temp = Path(dest.name)
            print(f"Downloading: {target.name}", flush=True)
            request = urllib.request.Request(
                url, headers={"User-Agent": "system-design-video-workspace"}
            )
            with urllib.request.urlopen(request, timeout=120) as source:
                shutil.copyfileobj(source, dest, length=1024 * 1024)
        if checksum(temp) != expected:
            raise ValueError(
                f"Downloaded file has an incorrect checksum: {target.name}"
            )
        # Hard-link creation fails rather than overwriting a file created concurrently.
        os.link(temp, target)
        print(f"Verified: {target.name}")
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def main():
    for name, digest in MODELS.items():
        ensure_file(MODEL_DIR / name, f"{RELEASE}/{name}", digest)


if __name__ == "__main__":
    main()
