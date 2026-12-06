"""Create, extend or re-render a static, offline media review page.

Every page has a JSON sidecar (<page>.json) holding its rounds; the HTML is
always rendered from that data with ../assets/review_template.html, so a
template change applies to every round (run --rebuild).
"""

import argparse
from datetime import date
from html import escape, unescape
import json
import math
import os
from pathlib import Path
import re
from string import Template
import tempfile
from urllib.parse import quote, unquote

MARKER = "<!-- scp-media-review: rounds -->"
TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "review_template.html"
VIDEO = {".mp4", ".webm", ".m4v"}
AUDIO = {".wav", ".mp3", ".aac", ".m4a", ".ogg", ".opus", ".flac"}
IMAGE = {".jpg", ".jpeg", ".png", ".webp"}
TIME = re.compile(r"^\s*(\d{1,2}):(\d{2})(?:[,.](\d+))?")


class GroupAction(argparse.Action):
    """--group TITLE TEXT: the --media items after it belong to this group."""
    def __call__(self, parser, ns, values, option_string=None):
        groups = getattr(ns, "groups", None) or []
        groups.append({"title": values[0], "text": values[1]})
        ns.groups = groups


class MediaAction(argparse.Action):
    def __call__(self, parser, ns, values, option_string=None):
        media = getattr(ns, "media", None) or []
        groups = getattr(ns, "groups", None) or []
        media.append([*values, len(groups) - 1 if groups else None])
        ns.media = media


def sidecar(page):
    return page.with_suffix(".json")


def atomic_write(path, text):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as tmp:
        tmp.write(text)
    os.replace(tmp.name, path)


# ---------- migration of pages made by template v1 (no sidecar) ----------

def strip(html):
    return unescape(re.sub(r"<[^>]+>", "", html))


def migrate(page):
    html = page.read_text(encoding="utf-8")
    if html.count(MARKER) != 1:
        raise ValueError("Existing file is not a managed review page")
    title = strip(re.search(r"<title>(.*?)</title>", html, re.S).group(1))
    rounds = []
    for sec in re.findall(r'<section id="round-.*?</section>', html, re.S):
        rid, day = re.search(r'<div class="badge">(.*?) / (\d{4}-\d{2}-\d{2})</div>', sec).groups()
        grab = lambda cls: (lambda m: strip(m.group(1)) if m else "")(
            re.search(rf'<p class="{cls}">(.*?)</p>', sec, re.S))
        media = []
        at = None
        for art in re.findall(r"<article>.*?</article>", sec, re.S):
            src = re.search(r'<(?:video|audio|img)[^>]*\ssrc="([^"]+)"', art).group(1)
            m = re.search(r'data-at="([^"]+)"', art)
            at = float(m.group(1)) if m else at
            note = re.search(r'<p class="note">(.*?)</p>', art, re.S)
            media.append({"label": strip(re.search(r"<h3>(.*?)</h3>", art, re.S).group(1)),
                          "file": unquote(unescape(src)), "note": strip(note.group(1)) if note else ""})
        rounds.append({"id": strip(rid), "date": day, "heading": strip(re.search(r"<h2>(.*?)</h2>", sec, re.S).group(1)),
                       "context": grab("context"), "feedback": grab("feedback") or None,
                       "question": grab("question"), "replies": [], "media": media, "at": at, "verdict": None})
    rounds.reverse()  # v1 pages list newest first; the sidecar keeps oldest first
    return {"title": title, "rounds": rounds}


# ---------- rendering ----------

def paragraphs(text):
    out, items = [], []
    for line in (text or "").split("\n"):
        line = line.strip()
        if line.startswith(("- ", "• ")):
            items.append(f"<li>{escape(line[2:])}</li>")
            continue
        if items:
            out.append("<ul>" + "".join(items) + "</ul>")
            items = []
        if line:
            out.append(f"<p>{escape(line)}</p>")
    if items:
        out.append("<ul>" + "".join(items) + "</ul>")
    return "".join(out)


