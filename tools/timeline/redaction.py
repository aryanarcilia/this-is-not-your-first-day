#!/usr/bin/env python3
"""Replace the spoken placeholder "redacted" in a voice take with the episode's fixed noise.

The voice speaks "redacted" where the script has [REDACTION SFX], so the sentence keeps a
natural slot. whisper.cpp finds the word, quiet dips in the audio set the cut points, and
timeline_tool.py splices the noise in. Raw takes are never modified.

  prepare-noise --episode SCP-XXXX [--source SFX-REDACTION] [--length 0.5]
      cuts the fixed clip from the downloaded sound into assets/sfx/derived/ and registers it
  set-cuts --episode SCP-XXXX --line P01-M05-012 --cuts 5.94-7.00 [1.18-2.18 ...]
      fix wrong cut points by hand for the line's latest take (one range per redaction,
      seconds in the raw take); `--clear` returns to automatic cuts
  apply --episode SCP-XXXX --in take.wav --out preview.wav
      listening test on one WAV that contains the placeholder

whisper.cpp location: $SCP_WHISPER_DIR, default ~/.local/share/scp-tools/whisper
"""

import argparse
import array
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "studio"))
import studio_store as store  # noqa: E402

NOISE_ID = "SFX-REDACTION-CUT"
PLACEHOLDER = "redacted"
PAD_S = 0.08            # silence on each side of the noise
FADE_S = 0.01
QUIET_DB = -50.0        # a 10 ms window below this is a safe place to cut
SEARCH_START_S = 0.15   # how far a word boundary may move to reach a quiet dip
SEARCH_END_S = 0.30     # whisper word ends are looser (they often include the pause)
NOISE_RMS_DB, NOISE_PEAK_DB = -26.0, -6.0


class RedactionError(Exception):
    pass


def transcribe(wav_path):
    """whisper.cpp tokens as [(text, start_s, end_s)]."""
    root = Path(os.environ.get("SCP_WHISPER_DIR") or Path.home() / ".local/share/scp-tools/whisper")
    binary, model = root / "build/bin/whisper-cli", root / "models/ggml-base.en.bin"
    if not binary.is_file() or not model.is_file():
        raise RedactionError(f"whisper.cpp not found in {root} (see tools/timeline/README.md)")
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "out"
        done = subprocess.run([str(binary), "-m", str(model), "-f", str(wav_path), "-l", "en", "-ng",
                               "-ojf", "-of", str(base)], capture_output=True)
        if done.returncode or not base.with_suffix(".json").is_file():
            raise RedactionError(f"whisper.cpp failed on {wav_path}")
        data = json.loads(base.with_suffix(".json").read_text(encoding="utf-8", errors="replace"))
    return [(t["text"], t["offsets"]["from"] / 1000, t["offsets"]["to"] / 1000)
            for segment in data["transcription"] for t in segment["tokens"] if not t["text"].startswith("[")]


def placeholder_spans(tokens):
    """[(start_s, end_s, attached)] for each heard "redacted", including a following 's.
    `attached` marks a hyphenated word ("redacted-concept"), whose boundary needs a listen."""
    letters, owner = "", []
    for index, (text, _, _) in enumerate(tokens):
        part = re.sub(r"[^a-z]", "", text.lower())
        letters += part
        owner += [index] * len(part)
    spans = []
    for found in re.finditer(PLACEHOLDER, letters):
        first, last = owner[found.start()], owner[found.end() - 1]
        following = "".join(t[0] for t in tokens[last + 1:last + 3]).replace("’", "'")
        if following.startswith("'s"):
            last += 1 if tokens[last + 1][0].strip().endswith("s") else 2
        attached = following.startswith("-")
        # whisper often gives the pause after a word to the following punctuation mark
        while last + 1 < len(tokens) and re.fullmatch(r"\s*[,.;:?!…]+", tokens[last + 1][0]):
            last += 1
        spans.append((tokens[first][1], tokens[last][2], attached))
    return spans


def quiet_runs(samples, rate):
    size = rate // 100
    runs, start = [], None
    count = math.ceil(len(samples) / size)
    for i in range(count + 1):
        chunk = samples[i * size:(i + 1) * size]
        rms = math.sqrt(sum(v * v for v in chunk) / len(chunk)) if chunk else 32768.0
        quiet = rms < 32768 * 10 ** (QUIET_DB / 20)
        if quiet and start is None:
            start = i * size / rate
        elif not quiet and start is not None:
            runs.append((start, min(i * size, len(samples)) / rate))
            start = None
    return runs


