#!/usr/bin/env python3
"""YouTube packaging, rights gate, schedule, upload handoff and upload record.

Data: production/SCP-XXXX/data/youtube.json (schema tools/studio/schemas/youtube.schema.json),
one record per video (V01...). Skills: .agents/skills/scp-youtube-packaging and
.agents/skills/scp-youtube-upload-handoff.

This tool NEVER uploads, schedules or publishes on YouTube and never calls a YouTube API.
Every status it writes is a local record: an assistant proposal, a decision the user
stated (quoted in user_said), or what the user reported having done.

  init      --episode E --video V01                    create the video record
  set       --episode E --video V01 --file pkg.json    update package fields (titles, pairs, description...)
  select    --pair P01 --user-said "..."               user picked a title+thumbnail pair
  thumbnail compose --pair P01 --base IMG-.. [--attempt N]  overlay text locally -> IMG-THUMB-<V>-<P> + 320x180 preview
  thumbnail qa --result pass|fail --note "..."         record the mobile-size check of the selected thumbnail
  settings  --made-for-kids yes|no --ai-disclosure yes|no (--user-said "..." | --proposed)
  risk      --assets A B --decision-vi ".." --user-said ".."   user accepts a licence risk (e.g. TiengDong)
  exclude   --asset ID --reason-vi ".." --user-said ".."       user confirms a registered asset is not in the video
  check     [--json]                                   read-only: assembled description, chapters, credit rules
  gate      [--render PATH]                            final gate against the exact export; writes gate
  approve-publication --user-said ".."                 user approves publishing THIS export (sha-bound)
  schedule  plan|record|list ...                       local publishing calendar (all projects)
  record-upload --url URL --user-said ".."             user reports the video is uploaded
  observe   --file metrics.json                        store a 24h/7d/28d Analytics snapshot
  handoff                                              write production/E/handoff/V01/ (index.html, ban-giao.txt, files)
  localize  --lang es --file loc.json [--status ready]  translated title/description for one language
                                                       (subtitles: tools/youtube/subtitles_tool.py)
  handoff-zip                                          pack handoff/V01/ into handoff/E-V01-handoff.zip (one file to send)
  report    --json                                     everything Studio needs (read-only)

Write commands accept --revision N (youtube.json revision the edit is based on).
"""
import argparse
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlparse
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "studio"))
import studio_store as store  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import subtitles_tool as subs  # noqa: E402

DESCRIPTION_LIMIT = 5000
TITLE_LIMIT = 100
TAGS_LIMIT = 500
PINNED_LIMIT = 10000
THUMB_MAX_BYTES = 2 * 1024 * 1024
DURATION_TOLERANCE_S = 1.0
DISPLAY_TZ = "Asia/Ho_Chi_Minh"
# Provisional cadence for an English, worldwide audience (no Analytics yet): 15:00 UTC =
# 10:00 New York, 15:00 London, 16:00 Berlin, 22:00 Viet Nam, on weekends. A test, not an optimum.
POLICY = {"slot_utc": "15:00", "weekdays": [5, 6], "min_gap_days": 3, "lead_days": 3}  # Sat/Sun: long-form viewing
GENERIC_CREATORS = {"scp wiki", "mixkit", "tiengdong.com", "pexels", "youtube audio library", "wikimedia commons"}
BEBAS = "/System/Library/PrivateFrameworks/FontServices.framework/Versions/A/Resources/Fonts/ApplicationSupport/BebasNeue.otf"
GUIDE_DIR = Path(__file__).resolve().parent / "upload-guide"
CAPCUT_ROOT = Path(os.path.expanduser("~/Movies/CapCut/User Data/Projects/com.lveditor.draft"))


class ToolError(store.DataError):
    pass


# ------------------------------------------------------------------ records

def decision(value=None, by=None, said=None):
    return {"value": value, "by": by, "user_said": said, "at": store.now() if by else None}


def empty_video(episode):
    return {
        "package": {
            "status": "empty",
            "source_work": {"title": episode, "authors": [], "url": "", "license": "CC BY-SA 3.0",
                            "license_url": "https://creativecommons.org/licenses/by-sa/3.0/"},
            "titles": [], "pairs": [], "description": "", "credits_block": "", "pinned_comment": None,
            "tags": [], "chapters": [], "thumbnail": {"asset_id": None, "mobile_qa": None},
            "creator_decisions_vi": [], "updated_at": None,
        },
        "upload_settings": {"made_for_kids": decision(), "ai_disclosure": decision(),
                            "language": "English", "category": "Entertainment", "captions": None},
        "rights": {"risk_acceptances": [], "exclusions": []},
        "gate": {"status": "not_run", "checked_at": None, "render": None, "checks": [], "description_chars": None},
        "publication_approval": {"status": "none", "video_sha256": None, "user_said": None, "at": None},
        "schedule": [],
        "upload": {"status": "waiting_upload", "youtube_url": None, "video_id": None, "recorded_at": None},
        "observations": [],
        "handoff": {"generated_at": None, "path": None, "ready": False, "problems_vi": []},
    }


def load_doc(episode, revision=None):
    doc = store.load(episode, "youtube", default=store.empty("youtube", episode))
    if revision is not None and (doc.get("revision") or 0) != revision:
        raise store.ConflictError(f"youtube is at revision {doc.get('revision') or 0}, edit was based on {revision}; reload")
    return doc


def video_of(doc, vid):
    if vid not in doc["videos"]:
        raise ToolError(f"{vid} chưa có trong youtube.json (chạy init)")
    return doc["videos"][vid]


def ep_dir(episode):
    return store.episode_dir(episode)


def rel(path):
    return store.rel(Path(path))


# ------------------------------------------------------------------ chapters + description

def read_spans(episode):
    path = ep_dir(episode) / "exports" / "spans.json"
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def fmt_ts(seconds, long_form):
    seconds = int(seconds)
    h, rest = divmod(seconds, 3600)
    m, s = divmod(rest, 60)
    return f"{h}:{m:02d}:{s:02d}" if long_form else f"{m}:{s:02d}"


def resolve_chapters(episode, vid, video):
    """[(seconds, label)], problems. Chapter times come only from spans.json (the builder's
    exact offsets) or from 'at:<s>' points the user verified; never from estimates."""
    chapters, problems = [], []
    spans = read_spans(episode)
    by_label = {s["label"]: s for s in (spans or {}).get("spans", [])} if spans and spans.get("video") == vid else {}
    for item in video["package"]["chapters"]:
        anchor = item["anchor"]
        if anchor == "start":
            at = 0.0
        elif anchor.startswith("at:"):
            try:
                at = float(anchor[3:])
            except ValueError:
                problems.append(f"Chương '{item['label']}': mốc {anchor} không hợp lệ")
                continue
        elif anchor in by_label:
            at = by_label[anchor]["start_s"]
        else:
            problems.append(f"Chương '{item['label']}': không thấy span {anchor} trong exports/spans.json của {vid}")
            continue
        chapters.append((round(at + item.get("offset_s", 0.0), 3), item["label"]))
    chapters.sort()
    if chapters:
        if chapters[0][0] != 0:
            problems.append("Chương đầu tiên phải ở 0:00")
        if len(chapters) < 3:
            problems.append("YouTube cần ít nhất 3 chương")
        for (a, la), (b, lb) in zip(chapters, chapters[1:]):
            if b - a < 10:
                problems.append(f"Chương '{la}' ngắn hơn 10 giây")
    return chapters, problems


def chapter_lines(chapters, total_s=None):
    # 0:00, 1:38, 54:39, 1:02:05: hours only where needed (YouTube reads mixed forms; first must be 0:00).
    return [f"{fmt_ts(at, at >= 3600)} {label}" for at, label in chapters]


def assemble_description(episode, vid, video):
    pkg = video["package"]
    spans = read_spans(episode) or {}
    total = next((s["duration_s"] for s in spans.get("spans", []) if s["label"] == vid), None)
    chapters, problems = resolve_chapters(episode, vid, video)
    parts = [pkg["description"].strip()]
    if chapters and not problems:
        parts.append("CHAPTERS\n" + "\n".join(chapter_lines(chapters, total)))
    if pkg["credits_block"].strip():
        parts.append(pkg["credits_block"].strip())
    return "\n\n".join(p for p in parts if p), chapters, problems


def assemble_localized(episode, vid, video, lang):
    """Translated description for one extra language: translated intro and chapter labels,
    same chapter times, then one translated heading line and the English credits block
    verbatim (licence attribution is not translated)."""
    loc = (video.get("localizations") or {}).get(lang)
    if not loc:
        raise ToolError(f"chưa có bản {lang}")
    spans = read_spans(episode) or {}
    total = next((s["duration_s"] for s in spans.get("spans", []) if s["label"] == vid), None)
    chapters, problems = resolve_chapters(episode, vid, video)
    problems = list(problems)
    parts = [loc["description_intro"].strip()]
    if chapters and not problems:
        labels = loc["chapter_labels"]
        if len(labels) != len(chapters):
            problems.append(f"{len(labels)} tên chương dịch, bản English có {len(chapters)}")
        else:
            parts.append(loc["chapters_heading"].strip() + "\n" + "\n".join(chapter_lines([(at, lab) for (at, _), lab in zip(chapters, labels)], total)))
    credits = video["package"]["credits_block"].strip()
    if credits:
        parts.append(loc["credits_heading"].strip() + "\n\n" + credits)
    return "\n\n".join(p for p in parts if p), problems


def localization_report(episode, vid, video):
    out = []
    for lang, loc in sorted((video.get("localizations") or {}).items()):
        desc, problems = assemble_localized(episode, vid, video, lang)
        sub = subs.check(episode, vid, lang)
        problems += [f"phụ đề: {p}" for p in sub["problems"]]
        if len(loc["title"]) > TITLE_LIMIT or re.search(r"[<>]", loc["title"]):
            problems.append(f"title {len(loc['title'])}/{TITLE_LIMIT} ký tự hoặc có < >")
        if len(desc) > DESCRIPTION_LIMIT:
            problems.append(f"mô tả {len(desc)}/{DESCRIPTION_LIMIT} ký tự")
        if re.search(r"[<>]", desc):
            problems.append("mô tả có ký tự < >")
        warnings = [f"phụ đề: {w}" for w in sub["warnings"]]
        if loc["status"] != "ready":
            warnings.append("bản dịch còn ở draft")
        name_en, name_vi = subs.LANGS.get(lang, (lang, lang))
        out.append({"lang": lang, "youtube_name": name_en, "name_vi": name_vi, "title": loc["title"],
                    "description": desc, "description_chars": len(desc), "status": loc["status"],
                    "subtitle": sub, "problems": problems, "warnings": warnings,
                    "check": "fail" if problems else ("warn" if warnings else "pass")})
    return out


