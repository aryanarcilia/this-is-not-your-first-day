#!/usr/bin/env python3
"""Search and download sound effects for an SCP episode, with provenance.

Sources, in default order (research 2026-11-28, see README.md):
  tiengdong  TiếngĐộng.com - best with Vietnamese queries; rights unverified.
  mixkit     Mixkit SFX (Sound Effects Free License) - English queries, WAV.
  commons    Wikimedia Commons audio - per-file CC0/PD/CC BY(-SA) metadata.

Subcommands:
  search   query sources; print candidates; optionally append to the episode's
           SFX_CANDIDATES.csv for the user to audition and select.
  fetch    download candidates the user marked `selected` (with an asset_id)
           into production/SCP-XXXX/assets/<sfx|ambience>/found/, write a
           .source.json sidecar, license evidence and an ASSET_MANIFEST row.

Never downloads music. One request per source per search; single files only.
"""

import argparse
import csv
import html
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
USER_AGENT = "SCPEpisodeSFXIntake/1.0 (single-file research tool; python-urllib)"
BROWSER_UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
MAX_AUDIO_BYTES = 60 * 1024 * 1024
SOURCES = ("tiengdong", "mixkit", "commons")

CANDIDATE_COLUMNS = [
    "cue_id", "candidate_id", "source", "title", "duration_s", "license",
    "license_class", "creator", "page_url", "preview_url", "download_url",
    "query", "status", "asset_id", "notes",
]
MANIFEST_COLUMNS = [
    "asset_id", "type", "origin", "path", "parent_id", "source_url", "creator",
    "license", "license_evidence", "status", "scene_uses", "credit_text", "notes",
]
CANDIDATE_STATUSES = {"candidate", "selected", "rejected", "downloaded", "failed"}
ASSET_ID = re.compile(r"^(SFX|AMB)-[A-Z0-9]+(?:-[A-Z0-9]+)*$")
EPISODE = re.compile(r"^SCP-[A-Za-z0-9-]+$")


# --------------------------------------------------------------------- http

def fetch_bytes(url, *, browser=False, limit=MAX_AUDIO_BYTES, timeout=30):
    request = urllib.request.Request(url, headers={"User-Agent": BROWSER_UA if browser else USER_AGENT})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        body = response.read(limit + 1)
        ctype = response.headers.get("Content-Type", "")
    if len(body) > limit:
        raise ValueError(f"Response from {url} exceeds {limit} bytes.")
    return body, ctype


def fetch_text(url, *, browser=False):
    body, ctype = fetch_bytes(url, browser=browser, limit=8 * 1024 * 1024)
    return body.decode("utf-8", errors="replace"), ctype


# ------------------------------------------------------------ license class

def classify_license(name):
    """ok = usable with credit check; sharealike = needs a user decision; reject = NC/ND."""
    text = (name or "").lower()
    if not text:
        return "unverified"
    if "nc" in re.split(r"[\s\-/]+", text) or "noncommercial" in text or "non-commercial" in text:
        return "reject"
    if re.search(r"\bnd\b", text) or "noderiv" in text:
        return "reject"
    if "sa" in re.split(r"[\s\-/]+", text) or "sharealike" in text or "share alike" in text:
        return "sharealike"
    if "cc0" in text or "public domain" in text or text.startswith("pd") or re.search(r"cc[\s-]by\b", text):
        return "ok"
    return "unverified"


# ------------------------------------------------------------------ parsers

def parse_tiengdong(page_html):
    items = re.findall(
        r"playPauseAudio\('[^']*',\s*'([^']+)'\).*?<div class=\"title-link-col\">\s*<a href=\"([^\"]+)\">\s*(.*?)\s*</a>",
        page_html, re.S,
    )
    results = []
    for audio, page, title in items:
        parsed = urllib.parse.urlparse(audio)
        if not valid_url("tiengdong", audio) or not parsed.path.lower().endswith(".mp3"):
            continue  # skip videos and anything outside the uploads path
        title = html.unescape(re.sub(r"<[^>]+>", "", title)).strip()
        results.append({
            "source": "tiengdong", "title": title, "duration_s": "",
            "license": "TiengDong.com terms (no explicit license; credit requested)",
            "license_class": "unverified", "creator": "TiengDong.com",
            "page_url": page, "preview_url": audio, "download_url": audio,
        })
    return results


