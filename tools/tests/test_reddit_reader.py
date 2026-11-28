import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request

from tools import reddit_reader as reader


URL = "https://www.reddit.com/r/SCPDeclassified/comments/18uc3h4/scp6820_termination_attempt/"


def listing(body="An interpretation with **formatting**."):
    return [
        {"data": {"children": [{"kind": "t3", "data": {
            "id": "18uc3h4", "title": "Example analysis", "author": "example",
            "subreddit": "SCPDeclassified", "selftext": body,
            "created_utc": 1700000000, "num_comments": 2,
        }}]}},
        {"data": {"children": [
            {"kind": "t1", "data": {"id": "c1", "parent_id": "t3_18uc3h4",
                                   "author": "reader", "body": "A comment", "replies": ""}},
            {"kind": "more", "data": {"count": 1}},
        ]}},
    ]


class ReaderTests(unittest.TestCase):
    def test_url_normalization(self):
        post_id, url = reader.post_identity(URL + "?utm_source=share")
        self.assertEqual(post_id, "18uc3h4")
        self.assertEqual(url, "https://www.reddit.com/r/SCPDeclassified/comments/18uc3h4/")

    def test_reject_unrelated_urls(self):
        for url in ["https://reddit.com.evil.test/comments/18uc3h4/",
                    "https://www.reddit.com@evil.test/comments/18uc3h4/",
                    "http://www.reddit.com/comments/18uc3h4/",
                    "https://www.reddit.com/r/SCPDeclassified/"]:
            with self.subTest(url=url), self.assertRaises(reader.ReadError):
                reader.post_identity(url)

    def test_json_preserves_markdown_and_comment_scope(self):
        post = reader.extract_json(listing(), "18uc3h4", 1)
        self.assertIn("**formatting**", post["body_markdown"])
        self.assertEqual(len(post["comments"]), 1)
        self.assertEqual(post["more_comment_nodes"], 1)

    def test_default_no_comments(self):
        self.assertEqual(reader.extract_json(listing(), "18uc3h4")["comments"], [])

    def test_wrong_post_id_is_not_success(self):
        with self.assertRaises(reader.ReadError):
            reader.extract_json(listing(), "wrong")

    def test_deleted_or_empty_body_is_not_success(self):
        for body in ["", "[removed]", "[deleted]", None]:
            with self.subTest(body=body), self.assertRaises(reader.ReadError):
                reader.extract_json(listing(body), "18uc3h4")

    def test_modern_html(self):
        html = '''<html><body><p>Unrelated navigation</p>
        <shreddit-post id="t3_18uc3h4" post-title="A &amp; B" author="writer">
        <div slot="text-body"><p>First paragraph.</p><p>Second
        <a href="https://scp-wiki.wikidot.com/scp-6820">source</a>.</p></div>
        </shreddit-post><p>Unrelated footer</p></body></html>'''
        post, method = reader.parse_content(html, "18uc3h4", 0)
        self.assertEqual(method, "reddit_html")
        self.assertEqual(post["title"], "A & B")
        self.assertIn("First paragraph.", post["body_markdown"])
        self.assertIn("https://scp-wiki.wikidot.com/scp-6820", post["body_markdown"])
        self.assertNotIn("Unrelated", post["body_markdown"])

    def test_legacy_html(self):
        html = '''<div id="thing_t3_18uc3h4"><a class="title">Legacy title</a>
        <div class="expando"><div class="md"><p>Legacy body<br>continues.</p>
        </div></div></div><div class="md">Other post</div>'''
        post, _ = reader.parse_content(html, "18uc3h4", 0)
        self.assertEqual(post["title"], "Legacy title")
        self.assertIn("continues.", post["body_markdown"])
        self.assertNotIn("Other post", post["body_markdown"])

    def test_login_html_is_not_a_post(self):
        with self.assertRaises(reader.ReadError):
            reader.parse_content("<html><title>Welcome to Reddit</title><p>Log in</p></html>",
                                 "18uc3h4", 0)

    def test_redirect_restrictions(self):
        redirect = reader.SafeRedirect()
        req = Request(URL)
        for url in ["https://example.com/", "http://www.reddit.com/",
                    "https://www.reddit.com/login/?dest=post"]:
            with self.subTest(url=url), self.assertRaises(reader.ReadError):
                redirect.redirect_request(req, None, 302, "", {}, url)

    @patch.dict("os.environ", {}, clear=True)
    @patch.object(reader, "fetch")
    def test_blocked_json_and_login_html_fail_truthfully(self, fetch):
        fetch.side_effect = [HTTPError(URL, 403, "Forbidden", {}, None),
                             "<html><p>Sign in</p></html>"]
        result = reader.read_post(URL)
        self.assertEqual(result["status"], "unavailable")
        self.assertNotIn("body_markdown", result)
        self.assertEqual(fetch.call_count, 2)

    @patch.dict("os.environ", {}, clear=True)
    @patch.object(reader, "fetch")
    def test_rate_limit_stops_without_retry(self, fetch):
        fetch.side_effect = HTTPError(URL, 429, "Rate limited", {}, None)
        self.assertEqual(reader.read_post(URL)["status"], "unavailable")
        self.assertEqual(fetch.call_count, 1)

    @patch.dict("os.environ", {"REDDIT_ACCESS_TOKEN": "test-only-token"}, clear=True)
    @patch.object(reader, "fetch")
    def test_authorized_endpoint_without_token_in_result(self, fetch):
        fetch.return_value = json.dumps(listing())
        result = reader.read_post(URL)
        self.assertTrue(fetch.call_args.args[0].startswith("https://oauth.reddit.com/"))
        self.assertNotIn("test-only-token", json.dumps(result))
        self.assertEqual(result["status"], "read")

    def test_local_cli_outputs_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "saved.json"
            source.write_text(json.dumps(listing()), encoding="utf-8")
            command = [sys.executable, str(Path(reader.__file__)), URL,
                       "--input", str(source), "--out-dir", str(root / "out")]
            first = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            saved = json.loads((root / "out/18uc3h4.json").read_text())
            self.assertEqual(saved["retrieval_method"], "local_reddit_json")
            self.assertIn("## Post Body", (root / "out/18uc3h4.md").read_text())
            second = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(second.returncode, 2)
            self.assertIn("Output exists", second.stderr)

    def test_saved_actual_block_page_is_rejected_if_available(self):
        path = Path("/tmp/reddit-probe-www.txt")
        if not path.exists():
            self.skipTest("No live-probe response saved on this machine.")
        with self.assertRaises(reader.ReadError):
            reader.parse_content(path.read_text(), "18uc3h4", 0)


if __name__ == "__main__":
    unittest.main()
