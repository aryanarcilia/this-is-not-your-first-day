"""Shared data layer for all episode tools (script, voice, images, sounds, assets).

Contract (see .agents/skills/scp-studio-data/SKILL.md):
  * Structured data lives in production/SCP-XXXX/data/*.json, one document per
    domain (+ one per script part), each with "schema_version" and a JSON Schema in
    tools/studio/schemas/.
  * Every write goes through save(): validated against its schema, atomic replace,
    optimistic lock on "revision" (a stale writer gets ConflictError). Invalid data is never written.
  * IDs are stable and opaque once created; documents reference each other by ID.
  * Paths are repository-relative POSIX strings; times are UTC ISO-8601.
  * index.json is derived (build_index) and never edited.
Standard library only.
"""

import hashlib
import json
import os
import re
import tempfile
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCHEMA_DIR = Path(__file__).resolve().parent / "schemas"
SCHEMA_VERSION = 1
EPISODE_RE = re.compile(r"^SCP-[A-Za-z0-9-]+$")

# document kind -> (schema file, path inside data/)
KINDS = {
    "episode": ("episode.schema.json", "episode.json"),
    "script_part": ("script-part.schema.json", "script/part{part:02d}.json"),
    "voice_cast": ("voice-cast.schema.json", "voice_cast.json"),
    "voice_part": ("voice-part.schema.json", "voice/part{part:02d}.json"),
    "images": ("images.schema.json", "images.json"),
    "sounds": ("sounds.schema.json", "sounds.json"),
    "assets": ("assets.schema.json", "assets.json"),
    "timeline": ("timeline.schema.json", "timeline/part{part:02d}.json"),
    "youtube": ("youtube.schema.json", "youtube.json"),
    "index": ("index.schema.json", "index.json"),
}


class DataError(Exception):
    pass


class ConflictError(DataError):
    """Optimistic-lock failure: the document was written by someone else after it was loaded."""


# ------------------------------------------------------------------ basics

def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def short_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def file_sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def rel(path, repo=None):
    repo = Path(repo or REPO).resolve()
    path = Path(path).resolve()
    return path.relative_to(repo).as_posix() if path.is_relative_to(repo) else path.as_posix()


def episode_dir(episode, repo=None):
    if not EPISODE_RE.match(episode or ""):
        raise DataError(f"episode must look like SCP-6820, got {episode!r}")
    return Path(repo or REPO) / "production" / episode


def doc_path(episode, kind, part=None, repo=None):
    _, pattern = KINDS[kind]
    return episode_dir(episode, repo) / "data" / pattern.format(part=int(part or 0))


# ------------------------------------------------------------------ schema

_SCHEMAS = {}


def schema(kind):
    name = KINDS[kind][0]
    if name not in _SCHEMAS:
        _SCHEMAS[name] = json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))
    return _SCHEMAS[name]


_TYPES = {
    "string": str, "integer": int, "number": (int, float), "boolean": bool,
    "object": dict, "array": list, "null": type(None),
}


def _type_ok(value, expected):
    for name in expected if isinstance(expected, list) else [expected]:
        kind = _TYPES[name]
        if name in {"integer", "number"} and isinstance(value, bool):
            continue
        if isinstance(value, kind):
            return True
    return False


def validate(value, sch, root=None, path="$"):
    """Small JSON Schema subset validator. Returns a list of 'path: problem' strings."""
    root = root or sch
    errors = []
    if "$ref" in sch:
        name = sch["$ref"].split("/")[-1]
        return validate(value, root["$defs"][name], root, path)
    for sub in sch.get("allOf", []):
        errors += validate(value, sub, root, path)
    if "type" in sch and not _type_ok(value, sch["type"]):
        return errors + [f"{path}: expected {sch['type']}, got {type(value).__name__}"]
    if "const" in sch and value != sch["const"]:
        errors.append(f"{path}: must be {sch['const']!r}")
    if "enum" in sch and value not in sch["enum"]:
        errors.append(f"{path}: {value!r} not in {sch['enum']}")
    if isinstance(value, str) and "pattern" in sch and not re.search(sch["pattern"], value):
        errors.append(f"{path}: {value!r} does not match {sch['pattern']}")
    if isinstance(value, (int, float)) and not isinstance(value, bool) and "minimum" in sch and value < sch["minimum"]:
        errors.append(f"{path}: below minimum {sch['minimum']}")
    if isinstance(value, dict):
        for key in sch.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing '{key}'")
        props = sch.get("properties", {})
        names = sch.get("propertyNames")
        for key, item in value.items():
            if names:
                errors += validate(key, names, root, f"{path}.<{key}>")
            if key in props:
                errors += validate(item, props[key], root, f"{path}.{key}")
            elif sch.get("additionalProperties") is False:
                errors.append(f"{path}: unexpected '{key}'")
            elif isinstance(sch.get("additionalProperties"), dict):
                errors += validate(item, sch["additionalProperties"], root, f"{path}.{key}")
    if isinstance(value, list) and "items" in sch:
        for number, item in enumerate(value):
            errors += validate(item, sch["items"], root, f"{path}[{number}]")
    return errors


