#!/usr/bin/env python3
"""Episode data hub: registry, script spine, assets, validation, index.

  init         create data/episode.json (finds brief, INTRO, outline, research notes, script parts)
  stage        set a production stage status
  part         set a script part's status (draft|review|approved|superseded)
  video        split the project into videos (default: one implicit V01 with every part)
  sync-script  extract scripts-en/SCP-XXXX/partNN-review.md into data/script/partNN.json
               with STABLE line IDs (kept across revisions, never reused)
  asset        register or update a media asset (e.g. music the user found)
  validate     schema + cross-reference check of every episode document
  index        rebuild data/index.json
  show         print the index

Data contract: .agents/skills/scp-studio-data/SKILL.md
"""

import argparse
import contextlib
import difflib
import io
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import studio_store as store  # noqa: E402

STAGES = ["research", "outline", "intro", "script", "voice", "visuals", "sound", "edit", "qa", "publish"]
LINE = re.compile(r"^\*\*(NARRATOR|ROLE_[A-Z0-9_]+):\*\*\s*(.+?)\s*$")
SCENE = re.compile(r"^##\s+([A-Z]+[0-9]+[A-Za-z]?)\b\s*(?:[—–-]\s*)?(.*)$")
SCENE_NOTE = re.compile(r"^\*\*(Giải thích cảnh|Coverage):\*\*\s*(.+)$")
CUE = re.compile(r"^\[(AUDIO_SCENE|VISUAL|SFX|MUSIC)\s+([A-Za-z0-9-]+)\s*:?\s*([^\]]*)\]\s*$")
REDACTION = re.compile(r"\[REDACTION SFX\]")
TAG = re.compile(r"\[[^\]]*\]")
MARK = "⟦R⟧"


# ---------------------------------------------------------------- cleaning

def clean_line(text):
    """(spoken, marked, redactions, removed_tags). A redaction cue is spoken as the placeholder
    "redacted" (timeline_tool.py replaces it with the fixed noise); marked keeps [REDACTION]."""
    text = re.sub(r"\*\*|__|(?<!\w)[*_](?=\S)|(?<=\S)[*_](?!\w)|`", "", text)
    redactions = len(REDACTION.findall(text))
    text = re.sub(REDACTION.pattern + r"((?:['’\-]\w+)*)", lambda m: f" {MARK}{m.group(1)} ", text)
    others = TAG.findall(text)
    text = TAG.sub(" ", text)
    text = re.sub(r"\s+([,.;:?!])", r"\1", re.sub(r"\s{2,}", " ", text)).strip()
    marked = text.replace(MARK, "[REDACTION]")
    # " — redacted — " gives the voice a slot of its own; a suffix such as 's stays attached.
    spoken = re.sub(MARK + r"((?:['’\-]\w+)*)", lambda m: f" — redacted{m.group(1)} — ", text)
    spoken = re.sub(r"\s{2,}", " ", spoken)
    spoken = re.sub(r"(—\s*){2,}", "— ", spoken)
    spoken = re.sub(r"\s*—\s*([,.;:?!])", r"\1", spoken)   # sentence punctuation already pauses
    spoken = re.sub(r"\s*—\s*$", "", spoken).strip()
    if spoken.startswith("— redacted"):
        spoken = "Redacted" + spoken[len("— redacted"):]
    spoken = re.sub(r"^—\s*", "", spoken).strip()
    return spoken, marked, redactions, others


