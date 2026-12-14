"""Offline tests for tools/youtube/youtube_tool.py (no YouTube, no CapCut, no gateway)."""

import json
import unittest
from datetime import date

from studio_fixture import TempRepo, load_tool, run, store

yt = load_tool("youtube_tool", "youtube/youtube_tool.py")
EP = "SCP-0000"


def add_asset(aid, **kw):
    asset = {"id": aid, "type": "image", "origin": "found", "path": None, "sidecar": None, "parent_id": None,
             "request": None, "source": {"site": "SCP Wiki", "page_url": None, "file_url": None, "creator": "Alice"},
             "license": {"name": "CC BY-SA 3.0", "class": "sharealike", "evidence": None, "credit_text": None},
             "tech": {}, "status": "cleared", "uses": [{"scene_id": "M05", "line_ids": [], "note": ""}], "notes": ""}
    for key, value in kw.items():
        if isinstance(value, dict) and isinstance(asset.get(key), dict):
            asset[key] = {**asset[key], **value}
        else:
            asset[key] = value
    store.upsert_asset(EP, asset)


PACKAGE = {
    "source_work": {"title": "SCP-0000", "authors": ["Writer"], "url": "https://scp-wiki.wikidot.com/scp-0000",
                    "license": "CC BY-SA 3.0", "license_url": "https://creativecommons.org/licenses/by-sa/3.0/"},
    "titles": [{"id": "T01", "text": "A title", "angle": "a", "promise_vi": "p"}],
    "pairs": [{"id": "P01", "title_id": "T01", "concept_vi": "c", "overlay": "HI", "honesty_vi": "h", "image_request_ids": []}],
    "description": "Story.",
    "credits_block": ("\"SCP-0000\" by Writer - https://scp-wiki.wikidot.com/scp-0000 CC BY-SA 3.0 "
                      "https://creativecommons.org/licenses/by-sa/3.0/ This video is released under CC BY-SA 3.0."),
    "tags": ["SCP"],
    "chapters": [{"label": "Start", "anchor": "start"}, {"label": "Part one", "anchor": "V01-P01"},
                 {"label": "Part two", "anchor": "V01-P02"}],
}


