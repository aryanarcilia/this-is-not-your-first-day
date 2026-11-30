"""Offline checks for the redaction noise: synthetic takes, whisper replaced by fixed tokens."""

import array
import math
import unittest
import wave
from unittest.mock import patch

from studio_fixture import TempRepo, run, studio, store
from test_timeline_tool import RATE, TimelineTests, tl, tone_wav

red = tl.redaction


class CleanLineTests(unittest.TestCase):
    def spoken(self, text):
        return studio.clean_line(text)[0]

    def test_placeholder_forms(self):
        self.assertEqual(self.spoken("Stop [REDACTION SFX]. Listen."), "Stop — redacted. Listen.")
        self.assertEqual(self.spoken("In [REDACTION SFX]'s case."), "In — redacted's — case.")
        self.assertEqual(self.spoken("[REDACTION SFX] has grown."), "Redacted — has grown.")
        self.assertEqual(self.spoken("The [REDACTION SFX]-concept."), "The — redacted-concept.")
        self.assertEqual(studio.clean_line("In [REDACTION SFX]'s case.")[1], "In [REDACTION]'s case.")


class SpanTests(unittest.TestCase):
    def test_suffix_and_punctuation(self):
        tokens = [(" Red", 0.0, 0.2), ("acted", 0.2, 0.5), ("'s", 0.5, 0.6), (",", 0.8, 0.9), (" redacted", 1.0, 1.4),
                  ("-", 1.4, 1.5), ("concept", 1.5, 2.0)]
        self.assertEqual(red.placeholder_spans(tokens), [(0.0, 0.9, False), (1.0, 1.4, True)])


class BuildTests(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()
        self.script = self.repo.load("script_part", 1)

    tearDown = TimelineTests.tearDown
    render_all = TimelineTests.render_all
    build = TimelineTests.build

    def prepare(self):
        folder = self.repo.root / "production/SCP-0000/assets/sfx/found"
        tone_wav(folder / "SFX-REDACTION.wav", [("tone", 0.5)])
        noise = self.repo.root / "production/SCP-0000/assets/sfx/derived/SFX-REDACTION-CUT.wav"
        tone_wav(noise, [("tone", 0.5)])
        return noise

    def test_noise_spliced_into_own_stem(self):
        noise = self.prepare()
        marked = [l for l in self.script["lines"] if l["redactions"]]
        self.render_all({l["id"]: [("tone", 1.0), ("gap", 0.2), ("tone", 0.6), ("gap", 0.2), ("tone", 1.0)]
                         for l in marked})
        tokens = [(" redacted", 1.2, 1.8)]
        with patch.object(red, "transcribe", return_value=tokens), patch.object(red, "noise_asset", return_value=noise):
            out, code = self.build()
        self.assertEqual(code, 0, out)
        doc = self.repo.load("timeline", 1)
        items = [r for l in doc["lines"] for r in l.get("redactions", [])]
        self.assertEqual(len(items), len(marked))
        self.assertTrue(all(r["confident"] for r in items))
        self.assertAlmostEqual(items[0]["end_s"] - items[0]["start_s"], 0.5, delta=0.01)
        stems = {s["role"]: s["file"] for s in doc["audio"]["stems"]}
        self.assertIn("REDACTION", stems)
        previews = [l["preview"] for l in doc["lines"] if "preview" in l]
        self.assertEqual(len(previews), len(marked))
        self.assertTrue(all((self.repo.root / p).is_file() for p in previews))

        def samples(path):
            with wave.open(str(self.repo.root / path)) as handle:
                return array.array("h", handle.readframes(handle.getnframes()))

        full = samples(doc["audio"]["file"])
        tracks = [samples(path) for path in stems.values()]
        self.assertEqual(full, array.array("h", (sum(v) for v in zip(*tracks))))
        a, b = (int(items[0][k] * RATE) + d for k, d in (("start_s", 50), ("end_s", -50)))
        for role, path in stems.items():
            self.assertEqual(any(samples(path)[a:b]), role == "REDACTION", role)

    def test_hand_set_cuts_replace_automatic_ones(self):
        noise = self.prepare()
        marked = [l for l in self.script["lines"] if l["redactions"]]
        self.render_all()
        with patch.object(red, "noise_asset", return_value=noise):
            for line in marked:
                out, code = run(red, "set-cuts", "--episode", "SCP-0000", "--line", line["id"], "--cuts", "0.2-0.6")
                self.assertEqual(code, 0, out)
            with patch.object(red, "transcribe", side_effect=AssertionError("not needed")):
                out, code = self.build()
        self.assertEqual(code, 0, out)
        items = [r for l in self.repo.load("timeline", 1)["lines"] for r in l.get("redactions", [])]
        self.assertEqual([r["take_cut_s"] for r in items], [[0.2, 0.6]] * len(marked))

    def test_missing_placeholder_in_take_stops_the_build(self):
        voice = self.render_all()
        line = next(l for l in self.script["lines"] if l["redactions"])
        voice["lines"][line["id"]]["takes"][0]["spoken_text"] = "no placeholder here"
        with patch.object(store, "take_matches", return_value=True):
            store.save("SCP-0000", "voice_part", {**voice, "revision": self.repo.load("voice_part", 1)["revision"]}, part=1)
            out, code = self.build()
        self.assertNotEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