# ------------------------------------------------------------------ which assets are in the video

def builder_sources(episode):
    num = re.sub(r"[^0-9a-z]", "", episode.lower())
    folder = store.REPO / "tools" / "capcut"
    files = sorted(folder.glob(f"{num}_*.py"))
    return [f for f in files + [folder / "cards.py", folder / "rednote.py"] if f.is_file()]


SHA_CACHE = store.REPO / ".cache" / "youtube-media-sha.json"
_DETECT_MEMO = {}


def cached_sha(path, cache):
    """sha256 of a draft media file, reused while its size and mtime are unchanged
    (hashing every CapCut media file on each Studio refresh took ~10 s)."""
    st = path.stat()
    key = str(path)
    stamp = [st.st_size, st.st_mtime_ns]
    hit = cache.get(key)
    if hit and hit[:2] == stamp:
        return hit[2]
    sha = store.file_sha256(path)
    cache[key] = stamp + [sha]
    return sha


def detect_assets(episode, assets, spans):
    memo_key = (episode, json.dumps(spans or {}, sort_keys=True, default=str)[:4096], len(assets))
    if memo_key in _DETECT_MEMO:
        return _DETECT_MEMO[memo_key]
    found = _detect_assets(episode, assets, spans)
    _DETECT_MEMO[memo_key] = found
    return found


def _detect_assets(episode, assets, spans):
    """asset_id -> evidence list. Builder code naming an asset id or file, or a draft media
    file with the same bytes / id-prefixed name. Evidence only: absence is reported, not trusted."""
    found = {}
    ids = sorted((a["id"] for a in assets), key=len, reverse=True)
    if not ids:
        return found
    code = "\n".join(f.read_text(encoding="utf-8", errors="ignore") for f in builder_sources(episode))
    id_re = re.compile(r"(?<![A-Za-z0-9-])(" + "|".join(map(re.escape, ids)) + r")(?![A-Za-z0-9])")
    for match in set(id_re.findall(code)):
        found.setdefault(match, []).append("builder")
    for a in assets:
        name = Path(a.get("path") or "").name
        if name and name in code:
            found.setdefault(a["id"], []).append("builder-file")
    draft = (spans or {}).get("draft")
    media = CAPCUT_ROOT / draft / "media" if draft else None
    if media and media.is_dir():
        by_sha = {a["tech"].get("sha256"): a["id"] for a in assets if (a.get("tech") or {}).get("sha256")}
        try:
            cache = json.loads(SHA_CACHE.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            cache = {}
        before = len(json.dumps(cache))
        for root, _, files in os.walk(media):
            for f in files:
                path = Path(root) / f
                hit = by_sha.get(cached_sha(path, cache))
                if not hit:
                    stem = path.stem
                    hit = next((i for i in ids if stem == i or re.match(re.escape(i) + r"[-._]", stem)), None)
                if hit:
                    found.setdefault(hit, []).append(f"draft:{draft}")
        if len(json.dumps(cache)) != before or not SHA_CACHE.exists():
            SHA_CACHE.parent.mkdir(parents=True, exist_ok=True)
            tmp = SHA_CACHE.with_suffix(".tmp")
            tmp.write_text(json.dumps(cache), encoding="utf-8")
            os.replace(tmp, SHA_CACHE)
    return found


def assets_in_video(episode, video, spans=None):
    """Assets to credit: every registered, kept asset with a use in the episode or detected
    in the build (over-crediting is safe), minus user-confirmed exclusions, plus every parent
    of an included derived asset."""
    assets = store.load(episode, "assets", default=store.empty("assets", episode))["assets"]
    by_id = {a["id"]: a for a in assets}
    spans = spans if spans is not None else read_spans(episode)
    detected = detect_assets(episode, assets, spans)
    excluded = {e["asset_id"] for e in video["rights"]["exclusions"]}
    out = {}
    for a in assets:
        if a["status"] in {"rejected", "candidate", "missing"} or a["id"] in excluded:
            continue
        if a["uses"] or a["id"] in detected:
            out[a["id"]] = {"asset": a, "evidence": detected.get(a["id"], []), "via": None}
    for aid in list(out):
        parent = out[aid]["asset"].get("parent_id")
        while parent and parent in by_id and parent not in out and parent not in excluded:
            out[parent] = {"asset": by_id[parent], "evidence": detected.get(parent, []), "via": aid}
            parent = by_id[parent].get("parent_id")
    return out, by_id


# ------------------------------------------------------------------ credit rules

def creator_names(asset, by_id):
    a = asset
    while a and not (a.get("source") or {}).get("creator") and a.get("parent_id"):
        a = by_id.get(a["parent_id"])
    raw = ((a or {}).get("source") or {}).get("creator") or ""
    raw = re.sub(r"\([^)]*\)", "", raw).replace("et al.", "")
    names = [n.strip(" .") for n in re.split(r",| and |&|/", raw) if n.strip(" .")]
    return [n for n in names if n.lower() not in GENERIC_CREATORS]


def page_refs(asset, by_id):
    """Wiki page ids (e.g. scp-5382) an asset with only a generic creator ('SCP Wiki') can be credited by."""
    a = asset
    while a:
        text = " ".join(filter(None, [(a.get("license") or {}).get("credit_text"), (a.get("source") or {}).get("page_url"),
                                      (a.get("source") or {}).get("creator")]))
        refs = [r.lower() for r in re.findall(r"\b(scp-\d{3,4})\b", text, re.I)]
        if refs:
            return refs
        a = by_id.get(a.get("parent_id")) if a.get("parent_id") else None
    return []


def license_kind(asset, by_id):
    a = asset
    lic = (a.get("license") or {})
    name = (lic.get("name") or "")
    if (not name or name.lower().startswith("như ")) and a.get("parent_id") in by_id:
        return license_kind(by_id[a["parent_id"]], by_id)
    site = ((a.get("source") or {}).get("site") or "").lower()
    if lic.get("class") == "generated" or a.get("origin") == "generated":
        return "generated"
    if "BY-SA" in name.upper() or lic.get("class") == "sharealike":
        return "by-sa"
    if re.search(r"CC BY \d", name.upper()):
        return "by"
    if lic.get("class") == "unverified" or "tiengdong" in site or "tiengdong" in name.lower():
        return "site-credit"
    return "free"


def short_license(asset, by_id):
    name = ((asset.get("license") or {}).get("name") or "")
    if (not name or name.lower().startswith("như ") or "adaptation" in name) and asset.get("parent_id") in by_id:
        return short_license(by_id[asset["parent_id"]], by_id)
    m = re.search(r"CC BY(?:-SA)? \d\.\d", name.upper())
    return m.group(0) if m else None


def credit_checks(episode, vid, video, included, by_id):
    block = video["package"]["credits_block"]
    low = block.lower()
    checks = []
    sw = video["package"]["source_work"]
    missing = [x for x in [sw["url"], sw["license"], sw["license_url"], *sw["authors"]] if x and x.lower() not in low]
    if not sw["url"] or not sw["authors"]:
        checks.append({"id": "source-work", "status": "fail", "detail_vi": "Chưa khai báo bài gốc (tác giả, URL) trong package.source_work"})
    elif missing:
        checks.append({"id": "source-work", "status": "fail", "detail_vi": "Khối credit thiếu: " + ", ".join(missing)})
    else:
        checks.append({"id": "source-work", "status": "pass", "detail_vi": f"Bài gốc: {', '.join(sw['authors'])}, {sw['license']}, có link bài và link license"})
    if "released under cc by-sa" not in low:
        checks.append({"id": "share-alike", "status": "fail", "detail_vi": "Thiếu dòng share-alike (bản chuyển thể phát hành theo CC BY-SA)"})
    else:
        checks.append({"id": "share-alike", "status": "pass", "detail_vi": "Có dòng share-alike"})
    cast = store.load(episode, "voice_cast", default={}) or {}
    if cast.get("roles"):
        ok = re.search(r"synthetic|ai[- ]generated voice|ai voice|text-to-speech", low)
        checks.append({"id": "synthetic-voice", "status": "pass" if ok else "fail",
                       "detail_vi": "Có dòng giọng đọc tổng hợp (AI)" if ok else "Thiếu dòng cho biết giọng đọc là giọng tổng hợp (AI)"})
    gen = sorted(i for i, x in included.items() if license_kind(x["asset"], by_id) == "generated")
    if gen:
        ok = "ai-generated" in low or "ai generated" in low
        checks.append({"id": "ai-illustrations", "status": "pass" if ok else "fail", "asset_ids": gen,
                       "detail_vi": f"{len(gen)} ảnh AI; " + ("đã có câu khai báo ảnh minh hoạ AI" if ok else "thiếu câu 'Some illustrations are AI-generated…'")})
    accepted = {aid for r in video["rights"]["risk_acceptances"] for aid in r["asset_ids"]}
    attribution_fail, data_gap, unverified, site_missing, not_cleared = [], [], [], [], []
    for aid, item in sorted(included.items()):
        a = item["asset"]
        kind = license_kind(a, by_id)
        if kind in {"by-sa", "by"}:
            names = creator_names(a, by_id)
            refs = page_refs(a, by_id)
            if not names and refs:
                if not any(r in low for r in refs):
                    attribution_fail.append(f"{aid} (nguồn {refs[0]})")
            elif not names:
                data_gap.append(aid)
            elif any(n.lower() not in low for n in names):
                attribution_fail.append(f"{aid} ({', '.join(n for n in names if n.lower() not in low)})")
            lic = short_license(a, by_id)
            if lic and lic.lower() not in low:
                attribution_fail.append(f"{aid} (license {lic})")
        if kind == "site-credit":
            if (a.get("license") or {}).get("class") == "unverified" and aid not in accepted:
                unverified.append(aid)
            if "tiengdong" not in low:
                site_missing.append(aid)
        if a["origin"] == "found" and a["status"] not in {"cleared"} and kind != "site-credit":
            not_cleared.append(aid)
    checks.append({"id": "attribution", "status": "fail" if attribution_fail else "pass",
                   "asset_ids": [x.split(" ")[0] for x in attribution_fail],
                   "detail_vi": ("Khối credit thiếu tác giả/license của: " + "; ".join(attribution_fail)) if attribution_fail
                   else "Mọi asset CC BY/CC BY-SA có tên tác giả và license trong khối credit"})
    if data_gap:
        checks.append({"id": "attribution-data", "status": "fail", "asset_ids": data_gap,
                       "detail_vi": "assets.json thiếu tác giả (source.creator) cho asset CC BY/BY-SA: " + ", ".join(data_gap)})
    checks.append({"id": "unverified-licence", "status": "needs_creator" if unverified else "pass", "asset_ids": unverified,
                   "detail_vi": ("Asset không có license rõ ràng, chưa được user chấp nhận rủi ro: " + ", ".join(unverified)) if unverified
                   else "Mọi asset license chưa rõ đã được user chấp nhận rủi ro (ghi trong rights.risk_acceptances)"})
    if site_missing:
        checks.append({"id": "site-credit", "status": "warn", "asset_ids": site_missing,
                       "detail_vi": "TiengDong.com đề nghị ghi nguồn; khối credit chưa nhắc tới"})
    if not_cleared:
        checks.append({"id": "rights-cleared", "status": "warn", "asset_ids": not_cleared,
                       "detail_vi": f"{len(not_cleared)} asset tìm được chưa ở trạng thái cleared (xác nhận quyền ở Studio → Assets)"})
    undetected = sorted(i for i, x in included.items() if not x["evidence"] and not x["via"])
    if undetected:
        checks.append({"id": "not-detected", "status": "warn", "asset_ids": undetected,
                       "detail_vi": "Có trong assets.json (có uses) nhưng không thấy trong builder/draft; vẫn được tính credit. "
                                    "Nếu chắc chắn không có trong video, ghi exclude."})
    return checks


def text_checks(vid, video, description):
    pkg = video["package"]
    checks = []
    n = len(description)
    checks.append({"id": "description-length", "status": "fail" if n > DESCRIPTION_LIMIT else "pass",
                   "detail_vi": f"Mô tả (kèm chương + credit) {n}/{DESCRIPTION_LIMIT} ký tự"})
    bad = [s for s in ("<", ">") if s in description]
    if bad:
        checks.append({"id": "description-chars", "status": "fail", "detail_vi": "YouTube không nhận ký tự < > trong mô tả"})
    if re.search(r"\b(TODO|TBD)\b|\[(LINK|URL|PLACEHOLDER)[^\]]*\]|\{\{", description):
        checks.append({"id": "placeholders", "status": "fail", "detail_vi": "Mô tả còn chỗ giữ chỗ (TODO/TBD/[LINK]…)"})
    title = next((t for t in pkg["titles"] if t["status"] == "selected"), None)
    if not title:
        checks.append({"id": "title", "status": "needs_creator", "detail_vi": "Chưa chọn cặp title + thumbnail"})
    else:
        ok = len(title["text"]) <= TITLE_LIMIT and not re.search(r"[<>]", title["text"])
        checks.append({"id": "title", "status": "pass" if ok else "fail",
                       "detail_vi": f"Title {len(title['text'])}/{TITLE_LIMIT} ký tự" + ("" if ok else ", quá dài hoặc có < >")})
    tags_len = sum(len(t) + (2 if " " in t else 0) for t in pkg["tags"]) + max(len(pkg["tags"]) - 1, 0)
    checks.append({"id": "tags", "status": "fail" if tags_len > TAGS_LIMIT else ("pass" if pkg["tags"] else "warn"),
                   "detail_vi": f"Tags {tags_len}/{TAGS_LIMIT} ký tự, {len(pkg['tags'])} thẻ"})
    if pkg["pinned_comment"] and len(pkg["pinned_comment"]) > PINNED_LIMIT:
        checks.append({"id": "pinned", "status": "fail", "detail_vi": "Bình luận ghim quá 10.000 ký tự"})
    return checks


# ------------------------------------------------------------------ media facts

def probe(path):
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height,codec_type",
                              "-of", "json", str(path)], capture_output=True, text=True, timeout=60).stdout
        data = json.loads(out)
    except (OSError, ValueError, subprocess.SubprocessError):
        return None, None, None
    video = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), {})
    dur = data.get("format", {}).get("duration")
    return (float(dur) if dur else None), video.get("width"), video.get("height")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def srt_facts(path):
    text = Path(path).read_text(encoding="utf-8", errors="ignore")
    times = re.findall(r"(\d{2}):(\d{2}):(\d{2}),(\d{3}) --> (\d{2}):(\d{2}):(\d{2}),(\d{3})", text)
    if not times:
        return 0, None
    h, m, s, ms = map(int, times[-1][4:])
    return len(times), h * 3600 + m * 60 + s + ms / 1000


