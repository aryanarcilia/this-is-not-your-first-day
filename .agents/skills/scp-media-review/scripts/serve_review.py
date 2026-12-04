"""Serve one generated review page and its players on loopback."""

import argparse
from html.parser import HTMLParser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import mimetypes
from pathlib import Path
import re
from urllib.parse import quote, unquote, urlsplit


class Sources(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.urls = set()
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        src = dict(attrs).get("src")
        if tag in {"audio", "video", "img"} and src:
            self.urls.add(src)


def handler(page, port):
    class ReviewHandler(BaseHTTPRequestHandler):
        def do_HEAD(self):
            self.send_file(body=False)

        def do_GET(self):
            self.send_file(body=True)

        def send_file(self, body):
            if self.headers.get("Host") not in {f"127.0.0.1:{port}", f"localhost:{port}"}:
                self.send_error(403)
                return
            url = urlsplit(self.path).path[1:]
            html = page.read_text(encoding="utf-8")
            if url == quote(page.name):
                content = html.encode()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(content)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                if body:
                    self.wfile.write(content)
                return
            file = (page.parent / unquote(url)).resolve()
            mime = mimetypes.guess_type(file)[0] or ""
            if (url not in Sources(html).urls or not file.is_relative_to(page.parent)
                    or not mime.startswith(("audio/", "video/", "image/")) or not file.is_file()):
                self.send_error(404)
                return
            with file.open("rb") as stream:
                size = file.stat().st_size
                start, end = 0, size - 1
                header = self.headers.get("Range")
                if header:
                    match = re.fullmatch(r"bytes=(\d*)-(\d*)", header)
                    first, last = match.groups() if match else ("", "")
                    if first:
                        start = int(first)
                        if last:
                            end = min(end, int(last))
                    elif last:
                        start = max(0, size - int(last))
                    if not (first or last) or not 0 <= start <= end < size:
                        self.send_response(416)
                        self.send_header("Content-Range", f"bytes */{size}")
                        self.end_headers()
                        return
                self.send_response(206 if header else 200)
                self.send_header("Content-Type", mime)
                self.send_header("Accept-Ranges", "bytes")
                self.send_header("Content-Length", str(end - start + 1))
                if header:
                    self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
                self.end_headers()
                if body:
                    stream.seek(start)
                    remaining = end - start + 1
                    while remaining > 0:
                        chunk = stream.read(min(65536, remaining))
                        if not chunk:
                            break
                        self.wfile.write(chunk)
                        remaining -= len(chunk)

    return ReviewHandler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("--port", type=int, default=4821)
    args = parser.parse_args()
    page = args.html.resolve(strict=True)
    if "<!-- scp-media-review: rounds -->" not in page.read_text(encoding="utf-8"):
        parser.error("Expected a generated review page")
    with ThreadingHTTPServer(("127.0.0.1", args.port), handler(page, args.port)) as server:
        print(f"http://127.0.0.1:{args.port}/{quote(page.name)}", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