def parse_script(source):
    scenes, lines, warnings = [], [], []
    scene, last = None, None

    def ensure_scene():
        nonlocal scene
        if scene is None:
            scene = {"id": "PRE", "order": 1, "title": "", "notes_vi": "", "coverage": "", "source_line": 1, "cues": []}
            scenes.append(scene)
        return scene

    for number, line in enumerate(source.read_text(encoding="utf-8").splitlines(), start=1):
        heading = SCENE.match(line)
        if heading:
            scene = {"id": heading.group(1), "order": len(scenes) + 1, "title": heading.group(2).strip(),
                     "notes_vi": "", "coverage": "", "source_line": number, "cues": []}
            scenes.append(scene)
            last = None
            continue
        note = SCENE_NOTE.match(line)
        if note and scene is not None:
            scene["notes_vi" if note.group(1) == "Giải thích cảnh" else "coverage"] = note.group(2).strip()
            last = None
            continue
        cue = CUE.match(line.strip())
        if cue and scene is not None:
            scene["cues"].append({"kind": cue.group(1), "label": cue.group(2), "text": cue.group(3).strip(), "source_line": number})
            last = None
            continue
        if line.startswith(">") and last is not None:
            last["text_vi"] = (last["text_vi"] + " " + line.lstrip("> ").strip()).strip()
            continue
        found = LINE.match(line)
        if not found:
            if line.strip():
                last = None
            continue
        role, raw = found.groups()
        text, marked, redactions, others = clean_line(raw)
        if others:
            warnings.append(f"line {number}: removed non-spoken tags {others}")
        if not re.search(r"[A-Za-z0-9]", text):
            warnings.append(f"line {number}: nothing speakable after cleaning; skipped")
            last = None
            continue
        last = {"scene": ensure_scene()["id"], "role": role, "text": text, "text_marked": marked, "text_vi": "",
                "source_text": raw, "text_hash": store.short_hash(role + "\n" + text), "redactions": redactions,
                "chars": len(text), "source_line": number}
        lines.append(last)
    return scenes, lines, warnings


# ---------------------------------------------------------------- stable IDs

