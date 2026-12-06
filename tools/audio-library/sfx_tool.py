#!/usr/bin/env python3
"""Search and download sound effects for an SCP episode (data contract: scp-studio-data).

Data: production/SCP-XXXX/data/sounds.json (cues -> candidates -> selection) and
      data/assets.json (downloaded files). Files: assets/<sfx|ambience>/found/<ASSET_ID>.<ext>
      + <ASSET_ID>.source.json; Commons license metadata in assets/license-evidence/.

Sources, in default order (research 2026-11-28, see README.md):
  tiengdong  TiếngĐộng.com - best with Vietnamese queries; rights unverified.
  mixkit     Mixkit SFX (Sound Effects Free License) - English 1-2 word tags, WAV.
  commons    Wikimedia Commons audio - per-file CC0/PD/CC BY(-SA) metadata.

  cue      add/update a sound need (kind sfx|ambience|music, scene/line refs, queries)
  search   query sources for a cue; append candidates (NC/ND dropped)
  select   user's pick: candidate -> asset ID (SFX-.../AMB-...)
  reject   reject candidates with a reason
  fetch    download selected candidates, register assets
  list     cues and candidates

Never downloads music: music cues are 'manual' (register the user's file with studio.py asset).
"""

import argparse
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "studio"))
import studio_store as store  # noqa: E402

REPO = store.REPO
USER_AGENT = "SCPEpisodeSFXIntake/1.0 (single-file research tool; python-urllib)"
BROWSER_UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
MAX_AUDIO_BYTES = 60 * 1024 * 1024
SOURCES = ("tiengdong", "mixkit", "commons")

ASSET_ID = re.compile(r"^(SFX|AMB)-[A-Z0-9]+(?:-[A-Z0-9]+)*$")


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



def to_seconds(value):
    try:
        return float(value) if value not in ("", None) else None
    except ValueError:
        return None


def load(episode):
    return store.load(episode, "sounds", default=store.empty("sounds", episode))


def find_cue(doc, cue_id):
    cue = next((c for c in doc["cues"] if c["id"] == cue_id), None)
    if not cue:
        sys.exit(f"cue {cue_id} not found in sounds.json (add it with `cue`)")
    return cue


def cmd_cue(args):
    if not re.fullmatch(r"[A-Z0-9]+(-[A-Z0-9]+)*", args.id):
        sys.exit("cue ID must look like ADD2-03 or INTRO-PULSE")
    doc = load(args.episode)
    cue = next((c for c in doc["cues"] if c["id"] == args.id), None)
    stamp = store.now()
    if cue is None:
        if not args.kind or not args.brief_vi:
            sys.exit("A new cue needs --kind and --brief-vi")
        cue = {"id": args.id, "kind": args.kind, "scene_id": None, "line_ids": [], "brief_vi": "",
               "queries": {"vi": "", "en": ""}, "max_duration_s": None,
               "status": "manual" if args.kind == "music" else "open", "candidates": [], "asset_ids": [],
               "notes": "", "created_at": stamp, "updated_at": stamp}
        doc["cues"].append(cue)
    for key in ("kind", "scene_id", "brief_vi", "notes"):
        if getattr(args, key) is not None:
            cue[key] = getattr(args, key)
    if args.line_ids is not None:
        cue["line_ids"] = args.line_ids
    if args.query_vi is not None:
        cue["queries"]["vi"] = args.query_vi
    if args.query_en is not None:
        cue["queries"]["en"] = args.query_en
    if args.max_duration is not None:
        cue["max_duration_s"] = args.max_duration
    if args.status:
        cue["status"] = args.status
    if args.add_asset:
        known = {a["id"] for a in store.load(args.episode, "assets", default=store.empty("assets", args.episode))["assets"]}
        if args.add_asset not in known:
            sys.exit(f"{args.add_asset} is not in data/assets.json; register it with studio.py asset first")
        if args.add_asset not in cue["asset_ids"]:
            cue["asset_ids"].append(args.add_asset)
        if cue["kind"] != "music":
            cue["status"] = "fulfilled"
    if cue["kind"] == "music":
        cue["status"] = "fulfilled" if cue["asset_ids"] else "manual"
    cue["updated_at"] = stamp
    store.save(args.episode, "sounds", doc)
    print(f"{cue['id']} ({cue['kind']}): {cue['status']}")


