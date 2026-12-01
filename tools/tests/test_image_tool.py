"""Offline checks for image_tool.py; the generator subprocess is mocked."""

import subprocess
import unittest
from unittest.mock import patch

from studio_fixture import TempRepo, load_tool, run, store

it = load_tool("image_tool", "image-generation/image_tool.py")


class ImageToolTests(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()

    def tearDown(self):
        self.repo.close()

    def i(self, *argv):
        return run(it, *argv)

    def fake_generate(self, command, **_):
        output = command[command.index("--output") + 1]
        path = store.Path(output).with_suffix(".jpg")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"\xff\xd8\xffjpeg")
        path.with_suffix(".md").write_text("- Model: `ag/test-model`\n- Returned dimensions: `1376x768`\n")
        return subprocess.CompletedProcess(command, 0, stdout=f"Saved image: {path}\n", stderr="")

    def add(self, prompt="A machine"):
        return self.i("request", "--episode", "SCP-0000", "--id", "IMG-M05-01", "--scene-id", "M05",
                      "--line-ids", "P01-M05-001", "--purpose-vi", "Quy mô cỗ máy", "--prompt", prompt)

    def test_full_flow_keep_registers_asset(self):
        self.add()
        with patch.object(it.subprocess, "run") as sub:
            self.i("generate", "--episode", "SCP-0000")
            sub.assert_not_called()                      # draft: not approved yet
        self.i("approve", "--episode", "SCP-0000", "IMG-M05-01")
        with patch.object(it.subprocess, "run", side_effect=self.fake_generate):
            out, code = self.i("generate", "--episode", "SCP-0000")
        self.assertEqual(code, 0, out)
        req = self.repo.load("images")["requests"][0]
        self.assertEqual(req["status"], "generated")
        attempt = req["attempts"][0]
        self.assertEqual((attempt["file"], attempt["width"], attempt["model"]),
                         ("production/SCP-0000/assets/visuals/generated/IMG-M05-01-a01.jpg", 1376, "ag/test-model"))
        self.i("review", "--episode", "SCP-0000", "--id", "IMG-M05-01", "--keep", "--note", "đúng quy mô")
        asset = self.repo.load("assets")["assets"][0]
        self.assertEqual((asset["id"], asset["origin"], asset["status"], asset["license"]["class"]),
                         ("IMG-M05-01", "generated", "inspected", "generated"))
        self.assertEqual(asset["uses"][0]["line_ids"], ["P01-M05-001"])
        self.assertEqual(store.validate_episode("SCP-0000"), [])

    def test_reject_revise_needs_new_approval(self):
        self.add()
        self.i("approve", "--episode", "SCP-0000", "IMG-M05-01")
        with patch.object(it.subprocess, "run", side_effect=self.fake_generate):
            self.i("generate", "--episode", "SCP-0000")
        self.i("review", "--episode", "SCP-0000", "--id", "IMG-M05-01", "--reject", "--revise", "--note", "chữ giả")
        self.add("A machine, no text")
        req = self.repo.load("images")["requests"][0]
        self.assertEqual((req["status"], req["attempts"][0]["status"]), ("draft", "rejected"))
        with patch.object(it.subprocess, "run") as sub:
            self.i("generate", "--episode", "SCP-0000")
            sub.assert_not_called()

    def test_failed_request_can_be_requeued(self):
        self.add()
        self.i("approve", "--episode", "SCP-0000", "IMG-M05-01")
        failed = type("R", (), {"returncode": 1, "stdout": "", "stderr": "Image API returned HTTP 429: quota"})()
        with patch.object(it.subprocess, "run", return_value=failed):
            self.i("generate", "--episode", "SCP-0000")
        self.assertEqual(self.repo.load("images")["requests"][0]["status"], "failed")
        self.i("approve", "--episode", "SCP-0000", "IMG-M05-01")
        self.assertEqual(self.repo.load("images")["requests"][0]["status"], "approved")

    def test_unknown_scene_reference_flagged(self):
        self.i("request", "--episode", "SCP-0000", "--id", "IMG-X-01", "--scene-id", "M99",
               "--purpose-vi", "x", "--prompt", "y")
        self.assertTrue(any("M99" in p for p in store.validate_episode("SCP-0000")))


if __name__ == "__main__":
    unittest.main()
