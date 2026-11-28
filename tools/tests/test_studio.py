"""Offline checks for the shared studio data layer and studio.py."""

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


class ScriptSpineTests(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()

    def tearDown(self):
        self.repo.close()

    def test_first_sync(self):
        doc = self.repo.load("script_part", 1)
        self.assertEqual([l["id"] for l in doc["lines"]], ["P01-M05-001", "P01-M05-002", "P01-M05-003", "P01-M06-001"])
        self.assertEqual(doc["lines"][1]["text"], "You've watched attempts to terminate. Listen.")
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
        self.assertEqual(by_text["You've watched attempts to terminate. Listen."]["id"], "P01-M05-002")
        revised_line = by_text["Have you found it for?"]
        self.assertEqual(revised_line["id"], "P01-M05-003")
        self.assertIsNotNone(revised_line["text_changed_at"])
        self.assertEqual(by_text["Inserted first."]["id"], "P01-M05-004")   # new ID, never a reused one
        self.assertEqual([r["id"] for r in doc["removed"]], ["P01-M06-001"])
        # Removed IDs stay reserved: a new M06 line gets 002.
        self.repo.sync(revised + "**NARRATOR:** Brand new M06 line.\n")
        doc = self.repo.load("script_part", 1)
        self.assertIn("P01-M06-002", [l["id"] for l in doc["lines"]])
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

    def test_stage_and_part_status(self):
        run(studio, "stage", "--episode", "SCP-0000", "--stage", "voice", "--status", "in_progress", "--note", "pilot M05")
        run(studio, "part", "--episode", "SCP-0000", "--part", "1", "--status", "approved")
        episode = self.repo.load("episode")
        self.assertEqual(episode["stages"]["voice"]["status"], "in_progress")
        self.assertEqual(episode["parts"][0]["status"], "approved")


if __name__ == "__main__":
    unittest.main()
