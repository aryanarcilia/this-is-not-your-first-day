"""Offline checks for the shared studio data layer and studio.py."""

import json
import unittest

from studio_fixture import SCRIPT, TempRepo, run, store, studio


class ValidatorTests(unittest.TestCase):
    def test_subset(self):
        sch = {"type": "object", "required": ["a"], "properties": {
            "a": {"enum": ["x", "y"]}, "b": {"type": ["integer", "null"]}, "c": {"$ref": "#/$defs/c"}},
            "$defs": {"c": {"type": "string", "pattern": "^P[0-9]+$"}}}
        self.assertEqual(store.validate({"a": "x", "b": None, "c": "P01"}, sch), [])
        problems = " ".join(store.validate({"b": True, "c": "Q"}, sch))
        self.assertIn("missing 'a'", problems)
        self.assertIn("expected", problems)       # bool is not integer
        self.assertIn("does not match", problems)

    def test_invalid_document_is_never_written(self):
        repo = TempRepo()
        try:
            with self.assertRaises(store.DataError):
                store.save("SCP-0000", "images", {"requests": [{"id": "bad"}]})
            self.assertFalse(store.doc_path("SCP-0000", "images").exists())
        finally:
            repo.close()


class LockTests(unittest.TestCase):
    def test_stale_writer_gets_conflict(self):
        repo = TempRepo()
        try:
            first = store.load("SCP-0000", "episode")
            second = store.load("SCP-0000", "episode")
            first["title"] = "A"
            store.save("SCP-0000", "episode", first)
            second["title"] = "B"
            with self.assertRaises(store.ConflictError):
                store.save("SCP-0000", "episode", second)
            self.assertEqual(store.load("SCP-0000", "episode")["title"], "A")
            first["title"] = "C"                      # the holder of the latest revision may keep writing
            store.save("SCP-0000", "episode", first)
            self.assertEqual(store.load("SCP-0000", "episode")["revision"], first["revision"])
        finally:
            repo.close()


