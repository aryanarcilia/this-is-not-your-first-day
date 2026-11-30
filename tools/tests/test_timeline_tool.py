"""Offline checks for timeline_tool.py with synthetic WAV takes (tone = speech, zeros = pause)."""

import array
import math
import struct
import unittest
import wave
from unittest.mock import patch

from studio_fixture import TempRepo, load_tool, run, store

tl = load_tool("timeline_tool", "timeline/timeline_tool.py")
RATE = 24000


def tone_wav(path, pattern):
    """pattern: list of ('tone'|'gap', seconds)."""
    frames = bytearray()
    for kind, seconds in pattern:
        for i in range(int(seconds * RATE)):
            value = int(8000 * math.sin(2 * math.pi * 220 * i / RATE)) if kind == "tone" else 0
            frames += struct.pack("<h", value)
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(RATE)
        out.writeframes(bytes(frames))


class TimelineTests(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()
        self.script = self.repo.load("script_part", 1)
        # Redaction splicing has its own tests (test_redaction.py); here it cuts nothing.
        noise = self.repo.root / "noise.wav"
        tone_wav(noise, [("tone", 0.1)])
        for name, value in (("find_cuts", []), ("load_noise", array.array("h")), ("noise_asset", noise)):
            patcher = patch.object(tl.redaction, name, return_value=value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def tearDown(self):
        self.repo.close()

    def render_all(self, patterns=None):
        voice = {"part": "P01", "lines": {}}
        for line in self.script["lines"]:
            wav = self.repo.root / f"production/SCP-0000/voice/raw/{line['id']}-t01.wav"
            tone_wav(wav, (patterns or {}).get(line["id"], [("tone", 1.0), ("gap", 0.8)]))
            voice["lines"][line["id"]] = {"takes": [{
                "take": 1, "voice": "orbit", "text_hash": line["text_hash"], "spoken_text": None,
                "file": store.rel(wav.with_suffix(".aac")), "wav": store.rel(wav), "duration_s": None,
                "text_match": 1.0, "chunks": 1, "created_at": store.now(), "status": "generated", "error": None,
                "notes": ""}], "review": {"status": "pending", "chosen_take": None, "notes": "", "reviewed_at": None, "actor": None}}
        store.save("SCP-0000", "voice_part", voice, part=1)
        return voice

    def build(self, *extra):
        return run(tl, "build", "--episode", "SCP-0000", "--part", "1", *extra)

    def test_pause_detection(self):
        path = self.repo.root / "p.wav"
        tone_wav(path, [("tone", 1.0), ("gap", 0.4), ("tone", 1.0), ("gap", 0.8)])
        rate, frames = tl.read_wav(path)
        found = tl.pauses(frames, rate)
        self.assertEqual(len(found), 2)
        self.assertAlmostEqual(found[0][0], 1.0, delta=0.03)
        self.assertAlmostEqual(found[0][1], 1.4, delta=0.03)
        self.assertEqual(tuple(round(x, 1) for x in tl.speech_span(3.2, found)), (0.0, 2.4))

    def test_requires_takes_unless_estimate(self):
        out, code = self.build()
        self.assertNotEqual(code, 0)
        out, code = self.build("--estimate")
        self.assertEqual(code, 0, out)
        doc = self.repo.load("timeline", 1)
        self.assertTrue(doc["provisional"])
        self.assertIsNone(doc["audio"]["file"])
        self.assertTrue(all(l["estimated"] for l in doc["lines"]))

    def test_assembly_timing_gaps_and_trim(self):
        self.render_all()
        out, code = self.build()
        self.assertEqual(code, 0, out)
        doc = self.repo.load("timeline", 1)
        self.assertFalse(doc["provisional"])
        lines = doc["lines"]
        # Each take: 1.0 s speech + 0.12 s tail pad (0.8 s silence trimmed).
        self.assertAlmostEqual(lines[0]["end_s"] - lines[0]["start_s"], 1.12, delta=0.03)
        # Speaker change NARRATOR -> GENEVIEVE: 0.45 s gap.
        self.assertAlmostEqual(lines[1]["start_s"] - lines[0]["end_s"], 0.45, delta=0.01)
        # Scene change M05 -> M06 (1.2 s) plus AUDIO_SCENE ACT-01 reserved 12 s.
        self.assertAlmostEqual(lines[3]["start_s"] - lines[2]["end_s"], 13.2, delta=0.01)
        self.assertEqual([g["kind"] for g in doc["gaps"]], ["scene_break", "audio_scene"])
        with wave.open(str(self.repo.root / doc["audio"]["file"])) as assembled:
            self.assertAlmostEqual(assembled.getnframes() / RATE, doc["audio"]["duration_s"], delta=0.01)
        self.assertEqual(store.validate_episode("SCP-0000"), [])

    def test_stems_are_full_length_and_sum_to_mix(self):
        self.render_all()
        out, code = self.build()
        self.assertEqual(code, 0, out)
        doc = self.repo.load("timeline", 1)

        def samples(rel):
            _, frames = tl.read_wav(self.repo.root / rel)
            return struct.unpack(f"<{len(frames) // 2}h", frames)

        mix = samples(doc["audio"]["file"])
        stems = {s["role"]: samples(s["file"]) for s in doc["audio"]["stems"]}
        self.assertEqual(set(stems), {l["role"] for l in self.script["lines"]})
        self.assertTrue(all(len(s) == len(mix) for s in stems.values()))
        # Roles never overlap, so the sample-wise sum is the assembled track.
        self.assertEqual(tuple(map(sum, zip(*stems.values()))), mix)
        first = doc["lines"][0]
        middle = int((first["start_s"] + 0.5) * RATE)
        for role, data in stems.items():
            self.assertEqual(any(data[middle:middle + 200]), role == first["role"])
        # A stem left over from a removed role is dropped on rebuild.
        stale = (self.repo.root / doc["audio"]["stems"][0]["file"]).with_name("part01.ROLE_GONE.wav")
        stale.write_bytes(b"")
        self.build()
        self.assertFalse(stale.exists())

    def test_subtitles_labels_redaction_and_snap(self):
        line_id = self.script["lines"][1]["id"]     # GENEVIEVE: two sentences, one redaction
        self.render_all({line_id: [("tone", 1.6), ("gap", 0.5), ("tone", 0.6), ("gap", 0.8)]})
        self.build()
        doc = self.repo.load("timeline", 1)
        cues = [c for c in doc["subtitles"] if c["line_id"] == line_id]
        self.assertTrue(cues[0]["text"].startswith("GENEVIEVE: "))
        self.assertIn("█████", " ".join(c["text"] for c in cues))
        srt = (self.repo.root / doc["exports"]["srt"]).read_text()
        self.assertIn("-->", srt)
        self.assertNotIn("[REDACTION", srt)
        self.assertNotIn("NARRATOR:", srt)
        self.assertIn("O5-8: Fine.", srt)
        if len(cues) > 1:   # boundary snapped into the 0.5 s pause
            start = next(l for l in doc["lines"] if l["line_id"] == line_id)["start_s"]
            self.assertTrue(1.55 <= cues[0]["end_s"] - start <= 2.15)
        for a, b in zip(doc["subtitles"], doc["subtitles"][1:]):
            self.assertLessEqual(a["end_s"], b["start_s"])

    def test_stale_after_new_take_and_map_links(self):
        self.render_all()
        self.build()
        self.assertFalse(self.repo.load("index")["timeline"]["parts"][0]["stale"])
        voice = store.load("SCP-0000", "voice_part", 1)
        rec = voice["lines"][self.script["lines"][0]["id"]]
        rec["takes"].append({**rec["takes"][0], "take": 2})
        store.save("SCP-0000", "voice_part", voice, part=1)
        self.assertTrue(self.repo.load("index")["timeline"]["parts"][0]["stale"])
        out, _ = run(tl, "show", "--episode", "SCP-0000", "--part", "1")
        self.assertIn("STALE", out)
        doc = self.repo.load("timeline", 1)
        self.assertIn("ACT-01", (self.repo.root / doc["exports"]["map"]).read_text())

    def test_removed_line_keeps_history_without_validation_errors(self):
        self.render_all()
        self.build()
        script = store.load("SCP-0000", "script_part", 1)
        script["removed"].append({**script["lines"].pop(), "removed_at": store.now()})
        store.save("SCP-0000", "script_part", script, part=1)
        self.assertEqual(store.validate_episode("SCP-0000"), [])
        self.assertTrue(self.repo.load("index")["timeline"]["parts"][0]["stale"])
        script["removed"] = []
        store.save("SCP-0000", "script_part", script, part=1)
        self.assertTrue(any("unknown line" in p for p in store.validate_episode("SCP-0000")))

    def test_boundary_snaps_to_pause(self):
        cues = ["A first sentence that is fairly long.", "Short end."]
        plain = tl.time_cues(cues, 0.0, 4.0, [], snap=False)
        snapped = tl.time_cues(cues, 0.0, 4.0, [(2.9, 3.3)], snap=True)
        self.assertNotAlmostEqual(plain[0][1], 3.1, delta=0.05)
        self.assertAlmostEqual(snapped[0][1], 3.1, delta=0.001)
        far = tl.time_cues(cues, 0.0, 4.0, [(0.2, 0.4)], snap=True)     # too far: not snapped
        self.assertAlmostEqual(far[0][1], plain[0][1], delta=0.001)

    def test_srt_time_format(self):
        self.assertEqual(tl.fmt(3723.4567), "01:02:03,457")


if __name__ == "__main__":
    unittest.main()