def cmd_search(args):
    sources = [s.strip() for s in args.sources.split(",") if s.strip()]
    for source in sources:
        if source not in SOURCES:
            sys.exit(f"Unknown source {source!r}; choose from {', '.join(SOURCES)}")
    cue = None
    if args.episode:
        doc = load(args.episode)
        cue = find_cue(doc, args.cue)
        if cue["kind"] == "music":
            sys.exit("Music is manual: no search/download (user decision 2026-11-28).")
    query_en = args.query or (cue["queries"]["en"] if cue else "")
    query_vi = args.query_vi or (cue["queries"]["vi"] if cue else "")
    max_duration = args.max_duration or (cue or {}).get("max_duration_s") or 300
    if not query_en and not query_vi:
        sys.exit("Give --query/--query-vi or set the cue's queries.")
    found = []
    for index, source in enumerate(sources):
        query = query_vi if source == "tiengdong" and query_vi else query_en
        if not query:
            continue
        if index:
            time.sleep(1)
        try:
            results = search_source(source, query, args.limit * 2)
        except (urllib.error.URLError, TimeoutError, ValueError, json.JSONDecodeError) as exc:
            print(f"[{source}] search failed: {exc}", file=sys.stderr)
            continue
        results = [r for r in results if to_seconds(r["duration_s"]) is None or to_seconds(r["duration_s"]) <= max_duration][:args.limit]
        print(f"\n[{source}] '{query}': {len(results)} result(s)")
        for item in results:
            item["query"] = query
            print(f"  - {item['title'][:70]} | {item['duration_s'] or '?'} s | {item['license_class']}: {item['license'][:40]} | {item['preview_url']}")
        found.extend(results)
    if not cue:
        return
    known = {c["download_url"] for c in cue["candidates"]}
    added = 0
    for item in found:
        if item["license_class"] == "reject" or item["download_url"] in known:
            continue
        added += 1
        cue["candidates"].append({
            "id": f"C{len(cue['candidates']) + 1:02d}", "source": item["source"], "title": item["title"],
            "duration_s": to_seconds(item["duration_s"]), "license": item["license"],
            "license_class": item["license_class"], "creator": item["creator"], "page_url": item["page_url"],
            "preview_url": item["preview_url"], "download_url": item["download_url"], "query": item["query"],
            "status": "candidate", "asset_id": None, "notes": item.get("notes", "")})
    if cue["status"] == "open" and cue["candidates"]:
        cue["status"] = "shortlisted"
    cue["updated_at"] = store.now()
    store.save(args.episode, "sounds", doc)
    print(f"\nAdded {added} candidate(s) to cue {cue['id']} (NC/ND results skipped).")


def cmd_select(args):
    if not ASSET_ID.match(args.asset_id):
        sys.exit("asset ID must look like SFX-ADD2-03 or AMB-INTRO-01")
    doc = load(args.episode)
    cue = find_cue(doc, args.cue)
    cand = next((c for c in cue["candidates"] if c["id"] == args.candidate), None)
    if not cand:
        sys.exit(f"{args.candidate} not in cue {cue['id']}")
    if cand["license_class"] == "reject":
        sys.exit("NC/ND license cannot be selected")
    expected = "SFX-" if cue["kind"] == "sfx" else "AMB-"
    if not args.asset_id.startswith(expected):
        sys.exit(f"cue kind {cue['kind']} needs an asset ID starting with {expected}")
    cand.update(status="selected", asset_id=args.asset_id, notes=args.note or cand["notes"])
    cue["status"], cue["updated_at"] = "selected", store.now()
    store.save(args.episode, "sounds", doc)
    print(f"{cue['id']} {cand['id']} -> {args.asset_id} (run fetch)")


def cmd_reject(args):
    doc = load(args.episode)
    cue = find_cue(doc, args.cue)
    for cand in cue["candidates"]:
        if cand["id"] in args.candidates:
            cand["status"], cand["notes"] = "rejected", args.note or cand["notes"]
    if args.gap:
        cue["status"] = "gap"
    cue["updated_at"] = store.now()
    store.save(args.episode, "sounds", doc)
    print(f"{cue['id']}: rejected {', '.join(args.candidates)}; cue {cue['status']}")


