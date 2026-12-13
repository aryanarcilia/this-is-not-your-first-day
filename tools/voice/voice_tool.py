#!/usr/bin/env python3
"""Render narration/dialogue through voice-gateway (data contract: scp-studio-data).

Reads   data/script/partNN.json   (line spine; create with tools/studio/studio.py sync-script)
        data/voice_cast.json      (role -> voice; scp-voice-caster)
Writes  data/voice/partNN.json    (takes + review per line ID)
        voice/raw/, voice/auditions/  (audio files)

  status    gateway health, node availability and stable voices
  cast      set/approve a role's voice in voice_cast.json (validated)
  audition  render one passage in several voices; recorded in voice_cast.json
  synth     render lines with the APPROVED cast
  review    record the user's verdict (choose take, needs_retake, approved, note)
  report    voice progress per part/role
  delivery  lint + compile audio-tag delivery (ElevenLabs roles only) into data/voice/partNN.json
  el        ElevenLabs: preflight, search (Voice Library, free), shortlist, add, approve, status

Providers (user 2026-12-06): a role is "aryice" (default) or "elevenlabs".
Aryice cannot perform audio tags: tags live only in voice/delivery/partNN.md for
ElevenLabs roles, and the Aryice path refuses any bracketed tag. ElevenLabs
renders run only from a preview the USER approved in a terminal (el approve),
with a credit ceiling (default 10,000 per part).

Rules (user, 2026-11-28/29): NARRATOR defaults to orbit but can be recast like any
role; stable (supported) voices only; no two roles (narrator included) share a
voice unless allow_shared_voices; approved roles only.
API key: $VOICE_GATEWAY_API_KEY or tools/voice/.env; never stored in production data.
"""

import argparse
import copy
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
import wave
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "studio"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import studio_store as store  # noqa: E402
import elevenlabs as el  # noqa: E402
import delivery as dl  # noqa: E402

NARRATOR_ROLE = "NARRATOR"
NARRATOR_VOICE = "orbit"
ENV_PATH = Path(__file__).resolve().parent / ".env"
DEFAULT_URL = "http://127.0.0.1:8800"
# Allow the gateway's default 10-minute queue plus 30-minute node timeout.
TTS_TIMEOUT = 2500
STABLE_FALLBACK = {
    "breeze": "female", "juniper": "female", "maple": "female", "shimmer": "female",
    "vale": "female", "harp": "female", "glimmer": "female",
    "ridge": "female", "reef": "female", "nova": "female",
    "cove": "male", "ember": "male", "orbit": "male", "fathom": "male", "fable": "male",
}
RETRY_CODES = {429, 503, 504}


# ------------------------------------------------------------------ api

def setting(name, default=None):
    if name in os.environ:
        return os.environ[name]
    try:
        lines = ENV_PATH.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return default
    except OSError:
        sys.exit(f"Cannot read voice gateway settings: {ENV_PATH}")
    values = {}
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[7:].lstrip()
        key, sep, value = line.partition("=")
        if sep:
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            values[key.strip()] = value
    return values.get(name, default)

def api_key():
    key = setting("VOICE_GATEWAY_API_KEY")
    if key:
        return key
    sys.exit(f"No voice gateway API key: set VOICE_GATEWAY_API_KEY in {ENV_PATH} "
             "or in the environment (use the gateway key, not a node's key).")


def base_url():
    return setting("VOICE_GATEWAY_URL", DEFAULT_URL).rstrip("/")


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
        raise AryiceError(0, "UNREACHABLE", f"{exc} - is voice-gateway running at {base_url()}?") from None
    with response:
        return response.read(), dict(response.headers)


def stable_voices():
    try:
        body, _ = call("/voices")
        return {v["id"]: v.get("gender", "") for v in json.loads(body)["voices"] if v.get("supported")}
    except (AryiceError, KeyError, json.JSONDecodeError):
        return dict(STABLE_FALLBACK)


def tts(text, voice, retries=2):
    problem = dl.aryice_tag_problem(text)
    if problem:
        raise AryiceError(0, "TAGS", problem)
    body = {"text": text, "voice": voice, "format": "aac", "strict": True, "save": False}
    for attempt in range(retries + 1):
        try:
            return call("/tts", body, timeout=TTS_TIMEOUT)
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
        sys.exit("Voice gateway is up but no healthy voice node is ready. "
                 "Check node connections and ChatGPT sessions in the gateway console.")
    # Health is public; verify client credentials before starting a render batch.
    try:
        call("/status", timeout=10)
    except AryiceError as exc:
        sys.exit(str(exc))


def session_fatal(exc):
    if exc.status == 502 and exc.code in {"UNAUTHORIZED", "NO_TOKEN"}:
        return "A gateway node's ChatGPT session expired: sign in on that node, then re-run (finished takes are kept)."
    if exc.code == "RATE_LIMITED":
        return "Gateway nodes are rate-limited: stop and resume later (re-run continues)."
    if exc.status in {401, 403}:
        return f"Gateway authentication failed: check VOICE_GATEWAY_API_KEY in {ENV_PATH}."
    if exc.code in {"NO_NODES_AVAILABLE", "NODE_UNREACHABLE"}:
        return "No gateway node is available: check the gateway console, then re-run (finished takes are kept)."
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


NUMBER_RE = re.compile(r"\d|\b(eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|"
                       r"twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|"
                       r"hundredth|thousandth|fifteenth)\b", re.I)   # digits and compound numbers, not "one"/"second"
WORDS_PER_S = 2.6          # about 156 wpm, the narrator's measured pace
SILENT_DB = -45.0          # 20 ms frames above this count as voiced
SHORT_RATIO = 0.35