def cues(note):
    parts = [p.strip() for p in re.split(r"\n| → ", note or "") if p.strip()]
    if not parts:
        return ""
    if not any(TIME.match(p) for p in parts):
        return f'<div class="block text">{paragraphs(note)}</div>'
    rows = []
    for p in parts:
        m = TIME.match(p)
        if not m:
            rows.append(f'<li class="plain">{escape(p)}</li>')
            continue
        mm, ss, frac = m.groups()
        sec = int(mm) * 60 + int(ss) + (float("0." + frac) if frac else 0)
        stamp = p[:m.end()].strip()
        rest = p[m.end():].lstrip(" :–-")
        rows.append(f'<li><button type="button" class="cue" data-at="{sec:g}">{escape(stamp)}</button>'
                    f'<span>{escape(rest)}</span></li>')
    return '<ol class="cues">' + "".join(rows) + "</ol>"


def player(item, at):
    url = escape(quote(item["file"]), quote=True)
    suffix = Path(item["file"]).suffix.lower()
    label = escape(item["label"])
    if suffix in IMAGE:
        tag = f'<img src="{url}" alt="{label}" loading="lazy">'
    else:
        kind = "video" if suffix in VIDEO else "audio"
        tag = f'<{kind} controls preload="metadata" src="{url}" aria-label="{label}"></{kind}>'
    jump = (f'<ol class="cues"><li><button type="button" class="cue" data-at="{at:g}">{at:g}s</button>'
            f'<span>Mốc so sánh chung</span></li></ol>') if at is not None and suffix not in IMAGE else ""
    return (f'<article><h3>{label}</h3>{tag}{cues(item["note"])}{jump}'
            f'<a class="open" href="{url}">Mở file riêng</a></article>')


def render_media(r):
    groups = r.get("groups") or []
    if not groups:
        return "".join(player(m, r.get("at")) for m in r["media"])
    rid = escape(r["id"])
    nav = "".join(f'<a href="#g-{rid}-{i}">{escape(g["title"])}</a>' for i, g in enumerate(groups))
    out = [f'<nav class="gnav">{nav}</nav>']
    for i, g in enumerate(groups):
        items = "".join(player(m, r.get("at")) for m in r["media"] if m.get("group") == i)
        out.append(f'<section class="group" id="g-{rid}-{i}"><h2 class="gtitle">'
                   f'<span class="gnum">{i + 1}/{len(groups)}</span>{escape(g["title"])}</h2>'
                   f'<div class="text gtext">{paragraphs(g["text"])}</div>{items}</section>')
    rest = "".join(player(m, r.get("at")) for m in r["media"] if m.get("group") is None)
    return "".join(out) + rest


def render_round(r, latest):
    verdict = (f'<span class="verdict">Đã chốt: {escape(r["verdict"])}</span>' if r.get("verdict")
               else ('<span class="verdict wait">Chờ trả lời</span>' if latest else ""))
    feedback = (f'<div class="block"><div class="label">Phản hồi trước &amp; đã đổi</div>'
                f'<div class="text feedback">{paragraphs(r["feedback"])}</div></div>') if r.get("feedback") else ""
    replies = "".join(f'<button type="button" class="reply" data-text="{escape(x, quote=True)}" '
                      f'title="Bấm để chép">{escape(x)}</button>' for x in r.get("replies") or [])
    asked = "ask done" if r.get("verdict") else "ask"
    title = "Câu hỏi của vòng này" if r.get("verdict") else "Cần bạn trả lời"
    ask = (f'<div class="{asked}"><div class="label">{title}</div><p>{escape(r["question"])}</p>'
           + (f'<div class="replies">{replies}</div>' if replies else "") + "</div>") if r.get("question") else ""
    media = render_media(r)
    return (f'<details id="round-{r["id"]}"{" open" if latest else ""}><summary>'
            f'<span class="rid">{escape(r["id"])}</span><span class="date">{r["date"]}</span>'
            f'<span class="htitle">{escape(r["heading"])}</span>{verdict}</summary><div class="body">'
            f'{ask}<div class="block"><div class="label">Bối cảnh</div><div class="text">{paragraphs(r["context"])}</div></div>'
            f'{feedback}{media}</div></details>')