THUMB_DRAFTS = "capcut/thumbnail-drafts"


def thumbnail_candidates(episode, vid, video):
    """Everything a person can look at per pair, for Studio: local mock-ups in
    production/E/capcut/thumbnail-drafts/<VID>-<PAIR>-*.jpg|png (not assets, not credited),
    the AI layer requests with their latest attempt, and composed IMG-THUMB-<VID>-<PAIR> assets."""
    folder = store.REPO / "production" / episode / THUMB_DRAFTS
    reqs = {r["id"]: r for r in store.load(episode, "images", default=store.empty("images", episode)).get("requests", [])}
    assets = store.load(episode, "assets", default=store.empty("assets", episode))["assets"]
    out = []
    for pair in video["package"]["pairs"]:
        items = []
        if folder.is_dir():
            for f in sorted(folder.glob(f"{vid}-{pair['id']}-*")):
                if f.suffix.lower() in {".jpg", ".jpeg", ".png"} and not f.stem.endswith("_320"):
                    small = f.with_name(f.stem + "_320" + f.suffix)
                    items.append({"kind": "mock", "label": f.stem, "status": "mock",
                                  "path": str(f.relative_to(store.REPO)),
                                  "small_path": str(small.relative_to(store.REPO)) if small.is_file() else None,
                                  "note_vi": "Ảnh làm mẫu ghép local, chưa phải thumbnail chính thức"})
        for rid in pair["image_request_ids"]:
            r = reqs.get(rid)
            if not r:
                items.append({"kind": "layer", "label": rid, "status": "missing", "path": None, "small_path": None,
                              "note_vi": "Không có request này trong images.json"})
                continue
            last = r["attempts"][-1] if r.get("attempts") else None
            items.append({"kind": "layer", "label": rid, "status": r["status"],
                          "path": last["file"] if last and last.get("file") else None, "small_path": None,
                          "note_vi": r.get("purpose_vi") or "", "prompt": r.get("prompt") or ""})
        for a in assets:
            if a["id"].startswith(f"IMG-THUMB-{vid}-{pair['id']}") and a.get("path"):
                items.append({"kind": "composed", "label": a["id"], "status": a["status"], "path": a["path"],
                              "small_path": None, "note_vi": "Thumbnail đã ghép chữ (asset)"})
        out.append({"pair": pair["id"], "items": items})
    return out


def thumbnail_facts(episode, video):
    aid = video["package"]["thumbnail"]["asset_id"]
    if not aid:
        return None, ["Chưa có thumbnail được chọn"]
    assets = {a["id"]: a for a in store.load(episode, "assets", default=store.empty("assets", episode))["assets"]}
    a = assets.get(aid)
    if not a or not a.get("path") or not (store.REPO / a["path"]).is_file():
        return None, [f"Thumbnail {aid} không có file"]
    path = store.REPO / a["path"]
    problems = []
    try:
        from PIL import Image
        with Image.open(path) as im:
            w, h = im.size
    except Exception:  # noqa: BLE001
        return None, [f"Không đọc được ảnh {a['path']}"]
    if w < 1280 or h < 720:
        problems.append(f"Thumbnail {w}×{h}, cần tối thiểu 1280×720")
    if abs(w / h - 16 / 9) > 0.01:
        problems.append(f"Thumbnail {w}×{h} không phải 16:9")
    size = path.stat().st_size
    if size > THUMB_MAX_BYTES:
        problems.append(f"Thumbnail {size} byte, YouTube giới hạn 2 MB")
    if path.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
        problems.append("Thumbnail nên là JPG hoặc PNG")
    return {"asset_id": aid, "path": a["path"], "width": w, "height": h, "bytes": size}, problems


def default_render(episode, vid, video=None):
    """The export to check: the one the gate was run on (--render), else the conventional
    exports/<VID>.production.mp4. The file name the user exported keeps its extension
    (.mp4 or .mov, both accepted by YouTube)."""
    gated = ((video or {}).get("gate") or {}).get("render") or {}
    if gated.get("path"):
        path = store.REPO / gated["path"]
        if path.is_file():
            return path
    return ep_dir(episode) / "exports" / f"{vid}.production.mp4"


# ------------------------------------------------------------------ reports