class _MixkitParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items, self.current, self.capture = [], None, None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("data-audio-player-item-type-value") == "sfx" and attrs.get("data-audio-player-item-id-value"):
            self.current = {"id": attrs["data-audio-player-item-id-value"],
                            "preview": attrs.get("data-audio-player-preview-url-value", ""),
                            "title": "", "duration": "", "tags": []}
            self.items.append(self.current)
        elif self.current is not None:
            cls = attrs.get("class", "") or ""
            if tag == "h2" and "item-grid-card__title" in cls:
                self.capture = "title"
            elif attrs.get("data-test-id") == "duration":
                self.capture = "duration"
            elif tag == "a" and "meta-links__link" in cls:
                self.capture = "tag"

    def handle_endtag(self, tag):
        if tag in {"h2", "div", "a"}:
            self.capture = None

    def handle_data(self, data):
        if self.current is None or not self.capture or not data.strip():
            return
        if self.capture == "tag":
            self.current["tags"].append(data.strip())
        else:
            self.current[self.capture] = (self.current[self.capture] + " " + data.strip()).strip()


def mmss_to_seconds(value):
    match = re.fullmatch(r"(\d+):(\d{2})", value.strip())
    return str(int(match.group(1)) * 60 + int(match.group(2))) if match else ""


def parse_mixkit(page_html, page_url):
    parser = _MixkitParser()
    parser.feed(page_html)
    results, seen = [], set()
    for item in parser.items:
        if not item["id"].isdigit() or item["id"] in seen:
            continue
        seen.add(item["id"])
        sid = item["id"]
        results.append({
            "source": "mixkit", "title": item["title"] or f"Mixkit SFX {sid}",
            "duration_s": mmss_to_seconds(item["duration"]),
            "license": "Mixkit Sound Effects Free License", "license_class": "ok",
            "creator": "Mixkit", "page_url": f"{page_url}#sfx-{sid}",
            "preview_url": item["preview"],
            "download_url": f"https://assets.mixkit.co/active_storage/sfx/{sid}/{sid}.wav",
            "notes": ("tags: " + ", ".join(item["tags"])) if item["tags"] else "",
        })
    return results


def parse_commons(payload):
    pages = (payload.get("query") or {}).get("pages") or {}
    results = []
    for page in sorted(pages.values(), key=lambda p: p.get("index", 0)):
        title = page.get("title", "")
        if title.startswith("File:LL-"):
            continue  # Lingua Libre pronunciation recordings, not SFX
        info = (page.get("imageinfo") or [{}])[0]
        meta = info.get("extmetadata") or {}
        value = lambda key: re.sub(r"<[^>]+>", "", html.unescape(meta.get(key, {}).get("value", ""))).strip()
        url = (info.get("url") or "").split("?", 1)[0]
        lic = value("LicenseShortName")
        duration = info.get("duration")
        results.append({
            "source": "commons", "title": title.removeprefix("File:"),
            "duration_s": f"{duration:.1f}" if isinstance(duration, (int, float)) else "",
            "license": lic, "license_class": classify_license(lic),
            "creator": re.sub(r"\s+", " ", value("Artist"))[:120],
            "page_url": info.get("descriptionurl", ""), "preview_url": url, "download_url": url,
            "notes": f"mime {info.get('mime', '')}",
        })
    return results


# ------------------------------------------------------------------ search

