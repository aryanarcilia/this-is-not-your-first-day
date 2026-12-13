#!/usr/bin/env python3
"""Assemble a part's voice, time every line, and export SRT subtitles + a visual map.

Data contract: .agents/skills/scp-studio-data/SKILL.md. Reads the script spine
(data/script/partNN.json), voice takes (data/voice/partNN.json), cast display
names, and the image/sound/asset links. Writes:

  data/timeline/partNN.json                     line timings, gaps, subtitle cues, settings
  production/SCP-XXXX/voice/assembled/lines/partNN/<LINE>.wav
                                                  each redacted line as it sounds in the part (for review)
  production/SCP-XXXX/voice/assembled/partNN.wav  chosen takes + planned gaps (not in --estimate)
  production/SCP-XXXX/voice/assembled/stems/partNN/partNN.<ROLE>.wav
                                                  one full-length track per role (not in --estimate),
                                                  plus partNN.REDACTION.wav (the noise, see redaction.py)
  production/SCP-XXXX/subtitles/partNN.en.srt   English subtitles
  production/SCP-XXXX/subtitles/partNN.map.md   time-coded scene/line/asset map for picture editing

  build   --episode SCP-XXXX --part N [--estimate] [gap/subtitle options]
  show    --episode SCP-XXXX --part N

Timing: line start/end is exact (from the assembled takes). Inside a line, cue
boundaries are distributed by spoken characters and snapped to real pauses found
in the take audio ("proportional+pauses"; no extra software). With --estimate, lines
without takes get durations from characters-per-second and no WAV is written.
"""

import argparse
import array
import json
import math
import re
import sys
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "studio"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "voice"))
import redaction  # noqa: E402
import studio_store as store  # noqa: E402
import elevenlabs as el  # noqa: E402

DEFAULTS = {
    "gap_same_speaker_s": 0.30, "gap_speaker_change_s": 0.45, "gap_scene_s": 1.20,
    "aligner": "proportional+pauses", "max_line_chars": 42, "max_lines": 2,
    "min_cue_s": 0.8, "max_cue_s": 7.0, "redaction_text": "█████", "speaker_labels": True,
    "estimate_cps": 15.0, "trim_head_pad_s": 0.05, "trim_tail_pad_s": 0.12,
    # Bleeped profanity (user 2026-12-06, SCP-6820 P05): the script keeps the source word,
    # the audio leaves a gap for the bleep, the subtitle shows the masked form.
    "subtitle_masks": {"fuck": "f***", "shit": "s***"},
}
CUE_GAP_S = 0.08          # minimum gap between subtitle cues (2 frames at 25 fps)
SNAP_WINDOW_S = 0.7       # how far a boundary may move to land on a pause
PROVISIONAL = re.compile(r"(\d+(?:\.\d+)?)\s*s\b")


# ------------------------------------------------------------------ audio

def read_wav(path):
    with wave.open(str(path), "rb") as handle:
        params = handle.getparams()
        frames = handle.readframes(params.nframes)
    if params.sampwidth != 2 or params.nchannels != 1:
        raise ValueError(f"{path}: expected 16-bit mono WAV, got {params.sampwidth * 8}-bit {params.nchannels} ch")
    return params.framerate, frames


def write_wav(path, rate, pcm):
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(rate)
        out.writeframes(bytes(pcm))


def write_stems(folder, number, rate, pcm, segments, noise_spans=()):
    """One WAV per role, as long as the assembled track and silent outside that role's lines.
    Stacked at 00:00 they reproduce the assembled WAV exactly, so the SRT still matches."""
    folder.mkdir(parents=True, exist_ok=True)
    out = []
    dry, tracks = bytearray(pcm), dict(segments)
    for start, end in noise_spans:      # the noise gets its own stem, so voice effects never touch it
        dry[start:end] = bytes(end - start)
    if noise_spans:
        tracks["REDACTION"] = list(noise_spans)
    for role, spans in tracks.items():
        source = pcm if role == "REDACTION" else dry
        track = bytearray(len(pcm))
        for start, end in spans:
            track[start:end] = source[start:end]
        path = folder / f"part{number:02d}.{role}.wav"
        write_wav(path, rate, track)
        out.append({"role": role, "file": store.rel(path), "sha256": store.file_sha256(path)})
    # Drop stems of roles that no longer speak in this part (tool-owned file names only).
    current = {Path(stem["file"]).name for stem in out}
    for old in folder.glob(f"part{number:02d}.*.wav"):
        if old.name not in current:
            old.unlink()
    return out