def build_report(episode, vid, video, render=None, hash_render=False):
    spans = read_spans(episode)
    description, chapters, chapter_problems = assemble_description(episode, vid, video)
    included, by_id = assets_in_video(episode, video, spans)
    checks = []
    checks.append({"id": "chapters", "status": "fail" if chapter_problems else ("pass" if chapters else "warn"),
                   "detail_vi": "; ".join(chapter_problems) if chapter_problems
                   else (f"{len(chapters)} chương lấy từ exports/spans.json" if chapters else "Chưa có chương (không bắt buộc)")})
    checks += text_checks(vid, video, description)
    checks += credit_checks(episode, vid, video, included, by_id)
    # render binding
    render_info = None
    path = Path(render) if render else default_render(episode, vid, video)
    if not path.is_absolute():
        path = store.REPO / path
    expected = next((s["duration_s"] for s in (spans or {}).get("spans", []) if s["label"] == vid), None)
    if spans and spans.get("video") != vid:
        expected = None
    if path.is_file():
        dur, w, h = probe(path)
        render_info = {"path": rel(path), "sha256": sha256_file(path) if hash_render else (video["gate"].get("render") or {}).get("sha256", ""),
                       "bytes": path.stat().st_size, "duration_s": round(dur, 3) if dur else None,
                       "draft": (spans or {}).get("draft"), "expected_duration_s": expected, "width": w, "height": h}
        if dur is None:
            checks.append({"id": "render", "status": "fail", "detail_vi": f"ffprobe không đọc được {rel(path)}"})
        elif expected is None:
            checks.append({"id": "render", "status": "needs_creator",
                           "detail_vi": f"Không có spans.json của {vid} để đối chiếu thời lượng {dur:.2f} s"})
        elif abs(dur - expected) > DURATION_TOLERANCE_S:
            checks.append({"id": "render", "status": "fail",
                           "detail_vi": f"Export dài {dur:.2f} s, draft {render_info['draft']} dài {expected:.2f} s: không khớp bản dựng hiện hành"})
        else:
            checks.append({"id": "render", "status": "pass",
                           "detail_vi": f"{rel(path)} {dur:.2f} s khớp draft {render_info['draft']} ({expected:.2f} s), {w}×{h}"})
        if w and h and (w, h) != (1920, 1080):
            checks.append({"id": "render-size", "status": "warn", "detail_vi": f"Export {w}×{h} (dự kiến 1920×1080)"})
    else:
        checks.append({"id": "render", "status": "fail",
                       "detail_vi": f"Chưa có export {rel(path)} (xuất từ CapCut vào exports/ với đúng tên này)"})
    srt = ep_dir(episode) / "subtitles" / f"{vid}.en.srt"
    if srt.is_file():
        count, last = srt_facts(srt)
        dur = (render_info or {}).get("duration_s")
        bad = dur is not None and last is not None and last > dur + 0.5
        checks.append({"id": "subtitles", "status": "fail" if bad else "pass",
                       "detail_vi": f"{rel(srt)}: {count} cue, cue cuối kết thúc {last or 0:.2f} s" + (", vượt độ dài video" if bad else "")})
    else:
        checks.append({"id": "subtitles", "status": "warn", "detail_vi": f"Không có {rel(srt)}"})
    thumb, thumb_problems = thumbnail_facts(episode, video)
    qa = video["package"]["thumbnail"]["mobile_qa"]
    if thumb_problems:
        checks.append({"id": "thumbnail", "status": "needs_creator" if not thumb else "fail", "detail_vi": "; ".join(thumb_problems)})
    elif not qa or qa["result"] != "pass":
        checks.append({"id": "thumbnail", "status": "needs_creator", "detail_vi": f"{thumb['path']}: chưa có kiểm tra cỡ 320×180 đạt"})
    else:
        checks.append({"id": "thumbnail", "status": "pass", "detail_vi": f"{thumb['path']} {thumb['width']}×{thumb['height']}, kiểm cỡ nhỏ đạt"})
    us = video["upload_settings"]
    for key, label in (("made_for_kids", "Dành cho trẻ em"), ("ai_disclosure", "Khai báo nội dung AI")):
        d = us[key]
        ok = d["by"] == "user" and d["value"] is not None
        checks.append({"id": key, "status": "pass" if ok else "needs_creator",
                       "detail_vi": f"{label}: " + (("Có" if d["value"] else "Không") + " (user chốt)" if ok
                                                     else "chưa được user chốt" + (f" (đề xuất: {'Có' if d['value'] else 'Không'})" if d["value"] is not None else ""))})
    locs = localization_report(episode, vid, video)
    for loc in locs:
        checks.append({"id": f"lang-{loc['lang']}", "status": loc["check"],
                       "detail_vi": f"{loc['name_vi']}: title + mô tả {loc['description_chars']}/{DESCRIPTION_LIMIT} ký tự, phụ đề {loc['subtitle']['cues']} cue"
                                    + ("" if not (loc["problems"] + loc["warnings"]) else " — " + "; ".join(loc["problems"] + loc["warnings"]))})
    statuses = {c["status"] for c in checks}
    status = "blocked" if "fail" in statuses else ("needs_creator" if "needs_creator" in statuses else "ready_for_publish_approval")
    return {
        "video": vid, "status": status, "checks": checks, "render": render_info,
        "description": description, "description_chars": len(description),
        "chapters": [{"at_s": at, "label": label} for at, label in chapters],
        "credits": [{"asset_id": aid, "type": x["asset"]["type"], "origin": x["asset"]["origin"],
                     "status": x["asset"]["status"], "license": (x["asset"].get("license") or {}).get("name"),
                     "license_class": (x["asset"].get("license") or {}).get("class"),
                     "kind": license_kind(x["asset"], by_id), "creators": creator_names(x["asset"], by_id),
                     "evidence": x["evidence"], "via": x["via"]} for aid, x in sorted(included.items())],
        "thumbnail": thumb,
        "thumbnail_candidates": thumbnail_candidates(episode, vid, video),
        "localizations": locs,
    }


# ------------------------------------------------------------------ schedule

