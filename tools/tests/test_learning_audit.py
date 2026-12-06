"""Offline checks for tools/learning/learning_audit.py (learning-loop gaps)."""

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / "learning" / "learning_audit.py"
spec = importlib.util.spec_from_file_location("learning_audit", TOOL)
la = importlib.util.module_from_spec(spec)
spec.loader.exec_module(la)


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data) if not isinstance(data, str) else data, encoding="utf-8")


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        data = self.repo / "production/SCP-0000/data"
        write(data / "episode.json", {"parts": [{"part": "P01", "status": "approved"}]})
        line = {"id": "P01-M05-001", "text": "New words.", "text_hash": "h2", "text_changed_at": "2026-12-04T00:00:00+00:00",
                "text_history": [{"text": "Old words.", "text_hash": "h1", "replaced_at": "2026-12-04T00:00:00+00:00",
                                  "part_status": "approved"}]}
        write(data / "script/part01.json", {"lines": [line, {"id": "P01-M05-002", "text": "Same.", "text_hash": "h3",
                                                             "text_changed_at": None}], "removed": []})
        approved = {"status": "approved", "actor": "user", "chosen_take": 1, "notes": "Duyệt nhanh theo nhóm"}
        write(data / "voice/part01.json", {"lines": {
            "P01-M05-001": {"takes": [{"take": 1, "text_hash": "h2", "qc": {"flags": ["number"]}}],
                            "review": approved, "review_history": [approved]},
            "P01-M05-002": {"takes": [{"take": 1, "text_hash": "h3", "qc": {"flags": ["silent"]},
                                       "created_at": "2026-12-04T01:00:00+00:00"},
                                      {"take": 2, "text_hash": "h3", "qc": {"flags": []},
                                       "created_at": "2026-12-04T02:00:00+00:00"}],
                            "review": {**approved, "chosen_take": 2}, "review_history": []}}})

    def tearDown(self):
        self.tmp.cleanup()

    def test_milestones_and_signals(self):
        self.assertEqual(set(la.milestones("SCP-0000", "P01", self.repo)), {"script", "voice"})
        sigs = la.signals("SCP-0000", "P01", self.repo)
        kinds = {(s["id"], s["kind"]) for s in sigs}
        # approval-only notes and "number" tags are not signals; the silent retake and the revision are
        self.assertEqual(kinds, {("P01-M05-001", "revised"), ("P01-M05-002", "retake")})
        revised = next(s for s in sigs if s["kind"] == "revised")
        self.assertTrue(revised["after_approval"])
        self.assertEqual(revised["before"], "Old words.")

    def test_record_covers_earlier_signals_only(self):
        report = la.audit(self.repo)
        self.assertEqual(la.gaps(report), 4)      # 2 milestones unrecorded + 2 signals
        write(self.repo / "knowledge/learning_log.json", {"schema_version": 1, "records": [
            {"project": "SCP-0000", "part": "P01", "phase": "script", "recorded_at": "2026-12-05T00:00:00+00:00"},
            {"project": "SCP-0000", "part": "P01", "phase": "voice", "recorded_at": "2026-12-04T01:30:00+00:00"}]})
        report = la.audit(self.repo)
        # the retake happened after the voice record, so it is still open
        self.assertEqual([s["id"] for s in report[0]["uncovered"]], ["P01-M05-002"])
        self.assertEqual(la.gaps(report), 1)

    def test_lesson_file_mention_covers_signal(self):
        write(self.repo / ".agents/skills/scp-english-narration/references/TTS_NOTES.md", "M05-002 silent once")
        uncovered = la.audit(self.repo)[0]["uncovered"]
        self.assertEqual([s["id"] for s in uncovered], ["P01-M05-001"])


if __name__ == "__main__":
    unittest.main()
