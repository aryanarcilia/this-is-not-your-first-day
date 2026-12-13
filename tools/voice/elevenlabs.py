#!/usr/bin/env python3
"""ElevenLabs provider for voice_tool.py (plan: production/ELEVENLABS_INTEGRATION_PLAN.md).

Money-safe by design (ported from interactive-video/tools/elevenlabs):
- one request builder for preview and execute; a preview records every byte that
  will be sent, with a fingerprint per request;
- a preview only runs after the USER approves it in an interactive terminal
  (`voice_tool.py el approve`), with a credit ceiling; AI cannot approve;
- execute holds a lock, writes a ledger before and after every POST, reads the
  quota before each POST, never retries a TTS POST, and refuses to continue
  when a previous run stopped mid-request (billing unknown).

Read-only helpers (models, voices, Voice Library search, quota) cost no credits.
Key: ELEVENLABS_API_KEY in tools/voice/.env or the environment; never stored in data.
"""

import hashlib
import json
import math
import os
import re
import struct
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import wave
from datetime import datetime, timezone
from pathlib import Path

API = "https://api.elevenlabs.io"
DEFAULT_MODEL = "eleven_v4"
# 24 kHz 16-bit mono PCM: same rate as the Aryice takes, so timeline can join them
# (user 2026-12-06: keep 24 kHz); lossless, wrapped into WAV locally.
OUTPUT_FORMAT = "pcm_24000"
PCM_RATE = 24000
PART_CREDIT_CEILING = 10000          # user 2026-12-06: default ceiling per part
AUDITION_MAX_ITEMS = 15
QUOTA_RETRY_DELAYS = (3, 4, 5)
TAG_RE = re.compile(r"\[[^\[\]\n]+\]")
VOICE_ID_RE = re.compile(r"^[A-Za-z0-9]{16,32}$")
ENV_PATH = Path(__file__).resolve().parent / ".env"


class ELError(Exception):
    """Safe stop; messages never contain the key."""


# ------------------------------------------------------------------ settings / http

def setting(name, default=None):
    if name in os.environ:
        return os.environ[name]
    try:
        lines = ENV_PATH.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return default
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[7:].lstrip()
        key, sep, value = line.partition("=")
        if sep and key.strip() == name:
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            return value or default
    return default


def api_key():
    key = setting("ELEVENLABS_API_KEY")
    if not key:
        raise ELError(f"No ElevenLabs key: set ELEVENLABS_API_KEY in {ENV_PATH} (git-ignored) or the environment.")
    return key


def error_detail(raw, key="", limit=400):
    text = raw.decode("utf-8", errors="replace") if isinstance(raw, bytes) else str(raw)
    try:
        detail = json.loads(text).get("detail", text)
        if isinstance(detail, dict):
            text = " — ".join(str(detail.get(k)) for k in ("status", "message") if detail.get(k)) or json.dumps(detail)
        elif isinstance(detail, list):
            text = "; ".join(str(d.get("msg", d)) if isinstance(d, dict) else str(d) for d in detail)
        else:
            text = str(detail)
    except (json.JSONDecodeError, AttributeError):
        pass
    if key:
        text = text.replace(key, "[REDACTED]")
    return text[:limit]