def snap(t, runs, window):
    """(cut point, found_a_quiet_dip): the quiet point nearest `t`, else `t` itself."""
    best = None
    for a, b in runs:
        inner_a, inner_b = (a + 0.01, b - 0.01) if b - a > 0.02 else ((a + b) / 2,) * 2
        point = min(max(t, inner_a), inner_b)
        distance = max(a - t, t - b, 0.0)
        if distance <= window and (best is None or distance < best[0]):
            best = (distance, point)
    return (best[1], True) if best else (t, False)


def find_cuts(wav_path, samples, rate, wanted):
    """Cut ranges for the placeholders. `wanted` has one bool per heard "redacted" in the
    spoken text, True where it stands for a redaction (False = a real word of the script)."""
    spans = placeholder_spans(transcribe(wav_path))
    if len(spans) != len(wanted):
        raise RedactionError(f"{wav_path}: expected {len(wanted)} x '{PLACEHOLDER}', whisper heard {len(spans)}; "
                             "listen to the take and retake it")
    runs, duration, cuts = quiet_runs(samples, rate), len(samples) / rate, []
    for (start, end, attached), replace in zip(spans, wanted):
        if not replace:
            continue
        # a word onset only snaps to a real gap (>= 20 ms), not to a stop inside the word
        gaps = [(x, y) for x, y in runs if y - x >= 0.019]
        a, a_ok = (0.0, True) if start < 0.1 else snap(start, gaps, SEARCH_START_S)
        b, b_ok = (duration, True) if end > duration - 0.1 else snap(end, runs, SEARCH_END_S)
        if not 0.15 <= b - a <= 2.5:
            raise RedactionError(f"{wav_path}: implausible cut {a:.2f}-{b:.2f} s; listen to the take")
        cuts.append({"start_s": round(a, 3), "end_s": round(b, 3), "confident": a_ok and b_ok and not attached})
    return cuts


def manual_cuts(take, count):
    """Hand-set cut ranges stored on a take, or None. A new take starts without them."""
    ranges = take.get("redaction_cuts")
    if not ranges:
        return None
    if len(ranges) != count or any(a >= b for a, b in ranges) or any(x[1] > y[0] for x, y in zip(ranges, ranges[1:])):
        raise RedactionError(f"take {take['take']}: need {count} ordered, separate cut range(s), got {ranges}")
    return [{"start_s": a, "end_s": b, "confident": False} for a, b in ranges]


def faded(chunk, rate, head, tail):
    out = array.array("h", chunk)
    n = min(int(FADE_S * rate), len(out))
    for j in range(n):
        if head:
            out[j] = int(out[j] * j / n)
        if tail:
            out[-1 - j] = int(out[-1 - j] * j / n)
    return out


def splice(samples, rate, cuts, noise):
    """New samples plus [(first_sample, end_sample)] where the noise sits."""
    out, spans, pos = array.array("h"), [], 0
    pad = array.array("h", [0]) * int(PAD_S * rate)
    for index, cut in enumerate(cuts):
        a, b = int(cut["start_s"] * rate), int(cut["end_s"] * rate)
        if a > 0:
            out += faded(samples[pos:a], rate, index > 0, True)
            out += pad
        spans.append((len(out), len(out) + len(noise)))
        out += noise
        out += pad
        pos = b
    out += faded(samples[pos:], rate, bool(cuts), False)
    return out, spans


def read_mono(path):
    with wave.open(str(path), "rb") as handle:
        if handle.getsampwidth() != 2 or handle.getnchannels() != 1:
            raise RedactionError(f"{path}: expected 16-bit mono WAV")
        samples = array.array("h", handle.readframes(handle.getnframes()))
        rate = handle.getframerate()
    if sys.byteorder == "big":
        samples.byteswap()
    return rate, samples


def write_mono(path, rate, samples):
    data = array.array("h", samples)
    if sys.byteorder == "big":
        data.byteswap()
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(rate)
        out.writeframes(data.tobytes())


def noise_asset(episode):
    assets = store.load(episode, "assets", default=store.empty("assets", episode))["assets"]
    asset = next((a for a in assets if a["id"] == NOISE_ID and a["status"] != "rejected"), None)
    if not asset or not asset.get("path") or not (store.REPO / asset["path"]).is_file():
        raise RedactionError(f"{episode}: no {NOISE_ID} asset; run tools/timeline/redaction.py prepare-noise")
    return store.REPO / asset["path"]


def load_noise(episode, rate):
    noise_rate, samples = read_mono(noise_asset(episode))
    if noise_rate != rate:
        raise RedactionError(f"{NOISE_ID} is {noise_rate} Hz, takes are {rate} Hz; run prepare-noise --rate {rate}")
    return samples