def cmd_fetch(args):
    doc = load(args.episode)
    queue = [(cue, cand) for cue in doc["cues"] for cand in cue["candidates"] if cand["status"] == "selected"]
    problems = [f"{cue['id']} {cand['id']}: URL not allowed for {cand['source']}" for cue, cand in queue
                if not valid_url(cand["source"], cand["download_url"])]
    if problems:
        sys.exit("\n".join(problems))
    if not queue:
        print("No selected candidates.")
        return
    for cue, cand in queue:
        print(f"{'[dry-run] ' if args.dry_run else ''}{cue['id']} {cand['id']} -> {cand['asset_id']} ({cand['source']}: {cand['title'][:60]})")
    if args.dry_run:
        return
    ep_dir = store.episode_dir(args.episode)
    failures = 0
    for index, (cue, cand) in enumerate(queue):
        if index:
            time.sleep(1)
        try:
            asset = download_one(cue, cand, ep_dir)
        except (urllib.error.URLError, TimeoutError, ValueError, OSError, json.JSONDecodeError) as exc:
            failures += 1
            cand["status"] = "failed"
            cand["notes"] = (cand["notes"] + f" | failed: {exc}").strip(" |")[:500]
            print(f"FAILED {cue['id']} {cand['id']}: {exc}", file=sys.stderr)
            store.save(args.episode, "sounds", doc)
            continue
        cand["status"] = "downloaded"
        if asset["id"] not in cue["asset_ids"]:
            cue["asset_ids"].append(asset["id"])
        cue["status"], cue["updated_at"] = "fulfilled", store.now()
        store.upsert_asset(args.episode, asset)
        store.save(args.episode, "sounds", doc)
        print(f"Saved {asset['path']}")
    print(f"\nDone: {len(queue) - failures} downloaded, {failures} failed.")
    print("The user listens to every file. 'downloaded' is not 'cleared'.")
    if failures:
        sys.exit(1)


RIGHTS = {
    "tiengdong": "unverified: site has no explicit license; check YouTube copyright checks at upload",
    "mixkit": "license text not machine-read; confirm Sound Effects Free License once in a browser",
    "commons": "per-file license recorded from Commons metadata; verify credit before release",
}


def download_one(cue, cand, ep_dir):
    asset_id = cand["asset_id"]
    kind = "sfx" if asset_id.startswith("SFX-") else "ambience"
    target_dir = ep_dir / "assets" / kind / "found"
    evidence_dir = ep_dir / "assets" / "license-evidence"
    if any(target_dir.glob(asset_id + ".*")):
        raise ValueError(f"{asset_id} already exists in {target_dir}; refusing to overwrite")
    url, note = cand["download_url"], ""
    if cand["source"] == "commons":
        url, note = commons_playable_url(url)
    if not valid_url(cand["source"], url):
        raise ValueError(f"Resolved URL not allowed: {url}")
    try:
        data, ctype = fetch_bytes(url, browser=cand["source"] != "commons")
    except urllib.error.HTTPError as exc:
        # Some Mixkit items serve no WAV (403); the preview MP3 is the file the user auditioned.
        prev = cand.get("preview_url") or ""
        if cand["source"] != "mixkit" or exc.code != 403 or not valid_url("mixkit", prev):
            raise
        url, note = prev, "Mixkit WAV returned 403; downloaded the preview MP3 the user auditioned"
        data, ctype = fetch_bytes(url, browser=True)
    ext = audio_extension(data)
    target_dir.mkdir(parents=True, exist_ok=True)
    audio_path = target_dir / f"{asset_id}{ext}"
    audio_path.write_bytes(data)
    evidence = None
    if cand["source"] == "commons":
        evidence_dir.mkdir(parents=True, exist_ok=True)
        path = evidence_dir / f"{asset_id}.commons.json"
        path.write_text(commons_license_evidence(cand["page_url"]), encoding="utf-8")
        evidence = store.rel(path)
    credit = {
        "tiengdong": "Download hiệu ứng âm thanh miễn phí: https://TiengDong.com",
        "mixkit": None,
        "commons": f"\"{cand['title']}\" by {cand['creator']}, {cand['license']}, via Wikimedia Commons",
    }[cand["source"]]
    sidecar = audio_path.with_suffix(".source.json")
    store.write_json(sidecar, {
        "asset_id": asset_id, "cue_id": cue["id"], "candidate_id": cand["id"], "title": cand["title"],
        "source": cand["source"], "source_page": cand["page_url"], "source_audio_url": url,
        "original_url": cand["download_url"], "conversion_note": note, "license": cand["license"],
        "license_class": cand["license_class"], "creator": cand["creator"], "credit_text": credit,
        "content_type": ctype, "size_bytes": len(data), "downloaded_at_utc": store.now(),
        "rights_status": RIGHTS[cand["source"]], "music": False})
    return {
        "id": asset_id, "type": kind, "origin": "found", "path": store.rel(audio_path), "sidecar": store.rel(sidecar),
        "parent_id": None, "request": {"kind": "sound", "id": cue["id"]},
        "source": {"site": cand["source"], "page_url": cand["page_url"], "file_url": url, "creator": cand["creator"]},
        "license": {"name": cand["license"], "class": cand["license_class"], "evidence": evidence or store.rel(sidecar),
                    "credit_text": credit},
        "tech": {"mime": ctype or None, "bytes": len(data), "sha256": store.file_sha256(audio_path),
                 "width": None, "height": None, "duration_s": cand["duration_s"]},
        "status": "downloaded", "uses": [{"scene_id": cue["scene_id"], "line_ids": cue["line_ids"], "note": cue["brief_vi"]}],
        "notes": "; ".join(x for x in (note, RIGHTS[cand["source"]]) if x)}