def search_source(source, query, limit):
    if source == "tiengdong":
        url = "https://tiengdong.com/?s=" + urllib.parse.quote_plus(query)
        text, _ = fetch_text(url, browser=True)
        return parse_tiengdong(text)[:limit]
    if source == "mixkit":
        # Mixkit "discover" pages are tag pages: 1-2 word phrases work best.
        words = re.sub(r"[^a-z0-9]+", " ", query.lower()).split()
        slugs = ["-".join(words)]
        if len(words) > 2:
            slugs.append("-".join(words[-2:]))
        for attempt, slug in enumerate(slugs):
            if attempt:
                time.sleep(1)
                print(f"[mixkit] no results for '{slugs[0]}', retrying '{slug}'", file=sys.stderr)
            url = f"https://mixkit.co/free-sound-effects/discover/{slug}/"
            try:
                text, _ = fetch_text(url, browser=True)
            except urllib.error.HTTPError as exc:
                if exc.code == 404:
                    continue
                raise
            results = parse_mixkit(text, url)
            if results:
                return results[:limit]
        return []
    if source == "commons":
        params = {
            "action": "query", "format": "json", "generator": "search",
            "gsrsearch": f"{query} filetype:audio", "gsrnamespace": "6",
            "gsrlimit": str(min(limit + 5, 50)), "prop": "imageinfo",
            "iiprop": "url|mime|size|extmetadata",
            "iiextmetadatafilter": "LicenseShortName|Artist|LicenseUrl|AttributionRequired",
        }
        url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
        text, _ = fetch_text(url)
        return parse_commons(json.loads(text))[:limit]
    raise ValueError(f"Unknown source {source}")


def cmd_search(args):
    sources = [s.strip() for s in args.sources.split(",") if s.strip()]
    for source in sources:
        if source not in SOURCES:
            sys.exit(f"Unknown source {source!r}; choose from {', '.join(SOURCES)}")
    found = []
    for index, source in enumerate(sources):
        query = args.query_vi if source == "tiengdong" and args.query_vi else args.query
        if index:
            time.sleep(1)
        try:
            results = search_source(source, query, args.limit * 2)
            results = [r for r in results if not r["duration_s"] or float(r["duration_s"]) <= args.max_duration][:args.limit]
        except (urllib.error.URLError, TimeoutError, ValueError, json.JSONDecodeError) as exc:
            print(f"[{source}] search failed: {exc}", file=sys.stderr)
            continue
        for item in results:
            item["query"] = query
        print(f"\n[{source}] '{query}': {len(results)} result(s)")
        for item in results:
            print(f"  - {item['title'][:70]} | {item['duration_s'] or '?'} s | {item['license_class']}: {item['license'][:40]} | {item['preview_url']}")
        found.extend(results)

    if args.episode and found:
        if not EPISODE.match(args.episode) or not args.cue:
            sys.exit("--episode SCP-XXXX and --cue are both required to append candidates.")
        path = REPO / "production" / args.episode / "SFX_CANDIDATES.csv"
        rows = read_csv(path) if path.exists() else []
        existing = {(r["cue_id"], r["download_url"]) for r in rows}
        number = sum(1 for r in rows if r["cue_id"] == args.cue)
        added = 0
        for item in found:
            if item["license_class"] == "reject" or (args.cue, item["download_url"]) in existing:
                continue
            number += 1
            added += 1
            rows.append({**item, "cue_id": args.cue, "candidate_id": f"{args.cue}-C{number:02d}",
                         "status": "candidate", "asset_id": "", "notes": item.get("notes", "")})
        write_csv(path, rows, CANDIDATE_COLUMNS)
        print(f"\nAppended {added} candidate(s) for {args.cue} to {path.relative_to(REPO)} (NC/ND results skipped).")


# ------------------------------------------------------------------- fetch

ALLOWED = {
    "tiengdong": lambda p: p.hostname in {"tiengdong.com", "www.tiengdong.com"} and p.path.startswith("/wp-content/uploads/"),
    "mixkit": lambda p: p.hostname == "assets.mixkit.co" and re.fullmatch(r"/active_storage/sfx/\d+/\d+(?:-preview)?\.(?:wav|mp3)", p.path) is not None,
    "commons": lambda p: p.hostname == "upload.wikimedia.org" and p.path.startswith("/wikipedia/commons/"),
}


def valid_url(source, url):
    parsed = urllib.parse.urlparse(url)
    return parsed.scheme == "https" and source in ALLOWED and ALLOWED[source](parsed)


def audio_extension(data):
    if data[:4] == b"RIFF" and data[8:12] == b"WAVE":
        return ".wav"
    if data.startswith(b"ID3") or (len(data) > 1 and data[0] == 0xFF and data[1] & 0xE0 == 0xE0):
        return ".mp3"
    if data.startswith(b"fLaC"):
        return ".flac"
    if data.startswith(b"OggS"):
        return ".ogg"
    raise ValueError("Downloaded content is not WAV, MP3, FLAC or Ogg audio.")


