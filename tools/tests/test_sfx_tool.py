"""Offline checks for sfx_tool.py; no network (fetch functions are mocked)."""

import unittest
from pathlib import Path
from unittest.mock import patch

from studio_fixture import TempRepo, load_tool, run, store

sfx = load_tool("sfx_tool", "audio-library/sfx_tool.py")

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


class FlowTests(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()

    def tearDown(self):
        self.repo.close()

    def s(self, *argv):
        return run(sfx, *argv)

    def cue(self, kind="sfx"):
        return self.s("cue", "--episode", "SCP-0000", "--id", "ADD2-01", "--kind", kind, "--scene-id", "M05",
                      "--line-ids", "P01-M05-002", "--brief-vi", "Tiếng nhiễu cố định", "--query-vi", "nhiễu", "--query-en", "static")

    def search(self, results):
        with patch.object(sfx, "search_source", side_effect=lambda source, q, limit: results.get(source, [])), \
                patch.object(sfx.time, "sleep"):
            return self.s("search", "--episode", "SCP-0000", "--cue", "ADD2-01")

    def item(self, source, url, lic="ok", duration="2"):
        return {"source": source, "title": f"{source} static", "duration_s": duration, "license": "L",
                "license_class": lic, "creator": "c", "page_url": "https://p", "preview_url": url, "download_url": url}

    def test_search_select_fetch_registers_asset(self):
        self.cue()
        mix = "https://assets.mixkit.co/active_storage/sfx/1/1.wav"
        out, code = self.search({"mixkit": [self.item("mixkit", mix)],
                                 "commons": [self.item("commons", "https://upload.wikimedia.org/wikipedia/commons/a.wav", lic="reject"),
                                             self.item("commons", "https://upload.wikimedia.org/wikipedia/commons/b.wav", duration="900")]})
        self.assertEqual(code, 0, out)
        cue = self.repo.load("sounds")["cues"][0]
        self.assertEqual([c["source"] for c in cue["candidates"]], ["mixkit"])      # NC/ND and too-long dropped
        self.assertEqual((cue["status"], cue["candidates"][0]["duration_s"]), ("shortlisted", 2.0))
        self.assertNotEqual(self.s("select", "--episode", "SCP-0000", "--cue", "ADD2-01", "--candidate", "C01",
                                   "--asset-id", "AMB-X-01")[1], 0)              # kind mismatch
        self.s("select", "--episode", "SCP-0000", "--cue", "ADD2-01", "--candidate", "C01", "--asset-id", "SFX-ADD2-01")
        wav = b"RIFF\0\0\0\0WAVEfmt " + b"\0" * 32
        with patch.object(sfx, "fetch_bytes", return_value=(wav, "audio/wav")), patch.object(sfx.time, "sleep"):
            out, code = self.s("fetch", "--episode", "SCP-0000")
        self.assertEqual(code, 0, out)
        asset = self.repo.load("assets")["assets"][0]
        self.assertEqual((asset["id"], asset["type"], asset["path"], asset["request"]),
                         ("SFX-ADD2-01", "sfx", "production/SCP-0000/assets/sfx/found/SFX-ADD2-01.wav",
                          {"kind": "sound", "id": "ADD2-01"}))
        cue = self.repo.load("sounds")["cues"][0]
        self.assertEqual((cue["status"], cue["asset_ids"], cue["candidates"][0]["status"]),
                         ("fulfilled", ["SFX-ADD2-01"], "downloaded"))
        self.assertEqual(store.validate_episode("SCP-0000"), [])

    def test_existing_file_not_overwritten(self):
        self.cue()
        self.search({"mixkit": [self.item("mixkit", "https://assets.mixkit.co/active_storage/sfx/1/1.wav")]})
        self.s("select", "--episode", "SCP-0000", "--cue", "ADD2-01", "--candidate", "C01", "--asset-id", "SFX-ADD2-01")
        found = self.repo.root / "production/SCP-0000/assets/sfx/found"
        found.mkdir(parents=True)
        (found / "SFX-ADD2-01.mp3").write_bytes(b"original")
        with patch.object(sfx, "fetch_bytes") as fetch:
            self.assertNotEqual(self.s("fetch", "--episode", "SCP-0000")[1], 0)
            fetch.assert_not_called()
        self.assertEqual((found / "SFX-ADD2-01.mp3").read_bytes(), b"original")
        self.assertEqual(self.repo.load("sounds")["cues"][0]["candidates"][0]["status"], "failed")

    def test_music_is_manual(self):
        self.cue("music")
        self.assertEqual(self.repo.load("sounds")["cues"][0]["status"], "manual")
        with patch.object(sfx, "search_source") as search:
            self.assertNotEqual(self.search({})[1], 0)
            search.assert_not_called()
        self.assertNotEqual(self.s("cue", "--episode", "SCP-0000", "--id", "ADD2-01", "--add-asset", "MUS-X-01")[1], 0)
        song = self.repo.root / "production/SCP-0000/assets/music/found/MUS-X-01.mp3"
        song.parent.mkdir(parents=True)
        song.write_bytes(b"ID3")
        run(load_tool("studio_cli2", "studio/studio.py"), "asset", "--episode", "SCP-0000", "--id", "MUS-X-01", "--path", str(song))
        self.s("cue", "--episode", "SCP-0000", "--id", "ADD2-01", "--add-asset", "MUS-X-01")
        cue = self.repo.load("sounds")["cues"][0]
        self.assertEqual((cue["status"], cue["asset_ids"]), ("fulfilled", ["MUS-X-01"]))
        self.assertEqual(store.validate_episode("SCP-0000"), [])


if __name__ == "__main__":
    unittest.main()