def cmd_list(args):
    for cue in load(args.episode)["cues"]:
        print(f"{cue['id']:<14} {cue['kind']:<8} {cue['status']:<11} scene {cue['scene_id'] or '-':<6} {cue['brief_vi'][:50]}")
        for cand in cue["candidates"]:
            print(f"    {cand['id']} {cand['status']:<10} {cand['source']:<9} {cand['license_class']:<11} "
                  f"{cand['duration_s'] or '?'} s  {cand['title'][:45]}  {cand['preview_url']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    c = sub.add_parser("cue")
    c.add_argument("--episode", required=True)
    c.add_argument("--id", required=True)
    c.add_argument("--kind", choices=["sfx", "ambience", "music"])
    c.add_argument("--scene-id", dest="scene_id")
    c.add_argument("--line-ids", dest="line_ids", nargs="*")
    c.add_argument("--brief-vi", dest="brief_vi")
    c.add_argument("--query-vi")
    c.add_argument("--query-en")
    c.add_argument("--max-duration", type=float)
    c.add_argument("--status", choices=["open", "shortlisted", "selected", "fulfilled", "gap", "manual"])
    c.add_argument("--notes")
    c.add_argument("--add-asset", help="link an asset already in data/assets.json (e.g. the user's music file)")
    s = sub.add_parser("search")
    s.add_argument("--episode", help="with --cue: store candidates in sounds.json")
    s.add_argument("--cue")
    s.add_argument("--query", help="English query (overrides the cue's)")
    s.add_argument("--query-vi", help="Vietnamese query for TiếngĐộng (overrides the cue's)")
    s.add_argument("--sources", default=",".join(SOURCES))
    s.add_argument("--limit", type=int, default=6)
    s.add_argument("--max-duration", type=float)
    x = sub.add_parser("select")
    x.add_argument("--episode", required=True)
    x.add_argument("--cue", required=True)
    x.add_argument("--candidate", required=True)
    x.add_argument("--asset-id", required=True)
    x.add_argument("--note")
    r = sub.add_parser("reject")
    r.add_argument("--episode", required=True)
    r.add_argument("--cue", required=True)
    r.add_argument("--candidates", nargs="+", required=True)
    r.add_argument("--note")
    r.add_argument("--gap", action="store_true", help="mark the cue as a gap (no usable source)")
    f = sub.add_parser("fetch")
    f.add_argument("--episode", required=True)
    f.add_argument("--dry-run", action="store_true")
    l = sub.add_parser("list")
    l.add_argument("--episode", required=True)
    args = parser.parse_args()
    if args.command == "search" and bool(args.episode) != bool(args.cue):
        sys.exit("--episode and --cue go together")
    try:
        {"cue": cmd_cue, "search": cmd_search, "select": cmd_select, "reject": cmd_reject,
         "fetch": cmd_fetch, "list": cmd_list}[args.command](args)
    except store.DataError as exc:
        sys.exit(f"ERROR: {exc}")


if __name__ == "__main__":
    main()
