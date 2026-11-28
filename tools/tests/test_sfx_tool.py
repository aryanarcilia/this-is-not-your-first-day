"""Offline checks for sfx_tool.py; no network (fetch functions are mocked)."""

import csv
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1] / "audio-library"
spec = importlib.util.spec_from_file_location("sfx_tool", ROOT / "sfx_tool.py")
sfx = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sfx)

TIENGDONG = """<li class="audio-play-item"><button onclick="playPauseAudio('a-1', 'https://tiengdong.com/wp-content/uploads/cua-sat.mp3')"></button>
<div class="title-link-col">
  <a href="https://tiengdong.com/cua-sat">Tiếng cửa sắt &#8230;</a></div></li>
<li class="audio-play-item"><button onclick="playPauseAudio('a-2', 'https://tiengdong.com/wp-content/uploads/video.mp4')"></button>
<div class="title-link-col"><a href="https://tiengdong.com/video">Video</a></div></li>"""

MIXKIT = """<div data-audio-player-preview-url-value="https://assets.mixkit.co/active_storage/sfx/195/195-preview.mp3"
  data-audio-player-item-id-value="195" data-audio-player-item-type-value="sfx"></div>
<h2 class="item-grid-card__title"> Creaky door open </h2>
<a class="meta-links__link" href="/free-sound-effects/doors/">Doors</a>
<div class="item-grid-sfx-preview__meta-time" data-test-id="duration"> 0:02 </div>"""

COMMONS = {"query": {"pages": {
    "1": {"index": 1, "title": "File:Rusty door.ogg", "imageinfo": [{
        "url": "https://upload.wikimedia.org/wikipedia/commons/a/ab/Rusty_door.ogg?utm=x",
        "descriptionurl": "https://commons.wikimedia.org/wiki/File:Rusty_door.ogg",
        "mime": "application/ogg", "duration": 3.25,
        "extmetadata": {"LicenseShortName": {"value": "Public domain"}, "Artist": {"value": "<a>stephan</a>"}}}]},
    "2": {"index": 2, "title": "File:LL-Q1860 (eng)-x.wav", "imageinfo": [{"url": "https://upload.wikimedia.org/wikipedia/commons/x.wav"}]},
}}}


class ParserTests(unittest.TestCase):
    def test_license_classes(self):
        self.assertEqual(sfx.classify_license("CC0"), "ok")
        self.assertEqual(sfx.classify_license("Public domain"), "ok")
        self.assertEqual(sfx.classify_license("CC BY 4.0"), "ok")
        self.assertEqual(sfx.classify_license("CC BY-SA 3.0"), "sharealike")
        self.assertEqual(sfx.classify_license("CC BY-NC 4.0"), "reject")
        self.assertEqual(sfx.classify_license("CC BY-ND 2.0"), "reject")
        self.assertEqual(sfx.classify_license(""), "unverified")

    def test_tiengdong_keeps_only_uploaded_mp3(self):
        items = sfx.parse_tiengdong(TIENGDONG)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["title"], "Tiếng cửa sắt …")
        self.assertEqual(items[0]["license_class"], "unverified")

    def test_mixkit_card(self):
        item = sfx.parse_mixkit(MIXKIT, "https://mixkit.co/free-sound-effects/discover/door/")[0]
        self.assertEqual(item["title"], "Creaky door open")
        self.assertEqual(item["duration_s"], "2")
        self.assertEqual(item["download_url"], "https://assets.mixkit.co/active_storage/sfx/195/195.wav")
        self.assertIn("Doors", item["notes"])

    def test_commons_skips_lingua_libre_and_strips_query(self):
        items = sfx.parse_commons(COMMONS)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["creator"], "stephan")
        self.assertEqual(items[0]["duration_s"], "3.2")
        self.assertTrue(items[0]["download_url"].endswith("Rusty_door.ogg"))

    def test_url_allowlist(self):
        self.assertTrue(sfx.valid_url("mixkit", "https://assets.mixkit.co/active_storage/sfx/1/1.wav"))
        self.assertFalse(sfx.valid_url("mixkit", "https://evil.example/active_storage/sfx/1/1.wav"))
        self.assertFalse(sfx.valid_url("tiengdong", "http://tiengdong.com/wp-content/uploads/a.mp3"))
        self.assertFalse(sfx.valid_url("commons", "https://upload.wikimedia.org/other/a.ogg"))

    def test_audio_magic(self):
        self.assertEqual(sfx.audio_extension(b"RIFF\0\0\0\0WAVEfmt "), ".wav")
        self.assertEqual(sfx.audio_extension(b"ID3\x04rest"), ".mp3")
        with self.assertRaises(ValueError):
            sfx.audio_extension(b"<html>")


