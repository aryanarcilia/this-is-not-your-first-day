#!/usr/bin/env python3
"""Render narration/dialogue through the local Aryice Voice API (data contract: scp-studio-data).

Reads   data/script/partNN.json   (line spine; create with tools/studio/studio.py sync-script)
        data/voice_cast.json      (role -> voice; scp-voice-caster)
Writes  data/voice/partNN.json    (takes + review per line ID)
        voice/raw/, voice/auditions/  (audio files)

  status    Aryice health and stable voices
  cast      set/approve a role's voice in voice_cast.json (validated)
  audition  render one passage in several voices; recorded in voice_cast.json
  synth     render lines with the APPROVED cast
  review    record the user's verdict (choose take, needs_retake, approved, note)
  report    voice progress per part/role

Fixed rules (user, 2026-11-28): NARRATOR = orbit; stable (supported) voices only;
no role uses orbit; no shared voices unless allow_shared_voices; approved roles only.
API key: $ARYICE_API_KEY or Aryice's config.json at runtime; never stored.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "studio"))
import studio_store as store  # noqa: E402

NARRATOR_ROLE = "NARRATOR"
NARRATOR_VOICE = "orbit"
CONFIG_PATH = Path.home() / "Library" / "Application Support" / "Aryice" / "config.json"
DEFAULT_URL = "http://127.0.0.1:8787"
STABLE_FALLBACK = {
    "breeze": "female", "juniper": "female", "maple": "female", "shimmer": "female",
    "vale": "female", "harp": "female", "glimmer": "female",
    "cove": "male", "ember": "male", "orbit": "male", "ridge": "male", "reef": "male", "fathom": "male",
}
RETRY_CODES = {429, 503, 504}


# ------------------------------------------------------------------ api

def api_key():
    key = os.getenv("ARYICE_API_KEY")
    if key:
        return key
    try:
        return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))["apiKey"]
    except (OSError, KeyError, json.JSONDecodeError):
        sys.exit(f"No Aryice API key: set ARYICE_API_KEY or start Aryice once ({CONFIG_PATH}).")


def base_url():
    return os.getenv("ARYICE_URL", DEFAULT_URL).rstrip("/")


class AryiceError(Exception):
    def __init__(self, status, code, message):
        super().__init__(f"{status} {code}: {message}")
        self.status, self.code = status, code


def call(path, body=None, timeout=30, auth=True):
    headers = {"Content-Type": "application/json"}
    key = api_key() if auth else None
    if key:
        headers["Authorization"] = f"Bearer {key}"
    data = json.dumps(body).encode("utf-8") if body is not None else None
    request = urllib.request.Request(base_url() + path, data=data, headers=headers,
                                     method="POST" if body is not None else "GET")
    try:
        response = urllib.request.urlopen(request, timeout=timeout)
    except urllib.error.HTTPError as exc:
        raw = exc.read(4000).decode("utf-8", errors="replace")
        if key:
            raw = raw.replace(key, "[REDACTED]")
        try:
            detail = json.loads(raw)
            raise AryiceError(exc.code, detail.get("error", "ERROR"), detail.get("message", raw)) from None
        except json.JSONDecodeError:
            raise AryiceError(exc.code, "HTTP", raw[:300]) from None
    except (urllib.error.URLError, TimeoutError) as exc:
        raise AryiceError(0, "UNREACHABLE", f"{exc} - is Aryice running at {base_url()}?") from None
    with response:
        return response.read(), dict(response.headers)


def stable_voices():
    try:
        body, _ = call("/voices")
        return {v["id"]: v.get("gender", "") for v in json.loads(body)["voices"] if v.get("supported")}
    except (AryiceError, KeyError, json.JSONDecodeError):
        return dict(STABLE_FALLBACK)


def tts(text, voice, retries=2):
    body = {"text": text, "voice": voice, "format": "aac", "strict": True, "save": False}
    for attempt in range(retries + 1):
        try:
            return call("/tts", body, timeout=900)
        except AryiceError as exc:
            if exc.status in RETRY_CODES and exc.code != "RATE_LIMITED" and attempt < retries:
                wait = 30 * (attempt + 1)
                print(f"  {exc.code}; retrying in {wait}s", file=sys.stderr)
                time.sleep(wait)
                continue
            raise


def preflight():
    try:
        body, _ = call("/health", auth=False, timeout=10)
    except AryiceError as exc:
        sys.exit(str(exc))
    if not json.loads(body).get("extension"):
        sys.exit("Aryice is up but its ChatGPT window is not ready (signed out, loading or paused).")


def session_fatal(exc):
    if exc.status == 502 and exc.code in {"UNAUTHORIZED", "NO_TOKEN"}:
        return "ChatGPT session expired in Aryice: sign in again, then re-run (finished takes are kept)."
    if exc.code == "RATE_LIMITED":
        return "ChatGPT is rate-limiting this account: stop and resume later (re-run continues)."
    return ""


# ------------------------------------------------------------------ audio

def to_wav(source):
    if not shutil.which("afconvert"):
        return "", "afconvert not found; WAV not made"
    target = source.with_suffix(".wav")
    result = subprocess.run(["afconvert", "-f", "WAVE", "-d", "LEI16", str(source), str(target)],
                            capture_output=True, text=True)
    if result.returncode != 0 or not target.exists():
        return "", f"afconvert failed: {result.stderr.strip()[:200]}"
    return target, ""


def duration_of(path):
    if not path or not shutil.which("afinfo"):
        return None
    result = subprocess.run(["afinfo", str(path)], capture_output=True, text=True)
    match = re.search(r"estimated duration:\s*([\d.]+)", result.stdout)
    return round(float(match.group(1)), 3) if match else None


def to_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def role_tag(role):
    return "NARR" if role == NARRATOR_ROLE else role.removeprefix("ROLE_").replace("_", "-")


# ------------------------------------------------------------------ cast

def validate_cast(cast, voices):
    problems, used = [], {}
    roles = cast.get("roles") or {}
    if roles.get(NARRATOR_ROLE, {}).get("voice") != NARRATOR_VOICE:
        problems.append(f"NARRATOR must use '{NARRATOR_VOICE}' (fixed project decision).")
    for role, entry in roles.items():
        voice = entry.get("voice", "")
        if voice not in voices:
            problems.append(f"{role}: '{voice}' is not a stable (supported) Aryice voice")
        if role != NARRATOR_ROLE and voice == NARRATOR_VOICE:
            problems.append(f"{role}: may not use the narrator voice '{NARRATOR_VOICE}'")
        if role != NARRATOR_ROLE:
            used.setdefault(voice, []).append(role)
    if not cast.get("allow_shared_voices"):
        for voice, names in used.items():
            if len(names) > 1:
                problems.append(f"voice '{voice}' shared by {', '.join(names)} (set allow_shared_voices to permit)")
    return problems


def load_cast(episode, voices):
    cast = store.load(episode, "voice_cast", default=store.empty("voice_cast", episode))
    if NARRATOR_ROLE not in cast["roles"]:
        cast["roles"][NARRATOR_ROLE] = {"voice": NARRATOR_VOICE, "status": "approved",
                                        "rationale_vi": "Giọng dẫn cố định của kênh", "approved_at": store.now()}
    problems = validate_cast(cast, voices)
    if problems:
        sys.exit("voice_cast.json problems:\n  " + "\n  ".join(problems))
    return cast


def spoken_text(text, cast):
    for written, spoken in (cast.get("pronunciations") or {}).items():
        text = re.sub(rf"\b{re.escape(written)}\b", spoken, text)
    return text


def cmd_cast(args):
    voices = stable_voices()
    cast = load_cast(args.episode, voices)
    if args.pronounce:
        written, _, spoken = args.pronounce.partition("=")
        if not spoken:
            sys.exit("--pronounce needs WRITTEN=SPOKEN")
        cast["pronunciations"][written.strip()] = spoken.strip()
    if args.role:
        if not re.fullmatch(r"(NARRATOR|ROLE_[A-Z0-9_]+)", args.role):
            sys.exit("role must be NARRATOR or ROLE_<NAME>")
        entry = cast["roles"].setdefault(args.role, {"voice": args.voice or "", "status": "proposed"})
        if args.voice:
            entry["voice"] = args.voice
        for key in ("profile_vi", "rationale_vi", "display_name"):
            if getattr(args, key) is not None:
                entry[key] = getattr(args, key)
        if args.alternates is not None:
            entry["alternates"] = args.alternates
        if args.approve:
            entry["status"], entry["approved_at"] = "approved", store.now()
        elif args.voice:
            entry["status"], entry["approved_at"] = "proposed", None
    problems = validate_cast(cast, voices)
    if problems:
        sys.exit("Not saved:\n  " + "\n  ".join(problems))
    store.save(args.episode, "voice_cast", cast)
    for role, entry in sorted(cast["roles"].items()):
        print(f"  {role:<20} {entry['voice']:<8} {entry['status']}")


# ------------------------------------------------------------------ data

def load_part(episode, part):
    script = store.load(episode, "script_part", part)
    voice = store.load(episode, "voice_part", part, default={"part": script["part"], "lines": {}})
    return script, voice


def voice_line(voice, line_id):
    return voice["lines"].setdefault(line_id, {"takes": [], "review": {
        "status": "pending", "chosen_take": None, "notes": "", "reviewed_at": None, "actor": None}})


# ------------------------------------------------------------------ commands

def cmd_audition(args):
    voices = stable_voices()
    wanted = list(voices) if args.voices == "all" else [v.strip() for v in args.voices.split(",") if v.strip()]
    bad = [v for v in wanted if v not in voices]
    if bad:
        sys.exit(f"Not stable Aryice voices: {', '.join(bad)}. Stable: {', '.join(voices)}")
    text, line_id = args.text, None
    if args.line:
        if not (args.episode and args.part):
            sys.exit("--line needs --episode and --part")
        script, _ = load_part(args.episode, args.part)
        line = next((l for l in script["lines"] if l["id"] == args.line), None)
        if not line:
            sys.exit(f"Line {args.line} not found")
        text, line_id = line["text"], line["id"]
    if not text:
        sys.exit("Give --text, or --episode/--part/--line.")
    out_dir = (store.episode_dir(args.episode) / "voice" / "auditions" / (args.role or "GENERAL")
               if args.episode else store.REPO / "production" / "_shared" / "voice-samples")
    out_dir.mkdir(parents=True, exist_ok=True)
    preflight()
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    results = []
    for voice in wanted:
        print(f"-> {voice}")
        try:
            audio, headers = tts(text, voice)
        except AryiceError as exc:
            print(f"   failed: {exc}", file=sys.stderr)
            if session_fatal(exc):
                sys.exit(session_fatal(exc))
            continue
        path = out_dir / f"{args.role or 'SAMPLE'}-{voice}-{stamp}.aac"
        path.write_bytes(audio)
        wav, note = to_wav(path)
        lower = {k.lower(): v for k, v in headers.items()}
        results.append({"voice": voice, "file": store.rel(path), "wav": store.rel(wav) if wav else None,
                        "duration_s": duration_of(wav or path), "text_match": to_float(lower.get("x-text-match")),
                        "verdict": None, "notes": note})
        print(f"   saved {store.rel(wav or path)} (match {lower.get('x-text-match', '?')})")
        time.sleep(args.pause)
    if args.episode:
        cast = load_cast(args.episode, voices)
        cast.setdefault("auditions", []).append({"id": f"AUD-{stamp}", "role": args.role, "line_id": line_id,
                                                 "text": text, "created_at": store.now(), "results": results})
        store.save(args.episode, "voice_cast", cast)
        print(f"Recorded audition AUD-{stamp} in voice_cast.json; record the user's verdicts there.")


def cmd_synth(args):
    voices = stable_voices()
    cast = load_cast(args.episode, voices)
    roles = cast["roles"]
    script, voice = load_part(args.episode, args.part)
    queue, blocked = [], set()
    for line in script["lines"]:
        if args.only and line["id"] not in args.only:
            continue
        if args.role and line["role"] != args.role:
            continue
        entry = roles.get(line["role"])
        if not entry or entry.get("status") != "approved":
            blocked.add(line["role"])
            continue
        state = store.voice_state(line, voice["lines"].get(line["id"]))
        if args.retake or state in {"not_rendered", "stale", "needs_retake"}:
            queue.append(line)
    for role in sorted(blocked):
        print(f"SKIP {role}: no approved cast entry", file=sys.stderr)
    if not queue:
        print("Nothing to render.")
        return
    print(f"{len(queue)} line(s), {sum(l['chars'] for l in queue)} chars, {len(queue)} Aryice job(s).")
    for line in queue[:10]:
        state = store.voice_state(line, voice["lines"].get(line["id"]))
        print(f"  {line['id']} {line['role']} -> {roles[line['role']]['voice']} [{state}]: {line['text'][:60]}")
    if len(queue) > 10:
        print(f"  ... {len(queue) - 10} more")
    if args.dry_run:
        return
    preflight()
    raw_dir = store.episode_dir(args.episode) / "voice" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    failures = 0
    for index, line in enumerate(queue):
        record = voice_line(voice, line["id"])
        name = roles[line["role"]]["voice"]
        number = 1 + max([t["take"] for t in record["takes"]] or [0])
        audio_path = raw_dir / f"VO-{role_tag(line['role'])}-{line['id']}-t{number:02d}.aac"
        spoken = spoken_text(line["text"], cast)
        take = {"take": number, "voice": name, "text_hash": line["text_hash"],
                "spoken_text": spoken if spoken != line["text"] else None, "file": None, "wav": None,
                "duration_s": None, "text_match": None, "chunks": None, "created_at": store.now(),
                "status": "failed", "error": None, "notes": ""}
        print(f"[{index + 1}/{len(queue)}] {line['id']} {line['role']} ({name}) take {number}")
        fatal = ""
        try:
            if audio_path.exists():
                raise AryiceError(0, "EXISTS", f"{store.rel(audio_path)} already exists")
            audio, headers = tts(spoken, name)
        except AryiceError as exc:
            failures += 1
            take["error"] = str(exc)[:300]
            print(f"   FAILED {exc}", file=sys.stderr)
            fatal = session_fatal(exc)
        else:
            audio_path.write_bytes(audio)
            wav, note = to_wav(audio_path)
            lower = {k.lower(): v for k, v in headers.items()}
            take.update(file=store.rel(audio_path), wav=store.rel(wav) if wav else None,
                        duration_s=duration_of(wav or audio_path), text_match=to_float(lower.get("x-text-match")),
                        chunks=int(lower["x-chunks"]) if lower.get("x-chunks", "").isdigit() else None,
                        status="generated", notes=note)
            if record["review"]["status"] == "needs_retake":
                record["review"]["status"] = "pending"
            print(f"   saved {store.rel(wav or audio_path)} ({take['duration_s']} s, match {take['text_match']})")
        record["takes"].append(take)
        store.save(args.episode, "voice_part", voice, part=args.part)
        if fatal:
            sys.exit(fatal)
        if index + 1 < len(queue):
            time.sleep(args.pause)
    print(f"\nDone: {len(queue) - failures} rendered, {failures} failed.")
    print("The user listens to every take; record verdicts with `review`. Rendered is not approved.")
    if failures:
        sys.exit(1)


def cmd_review(args):
    script, voice = load_part(args.episode, args.part)
    line = next((l for l in script["lines"] if l["id"] == args.line), None)
    if not line:
        sys.exit(f"Line {args.line} not in part {args.part}")
    record = voice_line(voice, line["id"])
    if args.choose is not None:
        target = next((t for t in record["takes"] if t["take"] == args.choose), None)
        if not target or not target["file"]:
            sys.exit(f"Take {args.choose} has no audio for {line['id']}")
        if target["text_hash"] != line["text_hash"]:
            sys.exit(f"Take {args.choose} was rendered from older text; re-render instead.")
        for take in record["takes"]:
            if take["status"] in {"generated", "chosen"}:
                take["status"] = "rejected"
        target["status"] = "chosen"
        record["review"]["chosen_take"] = args.choose
        record["review"]["status"] = args.status or "approved"
    elif args.status:
        if args.status == "approved" and not store.current_take(line, record):
            sys.exit("Cannot approve a line without a current take.")
        record["review"]["status"] = args.status
    if args.note is not None:
        record["review"]["notes"] = args.note
    record["review"]["reviewed_at"], record["review"]["actor"] = store.now(), args.actor
    store.save(args.episode, "voice_part", voice, part=args.part)
    print(f"{line['id']}: {store.voice_state(line, record)} (chosen take {record['review']['chosen_take']})")


def cmd_report(args):
    parts = [args.part] if args.part else store.script_parts(args.episode)
    for number in parts:
        script, voice = load_part(args.episode, number)
        by_role = {}
        for line in script["lines"]:
            state = store.voice_state(line, voice["lines"].get(line["id"]))
            by_role.setdefault(line["role"], {}).setdefault(state, 0)
            by_role[line["role"]][state] += 1
        print(f"{script['part']}: {len(script['lines'])} lines")
        for role, states in sorted(by_role.items()):
            print(f"  {role:<20} " + ", ".join(f"{k} {v}" for k, v in sorted(states.items())))
        low = [l["id"] for l in script["lines"]
               if (t := store.current_take(l, voice["lines"].get(l["id"]))) and (t["text_match"] or 0) < 1]
        if low:
            print(f"  text_match < 1: {', '.join(low)}")


def cmd_status(_args):
    try:
        print("health:", call("/health", auth=False, timeout=10)[0].decode())
        status = json.loads(call("/status")[0])
        print("queue:", status.get("queue"), "| version:", status.get("version"))
    except AryiceError as exc:
        sys.exit(str(exc))
    print("stable voices:", ", ".join(f"{v} ({g})" for v, g in stable_voices().items()))
    print(f"narrator (fixed): {NARRATOR_VOICE}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status")
    c = sub.add_parser("cast", help="set/approve a role's voice")
    c.add_argument("--episode", required=True)
    c.add_argument("--role")
    c.add_argument("--voice")
    c.add_argument("--approve", action="store_true", help="only on the user's explicit approval")
    c.add_argument("--alternates", nargs="*")
    c.add_argument("--profile-vi", dest="profile_vi")
    c.add_argument("--rationale-vi", dest="rationale_vi")
    c.add_argument("--pronounce", help="WRITTEN=SPOKEN pronunciation override")
    c.add_argument("--display-name", dest="display_name", help="name shown in subtitles, e.g. 'O5-8'")
    a = sub.add_parser("audition")
    a.add_argument("--voices", required=True, help="comma list or 'all'")
    a.add_argument("--text")
    a.add_argument("--episode")
    a.add_argument("--part", type=int)
    a.add_argument("--line")
    a.add_argument("--role")
    a.add_argument("--pause", type=float, default=3)
    y = sub.add_parser("synth")
    y.add_argument("--episode", required=True)
    y.add_argument("--part", type=int, required=True)
    y.add_argument("--only", nargs="+", metavar="LINE_ID")
    y.add_argument("--role")
    y.add_argument("--retake", action="store_true")
    y.add_argument("--dry-run", action="store_true")
    y.add_argument("--pause", type=float, default=3)
    r = sub.add_parser("review")
    r.add_argument("--episode", required=True)
    r.add_argument("--part", type=int, required=True)
    r.add_argument("--line", required=True)
    r.add_argument("--choose", type=int, metavar="TAKE")
    r.add_argument("--status", choices=["pending", "approved", "needs_retake"])
    r.add_argument("--note")
    r.add_argument("--actor", choices=["user", "ai"], default="user")
    p = sub.add_parser("report")
    p.add_argument("--episode", required=True)
    p.add_argument("--part", type=int)
    args = parser.parse_args()
    try:
        {"status": cmd_status, "cast": cmd_cast, "audition": cmd_audition, "synth": cmd_synth,
         "review": cmd_review, "report": cmd_report}[args.command](args)
    except store.DataError as exc:
        sys.exit(f"ERROR: {exc}")


if __name__ == "__main__":
    main()