def assign_ids(part, new_lines, old_doc, episode_parts=None):
    """Give each parsed line an ID. Unchanged lines (same role+text) keep their ID wherever they
    moved; revised lines keep the ID of the line they replaced in place (same role); everything
    else gets a fresh ID. IDs of removed lines stay reserved. Returns (lines, removed, stats)."""
    stamp = store.now()
    old_lines = old_doc["lines"] if old_doc else []
    reserved = {l["id"] for l in old_lines} | {l["id"] for l in (old_doc or {}).get("removed", [])}
    counters = {}
    for lid in reserved:
        prefix, num = lid.rsplit("-", 1)
        counters[prefix] = max(counters.get(prefix, 0), int(num))

    def fresh(scene):
        prefix = f"{part}-{scene}"
        counters[prefix] = counters.get(prefix, 0) + 1
        return f"{prefix}-{counters[prefix]:03d}"

    part_status = next((p.get("status") for p in (episode_parts or []) if p.get("part") == part), None)

    def carry(new, old):
        if old.get("text_history"):
            new["text_history"] = list(old["text_history"])

    def revise(new, old):
        """Keep the replaced wording: before/after pairs are what the learning loop harvests."""
        new["text_history"] = list(old.get("text_history", [])) + [{
            "text": old["text"], "text_hash": old["text_hash"], "replaced_at": stamp,
            "part_status": part_status}]

    matched_old = set()
    stats = {"kept": 0, "revised": 0, "added": 0, "removed": 0}
    matcher = difflib.SequenceMatcher(None, [l["text_hash"] for l in old_lines],
                                      [l["text_hash"] for l in new_lines], autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            for old, new in zip(old_lines[i1:i2], new_lines[j1:j2]):
                new.update(id=old["id"], first_synced_at=old["first_synced_at"], text_changed_at=old["text_changed_at"])
                carry(new, old)
                matched_old.add(old["id"])
                stats["kept"] += 1
        elif tag == "replace":
            for k, new in enumerate(new_lines[j1:j2]):
                old = old_lines[i1 + k] if i1 + k < i2 else None
                if old and old["role"] == new["role"]:
                    new.update(id=old["id"], first_synced_at=old["first_synced_at"], text_changed_at=stamp)
                    revise(new, old)
                    matched_old.add(old["id"])
                    stats["revised"] += 1
    # Moved lines: same text found elsewhere in the old part.
    unmatched_old = {}
    for old in old_lines:
        if old["id"] not in matched_old:
            unmatched_old.setdefault(old["text_hash"], []).append(old)
    for new in new_lines:
        if "id" in new:
            continue
        pool = unmatched_old.get(new["text_hash"])
        if pool:
            old = pool.pop(0)
            new.update(id=old["id"], first_synced_at=old["first_synced_at"], text_changed_at=old["text_changed_at"])
            carry(new, old)
            matched_old.add(old["id"])
            stats["kept"] += 1
        else:
            new.update(id=fresh(new["scene"]), first_synced_at=stamp, text_changed_at=None)
            stats["added"] += 1
    removed = list((old_doc or {}).get("removed", []))
    for old in old_lines:
        if old["id"] not in matched_old:
            removed.append({**old, "removed_at": stamp, "part_status": part_status})
            stats["removed"] += 1
    for order, line in enumerate(new_lines, start=1):
        line["order"] = order
    return new_lines, removed, stats


def cmd_sync_script(args):
    source = Path(args.script).resolve()
    match = re.search(r"part(\d+)", source.name)
    if not source.is_file() or not match:
        sys.exit("Give a review script such as scripts-en/SCP-XXXX/part01-review.md")
    number = int(match.group(1))
    part = f"P{number:02d}"
    scenes, lines, warnings = parse_script(source)
    if not lines:
        sys.exit("No **NARRATOR:** / **ROLE_X:** lines found.")
    old = store.load(args.episode, "script_part", number, default={}) or None
    ep_doc = store.load(args.episode, "episode", default={}) or {}
    lines, removed, stats = assign_ids(part, lines, old, ep_doc.get("parts"))
    doc = {"part": part, "source": {"path": store.rel(source), "sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
                                    "synced_at": store.now()},
           "scenes": scenes, "lines": [{k: l[k] for k in LINE_KEYS if k in l} for l in lines], "removed": removed}
    path = store.save(args.episode, "script_part", doc, part=number)
    ensure_episode_part(args.episode, part, store.rel(source))
    roles = {}
    for l in lines:
        roles.setdefault(l["role"], [0, 0])
        roles[l["role"]][0] += 1
        roles[l["role"]][1] += l["chars"]
    print(f"Synced {len(lines)} lines in {len(scenes)} scenes -> {store.rel(path)}")
    for role, (count, chars) in sorted(roles.items()):
        print(f"  {role:<20} {count:>4} lines {chars:>7} chars")
    if old:
        print("IDs: " + ", ".join(f"{k} {v}" for k, v in stats.items()))
    for warning in warnings:
        print("WARNING " + warning, file=sys.stderr)


LINE_KEYS = ["id", "order", "scene", "role", "text", "text_marked", "text_vi", "source_text", "text_hash",
             "redactions", "chars", "source_line", "first_synced_at", "text_changed_at", "text_history"]


# ---------------------------------------------------------------- episode

def default_episode(episode):
    ep = store.episode_dir(episode)
    def exists(path):
        return store.rel(path) if path.exists() else None
    intros = sorted(store.rel(p) for p in ep.glob("INTRO_v*.md"))
    return {
        "title": "",
        "docs": {
            "brief": exists(ep / "EPISODE_BRIEF.md"),
            "intro": intros,
            "visual_bible": exists(ep / "VISUAL_BIBLE.md"),
            "outline": exists(store.REPO / "scripts-en" / episode / "outline.md"),
            "research_notes": exists(store.REPO / "research" / episode / "notes.md"),
        },
        "parts": [],
        "stages": {s: {"status": "unknown", "note_vi": "", "updated_at": None} for s in STAGES},
    }


def add_part(doc, part, script_path):
    """Register a part; with explicit videos, a new part joins the last video (split later on request)."""
    if any(p["part"] == part for p in doc["parts"]):
        return False
    doc["parts"].append({"part": part, "script_path": script_path, "status": "draft", "note_vi": ""})
    doc["parts"].sort(key=lambda p: p["part"])
    if doc.get("videos"):
        doc["videos"][-1]["parts"].append(part)
    return True


def ensure_episode_part(episode, part, script_path):
    doc = store.load(episode, "episode", default={}) or default_episode(episode)
    if add_part(doc, part, script_path):
        store.save(episode, "episode", doc)


def load_locked(episode, kind, args):
    """Load for editing; --revision (sent by the web app) makes a stale edit fail instead of overwriting."""
    doc = store.load(episode, kind)
    expected = getattr(args, "revision", None)
    current = doc.get("revision") or 0          # documents written before revisions existed count as 0
    if expected is not None and current != expected:
        raise store.ConflictError(f"{kind} is at revision {current}, edit was based on {expected}; reload")
    return doc


def cmd_init(args):
    if store.doc_path(args.episode, "episode").exists() and not args.refresh_docs:
        sys.exit("episode.json exists (use --refresh-docs to re-detect document paths).")
    doc = store.load(args.episode, "episode", default={}) or default_episode(args.episode)
    if args.refresh_docs:
        doc["docs"].update(default_episode(args.episode)["docs"])
    if args.title is not None:
        doc["title"] = args.title
    for script in sorted((store.REPO / "scripts-en" / args.episode).glob("part[0-9]*-review.md")):
        number = int(re.search(r"part(\d+)", script.name).group(1))
        part = f"P{number:02d}"
        add_part(doc, part, store.rel(script))
    store.save(args.episode, "episode", doc)
    print(json.dumps(doc["docs"], ensure_ascii=False, indent=1))
    print("parts:", [p["part"] for p in doc["parts"]])


def cmd_stage(args):
    doc = load_locked(args.episode, "episode", args)
    doc["stages"][args.stage] = {"status": args.status, "note_vi": args.note or "", "updated_at": store.now()}
    store.save(args.episode, "episode", doc)
    print(f"{args.stage}: {args.status}")


def cmd_part(args):
    doc = load_locked(args.episode, "episode", args)
    part = f"P{args.part:02d}"
    entry = next((p for p in doc["parts"] if p["part"] == part), None)
    if not entry:
        sys.exit(f"{part} not registered; run sync-script first.")
    entry["status"] = args.status
    if args.note is not None:
        entry["note_vi"] = args.note
    store.save(args.episode, "episode", doc)
    print(f"{part}: {args.status}")


def video_id(value):
    if not re.match(r"^V[0-9]{2,}$", value):
        raise argparse.ArgumentTypeError("video ID looks like V01")
    return value


def cmd_video(args):
    """Create/update a video. Giving --parts moves those parts into it (out of any other video).
    The first explicit call materialises the implicit V01, so splitting never loses a part."""
    doc = load_locked(args.episode, "episode", args)
    if not doc.get("videos"):
        doc["videos"] = [{k: v for k, v in video.items() if k != "implicit"} for video in store.effective_videos(doc)]
    video = next((v for v in doc["videos"] if v["id"] == args.id), None)
    if video is None:
        if not args.parts:
            sys.exit(f"{args.id} is new: give --parts for it (a video must hold at least one part).")
        video = {"id": args.id, "title": "", "parts": [], "status": "planned", "note_vi": "", "youtube_url": None}
        doc["videos"].append(video)
    if args.parts:
        known = {p["part"] for p in doc["parts"]}
        wanted = [f"P{int(str(p).lstrip('Pp')):02d}" for p in args.parts]
        unknown = [p for p in wanted if p not in known]
        if unknown:
            sys.exit(f"unknown parts {unknown}; registered: {sorted(known)}")
        for other in doc["videos"]:
            other["parts"] = [p for p in other["parts"] if p not in wanted]
        video["parts"] = sorted(set(video["parts"]) | set(wanted))
        emptied = [v["id"] for v in doc["videos"] if not v["parts"] and v is not video]
        if emptied:
            sys.exit(f"moving {wanted} would leave {emptied} with no parts; move or merge explicitly.")
    for key in ("title", "status", "youtube_url"):
        if getattr(args, key) is not None:
            video[key] = getattr(args, key)
    if args.note is not None:
        video["note_vi"] = args.note
    doc["videos"].sort(key=lambda v: v["id"])
    store.save(args.episode, "episode", doc)
    for v in doc["videos"]:
        print(f"{v['id']}: {v['status']} {v['parts']} {v['title']}")


# ---------------------------------------------------------------- assets

ASSET_TYPES = {"IMG": "image", "CLIP": "clip", "SFX": "sfx", "AMB": "ambience", "MUS": "music"}


def cmd_asset(args):
    prefix = args.id.split("-", 1)[0]
    if prefix not in ASSET_TYPES:
        sys.exit("asset ID must start with IMG-, CLIP-, SFX-, AMB- or MUS-")
    doc = store.load(args.episode, "assets", default=store.empty("assets", args.episode))
    if getattr(args, "revision", None) is not None and (doc.get("revision") or 0) != args.revision:
        raise store.ConflictError(f"assets is at revision {doc.get('revision') or 0}, edit was based on {args.revision}; reload")
    current = next((a for a in doc["assets"] if a["id"] == args.id), None)
    if current is None and getattr(args, "existing", False):
        sys.exit(f"{args.id} is not in assets.json")
    asset = dict(current) if current else {
        "id": args.id, "type": ASSET_TYPES[prefix], "origin": args.origin or "found", "path": None, "sidecar": None,
        "parent_id": None, "request": None,
        "source": {"site": None, "page_url": None, "file_url": None, "creator": None},
        "license": {"name": None, "class": "unverified", "evidence": None, "credit_text": None},
        "tech": {}, "status": "missing", "uses": [], "notes": ""}
    if args.origin:
        asset["origin"] = args.origin
    if args.path:
        path = Path(args.path).resolve()
        asset["path"] = store.rel(path)
        if path.is_file():
            asset["tech"] = {**asset["tech"], "bytes": path.stat().st_size, "sha256": store.file_sha256(path)}
            if asset["status"] == "missing":
                asset["status"] = "downloaded"
    for key, field in (("site", "site"), ("page_url", "page_url"), ("creator", "creator")):
        if getattr(args, key):
            asset["source"][field] = getattr(args, key)
    if args.license:
        asset["license"]["name"] = args.license
    if args.license_class:
        asset["license"]["class"] = args.license_class
    if args.evidence:
        asset["license"]["evidence"] = store.rel(Path(args.evidence).resolve())
    if args.credit:
        asset["license"]["credit_text"] = args.credit
    if args.parent:
        asset["parent_id"] = args.parent
    if args.status:
        asset["status"] = args.status
    if args.clear_uses:  # replace, not append (e.g. after a script line is removed)
        asset["uses"] = []
    if args.use_scene or args.use_lines:
        asset["uses"].append({"scene_id": args.use_scene, "line_ids": args.use_lines or [], "note": args.use_note or ""})
    if args.note is not None:
        asset["notes"] = args.note
    store.upsert_asset(args.episode, asset)
    print(f"{args.id}: {asset['status']} ({asset['path']})")


def cmd_asset_bulk_clear(args):
    ids = args.ids
    if not 1 <= len(ids) <= 500 or len(ids) != len(set(ids)):
        raise store.DataError("Danh sách phải có 1–500 ID không trùng.")
    doc = store.load(args.episode, "assets", default=store.empty("assets", args.episode))
    if (doc.get("revision") or 0) != args.revision:
        raise store.ConflictError("Danh sách asset đã thay đổi. Hãy tải lại và chọn lại.")
    by_id = {asset["id"]: asset for asset in doc["assets"]}
    for asset_id in ids:
        asset = by_id.get(asset_id)
        if not asset:
            raise store.DataError(f"Không tìm thấy asset {asset_id}.")
        license_info = asset["license"]
        if (asset["status"] not in {"downloaded", "generated", "inspected"}
                or not asset["path"]
                or license_info["class"] not in {"ok", "sharealike", "generated"}
                or not (license_info["name"] or "").strip()):
            raise store.DataError(f"{asset_id} không đủ điều kiện duyệt nhanh quyền.")
    now = store.now()
    for asset_id in ids:
        by_id[asset_id].update(status="cleared", updated_at=now)
    store.save(args.episode, "assets", doc)
    print(f"Đã xác nhận quyền cho {len(ids)} asset.")

# ---------------------------------------------------------------- checks

def cmd_validate(args):
    episodes = [args.episode] if args.episode else sorted(
        p.parent.name for p in (store.REPO / "production").glob("SCP-*/data"))
    failed = False
    for episode in episodes:
        problems = store.validate_episode(episode)
        print(f"{episode}: {'OK' if not problems else f'{len(problems)} problem(s)'}")
        for problem in problems:
            print("  " + problem)
        failed |= bool(problems)
    sys.exit(1 if failed else 0)


def cmd_index(args):
    store.save(args.episode, "index", store.build_index(args.episode), rebuild_index=False)
    print(store.rel(store.doc_path(args.episode, "index")))


def cmd_show(args):
    print(json.dumps(store.build_index(args.episode), ensure_ascii=False, indent=1))


def cmd_voice_review(args):
    # Keep CLI and Studio verdict semantics in one domain tool (no gateway calls).
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "voice"))
    from voice_tool import cmd_review
    args.actor = "user"
    cmd_review(args)