def all_schedule_entries():
    out = []
    for folder in sorted((store.REPO / "production").glob("SCP-*/data/youtube.json")):
        episode = folder.parent.parent.name
        try:
            doc = json.loads(folder.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for vid, video in doc.get("videos", {}).items():
            for entry in video.get("schedule", []):
                out.append((episode, vid, entry))
    return out


def active_entry(video):
    return next((e for e in reversed(video["schedule"]) if e["status"] != "cancelled"), None)


def parse_at(text):
    return datetime.fromisoformat(text)


def next_slot(start, taken, policy=POLICY):
    hh, mm = map(int, policy["slot_utc"].split(":"))
    day = start
    for _ in range(120):
        if day.weekday() in policy["weekdays"]:
            at = datetime.combine(day, time(hh, mm), tzinfo=timezone.utc)
            if all(abs((at - t).total_seconds()) >= policy["min_gap_days"] * 86400 for t in taken):
                return at
        day += timedelta(days=1)
    raise ToolError("không tìm được khung giờ trống trong 120 ngày")


def schedule_label(entry):
    if not entry:
        return "Chưa có lịch"
    at = parse_at(entry["publish_at"])
    local = at.astimezone(ZoneInfo(DISPLAY_TZ))
    utc = at.astimezone(timezone.utc)
    return (f"{local:%d/%m/%Y} lúc {local:%H:%M} giờ Việt Nam (UTC+07:00) "
            f"= {utc:%H:%M} UTC = {at.astimezone(ZoneInfo('America/New_York')):%H:%M} New York "
            f"= {at.astimezone(ZoneInfo('Europe/London')):%H:%M} London")


# ------------------------------------------------------------------ handoff

def handoff_payload(episode, vid, video):
    report = build_report(episode, vid, video)
    title = next((t["text"] for t in video["package"]["titles"] if t["status"] == "selected"), "")
    entry = active_entry(video)
    problems = [c["detail_vi"] for c in report["checks"] if c["status"] in {"fail", "needs_creator"}]
    gate = video["gate"]
    if gate["status"] != "ready_for_publish_approval":
        problems.append(f"Final gate đã ghi: {gate['status']} (chạy youtube_tool.py gate sau khi export)")
    pa = video["publication_approval"]
    if pa["status"] != "approved" or pa["video_sha256"] != (gate.get("render") or {}).get("sha256"):
        problems.append("Chờ user duyệt đăng đúng bản export đã gate (approve-publication)")
    if not entry:
        problems.append("Chưa có ngày giờ đăng dự kiến")
    elif parse_at(entry["publish_at"]) < datetime.now(timezone.utc) and entry["status"] in {"proposed", "confirmed"}:
        problems.append("Ngày đăng đã qua: cần điều phối lại lịch, không tự dời")
    if not video["package"]["tags"]:
        problems.append("Chưa có tags")
    return report, title, entry, problems


def recipient_fields(video, report, title, entry):
    us = video["upload_settings"]
    yesno = lambda d, yes, no: (yes if d["value"] else no) if d["by"] == "user" and d["value"] is not None else "CHƯA XÁC NHẬN — hỏi chủ kênh"
    fields = [
        ("Ngày giờ đăng dự kiến", schedule_label(entry) + ("" if entry and entry["status"] in {"confirmed", "scheduled"} else " (đề xuất, chưa chốt)")),
        ("Tiêu đề", title),
        ("Mô tả — copy vào YouTube", report["description"]),
        ("Thẻ (Tags) — copy vào ô Thẻ", ", ".join(video["package"]["tags"])),
        ("Dành cho trẻ em", yesno(us["made_for_kids"], "Có", "Không, video này không dành cho trẻ em")),
        ("Sử dụng AI (Altered or synthetic content)", yesno(us["ai_disclosure"], "Có", "Không")),
        ("Ngôn ngữ video", us["language"]),
    ]
    if video["package"]["pinned_comment"]:
        fields.append(("Bình luận ghim (đăng sau khi video lên, rồi ghim)", video["package"]["pinned_comment"]))
    return fields


def upload_steps(video, entry, files):
    us = video["upload_settings"]
    kids = us["made_for_kids"]
    ai = us["ai_disclosure"]
    confirmed = entry and entry["status"] in {"confirmed", "scheduled"}
    steps = [
        f"YouTube Studio → Tạo → Tải video lên: chọn file {files['video']}. Mục Hình thu nhỏ: tải {files['thumbnail']}.",
        "Chi tiết: dán Tiêu đề và Mô tả ở trên. Mô tả đã gồm các chương có mốc giờ đã kiểm và toàn bộ credit bắt buộc: không xoá, không rút gọn phần credit.",
        "Đối tượng người xem: chọn " + ("“Không, nội dung này không dành cho trẻ em”" if kids["value"] is False and kids["by"] == "user"
                                        else "“Có, nội dung này dành cho trẻ em”" if kids["value"] and kids["by"] == "user"
                                        else "— chưa xác nhận, hỏi chủ kênh") + ". Đây không phải giới hạn độ tuổi 18+.",
        "Hiện thêm → Thuộc tính / Sử dụng AI: chọn " + (("“Có”" if ai["value"] else "“Không”") if ai["by"] == "user" and ai["value"] is not None
                                                        else "— chưa xác nhận, hỏi chủ kênh") + ".",
        "Hiện thêm → Thẻ: dán danh sách thẻ vào ô Thẻ, không dán vào mô tả.",
        "Hiện thêm → Ngôn ngữ video: English. Sau khi tải lên: Phụ đề → Thêm ngôn ngữ English → Tải tệp lên → “Có thời gian” → chọn " + files["srt"] + ".",
        "Danh mục: Entertainment. Kiếm tiền: bật theo cài đặt kênh. Nếu YouTube báo khiếu nại bản quyền (Content ID), chụp màn hình gửi chủ kênh, không tự xử lý.",
        (f"Hiển thị → Lên lịch: chọn {schedule_label(entry)}. Kiểm tra múi giờ rồi bấm Lên lịch." if confirmed
         else f"Lịch dự kiến: {schedule_label(entry)}. Lịch chưa được chủ kênh chốt: lưu ở chế độ Riêng tư, chỉ Lên lịch khi chủ kênh xác nhận."),
        "Sau khi lưu: gửi lại cho chủ kênh link video (dạng https://youtu.be/…) để ghi nhận.",
    ]
    if video["package"]["pinned_comment"]:
        steps.append("Khi video đã công khai: đăng nội dung ô “Bình luận ghim” bằng tài khoản kênh rồi chọn Ghim.")
    return steps


def guide_figures():
    items = [("tags", "1. Điền Thẻ (từ khoá) và Ngôn ngữ video",
              "Dán ô “Thẻ (Tags)” vào ô Thêm thẻ. Ngôn ngữ video chọn English."),
             ("ai", "2. Sử dụng AI", "Làm theo ô “Sử dụng AI” của video ở trên; lựa chọn trong ảnh chỉ là ví dụ."),
             ("audience", "3. Đối tượng người xem", "Làm theo ô “Dành cho trẻ em” ở trên. Không phải giới hạn độ tuổi 18+.")]
    out = []
    import base64
    for name, title, caption in items:
        path = GUIDE_DIR / f"{name}.png"
        if path.is_file():
            data = base64.b64encode(path.read_bytes()).decode()
            out.append(f'<figure><figcaption><h3>{html.escape(title)}</h3><p>{html.escape(caption)}</p></figcaption>'
                       f'<img src="data:image/png;base64,{data}" alt="{html.escape(title)}"></figure>')
    return "\n".join(out)


def handoff_html(episode, vid, title, fields, steps, problems, files):
    esc = html.escape
    field = lambda label, value: (f'<section><h3>{esc(label)}</h3><button type="button">Sao chép</button>'
                                  f'<textarea readonly rows="{18 if ("Mô tả" in label or label.startswith("Bình luận")) else 2}">{esc(value)}</textarea><small></small></section>')
    warn = ("" if not problems else
            '<div class="warning"><strong>CHƯA SẴN SÀNG ĐĂNG.</strong> Chỉ tải lên và lưu ở chế độ Riêng tư; chờ chủ kênh xác nhận.<ul>'
            + "".join(f"<li>{esc(p)}</li>" for p in problems) + "</ul></div>")
    attach = "".join(f"<li><code>{esc(v)}</code> — {esc(k)}</li>" for k, v in
                     (("video", files["video"]), ("thumbnail", files["thumbnail"]), ("phụ đề English", files["srt"]),
                      *((f"phụ đề {name}", f) for name, f in files.get("lang_srts", []))))
    return f"""<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Bàn giao YouTube — {esc(episode)} {esc(vid)}</title><style>
body{{font:16px/1.6 system-ui,sans-serif;background:#120607;color:#f1e7e7;max-width:980px;margin:auto;padding:24px}}
article{{background:#1d0b0d;border:1px solid #4a1a1e;border-radius:12px;padding:24px;margin:24px 0}}
h1,h2,h3{{line-height:1.3}}h1{{color:#e2484d}}
textarea{{display:block;box-sizing:border-box;width:100%;padding:12px;margin:8px 0;font:14px/1.5 ui-monospace,monospace;background:#0b0304;color:#f1e7e7;border:1px solid #4a1a1e;border-radius:6px;resize:vertical}}
button{{cursor:pointer;padding:6px 14px;border-radius:6px;border:1px solid #c72e33;background:#3a0f12;color:#fff}}
.warning{{background:#3d2a05;border-left:4px solid #e0a020;padding:12px 16px;border-radius:6px}}
figure img{{max-width:100%;border-radius:8px}}li{{margin-bottom:8px}}code{{overflow-wrap:anywhere}}small{{display:block;color:#9fd49f}}
</style>
<h1>Thông tin upload YouTube</h1>
<p>Video và thumbnail, phụ đề nằm cùng thư mục với file này (hoặc được gửi kèm). Copy từng ô và làm theo các bước bên dưới.</p>
{warn}
<article><h2>{esc(title or vid)}</h2>
<h3>File gửi kèm</h3><ul>{attach}</ul>
{''.join(field(l, v) for l, v in fields)}
<h3>Cách điền trong YouTube Studio</h3><ol>{''.join(f'<li>{esc(s)}</li>' for s in steps)}</ol></article>
<article><h2>Hướng dẫn bằng ảnh</h2>{guide_figures()}</article>
<script>document.querySelectorAll('section button').forEach(b=>b.addEventListener('click',async()=>{{const t=b.parentElement.querySelector('textarea'),s=b.parentElement.querySelector('small');try{{await navigator.clipboard.writeText(t.value);s.textContent='Đã sao chép.'}}catch(e){{t.focus();t.select();s.textContent='Đã chọn văn bản: nhấn Cmd+C / Ctrl+C.'}}}}));</script></html>
"""


def write_handoff(episode, vid, video):
    report, title, entry, problems = handoff_payload(episode, vid, video)
    out = ep_dir(episode) / "handoff" / vid
    out.mkdir(parents=True, exist_ok=True)
    files = {"video": f"{episode}-{vid}" + (default_render(episode, vid, video).suffix.lower() or ".mp4"), "thumbnail": "thumbnail.jpg", "srt": f"{episode}-{vid}.en.srt"}
    render = default_render(episode, vid, video)
    sha = video["gate"].get("render", {}) and video["gate"]["render"].get("sha256")
    target = out / files["video"]
    if render.is_file():
        if target.exists() or target.is_symlink():
            target.unlink()
        try:
            os.link(render, target)        # same bytes, no extra disk space
        except OSError:
            shutil.copy2(render, target)
    if report["thumbnail"]:
        src = store.REPO / report["thumbnail"]["path"]
        from PIL import Image
        with Image.open(src) as im:
            im.convert("RGB").save(out / files["thumbnail"], "JPEG", quality=92)
    srt = ep_dir(episode) / "subtitles" / f"{vid}.en.srt"
    if srt.is_file():
        shutil.copy2(srt, out / files["srt"])
    for old in out.glob(f"{episode}-{vid}.*.srt"):
        if old.name != files["srt"]:
            old.unlink()
    files["lang_srts"] = []
    for loc in report.get("localizations", []):
        src = ep_dir(episode) / "subtitles" / f"{vid}.{loc['lang']}.srt"
        if src.is_file():
            name = f"{episode}-{vid}.{loc['lang']}.srt"
            shutil.copy2(src, out / name)
            files["lang_srts"].append((loc["name_vi"], name))
    fields = recipient_fields(video, report, title, entry)
    for loc in report.get("localizations", []):
        fields.append((f"{loc['name_vi']} — Tiêu đề", loc["title"]))
        fields.append((f"{loc['name_vi']} — Mô tả", loc["description"]))
    steps = upload_steps(video, entry, files)
    if report.get("localizations"):
        langs = ", ".join(f"{l['youtube_name']} ({l['name_vi']})" for l in report["localizations"])
        steps.insert(6, "Ngôn ngữ khác: Phụ đề → Thêm ngôn ngữ, lần lượt " + langs + ". Ở mỗi dòng ngôn ngữ: cột “Tiêu đề và nội dung mô tả” → Thêm → dán ô Tiêu đề và Mô tả của ngôn ngữ đó (bên dưới) → Xuất bản; cột “Phụ đề” → Thêm → Tải tệp lên → “Có thời gian” → chọn đúng file "
                     + ", ".join(f for _, f in files["lang_srts"]) + " (mã ngôn ngữ ở cuối tên file). Phần credit tiếng Anh trong mô tả dịch là bắt buộc: không xoá.")
    (out / "index.html").write_text(handoff_html(episode, vid, title, fields, steps, problems, files), encoding="utf-8")
    text = [title or vid, ""]
    if problems:
        text += ["CHƯA SẴN SÀNG ĐĂNG — chỉ lưu Riêng tư:", *[f"- {p}" for p in problems], ""]
    text += [f"{label.upper()}\n{value}\n" for label, value in fields]
    text += ["CÁCH ĐIỀN TRONG YOUTUBE STUDIO", *[f"{i}. {s}" for i, s in enumerate(steps, 1)]]
    (out / "ban-giao.txt").write_text("\n".join(text) + "\n", encoding="utf-8")
    video["handoff"] = {"generated_at": store.now(), "path": rel(out / "index.html"), "ready": not problems,
                        "problems_vi": problems, "video_sha256": sha or None}
    return out, problems


# ------------------------------------------------------------------ thumbnail compose

def compose_thumbnail(episode, vid, video, pair_id, base, attempt=None):
    from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
    pair = next((p for p in video["package"]["pairs"] if p["id"] == pair_id), None)
    if not pair:
        raise ToolError(f"không có cặp {pair_id}")
    assets = {a["id"]: a for a in store.load(episode, "assets", default=store.empty("assets", episode))["assets"]}
    if base not in assets or not assets[base].get("path"):
        raise ToolError(f"{base} không có trong assets.json")
    src = store.REPO / assets[base]["path"]
    with Image.open(src) as im:
        im = im.convert("RGB")
        w, h = im.size
        target = 16 / 9
        if w / h > target:
            nw = int(h * target)
            im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        else:
            nh = int(w / target)
            im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
        im = im.resize((1920, 1080), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.12)
    overlay = pair["overlay"].strip()
    if overlay:
        draw = ImageDraw.Draw(im, "RGBA")
        lines = overlay.split("\n")
        size = 210 if max(len(l) for l in lines) <= 12 else 160
        font = ImageFont.truetype(BEBAS, size)
        x, y = 90, 1080 - 90 - size * len(lines) * 0.95
        shadow = Image.new("RGBA", im.size, (0, 0, 0, 0))
        sd = ImageDraw.Draw(shadow)
        for i, line in enumerate(lines):
            sd.text((x, y + i * size * 0.95), line, font=font, fill=(0, 0, 0, 230))
        shadow = shadow.filter(ImageFilter.GaussianBlur(18))
        im.paste(shadow, (0, 0), shadow)
        for i, line in enumerate(lines):
            draw.text((x, y + i * size * 0.95), line, font=font, fill=(0xF4, 0xEE, 0xEE) if i == 0 and len(lines) > 1 else (0xC7, 0x2E, 0x33),
                      stroke_width=3, stroke_fill=(0x18, 0x02, 0x04))
    folder = ep_dir(episode) / "assets" / "images" / "thumbnails"
    folder.mkdir(parents=True, exist_ok=True)
    aid = f"IMG-THUMB-{vid}-{pair_id}" + (f"-A{attempt:02d}" if attempt else "")
    out = folder / f"{aid}.jpg"
    if out.exists():
        raise ToolError(f"{rel(out)} đã có; không ghi đè (dùng --attempt N)")
    quality = 92
    while True:
        im.save(out, "JPEG", quality=quality, optimize=True)
        if out.stat().st_size <= THUMB_MAX_BYTES or quality <= 60:
            break
        quality -= 6
    small = folder / f"{aid}.320x180.jpg"
    im.resize((320, 180), Image.LANCZOS).save(small, "JPEG", quality=90)
    base_lic = assets[base].get("license") or {}
    store.upsert_asset(episode, {
        "id": aid, "type": "image", "origin": "derived", "path": rel(out), "sidecar": None, "parent_id": base,
        "request": None, "source": {"site": None, "page_url": None, "file_url": None, "creator": None},
        "license": {"name": base_lic.get("name"), "class": base_lic.get("class") or "unverified",
                    "evidence": base_lic.get("evidence"), "credit_text": base_lic.get("credit_text")},
        "tech": {"mime": "image/jpeg", "bytes": out.stat().st_size, "sha256": store.file_sha256(out), "width": 1920, "height": 1080, "duration_s": None},
        "status": "inspected", "uses": [{"scene_id": None, "line_ids": [], "note": f"YouTube thumbnail {vid} {pair_id}"}],
        "notes": f"Thumbnail ghép local từ {base}; chữ '{overlay}' font Bebas Neue (SIL OFL). Bản xem cỡ nhỏ: {rel(small)}",
    })
    return aid, out, small


# ------------------------------------------------------------------ url

def youtube_video_id(url):
    try:
        u = urlparse(url.strip())
    except ValueError:
        return None
    if u.scheme != "https" or u.username or u.password:
        return None
    host = (u.hostname or "").lower()
    vid = None
    if host == "youtu.be":
        vid = u.path.lstrip("/").split("/")[0]
    elif host in {"youtube.com", "www.youtube.com", "m.youtube.com"}:
        if u.path == "/watch":
            vid = (parse_qs(u.query).get("v") or [None])[0]
        else:
            m = re.match(r"^/(shorts|live)/([^/]+)", u.path)
            vid = m.group(2) if m else None
    return vid if vid and re.fullmatch(r"[A-Za-z0-9_-]{11}", vid) else None


# ------------------------------------------------------------------ commands

def save(args, doc):
    store.save(args.episode, "youtube", doc)


def cmd_init(args):
    doc = load_doc(args.episode, args.revision)
    if args.video in doc["videos"]:
        print(f"{args.video}: đã có, giữ nguyên")
        return
    doc["videos"][args.video] = empty_video(args.episode)
    save(args, doc)
    print(f"{args.video}: tạo bản ghi YouTube")


PACKAGE_FIELDS = {"status", "source_work", "titles", "pairs", "description", "credits_block", "pinned_comment",
                  "tags", "chapters", "creator_decisions_vi"}


def apply_package(video, payload):
    unknown = set(payload) - PACKAGE_FIELDS - {"thumbnail_style_vi"}
    if unknown:
        raise ToolError(f"trường không hỗ trợ: {sorted(unknown)}")
    pkg = video["package"]
    # A selection is the user's: a package edit never selects or unselects.
    selected = {x["id"] for x in pkg["titles"] + pkg["pairs"] if x["status"] == "selected"}
    for key in PACKAGE_FIELDS & set(payload):
        pkg[key] = payload[key]
    for item in pkg["titles"] + pkg["pairs"]:
        item.setdefault("status", "selected" if item["id"] in selected else "candidate")
    for item in pkg["titles"] + pkg["pairs"]:
        if item["status"] == "selected" and item["id"] not in selected:
            raise ToolError(f"{item['id']}: chỉ lệnh select (lời user) mới chọn")
    if "thumbnail_style_vi" in payload:
        pkg["thumbnail"]["style_vi"] = payload["thumbnail_style_vi"]
    pkg["updated_at"] = store.now()


def cmd_set(args):
    doc = load_doc(args.episode, args.revision)
    video = video_of(doc, args.video)
    payload = json.loads(Path(args.file).read_text(encoding="utf-8")) if args.file else json.loads(args.json_payload)
    apply_package(video, payload)
    save(args, doc)
    print(f"{args.video}: package cập nhật ({', '.join(sorted(payload))})")


def do_select(video, pair_id, user_said):
    pkg = video["package"]
    pair = next((p for p in pkg["pairs"] if p["id"] == pair_id), None)
    if not pair:
        raise ToolError(f"không có cặp {pair_id}")
    if not user_said:
        raise ToolError("cần --user-said (lời chọn của user)")
    for p in pkg["pairs"]:
        p["status"] = "selected" if p is pair else ("candidate" if p["status"] == "selected" else p["status"])
    for t in pkg["titles"]:
        t["status"] = "selected" if t["id"] == pair["title_id"] else ("candidate" if t["status"] == "selected" else t["status"])
    pkg["status"] = "selected"
    pkg.setdefault("creator_decisions_vi", []).append(f"{store.now()[:10]}: chọn {pair_id} — user: “{user_said}”")


def cmd_select(args):
    doc = load_doc(args.episode, args.revision)
    do_select(video_of(doc, args.video), args.pair, args.user_said)
    save(args, doc)
    print(f"{args.video}: chọn {args.pair}")


def cmd_thumbnail(args):
    doc = load_doc(args.episode, args.revision)
    video = video_of(doc, args.video)
    if args.action == "compose":
        aid, out, small = compose_thumbnail(args.episode, args.video, video, args.pair, args.base, args.attempt)
        doc = load_doc(args.episode)
        video = video_of(doc, args.video)
        pair = next(p for p in video["package"]["pairs"] if p["id"] == args.pair)
        if pair["status"] == "selected":
            video["package"]["thumbnail"] = {**video["package"]["thumbnail"], "asset_id": aid, "mobile_qa": None}
        save(args, doc)
        print(f"{aid}: {rel(out)}\n  320×180: {rel(small)}")
    elif args.action == "use":
        assets = {a["id"] for a in store.load(args.episode, "assets")["assets"]}
        if args.asset not in assets:
            raise ToolError(f"{args.asset} không có trong assets.json")
        video["package"]["thumbnail"] = {**video["package"]["thumbnail"], "asset_id": args.asset, "mobile_qa": None}
        save(args, doc)
        print(f"thumbnail = {args.asset}")
    else:  # qa
        if not video["package"]["thumbnail"]["asset_id"]:
            raise ToolError("chưa có thumbnail")
        video["package"]["thumbnail"]["mobile_qa"] = {"at": store.now(), "result": args.result, "note_vi": args.note or ""}
        save(args, doc)
        print(f"mobile QA: {args.result}")


def yes_no(text):
    if text is None:
        return None
    return {"yes": True, "co": True, "có": True, "true": True, "no": False, "khong": False, "không": False, "false": False}[text.lower()]


def do_settings(video, kids, ai, user_said, proposed):
    if not proposed and not user_said:
        raise ToolError("cần --user-said (quyết định của user) hoặc --proposed")
    by = "proposed" if proposed else "user"
    for key, value in (("made_for_kids", kids), ("ai_disclosure", ai)):
        if value is not None:
            if proposed and video["upload_settings"][key]["by"] == "user":
                continue  # never downgrade a user decision to a proposal
            video["upload_settings"][key] = decision(value, by, user_said)


def cmd_settings(args):
    doc = load_doc(args.episode, args.revision)
    do_settings(video_of(doc, args.video), yes_no(args.made_for_kids), yes_no(args.ai_disclosure), args.user_said, args.proposed)
    save(args, doc)
    print("cài đặt upload đã ghi")


def do_risk(episode, video, asset_ids, decision_vi, user_said):
    if not user_said:
        raise ToolError("cần --user-said")
    known = {a["id"] for a in store.load(episode, "assets")["assets"]}
    missing = [a for a in asset_ids if a not in known]
    if missing:
        raise ToolError(f"không có trong assets.json: {missing}")
    video["rights"]["risk_acceptances"].append({"asset_ids": asset_ids, "decision_vi": decision_vi, "user_said": user_said, "at": store.now()})


def cmd_risk(args):
    doc = load_doc(args.episode, args.revision)
    do_risk(args.episode, video_of(doc, args.video), args.assets, args.decision_vi, args.user_said)
    save(args, doc)
    print(f"ghi chấp nhận rủi ro: {', '.join(args.assets)}")


def cmd_exclude(args):
    doc = load_doc(args.episode, args.revision)
    video = video_of(doc, args.video)
    if not args.user_said:
        raise ToolError("cần --user-said")
    video["rights"]["exclusions"].append({"asset_id": args.asset, "reason_vi": args.reason_vi, "user_said": args.user_said, "at": store.now()})
    save(args, doc)
    print(f"{args.asset}: không tính vào {args.video}")


def print_report(report):
    print(f"Gate (chưa ghi): {report['status']}")
    for c in report["checks"]:
        mark = {"pass": "OK ", "warn": "CẢNH", "needs_creator": "CHỜ", "fail": "LỖI"}[c["status"]]
        print(f"  [{mark}] {c['id']}: {c['detail_vi']}")
        if c.get("asset_ids") and c["status"] != "pass" and c["id"] not in {"attribution"}:
            print(f"         {', '.join(c['asset_ids'])}")
    print(f"Mô tả: {report['description_chars']} ký tự; {len(report['credits'])} asset tính credit")


def cmd_check(args):
    doc = load_doc(args.episode)
    report = build_report(args.episode, args.video, video_of(doc, args.video), args.render)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=1))
    else:
        print_report(report)
        if args.show_description:
            print("\n----- DESCRIPTION -----\n" + report["description"])