def write_previews(folder, rate, pcm, previews, lines_out):
    """One WAV per redacted line, cut from the assembled track, so review can hear the final audio."""
    if previews:
        folder.mkdir(parents=True, exist_ok=True)
    for line in lines_out:
        if line["line_id"] in previews:
            start, end = previews[line["line_id"]]
            path = folder / f"{line['line_id']}.wav"
            write_wav(path, rate, pcm[start:end])
            line["preview"] = store.rel(path)
    for old in folder.glob("*.wav"):        # tool-owned folder
        if old.stem not in previews:
            old.unlink()


def pauses(frames, rate, window_s=0.02, min_len_s=0.12, rel_db=-32.0):
    """Silent intervals [(start_s, end_s)] by windowed RMS relative to the loudest window."""
    samples = array.array("h", frames)
    if sys.byteorder == "big":
        samples.byteswap()
    size = max(1, int(rate * window_s))
    levels = []
    for i in range(0, len(samples), size):
        chunk = samples[i:i + size]
        levels.append(math.sqrt(sum(v * v for v in chunk) / len(chunk)) if chunk else 0.0)
    if not levels:
        return []
    threshold = max(max(levels) * (10 ** (rel_db / 20)), 40.0)
    out, start = [], None
    for index, level in enumerate(levels + [threshold + 1]):
        if level < threshold and start is None:
            start = index
        elif level >= threshold and start is not None:
            if (index - start) * window_s >= min_len_s:
                out.append((start * window_s, min(index * window_s, len(samples) / rate)))
            start = None
    return out


def speech_span(duration, silences):
    """(first_speech_s, last_speech_s) ignoring leading/trailing silence."""
    begin, end = 0.0, duration
    for s, e in silences:
        if s <= 0.001:
            begin = e
        if e >= duration - 0.03:
            end = min(end, s)
    return (begin, end) if end > begin else (0.0, duration)


# ------------------------------------------------------------------ text -> cues

def display_text(line, settings):
    text = line["text_marked"].replace("[REDACTION]", settings["redaction_text"])
    for word, masked in (settings.get("subtitle_masks") or {}).items():
        text = re.sub(rf"(?<!\w){re.escape(word)}(?!\w)", masked, text, flags=re.I)
    return re.sub(r"\s{2,}", " ", text).strip()


WEAK_END = {"a", "an", "the", "of", "to", "in", "on", "at", "for", "by", "with", "from", "and", "or", "but",
            "as", "that", "which", "who", "is", "are", "was", "were", "be", "its", "their", "his", "her", "this",
            "these", "those", "into", "than", "not", "no", "our", "your", "my", "every", "each", "under"}
NUMBER = re.compile(r"^(zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|"
                    r"fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|"
                    r"eighty|ninety|hundred|thousand|million|point|and)(-[a-z]+)?$")
GOOD_START = {"which", "who", "that", "and", "or", "but", "as", "under", "when", "before", "after", "because",
              "while", "if", "so", "with", "without", "until", "unless", "where", "though", "although"}


def break_score(left, right):
    """Higher is a better place to break between `left` and `right` words."""
    last = left.rstrip().split(" ")[-1] if left.strip() else ""
    first = right.lstrip().split(" ")[0] if right.strip() else ""
    score = 0.0
    if re.search(r"[.!?…]$", last):
        score += 6
    elif re.search(r"[,;:—]$", last):
        score += 4
    if first.lower().strip("\"'(") in GOOD_START:
        score += 2
    if last.lower().strip(",.;:\"')") in WEAK_END:
        score -= 5
    if NUMBER.match(last.lower().strip(",.;:")) and NUMBER.match(first.lower().strip(",.;:")):
        score -= 8          # keep spoken numbers ("nineteen eighty-one") together
    return score


def best_split(text, target, tolerance):
    """Index of the space nearest `target` (within tolerance) with the best break score."""
    best = None
    for i, ch in enumerate(text):
        if ch == " " and abs(i - target) <= tolerance:
            score = break_score(text[:i], text[i + 1:]) - abs(i - target) / max(tolerance, 1) * 2
            if best is None or score > best[0]:
                best = (score, i)
    return best[1] if best else None