def commons_playable_url(url):
    """Return (url, note): original if WAV/FLAC/MP3, else Commons' MP3 transcode."""
    if re.search(r"\.(wav|flac|mp3)$", url, re.I):
        return url, ""
    title = "File:" + urllib.parse.unquote(url.rsplit("/", 1)[1])
    params = {"action": "query", "format": "json", "titles": title, "prop": "videoinfo", "viprop": "derivatives"}
    text, _ = fetch_text("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params))
    for page in (json.loads(text).get("query") or {}).get("pages", {}).values():
        for info in page.get("videoinfo") or []:
            for item in info.get("derivatives") or []:
                if item.get("type") == "audio/mpeg" and valid_url("commons", item.get("src", "")):
                    return item["src"], "Commons MP3 transcode of the original (original is Ogg/Opus; CapCut-safe copy)"
    return url, "original Ogg kept: no MP3 transcode found; check CapCut import"


def commons_license_evidence(page_url):
    title = urllib.parse.unquote(page_url.rsplit("/", 1)[1])
    params = {"action": "query", "format": "json", "titles": title, "prop": "imageinfo",
              "iiprop": "url|extmetadata|user|timestamp"}
    text, _ = fetch_text("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params))
    return text


def cmd_fetch(args):
    path = args.candidates.expanduser().resolve()
    match = re.search(r"production/(SCP-[^/]+)/SFX_CANDIDATES\.csv$", path.as_posix())
    if not match or not path.is_file():
        sys.exit("Give production/SCP-XXXX/SFX_CANDIDATES.csv")
    episode_dir = path.parent
    rows = read_csv(path)
    problems = []
    for row in rows:
        if row["status"] not in CANDIDATE_STATUSES:
            problems.append(f"{row['candidate_id']}: unknown status {row['status']!r}")
        if row["status"] == "selected":
            if not ASSET_ID.match(row["asset_id"]):
                problems.append(f"{row['candidate_id']}: selected row needs asset_id like SFX-ADD2-03 or AMB-INTRO-01")
            if not valid_url(row["source"], row["download_url"]):
                problems.append(f"{row['candidate_id']}: download URL not allowed for source {row['source']}")
            if row["license_class"] == "reject":
                problems.append(f"{row['candidate_id']}: NC/ND license cannot be selected")
    if problems:
        sys.exit("Candidate problems:\n  " + "\n  ".join(problems))
    queue = [r for r in rows if r["status"] == "selected"]
    if not queue:
        print("No selected candidates.")
        return
    for row in queue:
        print(f"{'[dry-run] ' if args.dry_run else ''}{row['candidate_id']} -> {row['asset_id']} ({row['source']}: {row['title'][:60]})")
    if args.dry_run:
        return

    manifest_path = episode_dir / "ASSET_MANIFEST.csv"
    failures = 0
    for index, row in enumerate(queue):
        if index:
            time.sleep(1)
        try:
            saved = download_one(row, episode_dir)
        except (urllib.error.URLError, TimeoutError, ValueError, OSError, json.JSONDecodeError) as exc:
            failures += 1
            row["status"] = "failed"
            row["notes"] = (row["notes"] + f" | failed: {exc}").strip(" |")[:500]
            print(f"FAILED {row['candidate_id']}: {exc}", file=sys.stderr)
        else:
            row["status"] = "downloaded"
            add_manifest_row(manifest_path, saved)
            print(f"Saved {saved['path']}")
        write_csv(path, rows, CANDIDATE_COLUMNS)
    print(f"\nDone: {len(queue) - failures} downloaded, {failures} failed.")
    print("Listen to every file before use. 'downloaded' is not 'cleared'.")
    if failures:
        sys.exit(1)


def download_one(row, episode_dir):
    kind = "sfx" if row["asset_id"].startswith("SFX-") else "ambience"
    target_dir = episode_dir / "assets" / kind / "found"
    evidence_dir = episode_dir / "assets" / "license-evidence"
    if any(target_dir.glob(row["asset_id"] + ".*")):
        raise ValueError(f"{row['asset_id']} already exists in {target_dir}; refusing to overwrite")

    url, note = row["download_url"], ""
    if row["source"] == "commons":
        url, note = commons_playable_url(url)
    if not valid_url(row["source"], url):
        raise ValueError(f"Resolved URL not allowed: {url}")
    data, ctype = fetch_bytes(url, browser=row["source"] != "commons")
    ext = audio_extension(data)
    target_dir.mkdir(parents=True, exist_ok=True)
    evidence_dir.mkdir(parents=True, exist_ok=True)
    audio_path = target_dir / f"{row['asset_id']}{ext}"
    audio_path.write_bytes(data)

    evidence_path = ""
    if row["source"] == "commons":
        evidence = evidence_dir / f"{row['asset_id']}.commons.json"
        evidence.write_text(commons_license_evidence(row["page_url"]), encoding="utf-8")
        evidence_path = rel(evidence)

    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    credit = {
        "tiengdong": "Download hiệu ứng âm thanh miễn phí: https://TiengDong.com",
        "mixkit": "",
        "commons": f"\"{row['title']}\" by {row['creator']}, {row['license']}, via Wikimedia Commons",
    }[row["source"]]
    sidecar = {
        "asset_id": row["asset_id"], "cue_id": row["cue_id"], "candidate_id": row["candidate_id"],
        "title": row["title"], "source": row["source"], "source_page": row["page_url"],
        "source_audio_url": url, "original_url": row["download_url"], "conversion_note": note,
        "license": row["license"], "license_class": row["license_class"], "creator": row["creator"],
        "credit_text": credit, "content_type": ctype, "size_bytes": len(data),
        "downloaded_at_utc": now, "query": row["query"], "music": False,
        "rights_status": {
            "tiengdong": "unverified: site has no explicit license; check YouTube copyright checks at upload",
            "mixkit": "license text not machine-read; confirm Sound Effects Free License once in a browser",
            "commons": "per-file license recorded from Commons metadata; verify credit before release",
        }[row["source"]],
    }
    sidecar_path = audio_path.with_suffix(".source.json")
    sidecar_path.write_text(json.dumps(sidecar, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {
        "asset_id": row["asset_id"], "type": kind, "origin": "found", "path": rel(audio_path),
        "parent_id": "", "source_url": row["page_url"], "creator": row["creator"],
        "license": row["license"], "license_evidence": evidence_path or rel(sidecar_path),
        "status": "downloaded", "scene_uses": row["cue_id"], "credit_text": credit,
        "notes": "; ".join(x for x in (note, row["license_class"]) if x),
    }


def add_manifest_row(path, entry):
    rows = read_csv(path) if path.exists() else []
    if any(r.get("asset_id") == entry["asset_id"] for r in rows):
        return
    fields = MANIFEST_COLUMNS + [c for c in (rows[0].keys() if rows else []) if c not in MANIFEST_COLUMNS]
    rows.append(entry)
    write_csv(path, rows, fields)


# --------------------------------------------------------------------- csv

def read_csv(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return [{k: (v or "") for k, v in row.items()} for row in csv.DictReader(handle)]


def write_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".tmp-", suffix=".csv")
    with os.fdopen(fd, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fields})
    os.replace(tmp, path)


def rel(path):
    path = Path(path).resolve()
    return str(path.relative_to(REPO)) if path.is_relative_to(REPO) else str(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    s = sub.add_parser("search", help="search sources for candidates")
    s.add_argument("--query", required=True, help="English query (Mixkit, Commons; TiếngĐộng if no --query-vi)")
    s.add_argument("--query-vi", help="Vietnamese query for TiếngĐộng.com")
    s.add_argument("--sources", default=",".join(SOURCES), help="comma list, in search order")
    s.add_argument("--limit", type=int, default=6, help="max results per source")
    s.add_argument("--max-duration", type=float, default=300, help="drop results longer than this many seconds")
    s.add_argument("--episode", help="SCP-XXXX: append results to its SFX_CANDIDATES.csv")
    s.add_argument("--cue", help="cue ID from SOUND_CUE_SHEET.md, e.g. ADD2-03")
    f = sub.add_parser("fetch", help="download candidates marked selected")
    f.add_argument("candidates", type=Path, help="production/SCP-XXXX/SFX_CANDIDATES.csv")
    f.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.command == "search":
        cmd_search(args)
    else:
        cmd_fetch(args)


if __name__ == "__main__":
    main()