# ------------------------------------------------------------------ io

def load(episode, kind, part=None, repo=None, default=None):
    path = doc_path(episode, kind, part, repo)
    if not path.is_file():
        if default is not None:
            return default
        raise DataError(f"{rel(path, repo)} not found")
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != SCHEMA_VERSION:
        raise DataError(f"{rel(path, repo)}: schema_version {data.get('schema_version')} != {SCHEMA_VERSION}")
    return data


def save(episode, kind, data, part=None, repo=None, rebuild_index=True):
    """Validate then atomically write a document; refresh the derived index."""
    path = doc_path(episode, kind, part, repo)
    on_disk = 0
    if path.is_file():
        on_disk = json.loads(path.read_text(encoding="utf-8")).get("revision", 0)
    if data.get("revision") is not None and data["revision"] != on_disk:
        raise ConflictError(f"{rel(path, repo)} changed since it was loaded (revision {data['revision']} -> {on_disk}); "
                            "reload and re-apply the change")
    data["schema_version"] = SCHEMA_VERSION
    data["episode"] = episode
    data["updated_at"] = now()
    data["revision"] = on_disk + 1
    problems = validate(data, schema(kind))
    if problems:
        data["revision"] = on_disk if on_disk else None
        raise DataError(f"refusing to write invalid {kind}:\n  " + "\n  ".join(problems[:20]))
    write_json(path, data)
    if rebuild_index and kind != "index":
        save(episode, "index", build_index(episode, repo), repo=repo, rebuild_index=False)
    return path


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".tmp-", suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    os.replace(tmp, path)


def empty(kind, episode):
    base = {"schema_version": SCHEMA_VERSION, "episode": episode, "updated_at": now()}
    return {**base, **{
        "images": {"visual_bible": None, "requests": []},
        "sounds": {"cues": []},
        "assets": {"assets": []},
        "voice_cast": {"allow_shared_voices": False, "roles": {}, "pronunciations": {}},
        "youtube": {"videos": {}},
    }[kind]}


def effective_videos(episode_doc):
    """Videos of a project. No explicit list = one implicit V01 holding every part (the default).
    Parts not claimed by any explicit video are reported by validate_episode, not silently assigned."""
    explicit = (episode_doc or {}).get("videos") or []
    if explicit:
        return explicit
    return [{"id": "V01", "title": (episode_doc or {}).get("title", ""), "status": "in_progress", "note_vi": "",
             "parts": [p["part"] for p in (episode_doc or {}).get("parts", [])], "implicit": True}]


def script_parts(episode, repo=None):
    folder = episode_dir(episode, repo) / "data" / "script"
    return sorted(int(p.stem[4:]) for p in folder.glob("part[0-9]*.json"))


# ------------------------------------------------------------------ voice state (shared by tools + index)

def effective_spoken_text(text, cast):
    for written, spoken in (cast or {}).get("pronunciations", {}).items():
        # Same word boundaries as spokenText() in studio/server/src/assets/media.ts.
        text = re.sub(rf"(?<!\w){re.escape(written)}(?!\w)", lambda _m: spoken, text)
    return text

ELEVENLABS_DEFAULT_MODEL = "eleven_v4"


def role_provider(entry):
    """'aryice' (default, also for every legacy entry) or 'elevenlabs'."""
    return (entry or {}).get("provider") or "aryice"