def split_units(text, limit):
    """Sentences; a sentence longer than `limit` is cut into near-equal parts at good break points."""
    units = []
    for sentence in (s for s in re.split(r"(?<=[.!?…])\s+", text) if s):
        pieces = [sentence]
        while any(len(piece) > limit for piece in pieces):
            out = []
            for piece in pieces:
                if len(piece) <= limit:
                    out.append(piece)
                    continue
                parts = math.ceil(len(piece) / limit)
                cut = best_split(piece, len(piece) // parts, len(piece) // (parts * 2))
                if cut is None:
                    cut = piece.rfind(" ", 0, limit) if piece.rfind(" ", 0, limit) > 0 else limit
                out += [piece[:cut].strip(), piece[cut:].strip()]
            pieces = out
        units += pieces
    return units


def pack(units, limit):
    """Join short consecutive units (e.g. two brief sentences) into one cue up to `limit` chars."""
    cues = []
    for unit in units:
        if cues and len(cues[-1]) + 1 + len(unit) <= limit and len(cues[-1]) < limit * 0.5:
            cues[-1] = f"{cues[-1]} {unit}"
        else:
            cues.append(unit)
    return cues


def wrap(text, width, max_lines):
    """Two balanced lines, preferring breaks after punctuation and never after a weak word."""
    if len(text) <= width or max_lines < 2:
        return text
    best = None
    for i, ch in enumerate(text):
        if ch != " ":
            continue
        left, right = text[:i], text[i + 1:]
        if len(left) > width or len(right) > width:
            continue
        score = break_score(left, right) - abs(len(left) - len(right)) / 6
        if best is None or score > best[0]:
            best = (score, left, right)
    if best is None and len(text) <= width * max_lines + 8:
        return wrap(text, width + 4, max_lines)      # rare: no space fits exactly; allow a slightly long line
    return f"{best[1]}\n{best[2]}" if best else text


def weight(text):
    """Spoken-time weight: letters plus pause allowance for trailing punctuation."""
    w = len(re.sub(r"[^A-Za-z0-9]", "", text)) + 0.3 * text.count(" ")
    if re.search(r"[.!?…]$", text):
        w += 6
    elif re.search(r"[,;:—]$", text):
        w += 3
    return w + 3 * text.count("█████")


def time_cues(cues, start, end, silences, snap):
    """Distribute [start, end] over cues by weight; snap inner boundaries to pause centres."""
    weights = [weight(c) for c in cues]
    total = sum(weights) or 1.0
    bounds, acc = [start], start
    for w in weights[:-1]:
        acc += (end - start) * w / total
        bounds.append(acc)
    bounds.append(end)
    if snap and silences:
        centres = [(s + e) / 2 for s, e in silences if start < (s + e) / 2 < end]
        for i in range(1, len(bounds) - 1):
            near = min(centres, key=lambda c: abs(c - bounds[i]), default=None)
            if near is not None and abs(near - bounds[i]) <= SNAP_WINDOW_S and bounds[i - 1] < near < bounds[i + 1]:
                bounds[i] = near
    return list(zip(bounds[:-1], bounds[1:]))


# ------------------------------------------------------------------ build

def speaker_name(role, cast):
    entry = ((cast or {}).get("roles") or {}).get(role, {})
    return entry.get("display_name") or role.removeprefix("ROLE_").replace("_", "-")


def fmt(seconds):
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def clock(seconds):
    m, s = divmod(seconds, 60)
    return f"{int(m):02d}:{s:05.2f}"


def cmd_build(args):
    episode, number = args.episode, args.part
    settings = dict(DEFAULTS)
    for key in ("gap_same_speaker_s", "gap_speaker_change_s", "gap_scene_s", "estimate_cps"):
        if getattr(args, key) is not None:
            settings[key] = getattr(args, key)
    if args.no_snap:
        settings["aligner"] = "proportional"
    script = store.load(episode, "script_part", number)
    voice = store.load(episode, "voice_part", number, default={"lines": {}})
    cast = store.load(episode, "voice_cast", default={}) or None
    ep_dir = store.episode_dir(episode)

    chosen, missing = {}, []
    for line in script["lines"]:
        take = store.current_take(line, voice["lines"].get(line["id"]), cast)
        if take and take.get("wav") and (store.REPO / take["wav"]).is_file():
            chosen[line["id"]] = take
        else:
            missing.append(line["id"])
    if missing and not args.estimate:
        sys.exit(f"{len(missing)} line(s) have no current take with a WAV (e.g. {', '.join(missing[:5])}). "
                 "Render them, or use --estimate for a provisional timeline.")
    provisional = bool(missing)

    cues_by_scene = {s["id"]: s.get("cues", []) for s in script["scenes"]}
    audio_cues = {}
    for scene_id, cues in cues_by_scene.items():
        for cue in cues:
            if cue["kind"] == "AUDIO_SCENE":
                audio_cues.setdefault(scene_id, []).append(cue)

    rate, pcm = None, bytearray()
    t, prev = 0.0, None
    lines_out, gaps, subs, warnings = [], [], [], []
    segments = {}   # role -> [(byte_start, byte_end)] inside the assembled PCM
    noise_spans = []
    previews = {}   # line_id -> (byte_start, byte_end) of lines that carry the noise
    for line in script["lines"]:
        # Gap before this line.
        if prev is not None:
            if line["scene"] != prev["scene"]:
                gap = settings["gap_scene_s"]
            elif line["role"] != prev["role"]:
                gap = settings["gap_speaker_change_s"]
            else:
                gap = settings["gap_same_speaker_s"]
            if line["scene"] != prev["scene"]:
                gaps.append({"kind": "scene_break", "label": f"{prev['scene']}→{line['scene']}", "start_s": round(t, 3),
                             "end_s": round(t + gap, 3)})
            t, pcm = advance(t, gap, pcm, rate)
        # Sound-only beats declared in the scene (placed before the scene's first line).
        if prev is None or line["scene"] != prev["scene"]:
            for cue in audio_cues.get(line["scene"], []):
                found = PROVISIONAL.search(cue["text"])
                length = float(found.group(1)) if found else 0.0
                if not found:
                    warnings.append(f"AUDIO_SCENE {cue['label']} has no 'N s' duration; reserved 0 s")
                gaps.append({"kind": "audio_scene", "label": cue["label"], "start_s": round(t, 3),
                             "end_s": round(t + length, 3), "before_line_id": line["id"]})
                t, pcm = advance(t, length, pcm, rate)
        take = chosen.get(line["id"])
        silences, hidden = [], []
        if take:
            take_rate, frames = read_wav(store.REPO / take["wav"])
            if rate is None:
                rate = take_rate
                pcm = bytearray(b"\x00\x00" * int(round(t * rate)))
            if take_rate != rate:
                sys.exit(f"{take['wav']}: sample rate {take_rate} differs from {rate}; re-render or convert first")
            post = None
            if take.get("provider") == "elevenlabs":
                # v4 clips are quieter and uneven (whispers up to 10 dB lower): per-clip gain on the
                # raw take, before redaction noise is placed; the edge fade comes after trimming.
                frames, post = el.post_process(frames, take_rate, normalize=True, fade=False)
            if line.get("redactions"):
                frames, hidden = replace_redactions(episode, line, take, frames, rate, warnings)
            raw_duration = len(frames) / 2 / rate
            raw_silences = pauses(frames, rate)
            r0, r1 = speech_span(raw_duration, raw_silences)
            # Trim the take's own leading/trailing silence (Aryice adds ~0.8 s at the end) so the
            # planned gaps alone set the pacing. Raw take files are never modified.
            cut0 = max(0.0, r0 - settings["trim_head_pad_s"])
            cut1 = min(raw_duration, r1 + settings["trim_tail_pad_s"])
            frames = frames[int(cut0 * rate) * 2:int(cut1 * rate) * 2]
            if post is not None:
                frames, fade_info = el.post_process(frames, rate, normalize=False, fade=True)
                post.update(fade_info)
            duration = len(frames) / 2 / rate
            silences = [(max(0.0, a - cut0), min(duration, b - cut0)) for a, b in raw_silences if b > cut0 and a < cut1]
            s0, s1 = r0 - cut0, r1 - cut0
            segments.setdefault(line["role"], []).append((len(pcm), len(pcm) + len(frames)))
            if hidden:
                previews[line["id"]] = (len(pcm), len(pcm) + len(frames))
            trimmed = int(cut0 * rate)
            for item in hidden:
                a, b = (max(0, min(x - trimmed, len(frames) // 2)) for x in item.pop("samples"))
                noise_spans.append((len(pcm) + a * 2, len(pcm) + b * 2))
                item.update(start_s=round(t + a / rate, 3), end_s=round(t + b / rate, 3))
            pcm.extend(frames)
            estimated = False
        else:
            post = None
            duration = max(len(line["text"]) / settings["estimate_cps"], 0.6)
            s0, s1 = 0.0, duration
            estimated = True
        start, end = t, t + duration
        lines_out.append({"line_id": line["id"], "scene": line["scene"], "role": line["role"],
                          "take": take["take"] if take else None, "estimated": estimated,
                          "start_s": round(start, 3), "end_s": round(end, 3),
                          "speech_start_s": round(start + s0, 3), "speech_end_s": round(start + s1, 3),
                          **({"redactions": hidden} if hidden else {}), **({"post": post} if post else {})})
        # Subtitles for the line.
        text = display_text(line, settings)
        # Slack so every cue can be wrapped into lines of max_line_chars at a real space.
        limit = settings["max_line_chars"] * settings["max_lines"] - 10
        label = ""
        if settings["speaker_labels"] and line["role"] != "NARRATOR" and (prev is None or prev["role"] != line["role"]):
            label = f"{speaker_name(line['role'], cast)}: "
        cue_texts = pack(split_units(text, limit - len(label)), limit - len(label))
        spans = time_cues(cue_texts, s0, s1, [(a, b) for a, b in silences if s0 < a and b < s1],
                          snap=settings["aligner"] == "proportional+pauses" and not estimated)
        for i, (cue_text, (a, b)) in enumerate(zip(cue_texts, spans)):
            body = (label + cue_text) if i == 0 else cue_text
            subs.append({"line_id": line["id"], "start_s": start + a, "end_s": start + b, "text": wrap(body, settings["max_line_chars"], settings["max_lines"])})
        t = end
        prev = line

    finalize_cues(subs, settings, warnings)
    if any(line.get("redactions") for line in script["lines"]) and chosen:
        settings["redaction_noise_sha256"] = store.file_sha256(redaction.noise_asset(episode))
    sub_dir = ep_dir / "subtitles"
    sub_dir.mkdir(parents=True, exist_ok=True)
    srt_path = sub_dir / f"part{number:02d}.en.srt"
    srt_path.write_text("".join(f"{c['n']}\n{fmt(c['start_s'])} --> {fmt(c['end_s'])}\n{c['text']}\n\n" for c in subs),
                        encoding="utf-8")
    audio = {"file": None, "sample_rate": rate, "duration_s": round(t, 3), "sha256": None}
    if not provisional and rate:
        wav_path = ep_dir / "voice" / "assembled" / f"part{number:02d}.wav"
        wav_path.parent.mkdir(parents=True, exist_ok=True)
        write_wav(wav_path, rate, pcm)
        audio.update(file=store.rel(wav_path), sha256=store.file_sha256(wav_path),
                     stems=write_stems(wav_path.parent / "stems" / f"part{number:02d}", number, rate, pcm, segments,
                                        noise_spans))
        write_previews(wav_path.parent / "lines" / f"part{number:02d}", rate, pcm, previews, lines_out)
    if provisional:
        warnings.insert(0, f"PROVISIONAL: {len(missing)} of {len(script['lines'])} lines estimated at {settings['estimate_cps']} chars/s; no WAV assembled")

    map_path = sub_dir / f"part{number:02d}.map.md"
    map_path.write_text(visual_map(episode, script, lines_out, gaps, provisional), encoding="utf-8")
    doc = {"part": script["part"], "built_at": store.now(), "provisional": provisional,
           "inputs_hash": store.timeline_inputs_hash(script["lines"], voice, settings, cast), "settings": settings,
           "audio": audio, "lines": lines_out, "gaps": gaps, "subtitles": subs,
           "exports": {"srt": store.rel(srt_path), "map": store.rel(map_path)}, "warnings": warnings}
    store.save(episode, "timeline", doc, part=number)
    print(f"{script['part']}: {len(lines_out)} lines, {len(subs)} subtitle cues, {clock(t)} "
          f"({'PROVISIONAL - estimated durations' if provisional else 'from rendered takes'})")
    if audio["file"]:
        print(f"  audio    {audio['file']}")
        for stem in audio["stems"]:
            print(f"  stem     {stem['file']}")
    print(f"  srt      {store.rel(srt_path)}")
    print(f"  map      {store.rel(map_path)}")
    for warning in warnings[:15]:
        print("  WARNING " + warning)
    if len(warnings) > 15:
        print(f"  ... {len(warnings) - 15} more warnings in the timeline JSON")


def replace_redactions(episode, line, take, frames, rate, warnings):
    """Splice the fixed noise over each spoken placeholder. Returns (frames, noise positions)."""
    spoken = take.get("spoken_text") or line["text"]
    markers = re.findall(r"\[REDACTION\]|redacted", line["text_marked"], re.I)
    wanted = [m == "[REDACTION]" for m in markers]
    if len(re.findall("redacted", spoken, re.I)) != len(wanted) or wanted.count(True) != line["redactions"]:
        sys.exit(f"{line['id']}: the take does not speak the redaction placeholder; "
                 "run studio.py sync-script and re-render this line")
    samples = array.array("h", frames)
    if sys.byteorder == "big":
        samples.byteswap()
    try:
        cuts = (redaction.manual_cuts(take, line["redactions"])
                or redaction.find_cuts(store.REPO / take["wav"], samples, rate, wanted))
        out, spans = redaction.splice(samples, rate, cuts, redaction.load_noise(episode, rate))
    except redaction.RedactionError as exc:
        sys.exit(f"ERROR: {line['id']}: {exc}")
    if sys.byteorder == "big":
        out.byteswap()
    hidden = []
    for cut, span in zip(cuts, spans):
        hidden.append({"samples": span, "take_cut_s": [cut["start_s"], cut["end_s"]], "confident": cut["confident"]})
        if not cut["confident"]:
            kind = "hand-set" if take.get("redaction_cuts") else "uncertain"
            warnings.append(f"CHECK BY EAR: {line['id']} {kind} redaction cut "
                            f"{cut['start_s']:.2f}-{cut['end_s']:.2f} s of the take")
    return out.tobytes(), hidden


def advance(t, seconds, pcm, rate):
    if rate and seconds > 0:
        pcm.extend(b"\x00\x00" * int(round(seconds * rate)))
    return t + seconds, pcm


def finalize_cues(subs, settings, warnings):
    """Enforce gaps, min/max durations; number cues; report fast reading speed."""
    for i, cue in enumerate(subs):
        nxt = subs[i + 1] if i + 1 < len(subs) else None
        if cue["end_s"] - cue["start_s"] < settings["min_cue_s"]:
            limit = nxt["start_s"] - CUE_GAP_S if nxt else cue["start_s"] + settings["min_cue_s"]
            cue["end_s"] = max(cue["end_s"], min(cue["start_s"] + settings["min_cue_s"], limit))
        if nxt and cue["end_s"] > nxt["start_s"] - CUE_GAP_S:
            cue["end_s"] = max(cue["start_s"] + 0.2, nxt["start_s"] - CUE_GAP_S)
        length = cue["end_s"] - cue["start_s"]
        chars = len(cue["text"].replace("\n", " "))
        cue["cps"] = round(chars / length, 1) if length > 0 else 0.0
        cue["n"] = i + 1
        cue["start_s"], cue["end_s"] = round(cue["start_s"], 3), round(cue["end_s"], 3)
        if length > settings["max_cue_s"] + 0.01:
            warnings.append(f"cue {i + 1} ({cue['line_id']}) lasts {length:.1f} s")
        if cue["cps"] > 21:
            warnings.append(f"cue {i + 1} ({cue['line_id']}) reads at {cue['cps']} chars/s")


def visual_map(episode, script, lines, gaps, provisional):
    """Markdown: per line, time range and linked images/sound/assets (joined by scene/line ID)."""
    images = store.load(episode, "images", default=store.empty("images", episode))["requests"]
    sounds = store.load(episode, "sounds", default=store.empty("sounds", episode))["cues"]
    assets = store.load(episode, "assets", default=store.empty("assets", episode))["assets"]
    text = {l["id"]: l for l in script["lines"]}
    titles = {s["id"]: s["title"] for s in script["scenes"]}

    def linked(line_id, scene):
        out = []
        for a in assets:
            if any(line_id in u["line_ids"] or (not u["line_ids"] and u["scene_id"] == scene) for u in a["uses"]):
                out.append(f"{a['id']} ({a['status']})")
        for r in images:
            if line_id in r["line_ids"] and not r.get("asset_id"):
                out.append(f"{r['id']} [image {r['status']}]")
        for c in sounds:
            if line_id in c["line_ids"] and not c["asset_ids"]:
                out.append(f"{c['id']} [{c['kind']} {c['status']}]")
        return ", ".join(out) or "—"

    rows = [f"# {episode} {script['part']} — time map", "",
            ("> PROVISIONAL: durations estimated (no takes yet). Re-build after rendering.\n" if provisional else "")
            + "Generated by `tools/timeline/timeline_tool.py`; do not edit. Times match the assembled WAV and the SRT.", ""]
    current = None
    for line in lines:
        if line["scene"] != current:
            current = line["scene"]
            rows += ["", f"## {current} — {titles.get(current, '')}", "", "| Time | Line | Role | Text | Visual / sound links |", "|---|---|---|---|---|"]
        for g in gaps:
            if g.get("before_line_id") == line["line_id"]:
                rows.append(f"| {clock(g['start_s'])}–{clock(g['end_s'])} | — | SOUND | [AUDIO_SCENE {g['label']}] | — |")
        words = text[line["line_id"]]["text_marked"]
        words = words if len(words) <= 70 else words[:67] + "…"
        est = " *(est.)*" if line["estimated"] else ""
        rows.append(f"| {clock(line['start_s'])}–{clock(line['end_s'])}{est} | {line['line_id']} | {line['role']} | "
                    f"{words.replace('|', '/')} | {linked(line['line_id'], line['scene'])} |")
    return "\n".join(rows) + "\n"


def timeline_state(episode, part):
    """(timeline doc, stale): stale = script, takes, cast, settings or redaction noise changed
    since the last build. Used by `show` and by the CapCut builders (refuse stale input)."""
    doc = store.load(episode, "timeline", part)
    script = store.load(episode, "script_part", part)
    voice = store.load(episode, "voice_part", part, default={"lines": {}})
    cast = store.load(episode, "voice_cast", default={}) or None
    stale = doc["inputs_hash"] != store.timeline_inputs_hash(script["lines"], voice, doc["settings"], cast)
    if doc["settings"].get("redaction_noise_sha256"):
        try:
            noise = store.file_sha256(redaction.noise_asset(episode))
        except redaction.RedactionError:
            noise = None
        stale = stale or noise != doc["settings"]["redaction_noise_sha256"]
    return doc, stale


def cmd_show(args):
    doc, stale = timeline_state(args.episode, args.part)
    print(f"{doc['part']}: {clock(doc['audio']['duration_s'])}, {len(doc['subtitles'])} cues, "
          f"{'PROVISIONAL' if doc['provisional'] else 'final'}{', STALE - rebuild' if stale else ''}")
    for key, value in doc["exports"].items():
        print(f"  {key}: {value}")
    if doc["audio"]["file"]:
        print(f"  audio: {doc['audio']['file']}")
    for stem in doc["audio"].get("stems", []):
        print(f"  stem {stem['role']}: {stem['file']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build")
    b.add_argument("--episode", required=True)
    b.add_argument("--part", type=int, required=True)
    b.add_argument("--estimate", action="store_true", help="allow lines without takes (provisional, no WAV)")
    b.add_argument("--gap-same-speaker", dest="gap_same_speaker_s", type=float)
    b.add_argument("--gap-speaker-change", dest="gap_speaker_change_s", type=float)
    b.add_argument("--gap-scene", dest="gap_scene_s", type=float)
    b.add_argument("--estimate-cps", dest="estimate_cps", type=float)
    b.add_argument("--no-snap", action="store_true", help="do not snap cue boundaries to pauses")
    s = sub.add_parser("show")
    s.add_argument("--episode", required=True)
    s.add_argument("--part", type=int, required=True)
    args = parser.parse_args()
    try:
        {"build": cmd_build, "show": cmd_show}[args.command](args)
    except store.DataError as exc:
        sys.exit(f"ERROR: {exc}")


if __name__ == "__main__":
    main()