class AssetBulkClearTests(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()
        self.addCleanup(self.repo.close)
        for name, license_class in (("ONE", "ok"), ("TWO", "sharealike"), ("BLOCKED", "unverified")):
            path = self.repo.root / f"production/SCP-0000/{name}.png"
            path.write_bytes(b"fixture")
            out, code = run(studio, "asset", "--episode", "SCP-0000", "--id", f"IMG-{name}",
                            "--path", str(path), "--license", "Fixture license", "--license-class", license_class)
            self.assertEqual(code, 0, out)

    def clear(self, revision, *ids):
        out, code = run(studio, "--json", "asset-bulk-clear", "--episode", "SCP-0000",
                        "--revision", str(revision), "--ids", *ids)
        return json.loads(out), code

    def test_only_selected_assets_are_changed_in_one_revision(self):
        before = self.repo.load("assets")
        result, code = self.clear(before["revision"], "IMG-ONE", "IMG-TWO")
        self.assertEqual(code, 0, result)
        after = self.repo.load("assets")
        self.assertEqual(after["revision"], before["revision"] + 1)
        self.assertEqual([a["status"] for a in after["assets"]], ["cleared", "cleared", "downloaded"])
        self.assertEqual([a["license"] for a in after["assets"]], [a["license"] for a in before["assets"]])

    def test_ineligible_unknown_duplicate_and_stale_requests_never_partially_save(self):
        before = self.repo.load("assets")
        for asset_id in ("IMG-BLOCKED", "IMG-MISSING", "IMG-ONE"):
            result, code = self.clear(before["revision"], "IMG-ONE", asset_id)
            self.assertNotEqual(code, 0, result)
            self.assertEqual(self.repo.load("assets"), before)
        result, code = self.clear(before["revision"] - 1, "IMG-ONE")
        self.assertNotEqual(code, 0)
        self.assertTrue(result["conflict"])
        self.assertEqual(self.repo.load("assets"), before)

class ScriptSpineTests(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()

    def tearDown(self):
        self.repo.close()

    def test_first_sync(self):
        doc = self.repo.load("script_part", 1)
        self.assertEqual([l["id"] for l in doc["lines"]], ["P01-M05-001", "P01-M05-002", "P01-M05-003", "P01-M06-001"])
        self.assertEqual(doc["lines"][1]["text"], "You've watched attempts to terminate — redacted. Listen.")
        self.assertEqual(doc["lines"][1]["text_marked"], "You've watched attempts to terminate [REDACTION]. Listen.")
        self.assertEqual(doc["lines"][1]["text_vi"], "Bà đã chứng kiến [TIẾNG NHIỄU].")
        self.assertEqual(doc["lines"][3]["text"], "Fine.")
        self.assertEqual(doc["scenes"][0]["notes_vi"], "Hồi tưởng về 2006.")
        self.assertEqual(doc["scenes"][1]["cues"][0]["label"], "ACT-01")
        episode = self.repo.load("episode")
        self.assertEqual(episode["parts"][0]["part"], "P01")
        self.assertEqual(store.validate_episode("SCP-0000"), [])

    def test_ids_stable_across_insert_edit_delete_move(self):
        revised = (SCRIPT
                   .replace("**NARRATOR:** We are going back to *June*.",
                            "**ROLE_GEARS:** Inserted first.\n**NARRATOR:** We are going back to *June*.")
                   .replace("Found it for", "Have you found it for")
                   .replace("**ROLE_O5_8:** [PAUSE:1.2s] Fine.\n", ""))
        self.repo.sync(revised)
        doc = self.repo.load("script_part", 1)
        by_text = {l["text"]: l for l in doc["lines"]}
        self.assertEqual(by_text["We are going back to June."]["id"], "P01-M05-001")
        self.assertEqual(by_text["You've watched attempts to terminate — redacted. Listen."]["id"], "P01-M05-002")
        revised_line = by_text["Have you found it for — redacted?"]
        self.assertEqual(revised_line["id"], "P01-M05-003")
        self.assertIsNotNone(revised_line["text_changed_at"])
        self.assertEqual(by_text["Inserted first."]["id"], "P01-M05-004")   # new ID, never a reused one
        self.assertEqual([r["id"] for r in doc["removed"]], ["P01-M06-001"])
        # Removed IDs stay reserved: a new M06 line gets 002.
        self.repo.sync(revised + "**NARRATOR:** Brand new M06 line.\n")
        doc = self.repo.load("script_part", 1)
        self.assertIn("P01-M06-002", [l["id"] for l in doc["lines"]])
        self.assertEqual(store.validate_episode("SCP-0000"), [])

    def test_revision_keeps_old_wording_for_learning_loop(self):
        run(studio, "part", "--episode", "SCP-0000", "--part", "1", "--status", "approved")
        self.repo.sync(SCRIPT.replace("Found it for", "Have you found it for"))
        self.repo.sync(SCRIPT.replace("Found it for", "Did you find it for"))
        doc = self.repo.load("script_part", 1)
        line = next(l for l in doc["lines"] if l["id"] == "P01-M05-003")
        self.assertEqual([h["text"] for h in line["text_history"]],
                         ["Found it for — redacted?", "Have you found it for — redacted?"])
        self.assertEqual(line["text_history"][0]["part_status"], "approved")
        unchanged = next(l for l in doc["lines"] if l["id"] == "P01-M05-001")
        self.assertNotIn("text_history", unchanged)
        self.assertEqual(store.validate_episode("SCP-0000"), [])

    def test_moved_line_keeps_id(self):
        moved = SCRIPT.replace("**ROLE_O5_8:** [PAUSE:1.2s] Fine.\n", "") \
                      .replace("## M05 — Cuộc họp\n", "## M05 — Cuộc họp\n**ROLE_O5_8:** Fine.\n")
        self.repo.sync(moved)
        doc = self.repo.load("script_part", 1)
        line = next(l for l in doc["lines"] if l["text"] == "Fine.")
        self.assertEqual(line["id"], "P01-M06-001")
        self.assertEqual(doc["removed"], [])

    def test_asset_register_and_index(self):
        music = self.repo.root / "production/SCP-0000/assets/music/found/MUS-BODY-01.mp3"
        music.parent.mkdir(parents=True)
        music.write_bytes(b"ID3fake")
        out, code = run(studio, "asset", "--episode", "SCP-0000", "--id", "MUS-BODY-01", "--path", str(music),
                        "--license", "user-licensed", "--use-scene", "M05")
        self.assertEqual(code, 0, out)
        asset = self.repo.load("assets")["assets"][0]
        self.assertEqual((asset["type"], asset["status"], asset["path"]),
                         ("music", "downloaded", "production/SCP-0000/assets/music/found/MUS-BODY-01.mp3"))
        index = self.repo.load("index")
        self.assertEqual(index["assets"]["by_type"], {"music": 1})
        self.assertEqual(index["voice"]["parts"][0]["states"], {"not_rendered": 4})
        music.unlink()
        self.assertTrue(any("not on disk" in p for p in store.validate_episode("SCP-0000")))

    def test_freed_asset_listed_in_media_lock_is_not_a_problem(self):
        import json
        run(studio, "asset", "--episode", "SCP-0000", "--id", "MUS-BODY-01", "--status", "downloaded",
            "--path", str(self.repo.root / "production/SCP-0000/assets/music/found/MUS-BODY-01.mp3"))
        self.assertTrue(any("not on disk" in p for p in store.validate_episode("SCP-0000")))
        lock = self.repo.root / "production/SCP-0000/media.lock.json"
        entry = {"size": 3, "md5": "0" * 32, "drive_id": "abc", "uploaded_at": "2026-11-29T00:00:00Z"}
        lock.write_text(json.dumps({"schema_version": 1, "files": {
            "production/SCP-0000/assets/music/found/MUS-BODY-01.mp3": entry}}), encoding="utf-8")
        self.assertEqual(store.validate_episode("SCP-0000"), [])
        lock.write_text(json.dumps({"schema_version": 1, "files": {"production/SCP-9999/x.wav": {"size": 1}}}), encoding="utf-8")
        problems = " ".join(store.validate_episode("SCP-0000"))
        self.assertIn("outside this project", problems)
        self.assertIn("missing 'md5'", problems)

    def test_stage_and_part_status(self):
        run(studio, "stage", "--episode", "SCP-0000", "--stage", "voice", "--status", "in_progress", "--note", "pilot M05")
        run(studio, "part", "--episode", "SCP-0000", "--part", "1", "--status", "approved")
        episode = self.repo.load("episode")
        self.assertEqual(episode["stages"]["voice"]["status"], "in_progress")
        self.assertEqual(episode["parts"][0]["status"], "approved")


class VideoTests(unittest.TestCase):
    """A project has one implicit video V01 until the user asks for a split."""

    def setUp(self):
        self.repo = TempRepo()
        part2 = self.repo.root / "scripts-en/SCP-0000/part02-review.md"
        part2.write_text("## M07 — x\n**NARRATOR:** Second part.\n", encoding="utf-8")
        out, code = run(studio, "sync-script", str(part2), "--episode", "SCP-0000")
        self.assertEqual(code, 0, out)

    def tearDown(self):
        self.repo.close()

    def test_default_is_one_implicit_video(self):
        self.assertNotIn("videos", self.repo.load("episode"))
        videos = self.repo.load("index")["videos"]
        self.assertEqual([(v["id"], v["parts"], v["implicit"]) for v in videos], [("V01", ["P01", "P02"], True)])
        self.assertEqual(store.validate_episode("SCP-0000"), [])

    def test_split_moves_parts_and_new_parts_join_last_video(self):
        out, code = run(studio, "video", "--episode", "SCP-0000", "--id", "V02", "--parts", "P02", "--title", "Two")
        self.assertEqual(code, 0, out)
        videos = self.repo.load("episode")["videos"]
        self.assertEqual([(v["id"], v["parts"]) for v in videos], [("V01", ["P01"]), ("V02", ["P02"])])
        part3 = self.repo.root / "scripts-en/SCP-0000/part03-review.md"
        part3.write_text("## M09 — y\n**NARRATOR:** Third.\n", encoding="utf-8")
        run(studio, "sync-script", str(part3), "--episode", "SCP-0000")
        self.assertEqual(self.repo.load("episode")["videos"][1]["parts"], ["P02", "P03"])
        self.assertEqual(store.validate_episode("SCP-0000"), [])

    def test_split_cannot_empty_a_video(self):
        _, code = run(studio, "video", "--episode", "SCP-0000", "--id", "V02", "--parts", "P01", "P02")
        self.assertEqual(code, 1)
        self.assertNotIn("videos", self.repo.load("episode"))

    def test_validate_reports_unassigned_and_double_assigned_parts(self):
        doc = self.repo.load("episode")
        doc["videos"] = [{"id": "V01", "title": "", "parts": ["P01"], "status": "planned", "note_vi": ""},
                         {"id": "V02", "title": "", "parts": ["P01"], "status": "planned", "note_vi": ""}]
        store.save("SCP-0000", "episode", doc)
        problems = " ".join(store.validate_episode("SCP-0000"))
        self.assertIn("already belongs to V01", problems)
        self.assertIn("P02: not assigned", problems)


class JsonModeTests(unittest.TestCase):
    """The web app calls studio.py --json and relies on ok/conflict/error."""

    def setUp(self):
        self.repo = TempRepo()

    def tearDown(self):
        self.repo.close()

    def call(self, *argv):
        import json
        out, code = run(studio, "--json", *argv)
        return json.loads(out), code

    def test_success_and_stale_revision(self):
        revision = self.repo.load("episode")["revision"]
        result, code = self.call("stage", "--episode", "SCP-0000", "--stage", "voice", "--status", "done",
                                 "--revision", str(revision))
        self.assertEqual((code, result["ok"], result["conflict"]), (0, True, False))
        self.assertIn("voice: done", result["output"])
        result, code = self.call("stage", "--episode", "SCP-0000", "--stage", "qa", "--status", "done",
                                 "--revision", str(revision))
        self.assertEqual((code, result["ok"], result["conflict"]), (1, False, True))
        self.assertEqual(self.repo.load("episode")["stages"]["qa"]["status"], "unknown")

    def test_document_without_revision_counts_as_zero(self):
        path = store.doc_path("SCP-0000", "episode")
        import json
        doc = json.loads(path.read_text(encoding="utf-8"))
        doc.pop("revision")
        path.write_text(json.dumps(doc), encoding="utf-8")
        result, code = self.call("stage", "--episode", "SCP-0000", "--stage", "voice", "--status", "done", "--revision", "0")
        self.assertEqual((code, result["ok"]), (0, True), result)
        self.assertEqual(self.repo.load("episode")["revision"], 1)

    def test_asset_edit_is_locked_and_never_creates(self):
        result, code = self.call("asset", "--episode", "SCP-0000", "--id", "MUS-X-01", "--status", "cleared",
                                 "--existing", "--revision", "0")
        self.assertEqual((code, result["ok"]), (1, False))
        self.assertIn("not in assets.json", result["error"])
        run(studio, "asset", "--episode", "SCP-0000", "--id", "MUS-X-01", "--license", "CC0")
        result, code = self.call("asset", "--episode", "SCP-0000", "--id", "MUS-X-01", "--license-class", "ok",
                                 "--existing", "--revision", "1")
        self.assertEqual((code, result["ok"]), (0, True), result)
        result, code = self.call("asset", "--episode", "SCP-0000", "--id", "MUS-X-01", "--status", "cleared",
                                 "--existing", "--revision", "1")
        self.assertTrue(result["conflict"])
        self.assertEqual(self.repo.load("assets")["assets"][0]["license"]["class"], "ok")

    def test_usage_error_is_reported(self):
        result, code = self.call("part", "--episode", "SCP-0000", "--part", "9", "--status", "approved")
        self.assertEqual((code, result["ok"]), (1, False))
        self.assertIn("P09 not registered", result["error"])


if __name__ == "__main__":
    unittest.main()