def role_model(entry, cast=None):
    return (entry or {}).get("model_id") or ((cast or {}).get("elevenlabs") or {}).get("default_model") \
        or ELEVENLABS_DEFAULT_MODEL


def take_matches(line, take, cast=None, voice_line=None):
    """A take is current when text, approved provider + voice (+ model, settings and
    tagged delivery for ElevenLabs) and the effective spoken text all still match.
    Mirrored by takeMatches() in studio/server/src/assets/media.ts."""
    if take["text_hash"] != line["text_hash"]:
        return False
    if cast is None:
        return True  # Legacy callers without a cast document.
    entry = cast.get("roles", {}).get(line["role"], {})
    spoken = effective_spoken_text(line["text"], cast)
    if not (entry.get("status") == "approved" and take.get("voice") == entry.get("voice")
            and (take.get("spoken_text") or line["text"]) == spoken):
        return False
    provider = role_provider(entry)
    if (take.get("provider") or "aryice") != provider:
        return False
    if provider == "elevenlabs":
        if take.get("model_id") != role_model(entry, cast) or take.get("voice_settings") != entry.get("voice_settings"):
            return False
        expected = ((voice_line or {}).get("delivery") or {}).get("text") or spoken
        if (take.get("delivery_text") or spoken) != expected:
            return False
    return True

def voice_state(line, voice_line, cast=None):
    """Derived state of one script line's voice: not_rendered|stale|rendered|needs_retake|approved."""
    voice_line = voice_line or {"takes": [], "review": {"status": "pending"}}
    current = current_take(line, voice_line, cast)
    status = voice_line["review"]["status"]
    if status == "approved" and current:
        return "approved"
    if status == "needs_retake":
        return "needs_retake"
    if current:
        return "rendered"
    if voice_line["takes"]:
        return "stale" if any(not take_matches(line, t, cast, voice_line) for t in voice_line["takes"]) else "not_rendered"
    return "not_rendered"


def timeline_inputs_hash(lines, voice, settings, cast=None):
    """Identity of what a timeline was built from: each line's take (or estimate) and text, plus settings."""
    keys = []
    for line in lines:
        take = current_take(line, voice["lines"].get(line["id"]), cast)
        keys.append(f"{line['id']}:{take['take'] if take else 'EST'}:{line['text_hash']}")
        if take and take.get("redaction_cuts"):
            keys.append(json.dumps(take["redaction_cuts"]))
    names = {role: entry["display_name"] for role, entry in (cast or {}).get("roles", {}).items()
             if entry.get("display_name") and role in {line["role"] for line in lines}}
    if names:
        keys.append(json.dumps(names, sort_keys=True))
    return short_hash("|".join(keys) + json.dumps(settings, sort_keys=True))


def current_take(line, voice_line, cast=None):
    takes = [t for t in (voice_line or {}).get("takes", [])
             if t["status"] in {"generated", "chosen"} and take_matches(line, t, cast, voice_line)]
    chosen = [t for t in takes if t["status"] == "chosen"]
    return (chosen or takes or [None])[-1]


# ------------------------------------------------------------------ index

def _count(items, key):
    counts = {}
    for item in items:
        counts[item[key]] = counts.get(item[key], 0) + 1
    return counts


