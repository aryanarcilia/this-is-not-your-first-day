"""Offline import checks; no image gateway, credentials or paid calls."""

import base64
import importlib.util
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

try:
    from PIL import Image
except ImportError:
    Image = None

ROOT = Path(__file__).resolve().parents[1] / "image-generation"


def load_module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


generate = load_module("generate_image")
motion = load_module("still_to_motion")


class ImageToolTests(unittest.TestCase):
    def test_invalid_base64_rejected(self):
        with self.assertRaises(ValueError):
            generate.image_payload({"data": [{"b64_json": "not base64!"}]})

    def test_non_http_image_url_rejected(self):
        with self.assertRaises(ValueError):
            generate.image_payload({"data": [{"url": "file:///tmp/private"}]})

    def test_missing_token_does_not_call_gateway(self):
        with patch.dict(os.environ, {}, clear=True), \
                patch.object(generate, "load_local_env"), \
                patch.object(sys, "argv", ["generate_image.py", "--prompt", "test",
                                          "--output", "/tmp/unused-image.png"]), \
                patch.object(generate.urllib.request, "urlopen") as fetch:
            with self.assertRaises(SystemExit):
                generate.main()
            fetch.assert_not_called()

    def test_existing_output_not_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "existing.png"
            output.write_bytes(b"original")
            with patch.dict(os.environ, {"IMAGE_GEN_API_KEY": "offline-test-only"}), \
                    patch.object(generate, "load_local_env"), \
                    patch.object(sys, "argv", ["generate_image.py", "--prompt", "test",
                                              "--output", str(output)]), \
                    patch.object(generate.urllib.request, "urlopen") as fetch:
                with self.assertRaises(SystemExit):
                    generate.main()
                fetch.assert_not_called()
            self.assertEqual(output.read_bytes(), b"original")

    @unittest.skipIf(Image is None, "Pillow is not installed")
    def test_mock_generation_saves_image_and_provenance(self):
        data = io.BytesIO()
        Image.new("RGB", (160, 90)).save(data, format="PNG")
        encoded = base64.b64encode(data.getvalue()).decode("ascii")
        response = json.dumps({"data": [{"b64_json": encoded}]}).encode()
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "machine.png"
            with patch.dict(os.environ, {"IMAGE_GEN_API_KEY": "offline-test-only"}), \
                    patch.object(generate, "load_local_env"), \
                    patch.object(sys, "argv", ["generate_image.py", "--prompt", "test",
                                              "--output", str(output)]), \
                    patch.object(generate.urllib.request, "urlopen",
                                 return_value=io.BytesIO(response)), \
                    patch("sys.stdout", new_callable=io.StringIO):
                generate.main()
            self.assertEqual(output.read_bytes(), data.getvalue())
            note = output.with_suffix(".md").read_text()
            self.assertIn("160x90", note)
            self.assertNotIn("offline-test-only", note)

    @unittest.skipIf(Image is None, "Pillow is not installed")
    def test_wrong_aspect_rejected(self):
        data = io.BytesIO()
        Image.new("RGB", (100, 100)).save(data, format="PNG")
        with self.assertRaises(ValueError):
            generate.inspect_aspect_ratio(data.getvalue(), "16:9")

    @unittest.skipIf(Image is None, "Pillow is not installed")
    def test_native_ratio_accepted_only_when_listed(self):
        data = io.BytesIO()
        Image.new("RGB", (150, 100)).save(data, format="PNG")
        with self.assertRaises(ValueError):
            generate.inspect_aspect_ratio(data.getvalue(), "16:9")
        self.assertEqual(generate.inspect_aspect_ratio(data.getvalue(), "16:9", ["3:2"]), (150, 100))

    def test_cx_profile_lists_fallback_ratios(self):
        self.assertIn("3:2", generate.model_profile("cx/gpt-6-sol-image")["fallback_ratios"])
        self.assertEqual(generate.model_profile("ag/gemini-3.1-flash-image"), {})

    @unittest.skipIf(Image is None, "Pillow is not installed")
    def test_request_body_watermark_and_extend_off_by_default(self):
        data = io.BytesIO()
        Image.new("RGB", (150, 100)).save(data, format="PNG")
        encoded = base64.b64encode(data.getvalue()).decode("ascii")
        response = json.dumps({"data": [{"b64_json": encoded}]}).encode()
        sent = {}

        def fake_urlopen(request, timeout=0):
            sent.update(json.loads(request.data))
            return io.BytesIO(response)

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "room.png"
            with patch.dict(os.environ, {"IMAGE_GEN_API_KEY": "offline-test-only"}), \
                    patch.object(generate, "load_local_env"), \
                    patch.object(sys, "argv", ["generate_image.py", "--prompt", "test", "--output", str(output),
                                              "--model", "cx/gpt-image-2.6-sunburst", "--aspect-ratio", "16:9"]), \
                    patch.object(generate.urllib.request, "urlopen", side_effect=fake_urlopen), \
                    patch("sys.stdout", new_callable=io.StringIO):
                generate.main()
            self.assertFalse(sent["watermark"])
            self.assertFalse(sent["prompt_extend"])
            self.assertEqual(sent["aspect_ratio"], "16:9")
            self.assertNotIn("cropped", sent["prompt"])
            note = output.with_suffix(".md").read_text()
            self.assertIn("fill-crop", note)
            self.assertIn("150x100", note)

    def test_motion_missing_ffmpeg_reports_dependency(self):
        with patch.object(sys, "argv", ["still_to_motion.py", "input.png",
                                      "output.mp4", "--duration", "6"]), \
                patch.object(motion.shutil, "which", return_value=None):
            with self.assertRaisesRegex(SystemExit, "FFmpeg not found"):
                motion.main()


if __name__ == "__main__":
    unittest.main()