class YoutubeToolTest(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo()
        self.ep = self.repo.root / "production" / EP
        (self.ep / "exports").mkdir(parents=True)
        (self.ep / "exports" / "spans.json").write_text(json.dumps({"video": "V01", "draft": None, "spans": [
            {"label": "V01", "start_s": 0, "end_s": 300, "duration_s": 300},
            {"label": "V01-P01", "start_s": 40.5, "end_s": 150, "duration_s": 109.5},
            {"label": "V01-P02", "start_s": 150, "end_s": 300, "duration_s": 150}]}), encoding="utf-8")
        out, code = run(yt, "init", "--episode", EP)
        self.assertEqual(code, 0, out)
        doc = yt.load_doc(EP)
        yt.apply_package(doc["videos"]["V01"], json.loads(json.dumps(PACKAGE)))
        store.save(EP, "youtube", doc)

    def tearDown(self):
        self.repo.close()

    def report(self):
        return yt.build_report(EP, "V01", yt.load_doc(EP)["videos"]["V01"])

    def check(self, report, cid):
        return next(c for c in report["checks"] if c["id"] == cid)

    def test_chapters_from_spans_and_description(self):
        report = self.report()
        self.assertEqual([c["at_s"] for c in report["chapters"]], [0.0, 40.5, 150])
        self.assertIn("0:00 Start\n0:40 Part one\n2:30 Part two", report["description"])
        self.assertEqual(self.check(report, "chapters")["status"], "pass")

    def test_attribution_and_ai_rules(self):
        add_asset("IMG-M05-01", source={"creator": "Alice"})
        add_asset("IMG-M05-02", origin="generated", license={"name": "AI", "class": "generated"})
        report = self.report()
        self.assertEqual(self.check(report, "attribution")["status"], "fail")
        self.assertEqual(self.check(report, "ai-illustrations")["status"], "fail")
        doc = yt.load_doc(EP)
        doc["videos"]["V01"]["package"]["credits_block"] += " Image by Alice. Some illustrations are AI-generated."
        store.save(EP, "youtube", doc)
        report = self.report()
        self.assertEqual(self.check(report, "attribution")["status"], "pass")
        self.assertEqual(self.check(report, "ai-illustrations")["status"], "pass")

    def test_unverified_needs_risk_acceptance(self):
        add_asset("SFX-M05-01", type="sfx", source={"site": "tiengdong", "creator": "TiengDong.com"},
                  license={"name": "TiengDong.com terms", "class": "unverified"})
        self.assertEqual(self.check(self.report(), "unverified-licence")["status"], "needs_creator")
        out, code = run(yt, "risk", "--episode", EP, "--assets", "SFX-M05-01", "--decision-vi", "ok", "--user-said", "chấp nhận")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.check(self.report(), "unverified-licence")["status"], "pass")

    def test_excluded_asset_and_parent_chain(self):
        add_asset("IMG-M05-01", source={"creator": "Bob"})
        add_asset("IMG-M05-01-PNG", origin="derived", parent_id="IMG-M05-01", source={"creator": None})
        credits = {c["asset_id"] for c in self.report()["credits"]}
        self.assertTrue({"IMG-M05-01", "IMG-M05-01-PNG"} <= credits)
        run(yt, "exclude", "--episode", EP, "--asset", "IMG-M05-01-PNG", "--reason-vi", "không dùng", "--user-said", "bỏ")
        run(yt, "exclude", "--episode", EP, "--asset", "IMG-M05-01", "--reason-vi", "không dùng", "--user-said", "bỏ")
        self.assertEqual({c["asset_id"] for c in self.report()["credits"]} & credits, set())

    def test_select_needs_user_and_package_cannot_select(self):
        doc = yt.load_doc(EP)
        bad = json.loads(json.dumps(PACKAGE))
        bad["pairs"][0]["status"] = "selected"
        with self.assertRaises(yt.ToolError):
            yt.apply_package(doc["videos"]["V01"], bad)
        out, code = run(yt, "select", "--episode", EP, "--pair", "P01", "--user-said", "chọn P01")
        self.assertEqual(code, 0, out)
        video = yt.load_doc(EP)["videos"]["V01"]
        self.assertEqual(video["package"]["titles"][0]["status"], "selected")
        self.assertEqual(self.check(self.report(), "title")["status"], "pass")

    def test_settings_proposal_never_overrides_user(self):
        run(yt, "settings", "--episode", EP, "--made-for-kids", "no", "--user-said", "không dành cho trẻ em")
        run(yt, "settings", "--episode", EP, "--made-for-kids", "yes", "--ai-disclosure", "yes", "--proposed")
        us = yt.load_doc(EP)["videos"]["V01"]["upload_settings"]
        self.assertEqual((us["made_for_kids"]["value"], us["made_for_kids"]["by"]), (False, "user"))
        self.assertEqual(us["ai_disclosure"]["by"], "proposed")
        self.assertEqual(self.check(self.report(), "ai_disclosure")["status"], "needs_creator")

    def test_upload_url_validation(self):
        self.assertEqual(yt.youtube_video_id("https://youtu.be/dQw4w9WgXcQ?t=3"), "dQw4w9WgXcQ")
        self.assertEqual(yt.youtube_video_id("https://www.youtube.com/watch?v=dQw4w9WgXcQ&list=x"), "dQw4w9WgXcQ")
        for bad in ("http://youtu.be/dQw4w9WgXcQ", "https://youtube.com.evil.io/watch?v=dQw4w9WgXcQ",
                    "https://www.youtube.com/@channel", "https://u:p@youtu.be/dQw4w9WgXcQ"):
            self.assertIsNone(yt.youtube_video_id(bad), bad)
        out, code = run(yt, "record-upload", "--episode", EP, "--url", "https://youtu.be/dQw4w9WgXcQ", "--user-said", "đã up")
        self.assertEqual(code, 0, out)
        out, code = run(yt, "record-upload", "--episode", EP, "--url", "https://youtu.be/aaaaaaaaaaa", "--user-said", "đã up")
        self.assertNotEqual(code, 0)

    def test_schedule_plan_and_record(self):
        out, code = run(yt, "schedule", "plan", "--episode", EP, "--start", date.today().isoformat(), "--reason", "r", "--source", "s")
        self.assertEqual(code, 0, out)
        out, code = run(yt, "schedule", "plan", "--episode", EP, "--reason", "r", "--source", "s")
        self.assertNotEqual(code, 0)  # second plan needs --reschedule
        out, code = run(yt, "schedule", "record", "--episode", EP, "--status", "published", "--source", "s")
        self.assertNotEqual(code, 0)  # published needs the actual time
        out, code = run(yt, "schedule", "record", "--episode", EP, "--status", "confirmed", "--source", "user")
        self.assertEqual(code, 0, out)
        entry = yt.load_doc(EP)["videos"]["V01"]["schedule"][-1]
        self.assertEqual(entry["status"], "confirmed")
        self.assertEqual(len(entry["history"]), 2)

    def test_studio_payload_revision_conflict(self):
        rev = yt.load_doc(EP)["revision"]
        with self.assertRaises(store.ConflictError):
            yt.apply_payload(EP, {"action": "select", "video": "V01", "revision": rev - 1, "pair": "P01"})
        yt.apply_payload(EP, {"action": "select", "video": "V01", "revision": rev, "pair": "P01", "user_said": "P01"})
        self.assertEqual(yt.load_doc(EP)["videos"]["V01"]["package"]["status"], "selected")

    def test_handoff_without_export_is_not_ready(self):
        out, code = run(yt, "handoff", "--episode", EP)
        self.assertEqual(code, 0, out)
        html = (self.ep / "handoff" / "V01" / "index.html").read_text(encoding="utf-8")
        self.assertIn("CHƯA SẴN SÀNG ĐĂNG", html)
        self.assertFalse(yt.load_doc(EP)["videos"]["V01"]["handoff"]["ready"])
        self.assertEqual(store.validate_episode(EP), [])

    def test_subtitle_translation_and_localization(self):
        subs = yt.subs
        old_repo = subs.REPO
        subs.REPO = self.repo.root
        self.addCleanup(setattr, subs, "REPO", old_repo)
        sd = self.ep / "subtitles"
        sd.mkdir()
        (sd / "V01.en.srt").write_text(
            "1\n00:00:01,000 --> 00:00:04,000\nHello there.\n\n"
            "2\n00:00:41,000 --> 00:00:45,000\nA fairly long sentence that must be split into two balanced lines.\n", encoding="utf-8")
        long_es = "Una frase bastante larga que hay que partir en dos líneas equilibradas."
        tr = {"lang": "es", "source_sha256": subs.sha256(sd / "V01.en.srt"), "cues": ["Hola.", long_es]}
        (sd / "V01.es.json").write_text(json.dumps(tr), encoding="utf-8")
        out = subs.build(EP, "V01", "es")
        blocks = out.read_text(encoding="utf-8").strip().split("\n\n")
        self.assertEqual(blocks[1].splitlines()[1], "00:00:41,000 --> 00:00:45,000")
        self.assertEqual(len(blocks[1].splitlines()), 4)  # n, timing, two wrapped lines
        self.assertTrue(all(len(l) <= 42 for l in blocks[1].splitlines()[2:]))
        self.assertEqual(subs.check(EP, "V01", "es")["problems"], [])
        # a changed English master invalidates the translation
        (sd / "V01.en.srt").write_text((sd / "V01.en.srt").read_text() + "\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            subs.build(EP, "V01", "es")
        tr["source_sha256"] = subs.sha256(sd / "V01.en.srt")
        (sd / "V01.es.json").write_text(json.dumps(tr), encoding="utf-8")
        subs.build(EP, "V01", "es")
        # localized title + description: translated chapter labels, English credits verbatim
        doc = yt.load_doc(EP)
        with self.assertRaises(yt.ToolError):
            yt.do_localize(doc["videos"]["V01"], "es", {"title": "T"}, "ready")
        yt.do_localize(doc["videos"]["V01"], "es", {
            "title": "SCP-0000: Título", "description_intro": "Historia.", "chapters_heading": "CAPÍTULOS",
            "chapter_labels": ["Inicio", "Parte uno", "Parte dos"], "credits_heading": "CRÉDITOS"}, "ready")
        store.save(EP, "youtube", doc)
        loc = self.report()["localizations"][0]
        self.assertEqual(loc["lang"], "es")
        self.assertIn("0:40 Parte uno", loc["description"])
        self.assertIn(PACKAGE["credits_block"], loc["description"])
        self.assertEqual(loc["problems"], [])
        self.assertEqual(self.check(self.report(), "lang-es")["status"], "pass")
        # FAR: manual errors + automatic readability; a sample can be scored on an archived SRT
        (sd / "archive").mkdir()
        (sd / "archive" / "V01.es.v1.srt").write_text(
            "1\n00:00:01,000 --> 00:00:04,000\nHola.\n\n"
            "2\n00:00:41,000 --> 00:00:45,000\n" + long_es + " Y mucho, mucho más texto aquí.\n", encoding="utf-8")
        (sd / "V01.es.far.json").write_text(json.dumps({"samples": {
            "v1": {"cues": [1, 2], "srt": "archive/V01.es.v1.srt", "errors": [
                {"cue": 1, "area": "F", "type": "semantic", "severity": "standard", "note": "x"}]},
            "v2": {"cues": [1, 2], "errors": []}}}), encoding="utf-8")
        r1, r2 = subs.far(EP, "V01", "es", "v1"), subs.far(EP, "V01", "es", "v2")
        self.assertEqual(r1["by_area"]["F"], 1)
        self.assertIn("R", r1["by_area"])  # archived cue 2 is long and fast
        self.assertNotIn("F", r2["by_area"])
        self.assertLess(r2["points"], r1["points"])

    def test_handoff_zip_packs_folder_and_flags_stale(self):
        import zipfile
        run(yt, "handoff", "--episode", EP)
        out, code = run(yt, "handoff-zip", "--episode", EP)
        self.assertEqual(code, 0, out)
        z = self.ep / "handoff" / f"{EP}-V01-handoff.zip"
        with zipfile.ZipFile(z) as zf:
            names = zf.namelist()
        self.assertIn(f"{EP}-V01/index.html", names)
        video = yt.load_doc(EP)["videos"]["V01"]
        listing = yt.handoff_listing(EP, "V01", video)
        self.assertEqual(listing["zip"]["stale_vi"], [])
        self.assertTrue(any(f["name"] == "index.html" for f in listing["files"]))
        self.assertEqual(store.validate_episode(EP), [])
        run(yt, "handoff", "--episode", EP)  # regenerated after zipping -> zip is stale
        listing = yt.handoff_listing(EP, "V01", yt.load_doc(EP)["videos"]["V01"])
        self.assertTrue(listing["zip"]["stale_vi"])


if __name__ == "__main__":
    unittest.main()