def build_index(episode, repo=None):
    cast_inputs = load(episode, "voice_cast", repo=repo, default={}) or None
    parts = []
    voice_parts = []
    timeline_parts = []
    for number in script_parts(episode, repo):
        script = load(episode, "script_part", number, repo)
        lines = script["lines"]
        parts.append({
            "part": script["part"], "file": rel(doc_path(episode, "script_part", number, repo), repo),
            "source": script["source"]["path"], "scenes": len(script["scenes"]), "lines": len(lines),
            "chars": sum(line["chars"] for line in lines),
            "roles": sorted({line["role"] for line in lines}),
        })
        voice = load(episode, "voice_part", number, repo, default={"lines": {}})
        states, duration = {}, 0.0
        for line in lines:
            state = voice_state(line, voice["lines"].get(line["id"]), cast_inputs)
            states[state] = states.get(state, 0) + 1
            take = current_take(line, voice["lines"].get(line["id"]), cast_inputs)
            duration += (take or {}).get("duration_s") or 0
        voice_parts.append({"part": script["part"], "states": states, "rendered_duration_s": round(duration, 1)})
        timeline = load(episode, "timeline", number, repo, default={})
        if timeline:
            timeline_parts.append({
                "part": script["part"], "built_at": timeline["built_at"], "provisional": timeline["provisional"],
                "duration_s": timeline["audio"]["duration_s"], "subtitles": len(timeline["subtitles"]),
                "stale": timeline["inputs_hash"] != timeline_inputs_hash(lines, voice if "lines" in voice else {"lines": {}}, timeline["settings"], cast_inputs)})
    images = load(episode, "images", repo=repo, default=empty("images", episode))
    sounds = load(episode, "sounds", repo=repo, default=empty("sounds", episode))
    assets = load(episode, "assets", repo=repo, default=empty("assets", episode))
    cast = load(episode, "voice_cast", repo=repo, default=empty("voice_cast", episode))
    registry = load(episode, "episode", repo=repo, default={})
    videos = [{"id": v["id"], "title": v["title"], "status": v["status"], "parts": v["parts"],
               "implicit": bool(v.get("implicit"))} for v in effective_videos(registry)]
    return {
        "schema_version": SCHEMA_VERSION, "episode": episode, "updated_at": now(),
        "videos": videos,
        "script": {"parts": parts},
        "voice": {"cast_roles": _count([{"s": r["status"]} for r in cast["roles"].values()], "s"),
                  "parts": voice_parts},
        "timeline": {"parts": timeline_parts},
        "images": {"requests": _count(images["requests"], "status")},
        "sounds": {"cues": _count(sounds["cues"], "status"),
                   "candidates": sum(len(c["candidates"]) for c in sounds["cues"])},
        "assets": {"by_type": _count(assets["assets"], "type"), "by_status": _count(assets["assets"], "status")},
        "youtube": {vid: {"gate": v["gate"]["status"], "upload": v["upload"]["status"],
                          "package": v["package"]["status"],
                          "schedule": next((e["status"] for e in reversed(v["schedule"]) if e["status"] != "cancelled"), None)}
                    for vid, v in load(episode, "youtube", repo=repo, default=empty("youtube", episode))["videos"].items()},
    }


