"""Offline checks for generate_batch.py; the generator subprocess is mocked."""

import csv
import importlib.util
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1] / "image-generation"
spec = importlib.util.spec_from_file_location("generate_batch", ROOT / "generate_batch.py")
batch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(batch)

FIELDS = ["prompt_id", "scene_id", "aspect_ratio", "output", "prompt", "status", "notes"]


def write(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def row(pid, status="approved", output=None):
    return {"prompt_id": pid, "scene_id": "S1", "aspect_ratio": "16:9",
            "output": output or f"production/SCP-0000/assets/visuals/generated/{pid}.png",
            "prompt": "test prompt", "status": status, "notes": ""}


class BatchTests(unittest.TestCase):
    def run_main(self, manifest, *extra, run_result=None):
        argv = ["generate_batch.py", str(manifest), *extra]
        with patch.object(sys, "argv", argv), \
                patch.object(batch.subprocess, "run", return_value=run_result) as run, \
                patch("sys.stdout", new_callable=io.StringIO), \
                patch("sys.stderr", new_callable=io.StringIO):
            try:
                batch.main()
            except SystemExit as exc:
                return run, exc
        return run, None

    def test_validate_rejects_bad_rows(self):
        problems = batch.validate([row("A"), row("A"), row("B", status="maybe"),
                                   row("C", output="../outside.png")])
        text = "\n".join(problems)
        self.assertIn("duplicate", text)
        self.assertIn("unknown status", text)
        self.assertIn("output must be", text)

    def test_dry_run_and_drafts_make_no_calls(self):
        with tempfile.TemporaryDirectory() as d:
            manifest = Path(d) / "IMAGE_PROMPTS.csv"
            write(manifest, [row("A"), row("B", status="draft")])
            run, exc = self.run_main(manifest, "--dry-run")
            run.assert_not_called()
            self.assertIsNone(exc)

    def test_only_approved_generated_and_manifest_updated(self):
        with tempfile.TemporaryDirectory() as d:
            manifest = Path(d) / "IMAGE_PROMPTS.csv"
            write(manifest, [row("A"), row("B", status="draft")])
            saved = batch.REPO / "production/SCP-0000/assets/visuals/generated/A.jpg"
            ok = subprocess.CompletedProcess([], 0, stdout=f"Saved image: {saved}\n", stderr="")
            run, exc = self.run_main(manifest, run_result=ok)
            self.assertIsNone(exc)
            self.assertEqual(run.call_count, 1)
            rows = list(csv.DictReader(manifest.open(encoding="utf-8")))
            self.assertEqual(rows[0]["status"], "generated")
            self.assertEqual(rows[0]["result_path"], "production/SCP-0000/assets/visuals/generated/A.jpg")
            self.assertEqual(rows[1]["status"], "draft")

    def test_failure_marks_row_failed(self):
        with tempfile.TemporaryDirectory() as d:
            manifest = Path(d) / "IMAGE_PROMPTS.csv"
            write(manifest, [row("A")])
            bad = subprocess.CompletedProcess([], 1, stdout="", stderr="Image API returned HTTP 500: boom")
            _, exc = self.run_main(manifest, run_result=bad)
            self.assertIsNotNone(exc)
            rows = list(csv.DictReader(manifest.open(encoding="utf-8")))
            self.assertEqual(rows[0]["status"], "failed")
            self.assertIn("HTTP 500", rows[0]["notes"])


if __name__ == "__main__":
    unittest.main()