def cmd_voice_bulk_review(args):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "voice"))
    from voice_tool import cmd_bulk_review
    cmd_bulk_review(args)

def cmd_voice_casting(args):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "voice"))
    from voice_tool import cmd_casting
    cmd_casting(args)


def cmd_youtube(args):
    # Studio's YouTube page: one revision-checked action through the domain tool (never calls YouTube).
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "youtube"))
    from youtube_tool import apply_payload
    try:
        apply_payload(args.episode, json.loads(args.payload))
    except (KeyError, ValueError) as exc:
        raise store.DataError(f"payload không hợp lệ: {exc}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--json", action="store_true",
                        help="machine output for the web app: one JSON object {ok, command, output, error, conflict}")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("init")
    p.add_argument("--episode", required=True)
    p.add_argument("--title")
    p.add_argument("--refresh-docs", action="store_true")
    p = sub.add_parser("stage")
    p.add_argument("--episode", required=True)
    p.add_argument("--stage", required=True, choices=STAGES)
    p.add_argument("--status", required=True, choices=["unknown", "not_started", "in_progress", "review", "done", "blocked"])
    p.add_argument("--note")
    p = sub.add_parser("part")
    p.add_argument("--episode", required=True)
    p.add_argument("--part", type=int, required=True)
    p.add_argument("--status", required=True, choices=["draft", "review", "approved", "superseded"])
    p.add_argument("--note")
    p = sub.add_parser("video")
    p.add_argument("--episode", required=True)
    p.add_argument("--id", required=True, type=video_id)
    p.add_argument("--parts", nargs="+", help="parts to put in this video, e.g. P03 P04 (moved out of other videos)")
    p.add_argument("--title")
    p.add_argument("--status", choices=["planned", "in_progress", "review", "done", "published"])
    p.add_argument("--youtube-url")
    p.add_argument("--note")
    for name in ("stage", "part", "video"):
        sub.choices[name].add_argument("--revision", type=int,
                                       help="revision of episode.json the edit is based on (optimistic lock)")
    p = sub.add_parser("sync-script")
    p.add_argument("script")
    p.add_argument("--episode", required=True)
    p = sub.add_parser("asset")
    p.add_argument("--episode", required=True)
    p.add_argument("--id", required=True)
    p.add_argument("--origin", choices=["found", "generated", "derived", "recorded"])
    p.add_argument("--path")
    p.add_argument("--site")
    p.add_argument("--page-url")
    p.add_argument("--creator")
    p.add_argument("--license")
    p.add_argument("--license-class", choices=["ok", "sharealike", "unverified", "reject", "generated"])
    p.add_argument("--evidence")
    p.add_argument("--credit")
    p.add_argument("--parent")
    p.add_argument("--status", choices=["candidate", "missing", "downloaded", "generated", "inspected", "cleared", "rejected"])
    p.add_argument("--use-scene")
    p.add_argument("--use-lines", nargs="+")
    p.add_argument("--use-note")
    p.add_argument("--clear-uses", action="store_true", help="drop existing uses before adding --use-scene/--use-lines")
    p.add_argument("--note")
    p.add_argument("--revision", type=int, help="revision of assets.json the edit is based on (optimistic lock)")
    p.add_argument("--existing", action="store_true", help="fail instead of creating a new asset (web app edits)")
    p = sub.add_parser("asset-bulk-clear", help="confirm usage rights for selected assets")
    p.add_argument("--episode", required=True)
    p.add_argument("--revision", type=int, required=True)
    p.add_argument("--ids", nargs="+", required=True)
    p = sub.add_parser("validate")
    p.add_argument("--episode")
    p = sub.add_parser("voice-review", help="record a user's voice verdict via voice_tool")
    p.add_argument("--episode", required=True)
    p.add_argument("--part", type=int, required=True)
    p.add_argument("--line", required=True)
    p.add_argument("--choose", type=int)
    p.add_argument("--status", required=True, choices=["pending", "approved", "needs_retake"])
    p.add_argument("--note")
    p.add_argument("--revision", type=int, required=True)
    p.add_argument("--script-revision", type=int, required=True)
    p.add_argument("--cast-revision", type=int)
    p = sub.add_parser("voice-bulk-review", help="approve several routine takes on the user's request")
    p.add_argument("--episode", required=True)
    p.add_argument("--part", type=int, required=True)
    p.add_argument("--lines", nargs="+", required=True)
    p.add_argument("--revision", type=int, required=True)
    p.add_argument("--script-revision", type=int, required=True)
    p.add_argument("--cast-revision", type=int, required=True)
    p = sub.add_parser("voice-casting", help="offline casting proposals, approvals, audition plans and verdicts")
    p.add_argument("--episode", required=True)
    p.add_argument("--payload", required=True, help="JSON mutation with cast and script revisions")
    p = sub.add_parser("youtube", help="YouTube package/gate/schedule/upload-record action via youtube_tool")
    p.add_argument("--episode", required=True)
    p.add_argument("--payload", required=True, help='JSON {"action", "video", "revision", ...}')
    for name in ("index", "show"):
        p = sub.add_parser(name)
        p.add_argument("--episode", required=True)
    args = parser.parse_args()
    command = {"init": cmd_init, "stage": cmd_stage, "part": cmd_part, "video": cmd_video,
               "sync-script": cmd_sync_script, "asset": cmd_asset, "asset-bulk-clear": cmd_asset_bulk_clear,
               "validate": cmd_validate, "index": cmd_index, "show": cmd_show,
               "voice-review": cmd_voice_review, "voice-bulk-review": cmd_voice_bulk_review,
               "voice-casting": cmd_voice_casting, "youtube": cmd_youtube}[args.command]
    if not args.json:
        try:
            command(args)
        except store.DataError as exc:
            sys.exit(f"ERROR: {exc}")
        return
    buffer = io.StringIO()
    result = {"ok": True, "command": args.command, "episode": getattr(args, "episode", None),
              "output": "", "error": None, "conflict": False}
    try:
        with contextlib.redirect_stdout(buffer):
            command(args)
    except store.ConflictError as exc:
        result.update(ok=False, error=str(exc), conflict=True)
    except store.DataError as exc:
        result.update(ok=False, error=str(exc))
    except SystemExit as exc:
        if exc.code not in (0, None):
            result.update(ok=False, error=exc.code if isinstance(exc.code, str) else None)
    result["output"] = buffer.getvalue()
    if not result["ok"] and result["error"] is None:
        result["error"] = result["output"].strip() or "failed"
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if result["ok"] else 1)


if __name__ == "__main__":
    main()