def cmd_gate(args):
    doc = load_doc(args.episode, args.revision)
    video = video_of(doc, args.video)
    report = build_report(args.episode, args.video, video, args.render, hash_render=True)
    old_sha = (video["gate"].get("render") or {}).get("sha256")
    video["gate"] = {"status": report["status"], "checked_at": store.now(), "render": report["render"],
                     "checks": report["checks"], "description_chars": report["description_chars"]}
    new_sha = (report["render"] or {}).get("sha256")
    if video["publication_approval"]["status"] == "approved" and video["publication_approval"]["video_sha256"] != new_sha:
        video["publication_approval"] = {"status": "none", "video_sha256": None, "user_said": None, "at": None}
        print("Export khác bản đã duyệt đăng: huỷ duyệt đăng cũ")
    elif old_sha and new_sha and old_sha != new_sha:
        print("Export đã thay đổi so với lần gate trước")
    save(args, doc)
    print_report(report)


def cmd_approve_publication(args):
    doc = load_doc(args.episode, args.revision)
    video = video_of(doc, args.video)
    gate = video["gate"]
    if gate["status"] != "ready_for_publish_approval":
        raise ToolError(f"gate đang ở {gate['status']}: chỉ duyệt đăng khi gate = ready_for_publish_approval")
    render = default_render(args.episode, args.video, video)
    if not render.is_file() or sha256_file(render) != gate["render"]["sha256"]:
        raise ToolError("export trên đĩa khác bản đã gate: chạy gate lại")
    if not args.user_said:
        raise ToolError("cần --user-said")
    video["publication_approval"] = {"status": "approved", "video_sha256": gate["render"]["sha256"], "user_said": args.user_said, "at": store.now()}
    save(args, doc)
    print("đã ghi duyệt đăng cho đúng export này")


