import json, os, sys, tempfile, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "exports"))
import exports_tool as et  # noqa: E402

EP = "production/SCP-0000"


class ExportsToolTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        os.environ["STUDIO_REPO_ROOT"] = self.root
        self.durations = {}
        self._probe = et.probe_duration
        et.probe_duration = lambda p: self.durations.get(os.path.basename(p))
        self.write(f"{EP}/data/assets.json", json.dumps({"assets": [
            {"id": "IMG-M04-01-MOTION", "path": f"{EP}/assets/visuals/derived/IMG-M04-01-motion.mp4"}]}))
        self.write("studio/media-sync.json", json.dumps({"exclude": ["*.production.*", "production/*/exports/",
                                                                     "production/*/capcut/"]}))
        self.write(f"{EP}/exports/spans.json", json.dumps({"video": "V01", "spans": [
            {"label": "V01", "duration_s": 702.89}, {"label": "V01-INTRO", "duration_s": 47.4}]}))

    def tearDown(self):
        et.probe_duration = self._probe
        os.environ.pop("STUDIO_REPO_ROOT", None)
        self.tmp.cleanup()

    def write(self, rel, data, dur=None):
        p = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(data.encode() if isinstance(data, str) else data)
        if dur is not None:
            self.durations[os.path.basename(p)] = dur
        return p

    def test_rules(self):
        self.write(f"{EP}/SCP-6820-V01-r5.mp4", b"full", 702.5)                    # export, labelled V01
        self.write(f"{EP}/assets/visuals/derived/IMG-M04-01-motion.mp4", b"m", 30)  # registered ingredient
        self.write(f"{EP}/assets/visuals/found/test.mov", b"short", 4)              # under 10 s
        self.write(f"{EP}/capcut/preview.mp4", b"p", 60)                          # already excluded
        self.write(f"{EP}/exports/V01.production.mp4", b"x", 702.9)               # already in exports
        self.write(f"{EP}/intro.mov", b"intro", 47.0)                             # export, V01-INTRO
        sus, _ = et.scan(et.Ctx("SCP-0000"))
        self.assertEqual({s["path"]: s["label"] for s in sus},
                         {f"{EP}/SCP-6820-V01-r5.mp4": "V01", f"{EP}/intro.mov": "V01-INTRO"})

    def test_sweep_moves_then_user_release_sticks(self):
        src = self.write(f"{EP}/V01 final.mp4", b"full-video", 702.89)
        moves, _ = et.sweep(et.Ctx("SCP-0000"), apply=False)
        self.assertTrue(os.path.exists(src))                                     # dry run
        moves, _ = et.sweep(et.Ctx("SCP-0000"), apply=True)
        self.assertEqual(moves[0]["to"], f"{EP}/exports/V01.production.mp4")
        dst = os.path.join(self.root, moves[0]["to"])
        self.assertTrue(os.path.exists(dst) and not os.path.exists(src))
        # second export with the same length: no overwrite
        self.write(f"{EP}/again.mp4", b"other-bytes", 702.89)
        moves, _ = et.sweep(et.Ctx("SCP-0000"), apply=True)
        self.assertEqual(moves[0]["to"], f"{EP}/exports/V01-2.production.mp4")
        # user moves the first one out to put it on Drive: released, never moved again
        out = os.path.join(self.root, EP, "for-drive", "V01.mp4")
        os.makedirs(os.path.dirname(out))
        os.rename(dst, out)
        self.durations["V01.mp4"] = 702.89
        sus, rel = et.scan(et.Ctx("SCP-0000"))
        self.assertEqual(sus, [])
        self.assertEqual(rel[0]["path"], f"{EP}/for-drive/V01.mp4")
        cfg = et.read_json(os.path.join(self.root, "studio/media-sync.json"), {})
        self.assertEqual(len(cfg["export_released"]), 1)
        self.assertEqual(cfg["exclude"][0], "*.production.*")                    # other keys kept
        self.assertEqual(et.scan(et.Ctx("SCP-0000")), ([], []))

    def test_exclude_syntax_matches_studio(self):
        rules = et.compile_exclude(["*.production.*", "production/*/exports/", "production/SCP-6820/capcut/**/*.mp4",
                                    "# c", "", "preview/"])
        hit = lambda p: et.excluded_by(rules, p)
        self.assertEqual(hit("production/SCP-6820/assets/x/clip.PRODUCTION.MOV"), "*.production.*")
        self.assertIsNone(hit("production/SCP-6820/assets/x/production.mp4"))
        self.assertEqual(hit("production/SCP-0001/exports/a/b/c.wav"), "production/*/exports/")
        self.assertIsNone(hit("production/SCP-6820/assets/exports.wav"))
        self.assertEqual(hit("production/SCP-6820/capcut/V01.mp4"), "production/SCP-6820/capcut/**/*.mp4")
        self.assertIsNone(hit("production/SCP-6820/capcut/V01.wav"))
        self.assertEqual(hit("production/SCP-6820/assets/sfx/derived/preview/t.wav"), "preview/")


if __name__ == "__main__":
    unittest.main()
