"""Offline checks for the ElevenLabs provider (network fully mocked, 0 credits)."""

import io
import json
import math
import struct
import unittest
from pathlib import Path
from unittest.mock import patch

from studio_fixture import TempRepo, load_tool, run, store, studio

vt = load_tool("voice_tool_el", "voice/voice_tool.py")
el = vt.el
dl = vt.dl
VOICES = dict(vt.STABLE_FALLBACK)
EL_A = "AbCdEfGhIjKlMnOpQrSt"     # fake ElevenLabs IDs (20 chars)
EL_B = "ZyXwVuTsRqPoNmLkJiHg"
LEXICON = {"[angry]": "nghe đạt", "[whispers]": "tài liệu", "[shouting]": "không đạt"}


def pcm(seconds=1.0, rate=24000, amp=6000):
    n = int(seconds * rate)
    return struct.pack("<%dh" % n, *(int(amp * math.sin(2 * math.pi * 220 * i / rate)) for i in range(n)))


class ElevenLabsTests(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()
        run(studio, "part", "--episode", "SCP-0000", "--part", "1", "--status", "approved")
        self.patches = [patch.object(vt, "stable_voices", return_value=VOICES), patch.object(vt, "preflight"),
                        patch.object(vt, "to_wav", return_value=("", "")), patch.object(vt, "duration_of", return_value=2.5),
                        patch.object(dl, "load_lexicon", return_value=LEXICON),
                        patch.object(el, "subscription", return_value=(100, 100000))]
        for p in self.patches:
            p.start()
        self.ep = store.episode_dir("SCP-0000")

    def tearDown(self):
        for p in self.patches:
            p.stop()
        self.repo.close()

    def v(self, *argv):
        return run(vt, *argv)

    def cast_el(self, role="ROLE_GEARS", voice=EL_A, approve=True):
        argv = ["cast", "--episode", "SCP-0000", "--role", role, "--provider", "elevenlabs", "--voice", voice,
                "--voice-name", "Test Voice"]
        return self.v(*argv, *(["--approve"] if approve else []))

    def line(self, role):
        return next(l for l in self.repo.load("script_part", 1)["lines"] if l["role"] == role)

    def spoken(self, role):
        return store.effective_spoken_text(self.line(role)["text"], self.repo.load("voice_cast"))

    def write_delivery(self, text):
        path = dl.path_for(self.ep, 1)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def approve_latest(self, scope="part01", ceiling=10000):
        preview = sorted((self.ep / "data/voice_runs" / scope).glob("preview-v*.json"))[-1]
        el.record_decision(preview, "approved", ceiling, by="test")
        return preview

    # ------------------------------------------------------------ cast

    def test_cast_provider_rules(self):
        out, code = self.cast_el()
        self.assertEqual(code, 0, out)
        cast = self.repo.load("voice_cast")
        g = cast["roles"]["ROLE_GEARS"]
        self.assertEqual((g["provider"], g["voice"], g["model_id"], g["status"]), ("elevenlabs", EL_A, "eleven_v4", "approved"))
        self.assertEqual(store.validate_episode("SCP-0000"), [])
        self.assertNotEqual(self.cast_el("ROLE_O5_8", EL_A)[1], 0)              # same EL voice shared
        self.assertNotEqual(self.cast_el("ROLE_O5_8", "orbit")[1], 0)           # not an EL id
        self.assertNotEqual(self.v("cast", "--episode", "SCP-0000", "--role", "ROLE_O5_8", "--voice", EL_B)[1], 0)  # Aryice role, EL id
        self.assertNotEqual(self.v("cast", "--episode", "SCP-0000", "--role", "ROLE_O5_8", "--voice", "cove",
                                   "--model", "eleven_v4")[1], 0)                # EL option on Aryice role

    def test_voiced_aryice_role_keeps_provider(self):
        self.v("cast", "--episode", "SCP-0000", "--role", "ROLE_GENEVIEVE", "--voice", "maple", "--approve")
        with patch.object(vt, "tts", return_value=(b"AAC", {"X-Text-Match": "1.000"})):
            self.v("synth", "--episode", "SCP-0000", "--part", "1", "--role", "ROLE_GENEVIEVE", "--pause", "0", "--confirm")
        out, code = self.cast_el("ROLE_GENEVIEVE", EL_B)
        self.assertNotEqual(code, 0)
        self.assertEqual(self.repo.load("voice_cast")["roles"]["ROLE_GENEVIEVE"]["voice"], "maple")
        out, code = run(vt, "cast", "--episode", "SCP-0000", "--role", "ROLE_GENEVIEVE", "--provider", "elevenlabs",
                        "--voice", EL_B, "--force-recast")
        self.assertEqual(code, 0, out)

    # ------------------------------------------------------------ tags per provider

    def test_aryice_never_gets_tags(self):
        with self.assertRaises(vt.AryiceError):
            vt.tts("[angry] Fine.", "cove")
        self.v("cast", "--episode", "SCP-0000", "--role", "ROLE_GEARS", "--voice", "cove", "--approve")
        line = self.line("ROLE_GEARS")
        self.write_delivery(f"#### {line['id']} · ROLE_GEARS\n[angry] {self.spoken('ROLE_GEARS')}\n")
        out, code = self.v("delivery", "--episode", "SCP-0000", "--part", "1")
        self.assertNotEqual(code, 0)
        self.assertIn("Aryice", out)
        self.assertNotIn("delivery", self.repo.load("voice_part", 1).get("lines", {}).get(line["id"], {}))

    def test_delivery_lint(self):
        self.cast_el()
        line = self.line("ROLE_GEARS")
        spoken = self.spoken("ROLE_GEARS")
        cast = self.repo.load("voice_cast")
        script = self.repo.load("script_part", 1)
        cases = {
            f"#### {line['id']} · ROLE_GEARS\n[angry] {spoken} Extra words.\n": "words differ",
            f"#### {line['id']} · ROLE_GEARS\n[angry]\n": "only tags",
            f"#### {line['id']} · ROLE_O5_8\n[angry] {spoken}\n": "heading says",
            f"#### {line['id']} · ROLE_GEARS\n[shouting] {spoken}\n": "rejected",
        }
        for text, expected in cases.items():
            errors, _w, compiled = dl.lint(self.write_delivery(text), script, cast, vt.spoken_text)
            self.assertTrue(any(expected in e for e in errors), (expected, errors))
            self.assertEqual(compiled, {})
        errors, warnings, compiled = dl.lint(self.write_delivery(
            f"#### {line['id']} · ROLE_GEARS\n[angry][whispers] {spoken}\n> ghi chú\n"), script, cast, vt.spoken_text)
        self.assertEqual(errors, [])
        self.assertTrue(any("tài liệu" in w for w in warnings))
        self.assertEqual(compiled, {line["id"]: f"[angry][whispers] {spoken}"})

    # ------------------------------------------------------------ preview → approve → execute

    def test_preview_approve_execute_and_staleness(self):
        self.cast_el()
        line = self.line("ROLE_GEARS")
        spoken = self.spoken("ROLE_GEARS")
        self.write_delivery(f"#### {line['id']} · ROLE_GEARS\n[angry] {spoken}\n")
        self.assertEqual(self.v("delivery", "--episode", "SCP-0000", "--part", "1")[1], 0)
        base = ("synth", "--episode", "SCP-0000", "--part", "1", "--role", "ROLE_GEARS", "--pause", "0")
        out, code = self.v(*base, "--confirm")                 # no preview → refused
        self.assertNotEqual(code, 0)
        out, code = self.v(*base, "--dry-run")
        self.assertEqual(code, 0, out)
        preview_path = sorted((self.ep / "data/voice_runs/part01").glob("preview-v*.json"))[-1]
        preview = json.loads(preview_path.read_text())
        self.assertEqual(preview["items"][0]["body"]["text"], f"[angry] {spoken}")
        self.assertEqual(preview["items"][0]["endpoint"].split("?")[1], "output_format=pcm_24000")
        rel = store.rel(preview_path)
        with patch.object(el, "post_tts") as post:
            out, code = self.v(*base, "--preview", rel, "--confirm")    # not approved
            self.assertNotEqual(code, 0)
            self.assertEqual(post.call_count, 0)
        with self.assertRaises(el.ELError):                             # AI cannot approve (no TTY)
            el.approve_interactive(preview_path, 10000, stdin=io.StringIO("X"), stdout=io.StringIO())
        self.approve_latest()
        with patch.object(el, "post_tts", return_value=(pcm(), {"characters": []}, "req-1")) as post:
            out, code = self.v(*base, "--preview", rel, "--confirm")
        self.assertEqual(code, 0, out)
        self.assertEqual(post.call_count, 1)
        rec = self.repo.load("voice_part", 1)["lines"][line["id"]]
        take = rec["takes"][-1]
        self.assertEqual((take["provider"], take["model_id"], take["delivery_text"]), ("elevenlabs", "eleven_v4", f"[angry] {spoken}"))
        self.assertTrue(take["wav"].endswith(".wav"))
        cast = self.repo.load("voice_cast")
        self.assertEqual(store.voice_state(line, rec, cast), "rendered")
        self.assertEqual(store.validate_episode("SCP-0000"), [])
        # re-running the same approved preview sends nothing
        with patch.object(el, "post_tts") as post:
            self.v(*base, "--preview", rel, "--confirm")
            self.assertEqual(post.call_count, 0)
        # a new tag makes the take stale and the old preview unusable
        self.write_delivery(f"#### {line['id']} · ROLE_GEARS\n[whispers] {spoken}\n")
        self.v("delivery", "--episode", "SCP-0000", "--part", "1")
        rec = self.repo.load("voice_part", 1)["lines"][line["id"]]
        self.assertEqual(store.voice_state(line, rec, self.repo.load("voice_cast")), "stale")
        ledger = preview_path.parent / "ledger-v1.json"
        ledger.unlink()
        with patch.object(el, "post_tts") as post:
            out, code = self.v(*base, "--preview", rel, "--confirm")
            self.assertNotEqual(code, 0)
            self.assertEqual(post.call_count, 0)

    def test_execute_safety(self):
        self.cast_el()
        base = ("synth", "--episode", "SCP-0000", "--part", "1", "--role", "ROLE_GEARS", "--pause", "0")
        self.v(*base, "--dry-run")
        preview = self.approve_latest(ceiling=1)                 # ceiling below the item
        with patch.object(el, "post_tts") as post:
            out, code = self.v(*base, "--preview", store.rel(preview), "--confirm")
            self.assertNotEqual(code, 0)
            self.assertEqual(post.call_count, 0)
        self.approve_latest(ceiling=10000)
        with patch.object(el, "post_tts", side_effect=el.ELError("ElevenLabs HTTP 500 — boom")) as post:
            out, code = self.v(*base, "--preview", store.rel(preview), "--confirm")
            self.assertNotEqual(code, 0)
            self.assertEqual(post.call_count, 1)                 # never retried
        ledger = json.loads((preview.parent / "ledger-v1.json").read_text())
        entry = next(iter(ledger["entries"].values()))
        entry["status"] = "request-starting"                     # crash mid-request
        (preview.parent / "ledger-v1.json").write_text(json.dumps(ledger))
        with patch.object(el, "post_tts") as post:
            out, code = self.v(*base, "--preview", store.rel(preview), "--confirm")
            self.assertNotEqual(code, 0)
            self.assertEqual(post.call_count, 0)

    def test_chat_approval(self):
        self.cast_el()
        self.v("synth", "--episode", "SCP-0000", "--part", "1", "--role", "ROLE_GEARS", "--dry-run")
        preview = sorted((self.ep / "data/voice_runs/part01").glob("preview-v*.json"))[-1]
        code = el.preview_code(el.file_sha(preview))
        out, rc = self.v("el", "approve", "--preview", store.rel(preview), "--code", "ZZZZZZ", "--user-said", "duyệt ZZZZZZ")
        self.assertNotEqual(rc, 0)                                   # wrong code
        out, rc = self.v("el", "approve", "--preview", store.rel(preview), "--code", code, "--user-said", "ok")
        self.assertNotEqual(rc, 0)                                   # message must quote the code
        self.assertIsNone(el.effective_approval(preview))
        out, rc = self.v("el", "approve", "--episode", "SCP-0000", "--preview", store.rel(preview), "--code", code,
                         "--user-said", f"duyệt {code.lower()}")
        self.assertEqual(rc, 0, out)
        decision = el.effective_approval(preview)
        self.assertEqual((decision["by"], decision["user_said"]), ("user-chat", f"duyệt {code.lower()}"))
        preview.write_text(preview.read_text() + " ")                  # any change voids it
        self.assertIsNone(el.effective_approval(preview))

    def test_part_ceiling(self):
        self.cast_el()
        cast = self.repo.load("voice_cast")
        cast.setdefault("elevenlabs", {})["part_credit_ceiling"] = 5
        store.save("SCP-0000", "voice_cast", cast)
        base = ("synth", "--episode", "SCP-0000", "--part", "1", "--role", "ROLE_GEARS", "--pause", "0")
        self.v(*base, "--dry-run")
        preview = self.approve_latest(ceiling=10000)
        with patch.object(el, "post_tts") as post:
            out, code = self.v(*base, "--preview", store.rel(preview), "--confirm")
            self.assertNotEqual(code, 0)
            self.assertEqual(post.call_count, 0)

    # ------------------------------------------------------------ search → shortlist → audition

    def test_search_shortlist_audition(self):
        library = [{"voice_id": EL_A, "public_owner_id": "own1", "name": "Deep Elder", "gender": "male", "age": "old",
                    "accent": "american", "descriptive": "deep", "use_case": "narrative_story", "category": "professional",
                    "usage_character_count_1y": 10 ** 7, "cloned_by_count": 900, "rate": None, "notice_period": 365,
                    "free_users_allowed": True, "live_moderation_enabled": False, "preview_url": None},
                   {"voice_id": EL_B, "public_owner_id": "own2", "name": "Pricey", "gender": "male", "age": "old",
                    "accent": "american", "descriptive": "deep", "use_case": "narrative_story", "category": "professional",
                    "usage_character_count_1y": 10 ** 7, "cloned_by_count": 900, "rate": 3.0, "notice_period": 0,
                    "free_users_allowed": True, "live_moderation_enabled": False, "preview_url": None}]
        with patch.object(el, "search_library", return_value=(library, False)):
            out, code = self.v("el", "search", "--episode", "SCP-0000", "--role", "ROLE_O5_8", "--gender", "male",
                               "--descriptive", "deep")
        self.assertEqual(code, 0, out)
        result = sorted((self.ep / "voice/el_search").glob("ROLE_O5_8-*.json"))[-1]
        voices = json.loads(result.read_text())["voices"]
        self.assertEqual(voices[0]["voice_id"], EL_A)            # custom rate + no notice ranks lower
        out, code = self.v("el", "shortlist", "--episode", "SCP-0000", "--role", "ROLE_O5_8", "--search", store.rel(result),
                           "--pick", f"{EL_A},{EL_B}", "--why", f"{EL_A}=già, trầm", "--propose", EL_A)
        self.assertEqual(code, 0, out)
        role = self.repo.load("voice_cast")["roles"]["ROLE_O5_8"]
        self.assertEqual((role["provider"], role["voice"], role["status"], role["voice_name"]),
                         ("elevenlabs", EL_A, "proposed", "Deep Elder"))
        self.assertEqual(len(role["candidates"]), 2)
        self.assertEqual(store.validate_episode("SCP-0000"), [])
        line = self.line("ROLE_O5_8")
        out, code = self.v("audition", "--episode", "SCP-0000", "--part", "1", "--role", "ROLE_O5_8", "--line", line["id"],
                           "--provider", "elevenlabs", "--voices", f"{EL_A},{EL_B}", "--delivery", f"[angry] {self.spoken('ROLE_O5_8')}")
        self.assertEqual(code, 0, out)
        preview = self.approve_latest("auditions")
        with patch.object(el, "post_tts", return_value=(pcm(), None, "r")) as post:
            out, code = self.v("audition", "--episode", "SCP-0000", "--role", "ROLE_O5_8", "--preview", store.rel(preview),
                               "--confirm", "--pause", "0")
        self.assertEqual(code, 0, out)
        self.assertEqual(post.call_count, 2)
        aud = self.repo.load("voice_cast")["auditions"][-1]
        self.assertEqual({r["voice"] for r in aud["results"]}, {EL_A, EL_B})
        self.assertEqual(aud["results"][0]["provider"], "elevenlabs")
        self.assertEqual(store.validate_episode("SCP-0000"), [])
        out, code = self.v("audition", "--episode", "SCP-0000", "--part", "1", "--role", "ROLE_O5_8", "--line", line["id"],
                           "--provider", "elevenlabs", "--voices", "QqQqQqQqQqQqQqQqQqQq")
        self.assertNotEqual(code, 0)                              # not on the shortlist

    # ------------------------------------------------------------ helpers

    def test_post_process(self):
        quiet = pcm(1.0, amp=600)
        out, info = el.post_process(quiet, 24000)
        x = struct.unpack("<%dh" % (len(out) // 2), out)
        self.assertEqual((x[0], x[-1]), (0, 0))                   # faded edges
        self.assertGreater(info["normalize_db"], 0)
        self.assertLessEqual(info["normalize_db"], 12)
        self.assertEqual(len(out), len(quiet))

    def test_build_request_and_redaction(self):
        with self.assertRaises(el.ELError):
            el.build_request("[sighs]", EL_A, "eleven_v4")
        req = el.build_request("[sighs] Fine.", EL_A, "eleven_v4", voice_settings=None)
        self.assertNotIn("voice_settings", req["body"])
        self.assertEqual(el.strip_tags("[a][b] Hi  there."), "Hi there.")
        self.assertEqual(el.error_detail(b'{"detail":{"status":"input_text_empty","message":"bad SECRET"}}', "SECRET"),
                         "input_text_empty — bad [REDACTED]")


if __name__ == "__main__":
    unittest.main()