def do_schedule_plan(episode, vid, video, start, reason, source, reschedule=False, at=None):
    current = active_entry(video)
    if current and current["status"] in {"scheduled", "published"} and not reschedule:
        raise ToolError(f"đã {current['status']}: muốn đổi lịch phải --reschedule")
    if current and not reschedule:
        raise ToolError(f"đã có lịch {current['status']} {current['publish_at']}; đổi lịch dùng --reschedule")
    if current and current["status"] == "published":
        raise ToolError("video đã public: không đổi lịch")
    taken = [parse_at(e["publish_at"]) for ep, v, e in all_schedule_entries()
             if e["status"] != "cancelled" and not (ep == episode and v == vid)]
    if at:
        slot = parse_at(at)
        if slot.tzinfo is None:
            raise ToolError("--at cần múi giờ, ví dụ 2026-12-20T22:00+07:00")
    else:
        earliest = max(start, date.today() + timedelta(days=POLICY["lead_days"]))
        slot = next_slot(earliest, taken)
    if slot < datetime.now(timezone.utc):
        raise ToolError("ngày đăng đã qua")
    now = store.now()
    if current:
        current["status"] = "cancelled"
        current["history"].append({"at": now, "status": "cancelled", "source": source, "reason_vi": f"Đổi lịch: {reason}"})
    entry_id = f"S{len(video['schedule']) + 1:02d}"
    local = slot.astimezone(ZoneInfo(DISPLAY_TZ))
    video["schedule"].append({"id": entry_id, "publish_at": local.isoformat(timespec="minutes"), "timezone": DISPLAY_TZ,
                              "status": "proposed", "reason_vi": reason, "evidence": source, "created_at": now,
                              "actual_published_at": None,
                              "history": [{"at": now, "status": "proposed", "source": source, "reason_vi": reason}]})
    return video["schedule"][-1]


def do_schedule_record(video, status, source, reason, actual=None):
    entry = active_entry(video)
    if not entry:
        raise ToolError("chưa có lịch")
    order = ["proposed", "confirmed", "scheduled", "published"]
    if status != "cancelled" and order.index(status) < order.index(entry["status"]):
        raise ToolError(f"không lùi trạng thái {entry['status']} → {status}")
    if status == "published":
        if not actual:
            raise ToolError("published cần --actual-published-at (giờ public thật)")
        entry["actual_published_at"] = parse_at(actual).isoformat()
    entry["status"] = status
    entry["history"].append({"at": store.now(), "status": status, "source": source, "reason_vi": reason})
    return entry


def cmd_schedule(args):
    if args.action == "list":
        rows = sorted(all_schedule_entries(), key=lambda r: r[2]["publish_at"])
        for ep, vid, e in rows:
            print(f"{e['publish_at']}  {ep} {vid} {e['id']} {e['status']}  {schedule_label(e)}")
        if not rows:
            print("(chưa có lịch nào)")
        return
    doc = load_doc(args.episode, args.revision)
    video = video_of(doc, args.video)
    if args.action == "plan":
        start = date.fromisoformat(args.start) if args.start else date.today()
        entry = do_schedule_plan(args.episode, args.video, video, start, args.reason, args.source, args.reschedule, args.at)
    else:
        if args.status in {"confirmed", "scheduled", "published"} and not args.source:
            raise ToolError("cần --source (ai xác nhận, ở đâu)")
        entry = do_schedule_record(video, args.status, args.source, args.reason or "", args.actual_published_at)
    save(args, doc)
    print(f"{entry['id']} {entry['status']}: {schedule_label(entry)}")


def do_record_upload(video, url, user_said):
    vid_id = youtube_video_id(url)
    if not vid_id:
        raise ToolError("link không phải link video YouTube hợp lệ (https://youtu.be/<id> hoặc https://www.youtube.com/watch?v=<id>)")
    if not user_said:
        raise ToolError("cần --user-said (user báo đã upload)")
    up = video["upload"]
    if up["status"] == "uploaded" and up["video_id"] == vid_id:
        return False
    if up["status"] == "uploaded" and up["video_id"] != vid_id:
        raise ToolError(f"đã ghi video {up['video_id']}; thay link chính phải hỏi user và dùng --replace")
    video["upload"] = {"status": "uploaded", "youtube_url": f"https://youtu.be/{vid_id}", "video_id": vid_id,
                       "recorded_at": store.now(), "user_said": user_said}
    return True


def cmd_record_upload(args):
    doc = load_doc(args.episode, args.revision)
    video = video_of(doc, args.video)
    if args.replace:
        video["upload"] = {"status": "waiting_upload", "youtube_url": None, "video_id": None, "recorded_at": None}
    changed = do_record_upload(video, args.url, args.user_said)
    if changed:
        save(args, doc)
    print(f"{args.video}: uploaded {video['upload']['youtube_url']}" + ("" if changed else " (đã ghi trước đó)"))


def cmd_observe(args):
    doc = load_doc(args.episode, args.revision)
    video = video_of(doc, args.video)
    snap = json.loads(Path(args.file).read_text(encoding="utf-8"))
    video["observations"].append({k: snap[k] for k in ("window_hours", "observed_at", "source", "metrics")})
    save(args, doc)
    print("đã lưu snapshot Analytics")


VIDEO_EXT = {".mp4", ".mov", ".mkv", ".webm"}


def handoff_dir(episode, vid):
    return ep_dir(episode) / "handoff" / vid


def handoff_zip_path(episode, vid):
    return ep_dir(episode) / "handoff" / f"{episode}-{vid}-handoff.zip"


def handoff_listing(episode, vid, video):
    """Files of the handoff folder and the zip, for Studio. Read-only, no hashing."""
    folder = handoff_dir(episode, vid)
    files = []
    if folder.is_dir():
        for f in sorted(folder.iterdir()):
            if f.is_file() and not f.name.startswith("."):
                st = f.stat()
                files.append({"name": f.name, "path": rel(f), "bytes": st.st_size,
                              "modified_at": datetime.fromtimestamp(st.st_mtime, timezone.utc).isoformat(timespec="seconds")})
    z = handoff_zip_path(episode, vid)
    zip_info = None
    if z.is_file():
        st = z.stat()
        rec = (video.get("handoff") or {}).get("zip") or {}
        gen = (video.get("handoff") or {}).get("generated_at")
        newest = max((x["modified_at"] for x in files), default=None)
        made = datetime.fromtimestamp(st.st_mtime, timezone.utc).isoformat(timespec="seconds")
        stale = []
        if rec.get("bytes") != st.st_size:
            stale.append("file zip không khớp bản đã ghi")
        if newest and newest > made:
            stale.append("thư mục bàn giao có file mới hơn file zip")
        if gen and gen > (rec.get("created_at") or ""):
            stale.append("gói bàn giao được tạo lại sau khi nén")
        zip_info = {"name": z.name, "path": rel(z), "bytes": st.st_size, "created_at": rec.get("created_at") or made,
                    "files": rec.get("files") or [], "stale_vi": stale}
    free = shutil.disk_usage(ep_dir(episode)).free if ep_dir(episode).is_dir() else None
    return {"folder": rel(folder), "exists": folder.is_dir(), "files": files, "total_bytes": sum(x["bytes"] for x in files),
            "zip": zip_info, "free_bytes": free}


def zip_handoff(episode, vid, video):
    """Pack handoff/<VID>/ into handoff/<EP>-<VID>-handoff.zip (top folder <EP>-<VID>/).
    Video is stored (already compressed), text/images deflated. Written to a temp file,
    then renamed; refuses when the disk would be left with < 1 GB."""
    import zipfile
    folder = handoff_dir(episode, vid)
    if not folder.is_dir():
        raise ToolError("chưa có thư mục bàn giao: tạo gói bàn giao trước")
    files = [f for f in sorted(folder.iterdir()) if f.is_file() and not f.name.startswith(".")]
    if not files:
        raise ToolError("thư mục bàn giao trống")
    need = sum(f.stat().st_size for f in files)
    free = shutil.disk_usage(folder).free
    if free - need < 1024 ** 3:
        raise ToolError(f"không đủ chỗ trống: cần ~{need / 1024 ** 3:.1f} GB, còn {free / 1024 ** 3:.1f} GB (giữ lại ít nhất 1 GB)")
    out = handoff_zip_path(episode, vid)
    tmp = out.with_suffix(".zip.part")
    top = f"{episode}-{vid}"
    try:
        with zipfile.ZipFile(tmp, "w", allowZip64=True) as zf:
            for f in files:
                method = zipfile.ZIP_STORED if f.suffix.lower() in VIDEO_EXT | {".jpg", ".jpeg", ".png"} else zipfile.ZIP_DEFLATED
                zf.write(f, f"{top}/{f.name}", compress_type=method)
        with zipfile.ZipFile(tmp) as zf:
            names = zf.namelist()
            sizes = {i.filename: i.file_size for i in zf.infolist()}
        for f in files:
            if sizes.get(f"{top}/{f.name}") != f.stat().st_size:
                raise ToolError(f"zip lỗi: {f.name} sai kích thước")
        os.replace(tmp, out)
    finally:
        if tmp.exists():
            tmp.unlink()
    video.setdefault("handoff", {})["zip"] = {"path": rel(out), "bytes": out.stat().st_size, "created_at": store.now(),
                                              "files": [n.split("/", 1)[1] for n in names],
                                              "ready": bool(video.get("handoff", {}).get("ready"))}
    return out