def validate_episode(episode, repo=None):
    """Validate every document of an episode plus cross-document references."""
    problems = []
    data_dir = episode_dir(episode, repo) / "data"
    docs = {}
    for kind in KINDS:
        if kind in {"script_part", "voice_part"}:
            continue
        path = doc_path(episode, kind, repo=repo)
        if path.is_file():
            docs[kind] = json.loads(path.read_text(encoding="utf-8"))
            problems += [f"{kind}: {p}" for p in validate(docs[kind], schema(kind))]
    line_ids, scene_ids = set(), set()
    # Removed lines keep their voice history; a timeline naming one is only stale until rebuilt.
    history_ids = set()
    for number in script_parts(episode, repo):
        for kind in ("script_part", "voice_part"):
            path = doc_path(episode, kind, number, repo)
            if path.is_file():
                doc = json.loads(path.read_text(encoding="utf-8"))
                problems += [f"{kind} {number}: {p}" for p in validate(doc, schema(kind))]
                if kind == "script_part":
                    line_ids |= {line["id"] for line in doc["lines"]}
                    scene_ids |= {s["id"] for s in doc["scenes"]}
                    history_ids |= {line["id"] for line in doc["lines"] + doc.get("removed", [])}
                else:
                    problems += [f"voice_part {number}: unknown line {lid}" for lid in doc["lines"] if lid not in history_ids]
        path = doc_path(episode, "timeline", number, repo)
        if path.is_file():
            doc = json.loads(path.read_text(encoding="utf-8"))
            problems += [f"timeline {number}: {p}" for p in validate(doc, schema("timeline"))]
            problems += [f"timeline {number}: unknown line {l['line_id']}" for l in doc.get("lines", []) if l["line_id"] not in history_ids]
            for key in ("srt", "map"):
                ref = doc.get("exports", {}).get(key)
                if ref and not (Path(repo or REPO) / ref).exists():
                    problems.append(f"timeline {number}: export {ref} missing")
    if docs.get("episode", {}).get("videos"):
        known_parts = {p["part"] for p in docs["episode"]["parts"]}
        seen_videos, owner = set(), {}
        for video in docs["episode"]["videos"]:
            if video["id"] in seen_videos:
                problems.append(f"video {video['id']}: duplicate id")
            seen_videos.add(video["id"])
            for part in video["parts"]:
                if part not in known_parts:
                    problems.append(f"video {video['id']}: part {part} not registered in parts[]")
                if part in owner:
                    problems.append(f"video {video['id']}: part {part} already belongs to {owner[part]}")
                owner.setdefault(part, video["id"])
        for part in sorted(known_parts - set(owner)):
            problems.append(f"part {part}: not assigned to any video")
    asset_ids = {a["id"] for a in docs.get("assets", {}).get("assets", [])}
    for req in docs.get("images", {}).get("requests", []):
        problems += _ref_problems(f"image {req['id']}", req, scene_ids, line_ids, asset_ids, "asset_id")
    for cue in docs.get("sounds", {}).get("cues", []):
        problems += _ref_problems(f"cue {cue['id']}", cue, scene_ids, line_ids, asset_ids, None)
        for aid in cue.get("asset_ids", []):
            if aid not in asset_ids:
                problems.append(f"cue {cue['id']}: asset {aid} not in assets.json")
        for cand in cue["candidates"]:
            if cand.get("asset_id") and cand["status"] == "downloaded" and cand["asset_id"] not in asset_ids:
                problems.append(f"cue {cue['id']} {cand['id']}: asset {cand['asset_id']} not in assets.json")
    on_drive, lock_problems = media_lock(episode, repo)
    problems += lock_problems
    for asset in docs.get("assets", {}).get("assets", []):
        if asset.get("parent_id") and asset["parent_id"] not in asset_ids:
            problems.append(f"asset {asset['id']}: parent {asset['parent_id']} missing")
        for use in asset.get("uses", []):
            problems += _ref_problems(f"asset {asset['id']} use", use, scene_ids, line_ids, asset_ids, None)
        if (asset.get("path") and not (Path(repo or REPO) / asset["path"]).exists() and asset["path"] not in on_drive
                and asset["status"] not in {"missing", "candidate", "rejected"}):
            problems.append(f"asset {asset['id']}: file {asset['path']} not on disk (nor on Drive per media.lock.json)")
    if not data_dir.is_dir():
        problems.append(f"{rel(data_dir, repo)} does not exist")
    return problems


def media_lock(episode, repo=None):
    """(paths safe on Google Drive, problems) from production/SCP-XXXX/media.lock.json.
    The lock is written by SCP Studio's Drive sync, not by Python; it is read-only here."""
    path = episode_dir(episode, repo) / "media.lock.json"
    if not path.is_file():
        return set(), []
    try:
        lock = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        return set(), [f"media.lock.json: not valid JSON ({exc})"]
    sch = json.loads((SCHEMA_DIR / "media-lock.schema.json").read_text(encoding="utf-8"))
    problems = [f"media.lock.json: {p}" for p in validate(lock, sch)]
    prefix = f"production/{episode}/"
    problems += [f"media.lock.json: {p} is outside this project" for p in lock.get("files", {}) if not p.startswith(prefix)]
    return set(lock.get("files", {})), problems


def _ref_problems(label, item, scene_ids, line_ids, asset_ids, asset_key):
    out = []
    if scene_ids and item.get("scene_id") and item["scene_id"] not in scene_ids and item["scene_id"] != "INTRO":
        out.append(f"{label}: scene {item['scene_id']} not in any script part")
    for lid in item.get("line_ids", []):
        if line_ids and lid not in line_ids:
            out.append(f"{label}: line {lid} not in any script part")
    if asset_key and item.get(asset_key) and item[asset_key] not in asset_ids:
        out.append(f"{label}: asset {item[asset_key]} not in assets.json")
    return out


# ------------------------------------------------------------------ assets helpers

def upsert_asset(episode, asset, repo=None):
    doc = load(episode, "assets", repo=repo, default=empty("assets", episode))
    existing = next((a for a in doc["assets"] if a["id"] == asset["id"]), None)
    stamp = now()
    if existing:
        existing.update({k: v for k, v in asset.items() if k not in {"created_at"}})
        existing["updated_at"] = stamp
    else:
        doc["assets"].append({"created_at": stamp, "updated_at": stamp, **asset})
    save(episode, "assets", doc, repo=repo)
    return doc