def audio_qc(wav, spoken):
    """Check the AUDIO, not the gateway's text_match header (user 2026-12-02: a
    one-word take, "Reptiles.", came back silent with text_match 1.0).
    Flags: silent (almost no voiced audio), short (voiced time far below what the
    words need: a dropped word or number), number / very_short (listen-first lines)."""
    import math, struct, wave as wavemod
    qc = {"flags": []}
    try:
        w = wavemod.open(str(wav))
        rate, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
        raw = w.readframes(w.getnframes())
        w.close()
    except (OSError, EOFError, wavemod.Error):
        qc["flags"].append("unreadable")
        return qc
    if sw != 2:
        qc["flags"].append("unchecked_format")
        return qc
    x = struct.unpack("<%dh" % (len(raw) // 2), raw)[::ch]
    hop = max(1, rate // 50)
    voiced = 0
    total_sq = 0.0
    for i in range(0, len(x), hop):
        seg = x[i:i + hop]
        sq = sum(v * v for v in seg)
        total_sq += sq
        r = math.sqrt(sq / len(seg)) if seg else 0
        if r and 20 * math.log10(r / 32768) > SILENT_DB:
            voiced += len(seg)
    rms = math.sqrt(total_sq / len(x)) if x else 0
    words = len(re.findall(r"[A-Za-z0-9']+", spoken))
    qc.update(rms_db=round(20 * math.log10(rms / 32768), 1) if rms else None,
              voiced_s=round(voiced / rate, 2), expected_s=round(words / WORDS_PER_S, 2))
    if qc["voiced_s"] < 0.25 or (qc["rms_db"] is not None and qc["rms_db"] < SILENT_DB):
        qc["flags"].append("silent")
    # approved SCP-6820 takes run 0.43-1.0 voiced/expected (median ~0.7), so 0.35
    # only catches gross failures; a number dropped inside a long line still needs ears
    elif qc["expected_s"] >= 1.0 and qc["voiced_s"] < SHORT_RATIO * qc["expected_s"]:
        qc["flags"].append("short")
    if NUMBER_RE.search(spoken):
        qc["flags"].append("number")
    if words <= 3:
        qc["flags"].append("very_short")
    return qc


BAD_QC = {"silent", "short", "unreadable"}


def to_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def role_tag(role):
    return "NARR" if role == NARRATOR_ROLE else role.removeprefix("ROLE_").replace("_", "-")


# ------------------------------------------------------------------ cast

def voice_ok(provider, voice, voices):
    if provider == "elevenlabs":
        return bool(el.VOICE_ID_RE.match(voice or ""))
    return voice in voices


def validate_cast(cast, voices):
    problems, used = [], {}
    roles = cast.get("roles") or {}
    for role, entry in roles.items():
        voice = entry.get("voice", "")
        provider = store.role_provider(entry)
        if not voice_ok(provider, voice, voices):
            problems.append(f"{role}: '{voice}' is not " + ("an ElevenLabs voice ID" if provider == "elevenlabs"
                                                             else "a stable (supported) Aryice voice"))
        used.setdefault((provider, voice), []).append(role)
        for candidate in entry.get("alternates", []):
            if candidate not in voices and not el.VOICE_ID_RE.match(candidate):
                problems.append(f"{role}: invalid candidate '{candidate}'")
        for c in entry.get("candidates", []):
            if not voice_ok(c.get("provider") or "aryice", c["voice"], voices):
                problems.append(f"{role}: invalid candidate '{c['voice']}'")
    if not cast.get("allow_shared_voices"):
        for (_provider, voice), names in used.items():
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
    return store.effective_spoken_text(text, cast)

def check_revision(doc, expected, label):
    if expected is not None and doc.get("revision", 0) != expected:
        raise store.ConflictError(f"{label} changed; reload")

def cast_history(cast, action):
    before = copy.deepcopy({k: v for k, v in cast.items() if k != "history"})
    cast.setdefault("history", []).append({"action": action, "at": store.now(), "before": before})

def record_audition(episode, audition, plan_id=None, status=None):
    """Merge one audition run into the latest voice_cast.json.

    Rendering is slow and the user keeps reviewing in Studio meanwhile, so never
    save a copy loaded before a render: reload, apply only this run, retry on a race.
    """
    for attempt in range(5):
        cast = load_cast(episode, STABLE_FALLBACK)
        runs = cast.setdefault("auditions", [])
        saved = next((a for a in runs if a["id"] == audition["id"]), None)
        if saved is None:
            runs.append(copy.deepcopy(audition))
        else:  # keep verdicts/notes already recorded; append only new results
            known = {r["voice"] for r in saved["results"]}
            saved["results"] += [copy.deepcopy(r) for r in audition["results"] if r["voice"] not in known]
        if plan_id:
            next(p for p in cast["audition_plans"] if p["id"] == plan_id)["status"] = status
        try:
            store.save(episode, "voice_cast", cast)
            return
        except store.ConflictError:
            if attempt == 4:
                raise

def cmd_casting(args):
    """Offline Studio mutation: casting, sample verdicts and explicit audition batch approval."""
    body = json.loads(args.payload)
    if not isinstance(body, dict) or type(body.get("revision")) is not int:
        raise store.DataError("Casting needs revision")
    cast = load_cast(args.episode, STABLE_FALLBACK)
    check_revision(cast, body["revision"], "Casting")
    scripts = {f"P{n:02d}": store.load(args.episode, "script_part", n)
               for n in store.script_parts(args.episode)}
    revisions = {p: s.get("revision", 0) for p, s in scripts.items()}
    if body.get("script_revisions") != revisions:
        raise store.ConflictError("Script inventory changed; reload")
    lines = [l for s in scripts.values() for l in s["lines"]]
    role, action = body.get("role"), body.get("action")
    if not isinstance(role, str) or role not in {l["role"] for l in lines}:
        raise store.DataError("Role is not in the active script")
    cast_history(cast, str(action))
    if action == "propose":
        voice = body.get("voice")
        if not isinstance(voice, str) or voice not in STABLE_FALLBACK:
            raise store.DataError("Choose a stable voice")
        candidates = body.get("candidates", [])
        if not isinstance(candidates, list):
            raise store.DataError("Candidates must be an array")
        for c in candidates:
            if (not isinstance(c, dict) or not isinstance(c.get("voice"), str) or c.get("voice") not in STABLE_FALLBACK
                    or not isinstance(c.get("rationale_vi"), str)):
                raise store.DataError("Candidate needs a stable character voice and rationale_vi")
        old = cast["roles"].get(role, {})
        if store.role_provider(old) == "elevenlabs":
            raise store.DataError("This role uses ElevenLabs; change it with voice_tool.py cast (CLI), not Studio")
        entry = copy.deepcopy(old)
        entry.update(voice=voice, status="proposed", approved_at=None)
        for key in ("profile_vi", "rationale_vi", "display_name"):
            if key in body:
                if not isinstance(body[key], str):
                    raise store.DataError(f"{key} must be text")
                entry[key] = body[key]
        # Preserve shortlist members when new alternatives are added.
        merged = {c["voice"]: c for c in old.get("candidates", [])}
        merged.update({c["voice"]: c for c in candidates})
        entry["candidates"] = list(merged.values())
        entry["alternates"] = [v for v in merged if v != entry["voice"]]
        cast["roles"][role] = entry
        # Sharing a voice between roles is opt-in: Studio sends this only after a confirmed click.
        if body.get("allow_shared") is True and any(
                other != role and e.get("voice") == voice for other, e in cast["roles"].items()):
            cast["allow_shared_voices"] = True
    elif action == "approve":
        entry = cast["roles"].get(role)
        if not entry or entry.get("voice") != body.get("voice"):
            raise store.DataError("Save the proposed voice before approving it")
        entry.update(status="approved", approved_at=store.now())
    elif action == "plan":
        line = next((l for l in lines if l["id"] == body.get("line_id") and l["role"] == role), None)
        wanted = body.get("voices")
        if (not line or not isinstance(wanted, list) or not wanted or any(not isinstance(v, str) for v in wanted)
                or len(set(wanted)) != len(wanted)
                or any(v not in STABLE_FALLBACK for v in wanted)):
            raise store.DataError("Choose a line of this role and distinct stable voices")
        part = next(int(p[1:]) for p, s in scripts.items() if line in s["lines"])
        cast.setdefault("audition_plans", []).append({
            "id": "AP-" + uuid.uuid4().hex[:12], "role": role, "part": part,
            "line_id": line["id"], "text": spoken_text(line["text"], cast), "voices": wanted,
            "status": "proposed", "created_at": store.now(), "approved_at": None})
    elif action == "approve-plan":
        plan = next((p for p in cast.get("audition_plans", []) if p["id"] == body.get("plan_id") and p["role"] == role), None)
        if not plan or plan["status"] != "proposed":
            raise store.DataError("No proposed audition batch")
        line = next((l for l in lines if l["id"] == plan["line_id"] and l["role"] == role), None)
        if not line or spoken_text(line["text"], cast) != plan["text"]:
            raise store.DataError("Sample changed; create a new batch")
        plan.update(status="approved", approved_at=store.now())
    elif action == "audition-verdict":
        audition = next((a for a in cast.get("auditions", []) if a["id"] == body.get("audition_id") and a["role"] == role), None)
        result = next((r for r in (audition or {}).get("results", []) if r["voice"] == body.get("voice")), None)
        if not result or body.get("verdict") not in (None, "preferred", "acceptable", "rejected"):
            raise store.DataError("Unknown audition result or verdict")
        if body.get("verdict") is not None and body.get("listened") is not True:
            raise store.DataError("Confirm listening before recording a sample verdict")
        if not isinstance(body.get("note", ""), str):
            raise store.DataError("Note must be text")
        result.update(verdict=body.get("verdict"), notes=body.get("note", result.get("notes", "")))
    else:
        raise store.DataError("Unknown casting action")
    problems = validate_cast(cast, STABLE_FALLBACK)
    if problems:
        raise store.DataError("; ".join(problems))
    store.save(args.episode, "voice_cast", cast)
    print(f"Saved casting: {action} {role}; no audio generated")


EL_FIELDS = ("voice_name", "model_id", "voice_settings", "public_owner_id", "library_voice_id", "rate", "words_per_second")


def role_has_takes(episode, role):
    """True when any part already has a rendered take for this role (its voice is then locked)."""
    for number in store.script_parts(episode):
        script = store.load(episode, "script_part", number)
        voice = store.load(episode, "voice_part", number, default={"lines": {}})
        ids = {l["id"] for l in script["lines"] + script.get("removed", []) if l["role"] == role}
        if any(t["status"] != "failed" for lid in ids for t in voice["lines"].get(lid, {}).get("takes", [])):
            return True
    return False


def cmd_cast(args):
    voices = STABLE_FALLBACK
    cast = load_cast(args.episode, voices)
    check_revision(cast, getattr(args, "revision", None), "Casting")
    cast_history(cast, "cast")
    if args.pronounce:
        written, _, spoken = args.pronounce.partition("=")
        if not spoken:
            sys.exit("--pronounce needs WRITTEN=SPOKEN")
        cast["pronunciations"][written.strip()] = spoken.strip()
    if args.role:
        if not re.fullmatch(r"(NARRATOR|ROLE_[A-Z0-9_]+)", args.role):
            sys.exit("role must be NARRATOR or ROLE_<NAME>")
        exists = args.role in cast["roles"]
        entry = cast["roles"].setdefault(args.role, {"voice": args.voice or "", "status": "proposed"})
        provider = getattr(args, "provider", None)
        if provider and exists and provider != store.role_provider(entry):
            # User 2026-12-06: roles already voiced keep their provider and voice.
            if role_has_takes(args.episode, args.role) and not getattr(args, "force_recast", False):
                sys.exit(f"{args.role} already has rendered takes with {store.role_provider(entry)}; it stays as cast "
                         "(user 2026-12-06). Only the user can ask to recast it (--force-recast), and every part "
                         "with this role must then be re-rendered.")
        if provider:
            entry["provider"] = provider
            if provider == "aryice":
                for key in EL_FIELDS:
                    entry.pop(key, None)
        if args.voice:
            if args.voice != entry.get("voice"):
                for key in ("voice_name", "public_owner_id", "library_voice_id", "rate"):
                    entry.pop(key, None)
            entry["voice"] = args.voice
            if store.role_provider(entry) == "elevenlabs":
                # Fill library metadata from the shortlist when the voice came from `el shortlist`.
                found = next((c for c in entry.get("candidates", []) if c["voice"] == args.voice), None)
                for key in ("voice_name", "public_owner_id", "rate", "model_id"):
                    if found and found.get(key) is not None and key not in entry:
                        entry[key] = found[key]
        for key in ("profile_vi", "rationale_vi", "display_name"):
            if getattr(args, key) is not None:
                entry[key] = getattr(args, key)
        if store.role_provider(entry) == "elevenlabs":
            for key, attr in (("voice_name", "voice_name"), ("model_id", "model"), ("rate", "rate"),
                              ("words_per_second", "wps"), ("public_owner_id", "owner")):
                if getattr(args, attr, None) is not None:
                    entry[key] = getattr(args, attr)
            if getattr(args, "voice_settings", None) is not None:
                entry["voice_settings"] = json.loads(args.voice_settings)   # 'null' = do not send
            entry.setdefault("model_id", (cast.get("elevenlabs") or {}).get("default_model") or el.DEFAULT_MODEL)
        elif any(getattr(args, a, None) is not None for a in ("voice_name", "model", "rate", "wps", "owner", "voice_settings")):
            sys.exit("ElevenLabs options need --provider elevenlabs")
        if args.alternates is not None:
            entry["alternates"] = args.alternates
        if args.approve:
            entry["status"], entry["approved_at"] = "approved", store.now()
        elif args.voice or provider:
            entry["status"], entry["approved_at"] = "proposed", None
    problems = validate_cast(cast, voices)
    if problems:
        sys.exit("Not saved:\n  " + "\n  ".join(problems))
    store.save(args.episode, "voice_cast", cast)
    for role, entry in sorted(cast["roles"].items()):
        label = entry.get("voice_name") or entry["voice"]
        print(f"  {role:<20} {store.role_provider(entry):<10} {label:<20} {entry['status']}")


# ------------------------------------------------------------------ data

def load_part(episode, part):
    script = store.load(episode, "script_part", part)
    voice = store.load(episode, "voice_part", part, default={"part": script["part"], "lines": {}})
    return script, voice


def voice_line(voice, line_id):
    return voice["lines"].setdefault(line_id, {"takes": [], "review": {
        "status": "pending", "chosen_take": None, "notes": "", "reviewed_at": None, "actor": None}})


# ------------------------------------------------------------------ commands

# ------------------------------------------------------------------ ElevenLabs

def run_dir(episode, scope):
    return store.episode_dir(episode) / "data" / "voice_runs" / scope


def part_scope(part):
    return f"part{int(part):02d}"


def el_settings(cast):
    return (cast or {}).get("elevenlabs") or {}


def part_ceiling(cast):
    return el_settings(cast).get("part_credit_ceiling", el.PART_CREDIT_CEILING)


def model_multiplier(cast, model):
    return ((el_settings(cast).get("models") or {}).get(model) or {}).get("multiplier") or 1.0


def is_el(cast, role):
    return store.role_provider((cast.get("roles") or {}).get(role)) == "elevenlabs"


def neighbours_of(script, line_id, cast):
    lines = script["lines"]
    i = next(n for n, l in enumerate(lines) if l["id"] == line_id)
    prev = spoken_text(lines[i - 1]["text"], cast) if i > 0 else None
    nxt = spoken_text(lines[i + 1]["text"], cast) if i + 1 < len(lines) else None
    return prev, nxt


def el_line_item(script, line, record, cast):
    """The ElevenLabs request for one production line, from CURRENT data."""
    entry = cast["roles"][line["role"]]
    spoken = spoken_text(line["text"], cast)
    tagged = ((record or {}).get("delivery") or {}).get("text") or spoken
    cfg = el_settings(cast)
    prev, nxt = neighbours_of(script, line["id"], cast) if cfg.get("context_text") else (None, None)
    model = store.role_model(entry, cast)
    req = el.build_request(tagged, entry["voice"], model, entry.get("voice_settings"), cfg.get("language_code"),
                           cfg.get("seed"), prev, nxt)
    return {**req, "target": line["id"], "line_id": line["id"], "role": line["role"], "voice_id": entry["voice"],
            "voice_name": entry.get("voice_name"), "spoken_text": spoken,
            "credits_estimate": el.credit_estimate(req["characters"], model_multiplier(cast, model), entry.get("rate"))}


def delivery_fresh(episode, part, voice):
    path = dl.path_for(store.episode_dir(episode), part)
    current = dl.sha_of(path) if path.is_file() else None
    stored = voice.get("delivery_source_sha256")
    if current != stored:
        return (f"{store.rel(path)} changed since it was compiled; run "
                f"`voice_tool.py delivery --episode {episode} --part {part}` first")
    return ""


def wav_duration(path):
    with wave.open(str(path), "rb") as handle:
        return round(handle.getnframes() / handle.getframerate(), 3)


def store_el_take(episode, part, item, pcm, alignment, request_id, preview_name):
    """Save one ElevenLabs production take; same record shape as an Aryice take."""
    raw_dir = store.episode_dir(episode) / "voice" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    for attempt in range(5):
        script, voice = load_part(episode, part)
        cast = store.load(episode, "voice_cast", default={})
        line = next(l for l in script["lines"] if l["id"] == item["line_id"])
        record = voice_line(voice, line["id"])
        number = 1 + max([t["take"] for t in record["takes"]] or [0])
        wav_path = raw_dir / f"VO-{role_tag(line['role'])}-{line['id']}-t{number:02d}.wav"
        align_path = wav_path.with_suffix(".align.json")
        if wav_path.exists():
            raise el.ELError(f"{store.rel(wav_path)} already exists")
        el.pcm_to_wav(pcm, wav_path)
        el.write_json(align_path, alignment or {})
        entry = cast["roles"][line["role"]]
        spoken = item["spoken_text"]
        take = {"take": number, "voice": item["voice_id"], "text_hash": line["text_hash"],
                "spoken_text": spoken if spoken != line["text"] else None, "file": store.rel(wav_path),
                "wav": store.rel(wav_path), "duration_s": wav_duration(wav_path), "text_match": None, "chunks": None,
                "created_at": store.now(), "status": "generated", "error": None, "notes": "",
                "provider": "elevenlabs", "model_id": item["body"]["model_id"],
                "voice_settings": entry.get("voice_settings"),
                "delivery_text": item["body"]["text"] if item["body"]["text"] != spoken else None,
                "fingerprint": item["fingerprint"], "request_id": request_id, "characters": item["characters"],
                "credits_estimate": item["credits_estimate"], "alignment": store.rel(align_path), "preview": preview_name}
        take["qc"] = audio_qc(wav_path, spoken)
        if record["review"].get("reviewed_at") and "review_history" not in record:
            record["review_history"] = [copy.deepcopy(record["review"])]
        for previous in record["takes"]:
            if previous["status"] == "chosen":
                previous["status"] = "generated"
        record["review"].update(status="pending", chosen_take=None, reviewed_at=None, actor=None)
        record["takes"].append(take)
        try:
            store.save(episode, "voice_part", voice, part=part)
        except store.ConflictError:
            wav_path.unlink(missing_ok=True)
            align_path.unlink(missing_ok=True)
            if attempt == 4:
                raise
            continue
        flags = set(take["qc"]["flags"]) & BAD_QC
        note = f"take {number}, {take['duration_s']} s" + (f", QC {'/'.join(sorted(flags)).upper()}: retake" if flags else "")
        print(f"   saved {take['wav']} ({note})")
        return note


def el_synth_preview(args, script, voice, cast, el_queue):
    items = [el_line_item(script, l, voice["lines"].get(l["id"]), cast) for l in el_queue]
    scope_dir = run_dir(args.episode, part_scope(args.part))
    spent, ceiling = el.ledgers_spent(scope_dir), part_ceiling(cast)
    notes = [f"Trần part: đã dùng/giữ {spent}/{ceiling} credit"]
    path, new = el.write_preview(scope_dir, "synth", script["part"], items, notes)
    total = sum(i["credits_estimate"] for i in items)
    print(f"ElevenLabs: {len(items)} request(s), {sum(i['characters'] for i in items)} chars, ~{total} credits "
          f"(part {spent}/{ceiling} used). Preview {'written' if new else 'unchanged'}: {store.rel(path)}")
    if spent + total > ceiling:
        print(f"  WARNING over the part ceiling ({spent} + {total} > {ceiling}); narrow the scope or the user raises it",
              file=sys.stderr)
    code = el.preview_code(el.file_sha(path))
    print(f"  Approval code {code}. Show the user the preview .md; record ONLY the user's own chat reply quoting it:\n"
          f"    python3 tools/voice/voice_tool.py el approve --episode {args.episode} --preview {store.rel(path)} "
          f"--code {code} --user-said \"<user's message>\"\n"
          f"  then, when they ask for the render:\n"
          f"    python3 tools/voice/voice_tool.py synth --episode {args.episode} --part {args.part} "
          f"--preview {store.rel(path)} --confirm")


def el_synth_execute(args):
    preview_path = store.REPO / args.preview if not Path(args.preview).is_absolute() else Path(args.preview)
    if preview_path.parent != run_dir(args.episode, part_scope(args.part)):
        sys.exit("This preview does not belong to that part")
    if not args.confirm:
        sys.exit("Production batch requires explicit render consent (--confirm)")

    def rebuild(item):
        script, voice = load_part(args.episode, args.part)
        cast = store.load(args.episode, "voice_cast")
        problem = delivery_fresh(args.episode, args.part, voice)
        if problem:
            raise el.ELError(problem)
        line = next((l for l in script["lines"] if l["id"] == item["line_id"]), None)
        entry = cast["roles"].get(item["role"], {})
        if not line or entry.get("status") != "approved" or not is_el(cast, item["role"]):
            raise el.ELError(f"{item['target']}: line removed or role no longer an approved ElevenLabs role")
        return el_line_item(script, line, voice["lines"].get(line["id"]), cast)

    cast = store.load(args.episode, "voice_cast")
    try:
        el.execute(preview_path, rebuild,
                   lambda item, pcm, alignment, rid: store_el_take(args.episode, args.part, item, pcm, alignment, rid,
                                                                  preview_path.name),
                   part_ceiling=part_ceiling(cast), pause=args.pause)
    except el.ELError as exc:
        sys.exit(f"STOPPED: {exc}")
    print("Done. The user listens to every take; record verdicts with `review`. Rendered is not approved.")


def el_audition(args):
    if not args.episode or not args.role:
        sys.exit("ElevenLabs audition needs --episode and --role")
    scope_dir = run_dir(args.episode, "auditions")
    if args.preview:
        return el_audition_execute(args, scope_dir)
    if args.confirm:
        sys.exit("ElevenLabs auditions run from an approved preview: make it (no --confirm), the user runs "
                 "`el approve`, then pass --preview ... --confirm")
    cast = load_cast(args.episode, STABLE_FALLBACK)
    items = el_audition_items(args.episode, args.part, args.role, args.line, args.voices, args.delivery, cast)
    if len(items) > el.AUDITION_MAX_ITEMS:
        sys.exit(f"At most {el.AUDITION_MAX_ITEMS} audition requests per preview")
    path, new = el.write_preview(scope_dir, "audition", f"{args.role} {args.line}", items)
    print(f"ElevenLabs audition: {len(items)} request(s), ~{sum(i['credits_estimate'] for i in items)} credits. "
          f"Preview {'written' if new else 'unchanged'}: {store.rel(path)}")
    code = el.preview_code(el.file_sha(path))
    print(f"  Approval code {code}; record only the user's chat reply quoting it: python3 tools/voice/voice_tool.py "
          f"el approve --preview {store.rel(path)} --code {code} --user-said \"<user's message>\"\n"
          f"  then: python3 tools/voice/voice_tool.py audition --episode {args.episode} --role {args.role} "
          f"--preview {store.rel(path)} --confirm")


def el_audition_items(episode, part, role, line_id, voices_arg, delivery_text, cast):
    if not (part and line_id and voices_arg):
        sys.exit("--part, --line and --voices (ElevenLabs IDs from the role's shortlist) are required")
    script, voice = load_part(episode, part)
    line = next((l for l in script["lines"] if l["id"] == line_id), None)
    if not line or line["role"] != role:
        sys.exit("Sample line not found or not of this role")
    entry = cast["roles"].get(role) or {}
    shortlist = {c["voice"]: c for c in entry.get("candidates", []) if c.get("provider") == "elevenlabs"}
    if entry.get("provider") == "elevenlabs":
        shortlist.setdefault(entry["voice"], {"voice": entry["voice"], "voice_name": entry.get("voice_name"),
                                              "model_id": entry.get("model_id"), "rate": entry.get("rate")})
    wanted = [v.strip() for v in voices_arg.split(",") if v.strip()]
    missing = [v for v in wanted if v not in shortlist]
    if missing:
        sys.exit(f"Not on {role}'s ElevenLabs shortlist: {', '.join(missing)} (use `el shortlist` first)")
    spoken = spoken_text(line["text"], cast)
    tagged = delivery_text or ((voice["lines"].get(line_id) or {}).get("delivery") or {}).get("text") or spoken
    if dl.norm(el.strip_tags(tagged)) != dl.norm(spoken):
        sys.exit(f"--delivery words differ from the spoken line:\n  spoken: {spoken}\n  sent:   {el.strip_tags(tagged)}")
    cfg, items = el_settings(cast), []
    for vid in wanted:
        c = shortlist[vid]
        model = c.get("model_id") or cfg.get("default_model") or el.DEFAULT_MODEL
        req = el.build_request(dl.norm(tagged), vid, model, None, cfg.get("language_code"), cfg.get("seed"))
        items.append({**req, "target": f"{role}:{line_id}:{vid}", "line_id": line_id, "role": role, "voice_id": vid,
                      "voice_name": c.get("voice_name"), "spoken_text": spoken,
                      "credits_estimate": el.credit_estimate(req["characters"], model_multiplier(cast, model), c.get("rate"))})
    return items


def el_audition_execute(args, scope_dir):
    preview_path = store.REPO / args.preview if not Path(args.preview).is_absolute() else Path(args.preview)
    if preview_path.parent != scope_dir:
        sys.exit("Not an audition preview of this episode")
    if not args.confirm:
        sys.exit("Audition needs explicit consent (--confirm) for this approved preview")
    preview = el.read_json(preview_path)
    first = preview["items"][0]
    part = int(first["line_id"][1:3])
    out_dir = store.episode_dir(args.episode) / "voice" / "auditions" / first["role"]
    out_dir.mkdir(parents=True, exist_ok=True)
    audition = {"id": f"AUD-EL-{preview_path.stem}-{el.file_sha(preview_path)[:6]}", "role": first["role"],
                "line_id": first["line_id"], "text": first["spoken_text"], "created_at": store.now(), "results": []}

    def rebuild(item):
        cast = store.load(args.episode, "voice_cast")
        return next(i for i in el_audition_items(args.episode, part, item["role"], item["line_id"], item["voice_id"],
                                                 item["body"]["text"], cast))

    def on_result(item, pcm, alignment, request_id):
        slug = re.sub(r"[^A-Za-z0-9]+", "-", item.get("voice_name") or item["voice_id"]).strip("-")[:30]
        path = out_dir / f"{item['role']}-EL-{slug}-{item['voice_id'][:8]}-{preview_path.stem}.wav"
        el.pcm_to_wav(pcm, path)
        audition["results"].append({
            "voice": item["voice_id"], "provider": "elevenlabs", "voice_name": item.get("voice_name") or "",
            "model_id": item["body"]["model_id"], "file": store.rel(path), "wav": store.rel(path),
            "duration_s": wav_duration(path), "text_match": None, "verdict": None, "notes": "",
            "delivery_text": item["body"]["text"] if item["body"]["text"] != item["spoken_text"] else None,
            "request_id": request_id, "credits_estimate": item["credits_estimate"]})
        record_audition(args.episode, audition)
        print(f"   saved {store.rel(path)}")
        return store.rel(path)

    try:
        el.execute(preview_path, rebuild, on_result, pause=args.pause)
    except el.ELError as exc:
        sys.exit(f"STOPPED: {exc}")
    print(f"Recorded {audition['id']} in voice_cast.json; the user listens and gives verdicts.")


def cmd_delivery(args):
    script, voice = load_part(args.episode, args.part)
    cast = load_cast(args.episode, STABLE_FALLBACK)
    path = dl.path_for(store.episode_dir(args.episode), args.part)
    if not path.is_file():
        stale = [lid for lid, rec in voice["lines"].items() if rec.get("delivery")]
        if not stale and not voice.get("delivery_source_sha256"):
            print(f"No {store.rel(path)}; ElevenLabs lines are sent without tags.")
            return
        errors, warnings, compiled = [], [], {}
    else:
        errors, warnings, compiled = dl.lint(path, script, cast, spoken_text)
    for w in warnings:
        print("  WARNING " + w)
    for e in errors:
        print("  ERROR " + e)
    if errors:
        sys.exit(f"{len(errors)} error(s): nothing compiled")
    print(f"{len(compiled)} delivery line(s) OK, {len(warnings)} warning(s)")
    if args.check:
        return
    changed = 0
    for lid, rec in voice["lines"].items():
        if rec.get("delivery") and lid not in compiled:
            rec.pop("delivery")
            changed += 1
    for lid, text in compiled.items():
        rec = voice_line(voice, lid)
        if (rec.get("delivery") or {}).get("text") != text:
            rec["delivery"] = {"text": text, "compiled_at": store.now()}
            changed += 1
    voice["delivery_source_sha256"] = dl.sha_of(path) if path.is_file() else None
    store.save(args.episode, "voice_part", voice, part=args.part)
    print(f"Compiled into data/voice/part{args.part:02d}.json ({changed} line(s) changed; their takes become stale)")


# ------------------------------------------------------------------ el subcommands

def el_used_ids(cast, except_role=None):
    return {e["voice"] for r, e in (cast.get("roles") or {}).items()
            if r != except_role and store.role_provider(e) == "elevenlabs"}


def cmd_el(args):
    try:
        {"preflight": el_preflight, "search": el_search, "shortlist": el_shortlist, "add": el_add,
         "approve": el_approve, "status": el_status}[args.el_command](args)
    except el.ELError as exc:
        sys.exit(f"STOPPED: {exc}")


def el_preflight(args):
    cast = load_cast(args.episode, STABLE_FALLBACK) if args.episode else {}
    model_id = args.model or el_settings(cast).get("default_model") or el.DEFAULT_MODEL
    models = el.models()
    print("TTS models:", ", ".join(sorted(models)))
    m = models.get(model_id)
    if not m:
        raise el.ELError(f"Model {model_id} is not available for TTS on this key")
    info = {"max_characters": m.get("maximum_text_length_per_request"),
            "multiplier": (m.get("model_rates") or {}).get("character_cost_multiplier") or 1.0,
            "checked_at": store.now()}
    print(f"{model_id}: max {info['max_characters']} chars/request, credit multiplier {info['multiplier']}")
    used, limit = el.subscription()
    print(f"quota: {used}/{limit} credits used ({limit - used} left)")
    voice_ids = list(args.voice or [])
    for role, entry in (cast.get("roles") or {}).items():
        if store.role_provider(entry) == "elevenlabs":
            voice_ids.append(entry["voice"])
    for vid in dict.fromkeys(voice_ids):
        try:
            v = el.voice(vid)
            hq = model_id in (v.get("high_quality_base_model_ids") or [])
            print(f"  voice {vid}: {v.get('name')} ({v.get('category')}) in account; "
                  f"{'optimised' if hq else 'not listed as optimised'} for {model_id}")
        except el.ELError as exc:
            print(f"  voice {vid}: NOT usable yet ({exc}); a Voice Library voice must be added (`el add`)")
    if args.episode:
        cast.setdefault("elevenlabs", {}).setdefault("models", {})[model_id] = info
        store.save(args.episode, "voice_cast", cast)
        print("Recorded model check in voice_cast.json (no key stored).")


def el_search(args):
    cast = load_cast(args.episode, STABLE_FALLBACK)
    used = el_used_ids(cast, args.role)
    query = {k: getattr(args, k) for k in ("gender", "age", "accent", "language", "search", "category", "sort")}
    query["use_cases"], query["descriptives"] = args.use_case or [], args.descriptive or []
    if args.account:
        raw = el.account_voices(args.search)
        voices = [{"voice_id": v["voice_id"], "name": v.get("name"), "category": v.get("category"),
                   "description": v.get("description"), "preview_url": v.get("preview_url"),
                   **{k: (v.get("labels") or {}).get(k) for k in ("gender", "age", "accent", "descriptive", "use_case")},
                   "in_account": True} for v in raw]
    else:
        voices, raw_more = [], True
        for page in range(args.pages):
            batch, raw_more = el.search_library(page_size=args.limit, page=page, **query)
            voices += [el.compact_library_voice(v) for v in batch]
            if not raw_more:
                break
    for v in voices:
        v["score"] = el.score_library_voice(v, args.descriptive or [], used)
        v["used_by_other_role"] = v["voice_id"] in used
    voices.sort(key=lambda v: -v["score"])
    out_dir = store.episode_dir(args.episode) / "voice" / "el_search"
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    if args.previews:
        prev_dir = out_dir / "previews"
        prev_dir.mkdir(parents=True, exist_ok=True)
        for v in voices[: args.previews]:
            url = v.get("preview_url")
            target = prev_dir / f"{v['voice_id']}.mp3"
            if url and not target.exists() and url.startswith("https://"):
                try:   # public sample file: plain GET, the API key is never sent to another host
                    with urllib.request.urlopen(url, timeout=60) as resp:
                        target.write_bytes(resp.read())
                except (urllib.error.URLError, TimeoutError) as exc:
                    print(f"  preview {v['voice_id']}: {exc}", file=sys.stderr)
            if target.exists():
                v["preview_file"] = store.rel(target)
    path = out_dir / f"{args.role}-{stamp}.json"
    el.write_json(path, {"schema_version": 1, "role": args.role, "created_at": store.now(),
                         "query": {**query, "account": args.account}, "voices": voices})
    print(f"{len(voices)} voice(s) → {store.rel(path)} (free; no credits used)")
    print(f"{'voice_id':<22} {'name':<28} {'g/age/accent':<26} {'descriptive/use':<26} rate notice  score")
    for v in voices[: args.show]:
        ga = "/".join(str(v.get(k) or "-") for k in ("gender", "age", "accent"))
        du = "/".join(str(v.get(k) or "-") for k in ("descriptive", "use_case"))
        print(f"{v['voice_id']:<22} {str(v.get('name'))[:27]:<28} {ga[:25]:<26} {du[:25]:<26} "
              f"{v.get('rate') or 1:<4} {str(v.get('notice_period') if v.get('notice_period') is not None else '-'):<7} "
              f"{v['score']}{'  USED' if v['used_by_other_role'] else ''}")


def el_shortlist(args):
    cast = load_cast(args.episode, STABLE_FALLBACK)
    check_revision(cast, getattr(args, "revision", None), "Casting")
    found = {}
    for f in args.search:
        doc = el.read_json(store.REPO / f if not Path(f).is_absolute() else f)
        for v in doc["voices"]:
            found.setdefault(v["voice_id"], {**v, "_search": store.rel(store.REPO / f if not Path(f).is_absolute() else Path(f))})
    why = dict(w.split("=", 1) for w in args.why or [] if "=" in w)
    picks = [p.strip() for p in args.pick.split(",") if p.strip()]
    missing = [p for p in picks if p not in found]
    if missing:
        sys.exit(f"Not in the given search results: {', '.join(missing)}")
    used = el_used_ids(cast, args.role)
    if any(p in used for p in picks):
        sys.exit("A picked voice is already cast for another role")
    cast_history(cast, "el-shortlist")
    entry = cast["roles"].get(args.role)
    if entry is None:
        if not args.propose:
            sys.exit(f"{args.role} has no cast entry yet: give --propose <one picked ID>")
        entry = cast["roles"][args.role] = {"voice": args.propose, "status": "proposed", "provider": "elevenlabs",
                                            "approved_at": None}
    cands = {c["voice"]: c for c in entry.get("candidates", [])}
    for p in picks:
        v = found[p]
        cands[p] = {"voice": p, "provider": "elevenlabs", "voice_name": v.get("name") or p,
                    "rationale_vi": why.get(p, cands.get(p, {}).get("rationale_vi", "")),
                    "public_owner_id": v.get("public_owner_id") or "", "rate": v.get("rate"),
                    "preview_file": v.get("preview_file"), "search": v["_search"],
                    "meta": {k: v.get(k) for k in ("gender", "age", "accent", "descriptive", "use_case", "category",
                                                    "notice_period", "language") if v.get(k) is not None}}
        if not cands[p]["public_owner_id"]:
            cands[p].pop("public_owner_id")
    entry["candidates"] = list(cands.values())
    if args.propose:
        if args.propose not in picks and args.propose not in cands:
            sys.exit("--propose must be one of the picked voices")
        if role_has_takes(args.episode, args.role) and store.role_provider(entry) != "elevenlabs":
            sys.exit(f"{args.role} already has rendered takes with Aryice; it stays as cast (user 2026-12-06)")
        c = cands[args.propose]
        entry.update(provider="elevenlabs", voice=args.propose, voice_name=c["voice_name"], status="proposed",
                     approved_at=None)
        entry.setdefault("model_id", el_settings(cast).get("default_model") or el.DEFAULT_MODEL)
        for key in ("public_owner_id", "rate"):
            if c.get(key) is not None:
                entry[key] = c[key]
    problems = validate_cast(cast, STABLE_FALLBACK)
    if problems:
        sys.exit("Not saved:\n  " + "\n  ".join(problems))
    store.save(args.episode, "voice_cast", cast)
    print(f"{args.role}: {len(picks)} ElevenLabs candidate(s) saved"
          + (f"; proposed {args.propose}" if args.propose else "") + ". No audio generated, no credits used.")


def el_add(args):
    if not args.confirm:
        sys.exit("Adding a Voice Library voice uses a voice slot of the account: needs the user's --confirm")
    cast = load_cast(args.episode, STABLE_FALLBACK)
    entry = cast["roles"].get(args.role) or {}
    cand = next((c for c in entry.get("candidates", []) if c["voice"] == args.voice and c.get("provider") == "elevenlabs"), None)
    if not cand or not cand.get("public_owner_id"):
        sys.exit("Voice must be on the role's ElevenLabs shortlist with a public_owner_id (from el search)")
    new_id = el.add_library_voice(cand["public_owner_id"], args.voice, cand.get("voice_name") or args.voice)
    cast_history(cast, "el-add")
    if new_id != args.voice:
        cand["library_voice_id"] = args.voice
        cand["voice"] = new_id
        if entry.get("voice") == args.voice:
            entry.update(voice=new_id, library_voice_id=args.voice)
    store.save(args.episode, "voice_cast", cast)
    print(f"Added to the account as {new_id} (no credits used).")


def el_approve(args):
    path = store.REPO / args.preview if not Path(args.preview).is_absolute() else Path(args.preview)
    preview = el.read_json(path)
    ceiling = args.ceiling
    if ceiling is None:
        ceiling = preview["credits_estimate"]
        if preview["kind"] == "synth":
            cast = store.load(args.episode, "voice_cast") if args.episode else {}
            remaining = part_ceiling(cast) - el.ledgers_spent(path.parent)
            if remaining < ceiling:
                raise el.ELError(f"Estimate {ceiling} exceeds what is left of the part ceiling ({remaining}); "
                                 "narrow the batch or pass --ceiling explicitly")
    if args.code:
        result = el.approve_chat(path, ceiling, args.code, args.user_said, reject=args.reject)
        print(f"Recorded: {result} (user-chat, ceiling {ceiling}). Render runs only when the user asks.")
    else:
        el.approve_interactive(path, ceiling, reject=args.reject)


def el_status(args):
    root = store.episode_dir(args.episode) / "data" / "voice_runs"
    cast = store.load(args.episode, "voice_cast", default={})
    if not root.is_dir():
        print("No ElevenLabs runs yet.")
        return
    for scope in sorted(p for p in root.iterdir() if p.is_dir()):
        spent = el.ledgers_spent(scope)
        cap = part_ceiling(cast) if scope.name.startswith("part") else None
        print(f"{scope.name}: {spent} credits charged/reserved" + (f" of {cap}" if cap else ""))
        for prev in sorted(scope.glob("preview-v*.json"), key=lambda p: int(re.search(r"v(\d+)", p.stem).group(1))):
            doc = el.read_json(prev)
            dec = el.effective_approval(prev)
            ledger = scope / f"ledger-v{doc['version']}.json"
            done = sum(1 for e in el.read_json(ledger)["entries"].values() if e["status"] == "done") if ledger.exists() else 0
            print(f"  {prev.name}: {len(doc['items'])} req, ~{doc['credits_estimate']} cr, "
                  f"{'approved ≤' + str(dec['credit_ceiling']) if dec else 'NOT approved'}, done {done}/{len(doc['items'])}"
                  f", code {el.preview_code(el.file_sha(prev))}")


def cmd_audition(args):
    if getattr(args, "provider", None) == "elevenlabs" or getattr(args, "preview", None):
        return el_audition(args)
    plan = None
    if args.plan:
        if not args.episode:
            sys.exit("--plan needs --episode")
        cast = load_cast(args.episode, STABLE_FALLBACK)
        plan = next((p for p in cast.get("audition_plans", []) if p["id"] == args.plan), None)
        if not plan or plan["status"] != "approved":
            sys.exit("Audition batch must be explicitly approved first")
        args.role, args.part, args.line = plan["role"], plan["part"], plan["line_id"]
        args.voices = ",".join(plan["voices"])
    elif not args.confirm:
        sys.exit("Audition needs explicit batch consent (--confirm), or an approved --plan")
    if not args.voices:
        sys.exit("--voices required")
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
        if args.role and line["role"] != args.role:
            sys.exit("Sample line does not belong to requested role")
        text, line_id = line["text"], line["id"]
    if args.episode:
        cast = load_cast(args.episode, voices)
        text = spoken_text(text or "", cast)
    if plan and text != plan["text"]:
        sys.exit("Audition text/pronunciation changed; create and approve a new batch")
    if not text:
        sys.exit("Give --text, or --episode/--part/--line.")
    out_dir = (store.episode_dir(args.episode) / "voice" / "auditions" / (args.role or "GENERAL")
               if args.episode else store.REPO / "production" / "_shared" / "voice-samples")
    out_dir.mkdir(parents=True, exist_ok=True)
    preflight()
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:8]
    audition = {"id": f"AUD-{stamp}", "role": args.role, "line_id": line_id,
                "text": text, "created_at": store.now(), "results": []}
    if args.episode:
        record_audition(args.episode, audition, args.plan, "rendering")
    failures = 0
    for voice in wanted:
        print(f"-> {voice}")
        try:
            audio, headers = tts(text, voice)
        except AryiceError as exc:
            failures += 1
            print(f"   failed: {exc}", file=sys.stderr)
            if session_fatal(exc):
                if plan:
                    record_audition(args.episode, audition, args.plan, "failed")
                sys.exit(session_fatal(exc))
            continue
        path = out_dir / f"{args.role or 'SAMPLE'}-{voice}-{stamp}.aac"
        path.write_bytes(audio)
        wav, note = to_wav(path)
        lower = {k.lower(): v for k, v in headers.items()}
        audition["results"].append({"voice": voice, "file": store.rel(path), "wav": store.rel(wav) if wav else None,
                        "duration_s": duration_of(wav or path), "text_match": to_float(lower.get("x-text-match")),
                        "verdict": None, "notes": note})
        if args.episode:
            record_audition(args.episode, audition, args.plan, "rendering")
        print(f"   saved {store.rel(wav or path)} (match {lower.get('x-text-match', '?')})")
        time.sleep(args.pause)
    if args.episode:
        record_audition(args.episode, audition, args.plan, "failed" if failures else "completed")
        print(f"Recorded audition AUD-{stamp} in voice_cast.json; record the user's verdicts there.")


def cmd_synth(args):
    if getattr(args, "preview", None):
        return el_synth_execute(args)
    voices = stable_voices()
    cast = load_cast(args.episode, voices)
    roles = cast["roles"]
    script, voice = load_part(args.episode, args.part)
    registry = store.load(args.episode, "episode", default={})
    part_entry = next((p for p in registry.get("parts", []) if p["part"] == script["part"]), {})
    if part_entry.get("status") != "approved":
        sys.exit("Script part needs narrative approval before production synthesis")
    selected = [l for l in script["lines"] if (not args.only or l["id"] in args.only)
                and (not args.role or l["role"] == args.role)]
    if not selected or (args.only and set(args.only) != {l["id"] for l in selected}):
        sys.exit("Requested scope contains no lines or unknown/mismatched line IDs")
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
        state = store.voice_state(line, voice["lines"].get(line["id"]), cast)
        if args.retake or state in {"not_rendered", "stale", "needs_retake"}:
            queue.append(line)
    if blocked:
        sys.exit("No approved casting for requested scope: " + ", ".join(sorted(blocked)))
    if not queue:
        print("Nothing to render.")
        return
    el_queue = [l for l in queue if is_el(cast, l["role"])]
    tagged = [l["id"] for l in queue if not is_el(cast, l["role"]) and (voice["lines"].get(l["id"]) or {}).get("delivery")]
    if tagged:
        sys.exit("Aryice cannot perform audio tags, but these Aryice lines carry a compiled delivery: "
                 + ", ".join(tagged) + ". Remove their blocks from the delivery file and run `delivery` again.")
    if el_queue and delivery_fresh(args.episode, args.part, voice):
        sys.exit(delivery_fresh(args.episode, args.part, voice))
    aryice_n = len(queue) - len(el_queue)
    print(f"{len(queue)} line(s), {sum(l['chars'] for l in queue)} chars: {aryice_n} gateway request(s)"
          + (f", {len(el_queue)} ElevenLabs request(s)" if el_queue else "") + ".")
    for line in queue[:10]:
        state = store.voice_state(line, voice["lines"].get(line["id"]), cast)
        entry = roles[line["role"]]
        label = (f"EL {entry.get('voice_name') or entry['voice']}" if is_el(cast, line["role"]) else entry["voice"])
        print(f"  {line['id']} {line['role']} -> {label} [{state}]: {line['text'][:60]}")
    if len(queue) > 10:
        print(f"  ... {len(queue) - 10} more")
    if args.dry_run:
        if el_queue:
            el_synth_preview(args, script, voice, cast, el_queue)
        return
    if el_queue:
        sys.exit(f"{len(el_queue)} ElevenLabs line(s) in scope need a preview the user approved: run --dry-run, the "
                 "user runs `el approve`, then `--preview <file> --confirm`. To render only Aryice lines now, "
                 "narrow the scope with --role/--only.")
    if not args.confirm:
        sys.exit("Production batch requires explicit render consent (--confirm)")
    preflight()
    raw_dir = store.episode_dir(args.episode) / "voice" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    failures = 0
    for index, line in enumerate(queue):
        check_revision(store.load(args.episode, "script_part", args.part), script.get("revision", 0), "Script")
        check_revision(store.load(args.episode, "voice_cast", default={}), cast.get("revision", 0), "Casting")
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
            take["qc"] = audio_qc(wav, spoken) if wav else {"flags": ["unchecked_format"]}
            # A new successful retake needs a fresh verdict; the old chosen take
            # must not mask it or make it inherit the previous approval.
            if record["review"].get("reviewed_at") and "review_history" not in record:
                record["review_history"] = [copy.deepcopy(record["review"])]
            for previous in record["takes"]:
                if previous["status"] == "chosen":
                    previous["status"] = "generated"
            record["review"].update(status="pending", chosen_take=None, reviewed_at=None, actor=None)
            print(f"   saved {store.rel(wav or audio_path)} ({take['duration_s']} s, match {take['text_match']})")
            if set(take["qc"]["flags"]) & BAD_QC:
                print(f"   QC {'/'.join(sorted(set(take['qc']['flags']) & BAD_QC)).upper()}: "
                      f"voiced {take['qc'].get('voiced_s')} s for ~{take['qc'].get('expected_s')} s of words; retake", file=sys.stderr)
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
    cast = store.load(args.episode, "voice_cast", default={}) or None
    check_revision(cast or {}, getattr(args, "cast_revision", None), "Casting")
    if args.status == "approved" and args.actor != "user":
        sys.exit("Only the user may approve a production take")
    for doc, name, expected in (
        (voice, "voice", getattr(args, "revision", None)),
        (script, "script", getattr(args, "script_revision", None)),
    ):
        if expected is not None and (doc.get("revision") or 0) != expected:
            raise store.ConflictError(f"{name} changed since review was opened; reload")
    line = next((l for l in script["lines"] if l["id"] == args.line), None)
    if not line:
        sys.exit(f"Line {args.line} not in part {args.part}")
    record = voice_line(voice, line["id"])
    if "review_history" not in record and record["review"].get("reviewed_at"):
        record["review_history"] = [copy.deepcopy(record["review"])]
    if args.choose is not None:
        target = next((t for t in record["takes"] if t["take"] == args.choose), None)
        if not target or target["status"] == "failed" or not (target["file"] or target.get("wav")):
            sys.exit(f"Take {args.choose} has no audio for {line['id']}")
        if not store.take_matches(line, target, cast, record):
            sys.exit(f"Take {args.choose} was rendered from older text/casting/pronunciation; re-render instead.")
        for take in record["takes"]:
            if take["status"] in {"generated", "chosen"}:
                take["status"] = "rejected"
        target["status"] = "chosen"
        record["review"]["chosen_take"] = args.choose
        record["review"]["status"] = args.status or "approved"
    elif args.status:
        if args.status == "approved" and not store.current_take(line, record, cast):
            sys.exit("Cannot approve a line without a current take.")
        record["review"]["status"] = args.status
    if args.note is not None:
        record["review"]["notes"] = args.note
    record["review"]["reviewed_at"], record["review"]["actor"] = store.now(), args.actor
    record.setdefault("review_history", []).append(copy.deepcopy(record["review"]))
    store.save(args.episode, "voice_part", voice, part=args.part)
    print(f"{line['id']}: {store.voice_state(line, record, cast)} (chosen take {record['review']['chosen_take']})")


BULK_NOTE = "Duyệt nhanh theo nhóm"


def cmd_bulk_review(args):
    """The user approves the current take of several routine lines at once. All or nothing.
    Lines that need an individual listen (redaction, imperfect text match, a review note,
    anything not simply "rendered") are refused."""
    script, voice = load_part(args.episode, args.part)
    cast = store.load(args.episode, "voice_cast", default={}) or None
    check_revision(cast or {}, args.cast_revision, "Casting")
    for doc, name, expected in ((voice, "voice", args.revision), (script, "script", args.script_revision)):
        if (doc.get("revision") or 0) != expected:
            raise store.ConflictError(f"{name} changed since review was opened; reload")
    by_id = {l["id"]: l for l in script["lines"]}
    picked, refused = [], []
    for line_id in dict.fromkeys(args.lines):
        line = by_id.get(line_id)
        record = voice["lines"].get(line_id)
        take = line and store.current_take(line, record, cast)
        if not take or store.voice_state(line, record, cast) != "rendered":
            reason = "not waiting for review"
        elif line.get("redactions"):
            reason = "has a redaction"
        elif take.get("text_match") != 1:
            reason = "text match below 100%"
        elif set((take.get("qc") or {}).get("flags", [])) & (BAD_QC | {"number", "very_short"}):
            reason = "audio QC: listen one by one"
        elif record["review"]["notes"]:
            reason = "has a review note"
        else:
            picked.append((line_id, take))
            continue
        refused.append(f"{line_id} ({reason})")
    if refused:
        sys.exit("Review these one by one: " + ", ".join(refused))
    for line_id, chosen in picked:
        record = voice_line(voice, line_id)
        if "review_history" not in record and record["review"].get("reviewed_at"):
            record["review_history"] = [copy.deepcopy(record["review"])]
        for take in record["takes"]:
            if take["status"] in {"generated", "chosen"}:
                take["status"] = "rejected"
        chosen["status"] = "chosen"
        record["review"].update(status="approved", chosen_take=chosen["take"], notes=BULK_NOTE,
                                reviewed_at=store.now(), actor="user")
        record.setdefault("review_history", []).append(copy.deepcopy(record["review"]))
    store.save(args.episode, "voice_part", voice, part=args.part)
    print(f"approved {len(picked)} line(s)")


def cmd_report(args):
    cast = store.load(args.episode, "voice_cast", default={}) or None
    parts = [args.part] if args.part else store.script_parts(args.episode)
    for number in parts:
        script, voice = load_part(args.episode, number)
        by_role = {}
        for line in script["lines"]:
            state = store.voice_state(line, voice["lines"].get(line["id"]), cast)
            by_role.setdefault(line["role"], {}).setdefault(state, 0)
            by_role[line["role"]][state] += 1
        print(f"{script['part']}: {len(script['lines'])} lines")
        for role, states in sorted(by_role.items()):
            print(f"  {role:<20} " + ", ".join(f"{k} {v}" for k, v in sorted(states.items())))
        low = [l["id"] for l in script["lines"]
               if (t := store.current_take(l, voice["lines"].get(l["id"]), cast)) and (t["text_match"] or 0) < 1]
        if low:
            print(f"  text_match < 1: {', '.join(low)}")
        qc = {}
        for l in script["lines"]:
            t = store.current_take(l, voice["lines"].get(l["id"]), cast)
            for f in ((t or {}).get("qc") or {}).get("flags", []):
                qc.setdefault(f, []).append(l["id"])
        for f in ("silent", "short", "unreadable", "number", "very_short"):
            if qc.get(f):
                print(f"  QC {f}: {', '.join(qc[f])}")


def cmd_qc(args):
    """(Re)run the audio check on every existing take of a part and store it."""
    cast = store.load(args.episode, "voice_cast", default={}) or None
    script, voice = load_part(args.episode, args.part)
    by_id = {l["id"]: l for l in script["lines"]}
    n = 0
    for line_id, record in voice["lines"].items():
        for take in record.get("takes", []):
            if take.get("wav"):
                spoken = take.get("spoken_text") or spoken_text(by_id.get(line_id, {}).get("text", ""), cast)
                take["qc"] = audio_qc(store.REPO / take["wav"], spoken)
                n += 1
    store.save(args.episode, "voice_part", voice, part=args.part)
    print(f"QC stored for {n} take(s)")
    cmd_report(args)


def cmd_status(_args):
    try:
        print("gateway:", base_url())
        print("health:", call("/health", auth=False, timeout=10)[0].decode())
        status = json.loads(call("/status")[0])
        print("queue:", status.get("queue"), "| version:", status.get("version"))
        print("nodes:", json.dumps(status.get("nodes", {})))
    except AryiceError as exc:
        sys.exit(str(exc))
    print("stable voices:", ", ".join(f"{v} ({g})" for v, g in stable_voices().items()))
    print(f"narrator default: {NARRATOR_VOICE}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status")
    c = sub.add_parser("cast", help="set/approve a role's voice")
    c.add_argument("--episode", required=True)
    c.add_argument("--revision", type=int)
    c.add_argument("--role")
    c.add_argument("--voice")
    c.add_argument("--approve", action="store_true", help="only on the user's explicit approval")
    c.add_argument("--alternates", nargs="*")
    c.add_argument("--profile-vi", dest="profile_vi")
    c.add_argument("--rationale-vi", dest="rationale_vi")
    c.add_argument("--pronounce", help="WRITTEN=SPOKEN pronunciation override")
    c.add_argument("--display-name", dest="display_name", help="name shown in subtitles, e.g. 'O5-8'")
    c.add_argument("--provider", choices=["aryice", "elevenlabs"])
    c.add_argument("--voice-name", dest="voice_name")
    c.add_argument("--model", help="ElevenLabs model pinned for the role (default eleven_v4)")
    c.add_argument("--owner", help="Voice Library public_owner_id")
    c.add_argument("--rate", type=float, help="Voice Library credit multiplier")
    c.add_argument("--wps", type=float, help="measured words per second")
    c.add_argument("--voice-settings", dest="voice_settings", help="JSON object, or null = not sent")
    c.add_argument("--force-recast", dest="force_recast", action="store_true",
                   help="only when the USER asks to change the provider of a role that already has takes")
    d = sub.add_parser("delivery", help="lint + compile voice/delivery/partNN.md (ElevenLabs tags)")
    d.add_argument("--episode", required=True)
    d.add_argument("--part", type=int, required=True)
    d.add_argument("--check", action="store_true", help="lint only")
    e = sub.add_parser("el", help="ElevenLabs helpers")
    es = e.add_subparsers(dest="el_command", required=True)
    e1 = es.add_parser("preflight", help="GET models/voices/quota (free)")
    e1.add_argument("--episode")
    e1.add_argument("--model")
    e1.add_argument("--voice", action="append")
    e2 = es.add_parser("search", help="search the Voice Library (free) for one role")
    e2.add_argument("--episode", required=True)
    e2.add_argument("--role", required=True)
    for flag in ("gender", "age", "accent", "search", "category"):
        e2.add_argument(f"--{flag}")
    e2.add_argument("--language", default="en")
    e2.add_argument("--sort", default="usage_character_count_1y",
                    choices=["created_date", "usage_character_count_1y", "trending", "cloned_by_count"])
    e2.add_argument("--use-case", dest="use_case", action="append")
    e2.add_argument("--descriptive", action="append")
    e2.add_argument("--limit", type=int, default=30)
    e2.add_argument("--pages", type=int, default=1)
    e2.add_argument("--show", type=int, default=20)
    e2.add_argument("--previews", type=int, default=0, help="download N free sample MP3s for listening")
    e2.add_argument("--account", action="store_true", help="search voices already in the account instead")
    e3 = es.add_parser("shortlist", help="save picked voices as candidates of a role")
    e3.add_argument("--episode", required=True)
    e3.add_argument("--role", required=True)
    e3.add_argument("--search", nargs="+", required=True, help="el search result file(s)")
    e3.add_argument("--pick", required=True, help="comma list of voice IDs")
    e3.add_argument("--why", action="append", help="ID=lý do (Vietnamese)")
    e3.add_argument("--propose", help="one picked ID as the proposed voice")
    e3.add_argument("--revision", type=int)
    e4 = es.add_parser("add", help="add a shortlisted Voice Library voice to the account (voice slot)")
    e4.add_argument("--episode", required=True)
    e4.add_argument("--role", required=True)
    e4.add_argument("--voice", required=True)
    e4.add_argument("--confirm", action="store_true")
    e5 = es.add_parser("approve", help="record the USER's approval of a preview + credit ceiling "
                                      "(chat: --code + --user-said; or interactive terminal)")
    e5.add_argument("--code", help="preview code quoted by the user in chat")
    e5.add_argument("--user-said", dest="user_said", help="the user's chat message, verbatim")
    e5.add_argument("--preview", required=True)
    e5.add_argument("--episode")
    e5.add_argument("--ceiling", type=int)
    e5.add_argument("--reject", action="store_true")
    e6 = es.add_parser("status", help="previews, approvals, ledgers and part budget")
    e6.add_argument("--episode", required=True)
    a = sub.add_parser("audition")
    a.add_argument("--voices", help="comma list or 'all'")
    a.add_argument("--plan", help="explicitly approved audition plan ID")
    a.add_argument("--confirm", action="store_true", help="user approved this exact sample batch")
    a.add_argument("--text")
    a.add_argument("--episode")
    a.add_argument("--part", type=int)
    a.add_argument("--line")
    a.add_argument("--role")
    a.add_argument("--pause", type=float, default=3)
    a.add_argument("--provider", choices=["aryice", "elevenlabs"], help="elevenlabs: --voices are IDs from the shortlist")
    a.add_argument("--preview", help="approved ElevenLabs audition preview to run (with --confirm)")
    a.add_argument("--delivery", help="tagged sample text for an ElevenLabs audition (words must match the line)")
    y = sub.add_parser("synth")
    y.add_argument("--episode", required=True)
    y.add_argument("--part", type=int, required=True)
    y.add_argument("--only", nargs="+", metavar="LINE_ID")
    y.add_argument("--role")
    y.add_argument("--retake", action="store_true")
    y.add_argument("--dry-run", action="store_true")
    y.add_argument("--confirm", action="store_true", help="user requested this exact production batch")
    y.add_argument("--pause", type=float, default=3)
    y.add_argument("--preview", help="run an ElevenLabs preview the user approved (with --confirm)")
    r = sub.add_parser("review")
    r.add_argument("--episode", required=True)
    r.add_argument("--part", type=int, required=True)
    r.add_argument("--line", required=True)
    r.add_argument("--choose", type=int, metavar="TAKE")
    r.add_argument("--status", choices=["pending", "approved", "needs_retake"])
    r.add_argument("--note")
    r.add_argument("--actor", choices=["user", "ai"], default="user")
    r.add_argument("--revision", type=int, help="voice part revision opened for review")
    r.add_argument("--script-revision", type=int, help="script part revision opened for review")
    r.add_argument("--cast-revision", type=int)
    p = sub.add_parser("report")
    p.add_argument("--episode", required=True)
    p.add_argument("--part", type=int)
    q = sub.add_parser("qc", help="re-run the audio check (silence, dropped words) on existing takes")
    q.add_argument("--episode", required=True)
    q.add_argument("--part", type=int, required=True)
    args = parser.parse_args()
    try:
        {"status": cmd_status, "cast": cmd_cast, "audition": cmd_audition, "synth": cmd_synth,
         "review": cmd_review, "report": cmd_report, "qc": cmd_qc, "delivery": cmd_delivery,
         "el": cmd_el}[args.command](args)
    except store.DataError as exc:
        sys.exit(f"ERROR: {exc}")


if __name__ == "__main__":
    main()
