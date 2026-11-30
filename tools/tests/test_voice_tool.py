"""Offline checks for voice_tool.py on the studio data layer; Aryice is mocked."""

import unittest
import json
from pathlib import Path
from unittest.mock import patch

from studio_fixture import SCRIPT, TempRepo, load_tool, run, store, studio

vt = load_tool("voice_tool", "voice/voice_tool.py")
VOICES = dict(vt.STABLE_FALLBACK)


class VoiceTests(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()
        run(studio, "part", "--episode", "SCP-0000", "--part", "1", "--status", "approved")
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
        if "--only" not in extra and "--role" not in extra:
            extra = (*extra, "--role", "NARRATOR")
        with patch.object(vt, "tts", return_value=(b"AAC", {"X-Text-Match": "1.000", "X-Chunks": "1"})) as tts:
            out, code = self.v("synth", "--episode", "SCP-0000", "--part", "1", "--pause", "0", "--confirm", *extra)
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
        self.assertEqual(vt.validate_cast({"roles": {"NARRATOR": {"voice": "cove"}}}, VOICES), [])            # recastable

    def test_only_approved_roles_rendered_by_line_id(self):
        self.approve("ROLE_GENEVIEVE", "maple")
        self.v("cast", "--episode", "SCP-0000", "--role", "ROLE_GEARS", "--voice", "cove")   # proposed only
        blocked, _, code = self.synth("--only", "P01-M05-001", "P01-M05-002", "P01-M05-003")
        self.assertNotEqual(code, 0)
        self.assertEqual(blocked.call_count, 0)
        tts, _, code = self.synth("--only", "P01-M05-001", "P01-M05-002")
        self.assertEqual(code, 0)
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

    def review_web(self, status="approved", choose="1", revision=None, script_revision=None, line="P01-M05-001"):
        args = ["--json", "voice-review", "--episode", "SCP-0000", "--part", "1", "--line", line,
                "--status", status, "--note=listen notes",
                "--revision", str(revision if revision is not None else self.repo.load("voice_part", 1).get("revision", 0)),
                "--script-revision", str(script_revision if script_revision is not None else self.repo.load("script_part", 1).get("revision", 0))]
        if choose is not None:
            args.extend(["--choose", choose])
        out, code = run(studio, *args)
        return json.loads(out), code

    def test_web_review_keeps_history_and_rebuilds_index(self):
        self.synth()
        result, code = self.review_web()
        self.assertEqual(code, 0, result)
        self.assertEqual(self.repo.load("index")["voice"]["parts"][0]["states"]["approved"], 1)
        result, code = self.review_web("needs_retake", choose=None)
        self.assertEqual(code, 0, result)
        rec = self.repo.load("voice_part", 1)["lines"]["P01-M05-001"]
        self.assertEqual([r["status"] for r in rec["review_history"]], ["approved", "needs_retake"])
        self.assertTrue(all(r["actor"] == "user" for r in rec["review_history"]))
        self.assertEqual(len(rec["takes"]), 1)
        self.assertEqual(store.validate_episode("SCP-0000"), [])
        result, code = self.review_web("pending", choose=None)
        self.assertEqual(code, 0, result)
        self.assertEqual(self.repo.load("index")["voice"]["parts"][0]["states"]["rendered"], 1)

    def test_web_review_conflicts_voice_or_script_without_writing(self):
        self.synth()
        before = self.repo.load("voice_part", 1)
        for changes in ({"revision": 0}, {"script_revision": 0}):
            result, code = self.review_web(**changes)
            self.assertNotEqual(code, 0)
            self.assertTrue(result["conflict"], result)
            self.assertEqual(self.repo.load("voice_part", 1), before)

    def test_web_review_rejects_missing_and_stale_takes(self):
        self.synth()
        for changes in ({"choose": "99"}, {"line": "P01-M05-999"}, {"line": "P01-M05-003", "choose": None}):
            result, code = self.review_web(**changes)
            self.assertNotEqual(code, 0, result)
            self.assertFalse(result["conflict"])
        self.repo.sync(SCRIPT.replace("We are going back to *June*.", "We go back to *June*."))
        before = self.repo.load("voice_part", 1)
        result, code = self.review_web()
        self.assertNotEqual(code, 0)
        self.assertIn("older text", result["error"])
        self.assertEqual(self.repo.load("voice_part", 1), before)

    def test_review_can_restore_rejected_take_but_not_failed_take(self):
        self.synth()
        self.synth("--retake")
        self.assertEqual(self.review_web(choose="1")[1], 0)
        self.assertEqual(self.review_web(choose="2")[1], 0)
        voice = self.repo.load("voice_part", 1)
        rec = voice["lines"]["P01-M05-001"]
        self.assertEqual([t["status"] for t in rec["takes"]], ["rejected", "chosen"])
        rec["takes"][0]["status"] = "failed"
        store.save("SCP-0000", "voice_part", voice, part=1)
        before = self.repo.load("voice_part", 1)
        result, code = self.review_web(choose="1")
        self.assertNotEqual(code, 0, result)
        self.assertEqual(self.repo.load("voice_part", 1), before)

    def test_new_retake_does_not_inherit_approval_or_old_chosen_take(self):
        self.synth()
        self.assertEqual(self.review_web()[1], 0)
        self.synth("--retake")
        voice = self.repo.load("voice_part", 1)
        rec = voice["lines"]["P01-M05-001"]
        line = self.repo.load("script_part", 1)["lines"][0]
        self.assertEqual(store.voice_state(line, rec), "rendered")
        self.assertEqual(store.current_take(line, rec)["take"], 2)
        self.assertIsNone(rec["review"]["actor"])
        self.assertEqual(rec["review_history"][0]["status"], "approved")



    def casting(self, action, role="ROLE_GEARS", **kwargs):
        body = dict(action=action, role=role, revision=self.repo.load("voice_cast").get("revision", 0),
                    script_revisions={"P01": self.repo.load("script_part", 1)["revision"]}, **kwargs)
        out, code = run(studio, "--json", "voice-casting", "--episode", "SCP-0000", "--payload", json.dumps(body))
        return json.loads(out), code

    def test_casting_proposal_candidates_approval_history_conflict(self):
        result, code = self.casting("propose", voice="cove", profile_vi="Measured researcher",
                                    candidates=[dict(voice="fable", rationale_vi="Listen first")])
        self.assertEqual(code, 0, result)
        cast = self.repo.load("voice_cast")
        self.assertEqual(cast["roles"]["ROLE_GEARS"]["status"], "proposed")
        self.assertEqual(cast["roles"]["ROLE_GEARS"]["candidates"][0]["voice"], "fable")
        self.assertEqual(self.casting("approve", voice="cove")[1], 0)
        self.assertEqual(self.repo.load("voice_cast")["roles"]["ROLE_GEARS"]["status"], "approved")
        before = self.repo.load("voice_cast")
        payload = dict(action="approve", role="ROLE_GEARS", voice="cove", revision=cast["revision"],
                       script_revisions={"P01": self.repo.load("script_part", 1)["revision"]})
        out, code = run(studio, "--json", "voice-casting", "--episode", "SCP-0000", "--payload", json.dumps(payload))
        self.assertNotEqual(code, 0)
        self.assertTrue(json.loads(out)["conflict"])
        self.assertEqual(before, self.repo.load("voice_cast"))
        self.assertGreaterEqual(len(before["history"]), 2)

    def test_audition_batch_approval_is_separate_and_no_auto_tts(self):
        with patch.object(vt, "tts") as tts:
            result, code = self.casting("plan", line_id="P01-M05-003", voices=["cove", "fable"])
            self.assertEqual(code, 0, result)
            plan = self.repo.load("voice_cast")["audition_plans"][0]
            self.assertEqual(plan["status"], "proposed")
            self.assertNotEqual(self.v("audition", "--episode", "SCP-0000", "--plan", plan["id"])[1], 0)
            self.assertEqual(tts.call_count, 0)
        self.assertEqual(self.casting("approve-plan", plan_id=plan["id"])[1], 0)
        cast = self.repo.load("voice_cast")
        self.assertNotIn("ROLE_GEARS", cast["roles"])
        with patch.object(vt, "tts", return_value=(b"AAC", {})) as tts:
            out, code = self.v("audition", "--episode", "SCP-0000", "--plan", plan["id"], "--pause", "0")
            self.assertEqual(code, 0, out)
            self.assertEqual(tts.call_count, 2)
        cast = self.repo.load("voice_cast")
        self.assertEqual(cast["audition_plans"][0]["status"], "completed")
        audition = cast["auditions"][0]
        self.assertIsNone(audition["results"][0]["verdict"])
        self.assertNotEqual(self.casting("audition-verdict", audition_id=audition["id"], voice="cove", verdict="preferred")[1], 0)
        self.assertEqual(self.casting("audition-verdict", audition_id=audition["id"], voice="cove", verdict="preferred", listened=True)[1], 0)
        self.assertNotIn("ROLE_GEARS", self.repo.load("voice_cast")["roles"])
        self.assertEqual(store.validate_episode("SCP-0000"), [])

    def test_batch_rejects_mismatched_role_or_changed_text_and_replay(self):
        self.assertNotEqual(self.casting("plan", line_id="P01-M05-001", voices=["cove"])[1], 0)
        self.assertNotEqual(self.casting("plan", line_id="P01-M05-003", voices=["echo"])[1], 0)
        self.assertEqual(self.casting("plan", line_id="P01-M05-003", voices=["cove"])[1], 0)
        plan = self.repo.load("voice_cast")["audition_plans"][0]
        self.assertEqual(self.casting("approve-plan", plan_id=plan["id"])[1], 0)
        self.v("cast", "--episode", "SCP-0000", "--pronounce", "Found=Fownd")
        with patch.object(vt, "tts") as tts:
            self.assertNotEqual(self.v("audition", "--episode", "SCP-0000", "--plan", plan["id"])[1], 0)
            self.assertEqual(tts.call_count, 0)

    def test_voice_and_pronunciation_change_invalidates_take_not_profile_edit(self):
        self.approve("ROLE_GEARS", "cove")
        self.synth("--role", "ROLE_GEARS")
        line = self.repo.load("script_part", 1)["lines"][2]
        rec = self.repo.load("voice_part", 1)["lines"][line["id"]]
        self.v("cast", "--episode", "SCP-0000", "--role", "ROLE_GEARS", "--profile-vi", "Updated note")
        self.assertEqual(store.voice_state(line, rec, self.repo.load("voice_cast")), "rendered")
        self.approve("ROLE_GEARS", "ember")
        self.assertEqual(store.voice_state(line, rec, self.repo.load("voice_cast")), "stale")
        self.assertNotEqual(self.review_web(line=line["id"])[1], 0)
        self.synth("--role", "ROLE_GEARS")
        rec = self.repo.load("voice_part", 1)["lines"][line["id"]]
        self.v("cast", "--episode", "SCP-0000", "--pronounce", "Found=Fownd")
        self.assertEqual(store.voice_state(line, rec, self.repo.load("voice_cast")), "stale")
        self.assertIsNone(store.current_take(line, rec, self.repo.load("voice_cast")))
        self.assertEqual(len(rec["takes"]), 2)

    def test_audition_keeps_studio_changes_made_while_rendering(self):
        record = vt.record_audition
        audition = dict(id="AUD-race", role="ROLE_GEARS", line_id="P01-M05-003", text="Found it for?",
                        created_at="2026-11-29T00:00:00+00:00", results=[])
        result = dict(voice="cove", file="cove.aac", wav=None, duration_s=1.0, text_match=1.0, verdict=None, notes="")
        record("SCP-0000", audition)
        audition["results"].append(result)
        record("SCP-0000", audition)
        # The user judges the first sample while the next one renders.
        self.casting("audition-verdict", audition_id="AUD-race", voice="cove", verdict="preferred", listened=True, note="ok")
        audition["results"].append(dict(result, voice="fable"))
        record("SCP-0000", audition)
        saved = self.repo.load("voice_cast")["auditions"][-1]["results"]
        self.assertEqual([(r["voice"], r["verdict"]) for r in saved], [("cove", "preferred"), ("fable", None)])

    def test_narrator_defaults_to_orbit_but_can_be_recast(self):
        self.assertEqual(self.casting("propose", role="ROLE_GEARS", voice="cove")[1], 0)
        self.assertEqual(self.repo.load("voice_cast")["roles"]["NARRATOR"]["voice"], "orbit")
        self.assertEqual(self.casting("plan", role="NARRATOR", line_id="P01-M05-001", voices=["orbit", "maple"])[1], 0)
        self.assertNotEqual(self.casting("propose", role="NARRATOR", voice="cove")[1], 0)       # shared with Gears
        self.assertNotEqual(self.casting("propose", role="ROLE_GEARS", voice="orbit")[1], 0)    # still the narrator's
        self.assertEqual(self.casting("propose", role="NARRATOR", voice="maple")[1], 0)
        narrator = self.repo.load("voice_cast")["roles"]["NARRATOR"]
        self.assertEqual((narrator["voice"], narrator["status"]), ("maple", "proposed"))
        self.assertEqual(self.casting("propose", role="ROLE_GEARS", voice="orbit")[1], 0)       # now free
        self.assertEqual(self.casting("approve", role="NARRATOR", voice="maple")[1], 0)

    def test_sharing_a_voice_needs_explicit_confirmation(self):
        self.assertNotEqual(self.casting("propose", voice="orbit")[1], 0)
        self.assertNotEqual(self.casting("propose", voice="orbit", allow_shared="yes")[1], 0)
        self.assertEqual(self.casting("propose", voice="cove", allow_shared=True)[1], 0)      # nothing shared
        self.assertFalse(self.repo.load("voice_cast")["allow_shared_voices"])
        self.assertEqual(self.casting("propose", voice="orbit", allow_shared=True)[1], 0)
        self.assertTrue(self.repo.load("voice_cast")["allow_shared_voices"])
        self.assertEqual(self.casting("approve", voice="orbit")[1], 0)

    def test_studio_voice_catalog_matches_tool(self):
        catalog = json.loads((Path(vt.__file__).resolve().parents[1] / "studio/voice_catalog.json").read_text(encoding="utf-8"))
        self.assertEqual({v["id"]: v["gender"] for v in catalog["voices"]}, vt.STABLE_FALLBACK)

    def test_synth_fails_closed_without_script_or_batch_consent(self):
        run(studio, "part", "--episode", "SCP-0000", "--part", "1", "--status", "draft")
        tts, _, code = self.synth()
        self.assertNotEqual(code, 0)
        self.assertEqual(tts.call_count, 0)
        run(studio, "part", "--episode", "SCP-0000", "--part", "1", "--status", "approved")
        with patch.object(vt, "tts") as tts:
            self.assertNotEqual(self.v("synth", "--episode", "SCP-0000", "--part", "1", "--role", "NARRATOR")[1], 0)
            self.assertEqual(tts.call_count, 0)
        self.assertEqual(self.synth("--only", "P01-NOT-999")[0].call_count, 0)

    def test_catalog_and_bad_candidates(self):
        self.assertEqual(VOICES["reef"], "female")
        self.assertEqual(VOICES["ridge"], "female")
        self.assertEqual(self.approve("ROLE_GEARS", "fable")[1], 0)
        self.assertEqual(self.approve("ROLE_GENEVIEVE", "nova")[1], 0)
        for c in ([dict(voice="echo", rationale_vi="bad")], [dict(voice=[], rationale_vi="bad")]):
            self.assertNotEqual(self.casting("propose", voice="cove", candidates=c)[1], 0)

if __name__ == "__main__":
    unittest.main()
