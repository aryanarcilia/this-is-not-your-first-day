"""Offline checks for voice_tool.py on the studio data layer; Aryice is mocked."""

import unittest
from unittest.mock import patch

from studio_fixture import SCRIPT, TempRepo, load_tool, run, store

vt = load_tool("voice_tool", "voice/voice_tool.py")
VOICES = dict(vt.STABLE_FALLBACK)


class VoiceTests(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()
        self.patches = [patch.object(vt, "stable_voices", return_value=VOICES), patch.object(vt, "preflight"),
                        patch.object(vt, "to_wav", return_value=("", "")), patch.object(vt, "duration_of", return_value=2.5)]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.repo.close()

    def v(self, *argv):
        return run(vt, *argv)

    def synth(self, *extra):
        with patch.object(vt, "tts", return_value=(b"AAC", {"X-Text-Match": "1.000", "X-Chunks": "1"})) as tts:
            out, code = self.v("synth", "--episode", "SCP-0000", "--part", "1", "--pause", "0", *extra)
        return tts, out, code

    def approve(self, role, voice):
        return self.v("cast", "--episode", "SCP-0000", "--role", role, "--voice", voice, "--approve")

    def test_cast_rules(self):
        self.assertNotEqual(self.approve("ROLE_GEARS", "orbit")[1], 0)          # narrator voice
        self.assertNotEqual(self.approve("ROLE_GEARS", "spruce")[1], 0)         # unstable
        self.assertEqual(self.approve("ROLE_GEARS", "cove")[1], 0)
        self.assertNotEqual(self.approve("ROLE_PHMD", "cove")[1], 0)           # shared
        cast = self.repo.load("voice_cast")
        self.assertEqual(cast["roles"]["NARRATOR"]["voice"], "orbit")
        self.assertEqual(cast["roles"]["ROLE_GEARS"]["status"], "approved")
        self.v("cast", "--episode", "SCP-0000", "--role", "ROLE_GEARS", "--display-name", "Gears")
        self.assertEqual(self.repo.load("voice_cast")["roles"]["ROLE_GEARS"]["display_name"], "Gears")
        self.assertNotIn("ROLE_PHMD", cast["roles"])
        self.assertEqual(vt.validate_cast({"roles": {"NARRATOR": {"voice": "cove"}}}, VOICES)[0][:8], "NARRATOR")

    def test_only_approved_roles_rendered_by_line_id(self):
        self.approve("ROLE_GENEVIEVE", "maple")
        self.v("cast", "--episode", "SCP-0000", "--role", "ROLE_GEARS", "--voice", "cove")   # proposed only
        tts, _, _ = self.synth()
        self.assertEqual([c.args[1] for c in tts.call_args_list], ["orbit", "maple"])
        voice = self.repo.load("voice_part", 1)
        take = voice["lines"]["P01-M05-001"]["takes"][0]
        self.assertEqual(take["file"], "production/SCP-0000/voice/raw/VO-NARR-P01-M05-001-t01.aac")
        self.assertEqual((take["status"], take["text_match"], take["duration_s"]), ("generated", 1.0, 2.5))
        self.assertNotIn("P01-M05-003", voice["lines"])
        self.assertEqual(store.validate_episode("SCP-0000"), [])
        self.assertEqual(self.repo.load("index")["voice"]["parts"][0]["states"], {"rendered": 2, "not_rendered": 2})

    def test_rerun_retake_review(self):
        self.synth()
        self.assertEqual(self.synth()[0].call_count, 0)
        self.synth("--retake", "--only", "P01-M05-001")
        out, code = self.v("review", "--episode", "SCP-0000", "--part", "1", "--line", "P01-M05-001", "--choose", "1", "--note", "ok")
        self.assertEqual(code, 0, out)
        rec = self.repo.load("voice_part", 1)["lines"]["P01-M05-001"]
        self.assertEqual([t["status"] for t in rec["takes"]], ["chosen", "rejected"])
        self.assertEqual((rec["review"]["status"], rec["review"]["actor"]), ("approved", "user"))
        self.v("review", "--episode", "SCP-0000", "--part", "1", "--line", "P01-M05-001", "--status", "needs_retake")
        self.assertEqual(self.synth()[0].call_count, 1)

    def test_script_revision_marks_stale_and_keeps_unchanged(self):
        self.synth()
        self.repo.sync(SCRIPT.replace("We are going back to *June*.", "We go back to *June*."))
        voice = self.repo.load("voice_part", 1)
        script = self.repo.load("script_part", 1)
        lines = {l["id"]: l for l in script["lines"]}
        self.assertEqual(store.voice_state(lines["P01-M05-001"], voice["lines"]["P01-M05-001"]), "stale")
        tts, _, _ = self.synth()
        self.assertEqual(tts.call_count, 1)
        self.assertEqual(len(self.repo.load("voice_part", 1)["lines"]["P01-M05-001"]["takes"]), 2)

    def test_pronunciation_override_recorded(self):
        self.v("cast", "--episode", "SCP-0000", "--pronounce", "June=Joon")
        tts, _, _ = self.synth()
        self.assertEqual(tts.call_args_list[0].args[0], "We are going back to Joon.")
        take = self.repo.load("voice_part", 1)["lines"]["P01-M05-001"]["takes"][0]
        self.assertEqual(take["spoken_text"], "We are going back to Joon.")


if __name__ == "__main__":
    unittest.main()