def shape_noise(samples, rate, length):
    """The loudest `length` seconds, level-matched to speech, with short fades."""
    n = int(length * rate)
    if len(samples) < n:
        raise RedactionError(f"source sound is shorter than {length} s")
    step = rate // 100
    start = max(range(0, len(samples) - n + 1, step), key=lambda i: sum(v * v for v in samples[i:i + n:4]))
    clip = samples[start:start + n]
    rms = math.sqrt(sum(v * v for v in clip) / n) or 1.0
    peak = max(abs(v) for v in clip) or 1
    gain = min(32768 * 10 ** (NOISE_RMS_DB / 20) / rms, 32768 * 10 ** (NOISE_PEAK_DB / 20) / peak)
    return faded(array.array("h", (int(v * gain) for v in clip)), rate, True, True)


def cmd_prepare(args):
    assets = store.load(args.episode, "assets", default=store.empty("assets", args.episode))["assets"]
    source = next((a for a in assets if a["id"] == args.source), None)
    if not source:
        sys.exit(f"no asset {args.source} in {args.episode}")
    folder = store.episode_dir(args.episode) / "assets/sfx/derived"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"{NOISE_ID}.wav"
    with tempfile.TemporaryDirectory() as tmp:
        mono = Path(tmp) / "mono.wav"
        subprocess.run(["afconvert", "-f", "WAVE", "-d", f"LEI16@{args.rate}", "-c", "1",
                        str(store.REPO / source["path"]), str(mono)], check=True)
        rate, samples = read_mono(mono)
    write_mono(target, rate, shape_noise(samples, rate, args.length))
    command = [sys.executable, str(Path(__file__).resolve().parents[1] / "studio/studio.py"), "asset",
               "--episode", args.episode, "--id", NOISE_ID, "--origin", "derived", "--path", store.rel(target),
               "--parent", args.source, "--license", source["license"]["name"],
               "--license-class", source["license"]["class"], "--status", "downloaded",
               "--note", f"{args.length} s loudest part of {args.source}, mono {rate} Hz, {NOISE_RMS_DB} dBFS RMS"]
    subprocess.run(command, check=True)
    print(f"noise    {store.rel(target)}")


def cmd_set_cuts(args):
    number = int(args.line[1:].split("-")[0])
    script = store.load(args.episode, "script_part", number)
    voice = store.load(args.episode, "voice_part", number)
    cast = store.load(args.episode, "voice_cast", default={}) or None
    line = next((l for l in script["lines"] if l["id"] == args.line), None)
    take = line and store.current_take(line, voice["lines"].get(line["id"]), cast)
    if not take or not line["redactions"]:
        sys.exit(f"{args.line}: needs a redaction and a current take")
    if args.clear:
        take.pop("redaction_cuts", None)
    else:
        take["redaction_cuts"] = [[float(x) for x in item.split("-")] for item in args.cuts or []]
        if manual_cuts(take, line["redactions"]) is None:
            sys.exit("give --cuts or --clear")
    store.save(args.episode, "voice_part", voice, part=number)
    print(f"{args.line} take {take['take']}: cuts {take.get('redaction_cuts', 'automatic')}; rebuild the timeline")


def cmd_apply(args):
    rate, samples = read_mono(args.input)
    wanted = [True] * len(placeholder_spans(transcribe(args.input)))
    cuts = find_cuts(args.input, samples, rate, wanted)
    out, _ = splice(samples, rate, cuts, load_noise(args.episode, rate))
    write_mono(args.out, rate, out)
    for cut in cuts:
        print(f"  cut {cut['start_s']:.2f}-{cut['end_s']:.2f} s{'' if cut['confident'] else '  CHECK BY EAR'}")
    print(f"wrote {args.out}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("prepare-noise")
    p.add_argument("--episode", required=True)
    p.add_argument("--source", default="SFX-REDACTION")
    p.add_argument("--length", type=float, default=0.5)
    p.add_argument("--rate", type=int, default=24000)
    c = sub.add_parser("set-cuts")
    c.add_argument("--episode", required=True)
    c.add_argument("--line", required=True)
    c.add_argument("--cuts", nargs="+")
    c.add_argument("--clear", action="store_true")
    a = sub.add_parser("apply")
    a.add_argument("--episode", required=True)
    a.add_argument("--in", dest="input", required=True)
    a.add_argument("--out", required=True)
    args = parser.parse_args()
    try:
        {"prepare-noise": cmd_prepare, "set-cuts": cmd_set_cuts, "apply": cmd_apply}[args.command](args)
    except (RedactionError, store.DataError) as exc:
        sys.exit(f"ERROR: {exc}")


if __name__ == "__main__":
    main()