def cmd_handoff_zip(args):
    doc = load_doc(args.episode, args.revision)
    video = video_of(doc, args.video)
    out = zip_handoff(args.episode, args.video, video)
    save(args, doc)
    z = video["handoff"]["zip"]
    print(f"{rel(out)}: {len(z['files'])} file, {z['bytes'] / 1024 ** 3:.2f} GB" + ("" if z["ready"] else " (gói CHƯA SẴN SÀNG)"))


LOC_FIELDS = {"title", "description_intro", "chapters_heading", "chapter_labels", "credits_heading", "method_vi"}


def do_localize(video, lang, payload, status=None):
    if not re.fullmatch(r"[a-z]{2}(-[A-Z]{2})?", lang):
        raise ToolError(f"mã ngôn ngữ {lang} không hợp lệ (vd. es, pt-BR)")
    unknown = set(payload) - LOC_FIELDS
    if unknown:
        raise ToolError(f"trường không hỗ trợ: {sorted(unknown)}")
    locs = video.setdefault("localizations", {})
    loc = locs.get(lang) or {"title": "", "description_intro": "", "chapters_heading": "", "chapter_labels": [],
                             "credits_heading": "", "status": "draft"}
    loc.update(payload)
    if status:
        loc["status"] = status
    loc["updated_at"] = store.now()
    missing = [k for k in ("title", "description_intro", "chapters_heading", "credits_heading") if not loc.get(k, "").strip()]
    if missing and loc["status"] == "ready":
        raise ToolError(f"{lang}: thiếu {missing}, chưa thể ready")
    locs[lang] = loc


def cmd_localize(args):
    doc = load_doc(args.episode, args.revision)
    video = video_of(doc, args.video)
    payload = json.loads(Path(args.file).read_text(encoding="utf-8")) if args.file else {}
    if args.remove:
        (video.get("localizations") or {}).pop(args.lang, None)
    else:
        do_localize(video, args.lang, payload, args.status)
    save(args, doc)
    if not args.remove:
        desc, problems = assemble_localized(args.episode, args.video, video, args.lang)
        print(f"{args.lang}: {video['localizations'][args.lang]['status']}, mô tả {len(desc)} ký tự" + "".join(f"\n  - {p}" for p in problems))
    else:
        print(f"{args.lang}: đã bỏ")


def cmd_handoff(args):
    doc = load_doc(args.episode, args.revision)
    video = video_of(doc, args.video)
    out, problems = write_handoff(args.episode, args.video, video)
    save(args, doc)
    print(f"{rel(out / 'index.html')}")
    print("SẴN SÀNG" if not problems else "CHƯA SẴN SÀNG:\n  " + "\n  ".join(problems))


def cmd_report(args):
    doc = load_doc(args.episode)
    out = {"revision": doc.get("revision") or 0, "videos": {}}
    for vid, video in doc["videos"].items():
        report = build_report(args.episode, vid, video)
        _, title, entry, problems = handoff_payload(args.episode, vid, video)
        out["videos"][vid] = {"record": video, "live": report, "handoff_problems_vi": problems,
                              "handoff_files": handoff_listing(args.episode, vid, video),
                              "schedule_label": schedule_label(entry), "title": title}
    print(json.dumps(out, ensure_ascii=False))


# ------------------------------------------------------------------ Studio payload (studio.py youtube)

def apply_payload(episode, payload):
    """One UI action. Every write is revision-checked; approvals carry the user's words."""
    action = payload.get("action")
    vid = payload.get("video", "V01")
    doc = load_doc(episode, payload.get("revision"))
    video = video_of(doc, vid)
    said = payload.get("user_said") or "Studio: user bấm"
    if action == "select":
        do_select(video, payload["pair"], said)
    elif action == "settings":
        do_settings(video, payload.get("made_for_kids"), payload.get("ai_disclosure"), said, False)
    elif action == "risk":
        do_risk(episode, video, payload["asset_ids"], payload.get("decision_vi", "Chấp nhận rủi ro"), said)
    elif action == "thumbnail-qa":
        video["package"]["thumbnail"]["mobile_qa"] = {"at": store.now(), "result": payload["result"], "note_vi": payload.get("note_vi", "")}
    elif action == "schedule-record":
        do_schedule_record(video, payload["status"], said, payload.get("reason_vi", ""), payload.get("actual_published_at"))
    elif action == "record-upload":
        do_record_upload(video, payload["url"], said)
    elif action == "approve-publication":
        gate = video["gate"]
        if gate["status"] != "ready_for_publish_approval":
            raise ToolError("gate chưa ready_for_publish_approval")
        video["publication_approval"] = {"status": "approved", "video_sha256": gate["render"]["sha256"], "user_said": said, "at": store.now()}
    elif action == "handoff":
        write_handoff(episode, vid, video)
    elif action == "handoff-zip":
        zip_handoff(episode, vid, video)
    elif action == "gate":
        report = build_report(episode, vid, video, hash_render=True)
        video["gate"] = {"status": report["status"], "checked_at": store.now(), "render": report["render"],
                         "checks": report["checks"], "description_chars": report["description_chars"]}
        if video["publication_approval"]["status"] == "approved" and video["publication_approval"]["video_sha256"] != (report["render"] or {}).get("sha256"):
            video["publication_approval"] = {"status": "none", "video_sha256": None, "user_said": None, "at": None}
    else:
        raise ToolError(f"action không hỗ trợ: {action}")
    store.save(episode, "youtube", doc)
    print(f"{vid}: {action} OK")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    def common(p, video=True):
        p.add_argument("--episode", required=True)
        if video:
            p.add_argument("--video", default="V01")
        p.add_argument("--revision", type=int)
        return p

    common(sub.add_parser("init"))
    p = common(sub.add_parser("set"))
    p.add_argument("--file")
    p.add_argument("--json-payload")
    p = common(sub.add_parser("select"))
    p.add_argument("--pair", required=True)
    p.add_argument("--user-said", required=True)
    p = common(sub.add_parser("thumbnail"))
    p.add_argument("action", choices=["compose", "use", "qa"])
    p.add_argument("--pair")
    p.add_argument("--base")
    p.add_argument("--attempt", type=int)
    p.add_argument("--asset")
    p.add_argument("--result", choices=["pass", "fail"])
    p.add_argument("--note")
    p = common(sub.add_parser("settings"))
    p.add_argument("--made-for-kids")
    p.add_argument("--ai-disclosure")
    p.add_argument("--user-said")
    p.add_argument("--proposed", action="store_true")
    p = common(sub.add_parser("risk"))
    p.add_argument("--assets", nargs="+", required=True)
    p.add_argument("--decision-vi", required=True)
    p.add_argument("--user-said", required=True)
    p = common(sub.add_parser("exclude"))
    p.add_argument("--asset", required=True)
    p.add_argument("--reason-vi", required=True)
    p.add_argument("--user-said", required=True)
    p = common(sub.add_parser("check"))
    p.add_argument("--render")
    p.add_argument("--json", action="store_true")
    p.add_argument("--show-description", action="store_true")
    p = common(sub.add_parser("gate"))
    p.add_argument("--render")
    p = common(sub.add_parser("approve-publication"))
    p.add_argument("--user-said", required=True)
    p = sub.add_parser("schedule")
    p.add_argument("action", choices=["plan", "record", "list"])
    p.add_argument("--episode")
    p.add_argument("--video", default="V01")
    p.add_argument("--revision", type=int)
    p.add_argument("--start")
    p.add_argument("--at")
    p.add_argument("--reschedule", action="store_true")
    p.add_argument("--reason", default="")
    p.add_argument("--source", default="")
    p.add_argument("--status", choices=["confirmed", "scheduled", "published", "cancelled"])
    p.add_argument("--actual-published-at")
    p = common(sub.add_parser("record-upload"))
    p.add_argument("--url", required=True)
    p.add_argument("--user-said", required=True)
    p.add_argument("--replace", action="store_true")
    p = common(sub.add_parser("observe"))
    p.add_argument("--file", required=True)
    common(sub.add_parser("handoff"))
    common(sub.add_parser("handoff-zip"))
    p = common(sub.add_parser("localize"))
    p.add_argument("--lang", required=True)
    p.add_argument("--file")
    p.add_argument("--status", choices=["draft", "ready"])
    p.add_argument("--remove", action="store_true")
    p = common(sub.add_parser("report"), video=False)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.command == "schedule" and args.action != "list" and not args.episode:
        parser.error("schedule plan/record cần --episode")
    if args.command == "schedule" and args.action == "record" and not args.status:
        parser.error("schedule record cần --status")
    command = {"init": cmd_init, "set": cmd_set, "select": cmd_select, "thumbnail": cmd_thumbnail,
               "settings": cmd_settings, "risk": cmd_risk, "exclude": cmd_exclude, "check": cmd_check,
               "gate": cmd_gate, "approve-publication": cmd_approve_publication, "schedule": cmd_schedule,
               "record-upload": cmd_record_upload, "observe": cmd_observe, "handoff": cmd_handoff, "handoff-zip": cmd_handoff_zip, "localize": cmd_localize,
               "report": cmd_report}[args.command]
    try:
        command(args)
    except (store.DataError, KeyError, ValueError) as exc:
        sys.exit(f"ERROR: {exc}")


if __name__ == "__main__":
    main()