def render(page, data):
    rounds = data["rounds"]
    latest = rounds[-1] if rounds else None
    toc = "".join(
        f'<a href="#round-{escape(r["id"])}" class="{"latest" if r is latest else ("done" if r.get("verdict") else "")}">'
        f'{escape(r["id"])}</a>' for r in reversed(rounds))
    status = ("Vòng mới nhất ở trên cùng và đang mở; bấm vào vòng cũ để xem lại."
              if latest and not latest.get("verdict") else "Mọi vòng đã có kết luận.")
    html = Template(TEMPLATE.read_text(encoding="utf-8")).safe_substitute(
        title=escape(data["title"]), status=status, toc=toc, marker=MARKER,
        rounds="\n".join(render_round(r, r is latest) for r in reversed(rounds)))
    atomic_write(page, html)


# ---------- commands ----------

def load(page):
    side = sidecar(page)
    if side.exists():
        return json.loads(side.read_text(encoding="utf-8"))
    if page.exists():
        return migrate(page)
    return None


def save(page, data):
    page.parent.mkdir(parents=True, exist_ok=True)
    atomic_write(sidecar(page), json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    render(page, data)
    print(page)


def add_round(page, data, args):
    for name in ("round", "heading", "context", "question", "media"):
        if not getattr(args, name):
            raise ValueError(f"--{name} is required to add a round")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", args.round):
        raise ValueError("Round ID must use letters, digits or hyphens")
    if args.at is not None and (not math.isfinite(args.at) or args.at < 0):
        raise ValueError("Playback marker must be a finite, non-negative number")
    if data is None:
        if not args.title:
            raise ValueError("--title is required to create the page")
        data = {"title": args.title, "rounds": []}
    elif args.title:
        raise ValueError("Omit --title when adding a round")
    if any(r["id"] == args.round for r in data["rounds"]):
        raise ValueError(f"Round already exists: {args.round}")
    media = []
    for label, source, note, group in args.media:
        file = Path(source).resolve(strict=True)
        if not file.is_file() or file.suffix.lower() not in VIDEO | AUDIO | IMAGE:
            raise ValueError(f"Not a supported audio/video/image file: {source}")
        item = {"label": label, "file": Path(os.path.relpath(file, page.parent)).as_posix(), "note": note}
        if group is not None:
            item["group"] = group
        media.append(item)
    data["rounds"].append({"id": args.round, "date": args.date.isoformat(), "heading": args.heading,
                           "context": args.context, "feedback": args.feedback, "question": args.question,
                           "replies": args.reply or [], "groups": args.groups or [], "media": media, "at": args.at, "verdict": None})
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("--title")
    parser.add_argument("--round")
    parser.add_argument("--heading")
    parser.add_argument("--date", type=date.fromisoformat, default=date.today())
    parser.add_argument("--context")
    parser.add_argument("--feedback")
    parser.add_argument("--question")
    parser.add_argument("--reply", action="append", help="ready-to-copy answer; repeat per option")
    parser.add_argument("--group", nargs=2, action=GroupAction, dest="groups", metavar=("TITLE", "TEXT"),
                        help="start a group; the --media items after it belong to it (heading + context box)")
    parser.add_argument("--media", nargs=3, action=MediaAction, metavar=("LABEL", "FILE", "NOTE"))
    parser.add_argument("--at", type=float)
    parser.add_argument("--verdict", nargs=2, metavar=("ROUND", "TEXT"), help="record the user's decision on a round")
    parser.add_argument("--rebuild", action="store_true", help="re-render from the sidecar with the current template")
    args = parser.parse_args()
    try:
        page = args.html.resolve()
        if page.suffix.lower() != ".html":
            raise ValueError("Output must be an .html file")
        data = load(page)
        if args.verdict:
            if data is None:
                raise ValueError("No such review page")
            rid, text = args.verdict
            match = [r for r in data["rounds"] if r["id"] == rid]
            if not match:
                raise ValueError(f"No round {rid}")
            match[0]["verdict"] = text
        elif args.rebuild:
            if data is None:
                raise ValueError("No such review page")
        else:
            data = add_round(page, data, args)
        save(page, data)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