def api_call(method, path, body=None, query=None, timeout=180):
    """Returns (parsed JSON or bytes, headers). Raises ELError with ElevenLabs' reason."""
    key = api_key()
    url = API + path
    if query:
        pairs = []
        for k, v in query.items():
            if v is None or v == "" or v == []:
                continue
            for item in (v if isinstance(v, (list, tuple)) else [v]):
                pairs.append((k, str(item).lower() if isinstance(item, bool) else str(item)))
        if pairs:
            url += ("&" if "?" in url else "?") + urllib.parse.urlencode(pairs)
    data = json.dumps(body, ensure_ascii=False).encode("utf-8") if body is not None else None
    headers = {"xi-api-key": key, "Accept": "application/json"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw, rheaders = resp.read(), dict(resp.headers)
    except urllib.error.HTTPError as exc:
        rid = exc.headers.get("request-id", "") if exc.headers else ""
        raise ELError(f"ElevenLabs HTTP {exc.code} — {error_detail(exc.read(4000), key)}"
                      + (f" (request_id {rid})" if rid else "")) from None
    except (urllib.error.URLError, TimeoutError) as exc:
        raise ELError(f"ElevenLabs unreachable: {str(exc).replace(key, '[REDACTED]')[:200]}") from None
    if "json" in rheaders.get("Content-Type", rheaders.get("content-type", "")):
        return json.loads(raw), rheaders
    return raw, rheaders


# ------------------------------------------------------------------ read-only (free)

def models():
    data, _ = api_call("GET", "/v1/models")
    return {m["model_id"]: m for m in data if m.get("can_do_text_to_speech")}


def voice(voice_id):
    data, _ = api_call("GET", "/v1/voices/" + urllib.parse.quote(voice_id, safe=""))
    return data


def subscription(delays=None, sleep=time.sleep):
    """(used, limit) credits; reading is free, retried 3/4/5 s; a TTS POST is never retried."""
    delays = QUOTA_RETRY_DELAYS if delays is None else delays
    last = None
    for attempt in range(len(delays) + 1):
        if attempt:
            sleep(delays[attempt - 1])
        try:
            data, _ = api_call("GET", "/v1/user/subscription")
            return int(data["character_count"]), int(data["character_limit"])
        except (ELError, KeyError, TypeError, ValueError) as exc:
            last = str(exc)[:200] or type(exc).__name__
    raise ELError(f"Cannot read quota after {len(delays) + 1} tries (GET /v1/user/subscription; the key needs "
                  f"User: Read). Last error: {last}. Stopped before any POST.")


def search_library(gender=None, age=None, accent=None, language="en", locale=None, search=None,
                   use_cases=None, descriptives=None, category=None, sort="usage_character_count_1y",
                   page_size=30, page=0, include_custom_rates=True, min_notice_period_days=None):
    """GET /v1/shared-voices (Voice Library). Free. Returns (voices, has_more)."""
    data, _ = api_call("GET", "/v1/shared-voices", query={
        "page_size": min(int(page_size), 100), "page": page, "gender": gender, "age": age, "accent": accent,
        "language": language, "locale": locale, "search": search, "use_cases": use_cases or [],
        "descriptives": descriptives or [], "category": category, "sort": sort,
        "include_custom_rates": include_custom_rates, "min_notice_period_days": min_notice_period_days})
    return data.get("voices", []), bool(data.get("has_more"))


def account_voices(search=None):
    """Voices already in the account (GET /v2/voices). Free."""
    data, _ = api_call("GET", "/v2/voices", query={"page_size": 100, "search": search})
    return data.get("voices", [])


def add_library_voice(public_owner_id, voice_id, new_name):
    """POST /v1/voices/add/{owner}/{voice}: adds a Voice Library voice to the account
    (uses a voice slot, no credits). Returns the account voice_id to use for TTS."""
    data, _ = api_call("POST", f"/v1/voices/add/{urllib.parse.quote(public_owner_id, safe='')}/"
                               f"{urllib.parse.quote(voice_id, safe='')}", body={"new_name": new_name})
    return data["voice_id"]


def compact_library_voice(v):
    """The fields the caster needs from one Voice Library entry."""
    keep = ("voice_id", "public_owner_id", "name", "gender", "age", "accent", "descriptive", "use_case",
            "language", "locale", "category", "description", "preview_url", "rate", "fiat_rate",
            "free_users_allowed", "notice_period", "cloned_by_count", "usage_character_count_1y",
            "live_moderation_enabled", "is_added_by_user")
    out = {k: v.get(k) for k in keep if k in v}
    out["verified_languages"] = [{k: x.get(k) for k in ("language", "model_id", "accent", "locale")}
                                 for x in v.get("verified_languages") or []]
    return out


def score_library_voice(v, wanted_descriptives=(), used_ids=()):
    """Deterministic pre-rank for the shortlist; the AI still chooses and explains.
    Higher = more proven and cheaper; penalties: custom rate, short notice period,
    live moderation, already used by another role."""
    s = math.log10(1 + (v.get("usage_character_count_1y") or 0)) + 0.5 * math.log10(1 + (v.get("cloned_by_count") or 0))
    desc = " ".join(str(v.get(k) or "") for k in ("descriptive", "description", "use_case")).lower()
    s += sum(1.0 for d in wanted_descriptives if d.lower() in desc)
    if (v.get("rate") or 1) > 1:
        s -= 2.0 * ((v.get("rate") or 1) - 1) + 1
    if v.get("notice_period") is not None and v["notice_period"] < 30:
        s -= 1.0
    if v.get("live_moderation_enabled"):
        s -= 0.5
    if v.get("voice_id") in used_ids:
        s -= 100
    return round(s, 2)


# ------------------------------------------------------------------ tags

def strip_tags(text):
    return re.sub(r"\s{2,}", " ", TAG_RE.sub("", text)).strip()


def tags_of(text):
    return TAG_RE.findall(text)


def speakable(text):
    return bool(re.search(r"[A-Za-z0-9]", strip_tags(text)))


# ------------------------------------------------------------------ requests

def jbytes(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def build_request(text, voice_id, model_id, voice_settings=None, language_code=None, seed=None,
                  previous_text=None, next_text=None):
    """The only request builder: preview and execute both call it."""
    if not speakable(text):
        raise ELError("A request with only tags is refused by ElevenLabs (input_text_empty); put the tag in a spoken line.")
    if not VOICE_ID_RE.match(voice_id or ""):
        raise ELError(f"Not an ElevenLabs voice ID: {voice_id!r}")
    body = {"text": text, "model_id": model_id}
    if language_code:
        body["language_code"] = language_code
    if seed is not None:
        body["seed"] = int(seed)
    if voice_settings:
        body["voice_settings"] = voice_settings
    if previous_text:
        body["previous_text"] = previous_text
    if next_text:
        body["next_text"] = next_text
    endpoint = ("/v1/text-to-speech/" + urllib.parse.quote(voice_id, safe="") + "/with-timestamps?"
                + urllib.parse.urlencode({"output_format": OUTPUT_FORMAT}))
    return {"method": "POST", "endpoint": endpoint, "body": body, "body_sha256": digest(jbytes(body)),
            "fingerprint": digest(jbytes({"endpoint": endpoint, "body": body})), "characters": len(text)}


def post_tts(request):
    """One POST. Returns (pcm_bytes, alignment, request_id). Never retried."""
    data, headers = api_call("POST", request["endpoint"], body=request["body"], timeout=600)
    if not isinstance(data, dict) or "audio_base64" not in data:
        raise ELError("Unexpected TTS response (no audio_base64)")
    import base64
    lower = {k.lower(): v for k, v in headers.items()}
    return base64.b64decode(data["audio_base64"]), data.get("alignment"), lower.get("request-id")


def pcm_to_wav(pcm, path, rate=PCM_RATE):
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(rate)
        out.writeframes(pcm[: len(pcm) // 2 * 2])
    return path


def credit_estimate(characters, model_multiplier=1.0, voice_rate=1.0):
    return int(math.ceil(characters * max(1.0, model_multiplier or 1.0) * max(1.0, voice_rate or 1.0)))


# ------------------------------------------------------------------ runs (preview / approve / execute)

def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def file_sha(path):
    return digest(Path(path).read_bytes())


def preview_code(sha):
    return sha[:6].upper()


def write_preview(run_dir, kind, scope, items, notes=()):
    """Write preview-vN.json (+ .md); reuse the latest unapproved preview when identical."""
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)
    existing = sorted(run_dir.glob("preview-v*.json"), key=lambda p: int(re.search(r"v(\d+)", p.stem).group(1)))
    fingerprints = [i["fingerprint"] for i in items]
    if existing:
        last = read_json(existing[-1])
        if [i["fingerprint"] for i in last["items"]] == fingerprints and not effective_approval(existing[-1]):
            return existing[-1], False
    version = 1 + (int(re.search(r"v(\d+)", existing[-1].stem).group(1)) if existing else 0)
    doc = {"schema_version": 1, "kind": kind, "scope": scope, "version": version, "created_at": now(),
           "output_format": OUTPUT_FORMAT, "items": items,
           "characters": sum(i["characters"] for i in items),
           "credits_estimate": sum(i["credits_estimate"] for i in items), "notes": list(notes)}
    path = run_dir / f"preview-v{version}.json"
    write_json(path, doc)
    sha = file_sha(path)
    md = [f"# Preview v{version} · {kind} · {scope}", "",
          f"- Mã duyệt: **{preview_code(sha)}** (SHA256 {sha[:16]}…)",
          f"- {len(items)} request, {doc['characters']} ký tự, ước tính {doc['credits_estimate']} credit",
          f"- Định dạng `{OUTPUT_FORMAT}`, endpoint `with-timestamps`; không retry POST", "",
          "| # | Mục | Vai | Voice | Model | Ký tự | Credit | Lời gửi đi |", "|---|---|---|---|---|---|---|---|"]
    for n, i in enumerate(items, 1):
        md.append(f"| {n} | {i['target']} | {i['role']} | {i['voice_name'] or i['voice_id']} | {i['body']['model_id']} | "
                  f"{i['characters']} | {i['credits_estimate']} | {i['body']['text'].replace('|', '/')} |")
    md += ["", *[f"- {n}" for n in notes]]
    path.with_suffix(".md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return path, True


def approval_path(preview_path):
    return Path(preview_path).parent / "approval.json"


def effective_approval(preview_path):
    """The latest decision for this exact preview file (path + sha), or None."""
    path = approval_path(preview_path)
    if not path.is_file():
        return None
    sha = file_sha(preview_path)
    decisions = [d for d in read_json(path).get("decisions", [])
                 if d["preview"] == Path(preview_path).name and d["preview_sha256"] == sha]
    if not decisions or decisions[-1]["decision"] != "approved":
        return None
    return decisions[-1]


def record_decision(preview_path, decision, ceiling=None, by="user-terminal", user_said=None):
    path = approval_path(preview_path)
    doc = read_json(path) if path.is_file() else {"schema_version": 1, "decisions": []}
    doc["decisions"].append({"preview": Path(preview_path).name, "preview_sha256": file_sha(preview_path),
                             "decision": decision, "credit_ceiling": ceiling, "at": now(), "by": by,
                             **({"user_said": user_said} if user_said else {})})
    write_json(path, doc)


def approve_chat(preview_path, ceiling, code, user_said, reject=False):
    """Chat gate (user 2026-12-06: "xác nhận trong chat cho gọn").

    The AI records the decision only from the user's own chat message, which must
    quote this preview's code; `user_said` keeps that message verbatim as evidence.
    Any later change to the preview file invalidates the approval."""
    preview = read_json(preview_path)
    expected = preview_code(file_sha(preview_path))
    if (code or "").strip().upper() != expected:
        raise ELError(f"Code {code!r} does not match this preview ({expected}); nothing recorded.")
    if not (user_said or "").strip() or expected not in user_said.upper():
        raise ELError("--user-said must be the user's chat message, quoting the preview code.")
    if reject:
        record_decision(preview_path, "rejected", by="user-chat", user_said=user_said)
        return "rejected"
    if ceiling < preview["credits_estimate"]:
        raise ELError(f"Ceiling {ceiling} is below the estimate {preview['credits_estimate']}.")
    record_decision(preview_path, "approved", ceiling, by="user-chat", user_said=user_said)
    return "approved"


def approve_interactive(preview_path, ceiling, reject=False, stdin=None, stdout=None):
    """User-only gate: refuses without an interactive terminal, needs the typed preview code."""
    stdin, stdout = stdin or sys.stdin, stdout or sys.stdout
    if not (stdin.isatty() and stdout.isatty()):
        raise ELError("approve only runs in the user's own interactive terminal (AI cannot approve spending).")
    preview = read_json(preview_path)
    code = preview_code(file_sha(preview_path))
    print(Path(preview_path).with_suffix(".md").read_text(encoding="utf-8"), file=stdout)
    if reject:
        record_decision(preview_path, "rejected")
        print("Recorded: rejected.", file=stdout)
        return
    if ceiling < preview["credits_estimate"]:
        raise ELError(f"Ceiling {ceiling} is below the estimate {preview['credits_estimate']}.")
    print(f"Approve {len(preview['items'])} request(s), ceiling {ceiling} credits? Type the code {code}: ",
          end="", file=stdout, flush=True)
    typed = stdin.readline().strip().upper()
    if typed != code:
        raise ELError("Code did not match; nothing approved.")
    record_decision(preview_path, "approved", ceiling)
    print("Recorded: approved. Run it with `--preview ... --confirm` when you ask for the render.", file=stdout)


def ledgers_spent(run_dir):
    """Credits charged or reserved across every ledger of a scope (part or auditions)."""
    total = 0
    for f in Path(run_dir).glob("ledger-v*.json"):
        total += sum(e.get("credits_estimate", 0) for e in read_json(f)["entries"].values()
                     if e["status"] in {"done", "request-starting"})
    return total


def execute(preview_path, rebuild, on_result, part_ceiling=None, sleep=time.sleep, pause=1.0):
    """Run an approved preview.

    rebuild(item) -> request rebuilt from CURRENT data (must equal the preview's fingerprint);
    on_result(item, pcm, alignment, request_id) stores the take and returns a short note.
    """
    preview_path = Path(preview_path)
    preview = read_json(preview_path)
    decision = effective_approval(preview_path)
    if not decision:
        raise ELError("Preview is not approved by the user (or was changed/rejected after approval).")
    run_dir = preview_path.parent
    ledger_path = run_dir / f"ledger-v{preview['version']}.json"
    ledger = read_json(ledger_path) if ledger_path.exists() else {
        "schema_version": 1, "preview": preview_path.name, "preview_sha256": decision["preview_sha256"], "entries": {}}
    for target, entry in ledger["entries"].items():
        if entry["status"] == "request-starting":
            raise ELError(f"{target}: the previous run stopped mid-request; billing unknown. Check Usage on "
                          "ElevenLabs and settle the ledger by hand before running again. No automatic retry.")
    for item in preview["items"]:
        if rebuild(item)["fingerprint"] != item["fingerprint"]:
            raise ELError(f"{item['target']}: script, delivery, cast or pronunciation changed since the preview; "
                          "make and approve a new preview.")
    todo = [i for i in preview["items"] if ledger["entries"].get(i["target"], {}).get("status") != "done"]
    if not todo:
        return ledger
    lock = run_dir / "execution.lock"
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.close(fd)
    except FileExistsError:
        raise ELError(f"Another run holds {lock}. If none is running, delete the lock file.") from None
    try:
        for n, item in enumerate(todo):
            spent_here = sum(e.get("credits_estimate", 0) for e in ledger["entries"].values() if e["status"] == "done")
            if spent_here + item["credits_estimate"] > decision["credit_ceiling"]:
                raise ELError(f"Approved ceiling reached ({spent_here}/{decision['credit_ceiling']}); stopped before {item['target']}.")
            if part_ceiling is not None and ledgers_spent(run_dir) + item["credits_estimate"] > part_ceiling:
                raise ELError(f"Scope ceiling {part_ceiling} credits reached; stopped before {item['target']}.")
            used, limit = subscription(sleep=sleep)
            if limit - used < item["credits_estimate"]:
                raise ELError(f"Quota left {limit - used}, need ~{item['credits_estimate']}.")
            entry = {"status": "request-starting", "fingerprint": item["fingerprint"], "characters": item["characters"],
                     "credits_estimate": item["credits_estimate"], "quota_before": used, "started_at": now()}
            ledger["entries"][item["target"]] = entry
            write_json(ledger_path, ledger)
            try:
                pcm, alignment, request_id = post_tts(item)
            except ELError as exc:
                entry.update(status="failed", error=str(exc), finished_at=now())
                write_json(ledger_path, ledger)
                raise
            entry.update(status="done", request_id=request_id, finished_at=now())
            write_json(ledger_path, ledger)
            entry["note"] = on_result(item, pcm, alignment, request_id)
            try:
                entry["quota_after"] = subscription(sleep=sleep)[0]
            except ELError:
                entry["quota_after"] = None
            write_json(ledger_path, ledger)
            if n + 1 < len(todo):
                sleep(pause)
    finally:
        lock.unlink(missing_ok=True)
    return ledger


# ------------------------------------------------------------------ audio post (timeline)

FADE_IN_S, FADE_OUT_S = 0.008, 0.040
NORMALIZE = {"target_db": -17.0, "strength": 0.75, "max_boost_db": 12.0, "max_cut_db": 12.0}


def gated_level_db(samples, rate):
    """Gated RMS of 400 ms blocks (-70 dB absolute, -10 dB relative); ~LUFS without K-weighting."""
    block = max(1, int(rate * 0.4))
    levels = []
    for i in range(0, max(1, len(samples) - block + 1), block):
        seg = samples[i:i + block]
        if not seg:
            continue
        ms = sum(v * v for v in seg) / len(seg) / (32768.0 ** 2)
        if ms > 0:
            levels.append(ms)
    loud = [m for m in levels if 10 * math.log10(m) > -70]
    if not loud:
        return None
    rel = 10 * math.log10(sum(loud) / len(loud)) - 10
    kept = [m for m in loud if 10 * math.log10(m) > rel] or loud
    return round(10 * math.log10(sum(kept) / len(kept)), 1)


def post_process(frames, rate, normalize=True, fade=True):
    """Per-clip gain toward NORMALIZE (keeps 1/4 of natural differences) and an
    edge fade (ElevenLabs cuts right after the last word: avoids a click).
    Returns (frames, info). Peak-safe: gain is reduced instead of clipping."""
    x = list(struct.unpack("<%dh" % (len(frames) // 2), frames))
    info = {"fade_in_ms": int(FADE_IN_S * 1000), "fade_out_ms": int(FADE_OUT_S * 1000)} if fade else {}
    gain_db = 0.0
    if normalize:
        level = gated_level_db(x, rate)
        info["level_db"] = level
        if level is not None:
            gain_db = (NORMALIZE["target_db"] - level) * NORMALIZE["strength"]
            gain_db = max(-NORMALIZE["max_cut_db"], min(NORMALIZE["max_boost_db"], gain_db))
            peak = max((abs(v) for v in x), default=0)
            if peak:
                headroom = 20 * math.log10(32767 / peak) - 0.5
                gain_db = min(gain_db, headroom)
        info["normalize_db"] = round(gain_db, 1)
    g = 10 ** (gain_db / 20)
    n_in, n_out = (int(rate * FADE_IN_S), int(rate * FADE_OUT_S)) if fade else (0, 0)
    total = len(x)
    for i in range(total):
        f = g
        if i < n_in:
            f *= 0.5 - 0.5 * math.cos(math.pi * i / n_in)
        if i >= total - n_out:
            f *= 0.5 - 0.5 * math.cos(math.pi * (total - 1 - i) / n_out)
        x[i] = max(-32768, min(32767, int(round(x[i] * f))))
    return struct.pack("<%dh" % total, *x), info