class FetchTests(unittest.TestCase):
    def make(self, directory, **override):
        episode = Path(directory) / "production" / "SCP-0000"
        episode.mkdir(parents=True)
        row = {c: "" for c in sfx.CANDIDATE_COLUMNS}
        row.update(cue_id="ADD2", candidate_id="ADD2-C01", source="mixkit", title="Door",
                   license="Mixkit Sound Effects Free License", license_class="ok", creator="Mixkit",
                   page_url="https://mixkit.co/x", download_url="https://assets.mixkit.co/active_storage/sfx/1/1.wav",
                   status="selected", asset_id="SFX-ADD2-01")
        row.update(override)
        path = episode / "SFX_CANDIDATES.csv"
        sfx.write_csv(path, [row], sfx.CANDIDATE_COLUMNS)
        return path

    def run_fetch(self, path, *extra):
        with patch.object(sys, "argv", ["sfx_tool.py", "fetch", str(path), *extra]), \
                patch("sys.stdout", new_callable=io.StringIO), patch("sys.stderr", new_callable=io.StringIO):
            try:
                sfx.main()
            except SystemExit as exc:
                return exc
        return None

    def test_selected_row_downloaded_with_sidecar_and_manifest(self):
        with tempfile.TemporaryDirectory() as d:
            path = self.make(d)
            wav = b"RIFF\0\0\0\0WAVEfmt " + b"\0" * 32
            with patch.object(sfx, "fetch_bytes", return_value=(wav, "audio/wav")), patch.object(sfx.time, "sleep"):
                self.assertIsNone(self.run_fetch(path))
            found = path.parent / "assets/sfx/found"
            self.assertEqual((found / "SFX-ADD2-01.wav").read_bytes(), wav)
            meta = json.loads((found / "SFX-ADD2-01.source.json").read_text())
            self.assertEqual(meta["source"], "mixkit")
            self.assertFalse(meta["music"])
            rows = list(csv.DictReader((path.parent / "ASSET_MANIFEST.csv").open()))
            self.assertEqual(rows[0]["asset_id"], "SFX-ADD2-01")
            self.assertEqual(rows[0]["status"], "downloaded")
            self.assertEqual(sfx.read_csv(path)[0]["status"], "downloaded")

    def test_amb_prefix_goes_to_ambience(self):
        with tempfile.TemporaryDirectory() as d:
            path = self.make(d, asset_id="AMB-INTRO-01")
            wav = b"RIFF\0\0\0\0WAVEfmt " + b"\0" * 32
            with patch.object(sfx, "fetch_bytes", return_value=(wav, "audio/wav")):
                self.run_fetch(path)
            self.assertTrue((path.parent / "assets/ambience/found/AMB-INTRO-01.wav").exists())

    def test_bad_selection_rejected_without_network(self):
        with tempfile.TemporaryDirectory() as d:
            path = self.make(d, asset_id="door1", license_class="reject")
            with patch.object(sfx, "fetch_bytes") as fetch:
                self.assertIsNotNone(self.run_fetch(path))
                fetch.assert_not_called()

    def test_existing_asset_not_overwritten(self):
        with tempfile.TemporaryDirectory() as d:
            path = self.make(d)
            found = path.parent / "assets/sfx/found"
            found.mkdir(parents=True)
            (found / "SFX-ADD2-01.mp3").write_bytes(b"original")
            with patch.object(sfx, "fetch_bytes") as fetch:
                self.assertIsNotNone(self.run_fetch(path))
                fetch.assert_not_called()
            self.assertEqual((found / "SFX-ADD2-01.mp3").read_bytes(), b"original")
            self.assertEqual(sfx.read_csv(path)[0]["status"], "failed")


if __name__ == "__main__":
    unittest.main()
