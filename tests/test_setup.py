import hashlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "download_models", ROOT / "scripts/download_models.py"
)
download_models = importlib.util.module_from_spec(spec)
spec.loader.exec_module(download_models)


class DownloadModelTests(unittest.TestCase):
    def test_valid_existing_file_is_not_downloaded(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "model.onnx"
            target.write_bytes(b"good")
            digest = hashlib.sha256(b"good").hexdigest()
            with patch.object(download_models.urllib.request, "urlopen") as fetch:
                download_models.ensure_file(
                    target, "https://example.invalid/model", digest
                )
                fetch.assert_not_called()

    def test_invalid_existing_file_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "model.onnx"
            target.write_bytes(b"user data")
            with self.assertRaisesRegex(ValueError, "checksum"):
                download_models.ensure_file(
                    target, "https://example.invalid/model", "0" * 64
                )
            self.assertEqual(target.read_bytes(), b"user data")

    def test_download_is_verified_before_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "model.onnx"
            digest = hashlib.sha256(b"model").hexdigest()
            with patch.object(
                download_models.urllib.request,
                "urlopen",
                return_value=io.BytesIO(b"model"),
            ):
                download_models.ensure_file(
                    target, "https://example.invalid/model", digest
                )
            self.assertEqual(target.read_bytes(), b"model")

    def test_bad_download_is_not_installed(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "model.onnx"
            with patch.object(
                download_models.urllib.request,
                "urlopen",
                return_value=io.BytesIO(b"bad"),
            ):
                with self.assertRaisesRegex(ValueError, "checksum"):
                    download_models.ensure_file(
                        target, "https://example.invalid/model", "0" * 64
                    )
            self.assertFalse(target.exists())
            self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_queue_example_uses_workspace_root(self):
        source = (ROOT / "examples/approved-queue/voice.py").read_text()
        self.assertNotIn('root = Path("/home/', source)
        self.assertIn("root = here.parents[1]", source)


if __name__ == "__main__":
    unittest.main()
