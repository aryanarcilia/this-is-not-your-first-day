#!/usr/bin/env python3
"""Translated subtitles for a finished video (skill: scp-youtube-subtitles).

The English SRT of the gated export is the master: a translation keeps every cue,
in order, with identical timings, so it can never drift from the picture.

Files (production/SCP-XXXX/subtitles/):
  <VID>.en.srt            master, written by the CapCut builder
  <VID>.cues.json         extract: one entry per English cue (n, start, end, text)
  <VID>.<lang>.json       the translation source, edited by hand or by the assistant:
                          {"lang", "source_sha256" (of <VID>.en.srt), "glossary", "cues": [text, ...]}
  <VID>.<lang>.srt        build: same cues and timings, text wrapped to <= 2 lines of <= 42 chars
  GLOSSARY.md             per-language terms for the episode (human-readable)

Commands:
  extract --episode E --video V01
  build   --episode E --video V01 --lang es [--lang fr ...]
  check   --episode E --video V01 [--lang es]     (read-only; exit 1 on a failure)
  far     --episode E --video V01 --lang vi [--label v1] [--verbose]   (FAR score of a sample)

Never uploads anything.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
MAX_LINE = 42
MAX_CPS = 20          # FAR model: above ~20 cps is a standard readability error (warning)
TARGET_CPS = 17       # Netflix interlingual adult target for es, pt-BR, fr, vi (counted, info)

# YouTube's language names, used in the handoff steps ("Add language").
LANGS = {
    "es": ("Spanish", "Tiếng Tây Ban Nha"),
    "pt-BR": ("Portuguese (Brazil)", "Tiếng Bồ Đào Nha (Brazil)"),
    "fr": ("French", "Tiếng Pháp"),
    "vi": ("Vietnamese", "Tiếng Việt"),
    "de": ("German", "Tiếng Đức"),
    "pl": ("Polish", "Tiếng Ba Lan"),
    "ru": ("Russian", "Tiếng Nga"),
    "id": ("Indonesian", "Tiếng Indonesia"),
    "it": ("Italian", "Tiếng Ý"),
}

TIME = re.compile(r"(\d\d):(\d\d):(\d\d),(\d\d\d) --> (\d\d):(\d\d):(\d\d),(\d\d\d)")


def sub_dir(episode):
    return REPO / "production" / episode / "subtitles"


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def seconds(h, m, s, ms):
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


def read_srt(path):
    """[{n, timing, start_s, end_s, lines}] in file order."""
    blocks = Path(path).read_text(encoding="utf-8-sig").replace("\r\n", "\n").strip().split("\n\n")
    cues = []
    for block in blocks:
        rows = block.split("\n")
        if len(rows) < 3:
            continue
        m = TIME.fullmatch(rows[1].strip())
        if not m:
            raise ValueError(f"{path}: dòng thời gian lỗi ở cue {rows[0]}")
        g = m.groups()
        cues.append({"n": int(rows[0]), "timing": rows[1].strip(), "start_s": seconds(*g[:4]),
                     "end_s": seconds(*g[4:]), "lines": rows[2:]})
    return cues


# Words a subtitle line should not end on (article, preposition, determiner, auxiliary,
# negation...): Netflix line-break rules - never separate a noun from its article, a verb
# from its auxiliary/negation, a preposition from its object. Lower-case, punctuation stripped.
NO_END = {
    "es": set("el la los las un una unos unas lo al del de a en con por para sin sobre entre hacia "
              "y e o u ni que su sus mi mis tu tus nuestro nuestra este esta estos estas ese esa "
              "aquel aquella se le les me te nos no ha han he había habían ser es son fue muy más "
              "cada todo toda todos todas otro otra".split()),
    "pt-BR": set("o a os as um uma uns umas ao à aos às do da dos das de em no na nos nas num numa "
                 "por pelo pela pelos pelas para pra com sem sobre entre e ou nem que se seu sua seus "
                 "suas meu minha este esta esse essa aquele aquela isso isto lhe me te nos não já "
                 "foi é são era muito mais cada todo toda todos todas outro outra tem têm".split()),
    "fr": set("le la les l' un une des du de d' au aux à en dans sur sous par pour avec sans "
              "entre vers et ou ni que qu' qui ce cet cette ces son sa ses mon ma mes leur leurs "
              "se s' ne n' y il elle ils elles on je j' tu nous vous a ont est sont été très plus "
              "chaque tout toute tous toutes".split()),
    "vi": set("những các một mỗi mọi của điều cái chiếc sự việc cuộc nỗi niềm không chưa chẳng "
              "đã sẽ đang vừa và với cho là bị được rất quá trong ngoài trên dưới bằng từ để mà thì "
              "nên nhưng hay hoặc khi nếu vì rằng ở".split()),
}
# Vietnamese words are space-separated syllables ("quản thúc", "bất khả"): a machine break
# can split a word, so every two-line Vietnamese cue carries the translator's '|' break.
MANUAL_BREAK_LANGS = {"vi"}
BREAK_BEFORE = {   # conjunctions / prepositions a new line may start with (small bonus)
    "es": set("y o pero que porque cuando si aunque mientras para con en de sin".split()),
    "pt-BR": set("e ou mas que porque quando se embora enquanto para com em de sem".split()),
    "fr": set("et ou mais que parce quand si bien pendant pour avec dans de sans".split()),
    "vi": set("và hay hoặc nhưng mà vì khi nếu để với trong từ rồi thì nên là của cho những các "
              "một mọi đã đang sẽ không chưa được bị ở như tới đến lên xuống vào ra theo bằng sau trước "
              "giữa cùng còn chỉ cũng vẫn".split()),
}


def _word(token):
    return token.strip(".,;:!?…\"«»“”()—-").lower()


def bad_line_end(line, lang):
    words = line.split()
    if not words or lang not in NO_END:
        return False
    if line.rstrip()[-1:] in ".,;:!?…—":
        return False
    last = words[-1].lower()
    return _word(last) in NO_END[lang] or last.endswith("'")


def safe_auto_break(lines, lang):
    """A machine break is safe when line one ends on punctuation or line two starts with
    a function word (so no multi-syllable Vietnamese word is cut)."""
    if len(lines) != 2:
        return True
    return lines[0].rstrip()[-1:] in ",;:.!?…—" or _word(lines[1].split()[0]) in BREAK_BEFORE.get(lang, set())


def wrap(text, width=MAX_LINE, lang=None):
    """One line if it fits, else two lines. An explicit break ('|' or newline) in the
    translation is kept as the translator's choice. Otherwise the break is chosen by
    length (each line <= width), then grammar (after punctuation, before a conjunction;
    never after an article/preposition/auxiliary of the language), then a bottom-heavy
    shape (Netflix: line two slightly longer)."""
    text = text.replace(" | ", "\n").replace("|", "\n")
    if "\n" in text:
        return [" ".join(x.split()) for x in text.split("\n") if x.strip()]
    text = " ".join(text.split())
    if len(text) <= width:
        return [text]
    spaces = [i for i, c in enumerate(text) if c == " "]
    if not spaces:
        return [text]

    def cost(i):
        a, b = text[:i], text[i + 1:]
        over = max(0, len(a) - width) + max(0, len(b) - width)
        grammar = 0
        if a[-1] in ",;:.!?…—":
            grammar -= 12
        if bad_line_end(a, lang):
            grammar += 30
        if re.fullmatch(r"[\w\-. ]{1,14} ?:", a):   # never leave a speaker label alone on line one
            grammar += 40
        if lang in BREAK_BEFORE and _word(b.split()[0]) in BREAK_BEFORE[lang]:
            grammar -= 15 if lang in MANUAL_BREAK_LANGS else 6
        shape = abs(len(a) - len(b)) + (4 if len(a) > len(b) + 6 else 0)
        return (over, grammar + shape)
    i = min(spaces, key=cost)
    return [text[:i], text[i + 1:]]


def master(episode, vid):
    path = sub_dir(episode) / f"{vid}.en.srt"
    if not path.is_file():
        raise ValueError(f"không có {path.relative_to(REPO)}")
    return path, read_srt(path)


def cmd_extract(args):
    path, cues = master(args.episode, args.video)
    out = sub_dir(args.episode) / f"{args.video}.cues.json"
    data = {"source": str(path.relative_to(REPO)), "source_sha256": sha256(path),
            "cues": [{"n": c["n"], "start_s": round(c["start_s"], 3), "end_s": round(c["end_s"], 3),
                      "text": " ".join(c["lines"])} for c in cues]}
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{out.relative_to(REPO)}: {len(cues)} cue")


def load_translation(episode, vid, lang):
    path = sub_dir(episode) / f"{vid}.{lang}.json"
    if not path.is_file():
        raise ValueError(f"không có {path.relative_to(REPO)}")
    return path, json.loads(path.read_text(encoding="utf-8"))


def build(episode, vid, lang):
    src, cues = master(episode, vid)
    path, tr = load_translation(episode, vid, lang)
    texts = tr["cues"]
    if len(texts) != len(cues):
        raise ValueError(f"{lang}: {len(texts)} câu dịch, bản English có {len(cues)} cue")
    if tr.get("source_sha256") != sha256(src):
        raise ValueError(f"{lang}: bản dịch làm từ một bản English khác ({src.name} đã đổi): dịch lại các cue đổi")
    blocks = []
    for c, text in zip(cues, texts):
        if not str(text).strip():
            raise ValueError(f"{lang}: cue {c['n']} trống")
        blocks.append(f"{c['n']}\n{c['timing']}\n" + "\n".join(wrap(str(text), lang=lang)))
    out = sub_dir(episode) / f"{vid}.{lang}.srt"
    out.write_text("\n\n".join(blocks) + "\n", encoding="utf-8")
    return out


def check(episode, vid, lang):
    """{'status': pass|warn|fail, 'problems': [...], 'warnings': [...], 'cues', 'path'}"""
    problems, warnings = [], []
    srt = sub_dir(episode) / f"{vid}.{lang}.srt"
    try:
        src, en = master(episode, vid)
    except ValueError as exc:
        return {"status": "fail", "problems": [str(exc)], "warnings": [], "cues": 0, "path": None}
    if not srt.is_file():
        return {"status": "fail", "problems": [f"chưa có {srt.relative_to(REPO)}"], "warnings": [], "cues": 0, "path": None}
    try:
        cues = read_srt(srt)
    except ValueError as exc:
        return {"status": "fail", "problems": [str(exc)], "warnings": [], "cues": 0, "path": str(srt.relative_to(REPO))}
    if len(cues) != len(en):
        problems.append(f"{len(cues)} cue, bản English có {len(en)}")
    moved = [a["n"] for a, b in zip(en, cues) if a["timing"] != b["timing"]]
    if moved:
        problems.append(f"{len(moved)} cue lệch thời gian so với English (đầu tiên: cue {moved[0]})")
    unmarked = []
    try:
        _, tr = load_translation(episode, vid, lang)
        if tr.get("source_sha256") != sha256(src):
            problems.append("bản English đã đổi sau khi dịch: dịch lại")
        if lang in MANUAL_BREAK_LANGS:
            unmarked = [i for i, t in enumerate(tr.get("cues", []), 1)
                        if len(" ".join(str(t).split())) > MAX_LINE and "|" not in str(t) and "\n" not in str(t)
                        and not safe_auto_break(wrap(str(t), lang=lang), lang)]
    except ValueError as exc:
        problems.append(str(exc))
    def cps(c):
        d = c["end_s"] - c["start_s"]
        return len(" ".join(c["lines"])) / d if d > 0 else 0
    long_lines = [c["n"] for c in cues if any(len(l) > MAX_LINE for l in c["lines"])]
    many = [c["n"] for c in cues if len(c["lines"]) > 2]
    fast = [c["n"] for c in cues if cps(c) > MAX_CPS]
    over_target = [c["n"] for c in cues if cps(c) > TARGET_CPS]
    dangling = [c["n"] for c in cues if len(c["lines"]) == 2 and bad_line_end(c["lines"][0], lang)]
    dots = [c["n"] for c in cues if "..." in " ".join(c["lines"])]
    fr_space = [c["n"] for c in cues if lang == "fr" and re.search(r"[^\s\u00a0\u202f][?!:;]", " ".join(c["lines"]).replace("://", ""))]
    ex = lambda ns: ", ".join(map(str, ns[:5]))
    if long_lines:
        problems.append(f"{len(long_lines)} cue có dòng > {MAX_LINE} ký tự (vd. {ex(long_lines)})")
    if many:
        problems.append(f"{len(many)} cue > 2 dòng (vd. {ex(many)})")
    if fast:
        warnings.append(f"{len(fast)} cue đọc nhanh > {MAX_CPS} ký tự/giây (vd. {ex(fast)})")
    if dangling:
        warnings.append(f"{len(dangling)} cue ngắt dòng sau mạo từ/giới từ/trợ từ (vd. {ex(dangling)})")
    if unmarked:
        warnings.append(f"{len(unmarked)} cue hai dòng chưa có dấu ngắt '|' do người dịch đặt (vd. {ex(unmarked)})")
    if dots:
        warnings.append(f"{len(dots)} cue dùng '...' thay vì '…' (vd. {ex(dots)})")
    if fr_space:
        warnings.append(f"{len(fr_space)} cue thiếu khoảng trắng trước ? ! : ; (vd. {ex(fr_space)})")
    longer = [c["n"] for c, e in zip(cues, en) if len(" ".join(c["lines"])) > 1.2 * len(" ".join(e["lines"])) + 4]
    if longer:
        warnings.append(f"{len(longer)} cue dài hơn bản English > 20 % (cần nén; vd. {ex(longer)})")
    stats = {"cues": len(cues), "longer_than_en": len(longer), "over_target_cps": len(over_target), "over_max_cps": len(fast),
             "dangling_breaks": len(dangling), "two_line": sum(1 for c in cues if len(c["lines"]) == 2)}
    status = "fail" if problems else ("warn" if warnings else "pass")
    return {"status": status, "problems": problems, "warnings": warnings, "cues": len(cues),
            "path": str(srt.relative_to(REPO)), "stats": stats}


PENALTY = {"semantic": (0.5, 1, 2)}          # Pedersen 2017: semantic errors weigh double
DEFAULT_PENALTY = (0.25, 0.5, 1)
SEVERITY = {"minor": 0, "standard": 1, "serious": 2}


def far(episode, vid, lang, label="current"):
    """FAR score (skill scp-subtitle-translation, protocol 5) for one language.
    Manual F/A errors come from <VID>.<lang>.far.json:
      {"samples": {"<label>": {"cues": [1, 2, ...], "srt": "<optional path>", "errors": [{"cue": 2, "area": "F|A|R",
        "type": "semantic|stylistic|grammar|spelling|idiomaticity|segmentation",
        "severity": "minor|standard|serious", "note": "..."}]}}}
    Readability (reading speed, line length) is added automatically from the built SRT."""
    path = sub_dir(episode) / f"{vid}.{lang}.far.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    sample = data["samples"][label]
    cues_n = sample["cues"]
    _, en = master(episode, vid)
    # A sample may name the SRT it was scored on (e.g. "archive/V01.vi.v1.srt"),
    # so an older version keeps its own score after the live file is rewritten.
    srt = sub_dir(episode) / sample.get("srt", f"{vid}.{lang}.srt")
    tr = {c["n"]: c for c in read_srt(srt)}
    ens = {c["n"]: c for c in en}
    rows = []
    for e in sample["errors"]:
        pen = PENALTY.get(e["type"], DEFAULT_PENALTY)[SEVERITY[e["severity"]]]
        rows.append({**e, "points": pen})
    for n in cues_n:
        c, ec = tr[n], ens[n]
        d = c["end_s"] - c["start_s"]
        text = " ".join(c["lines"])
        cps = len(text) / d if d > 0 else 0
        if cps > MAX_CPS and len(text) > len(" ".join(ec["lines"])):
            rows.append({"cue": n, "area": "R", "type": "reading-speed", "severity": "standard", "points": 0.5,
                         "note": f"{cps:.1f} cps, dài hơn English"})
        elif cps > TARGET_CPS and len(text) > len(" ".join(ec["lines"])):
            rows.append({"cue": n, "area": "R", "type": "reading-speed", "severity": "minor", "points": 0.25,
                         "note": f"{cps:.1f} cps"})
        if any(len(l) > MAX_LINE for l in c["lines"]) or len(c["lines"]) > 2:
            rows.append({"cue": n, "area": "R", "type": "line-length", "severity": "standard", "points": 0.5, "note": ""})
        if len(c["lines"]) == 2 and bad_line_end(c["lines"][0], lang):
            rows.append({"cue": n, "area": "R", "type": "segmentation", "severity": "minor", "points": 0.25,
                         "note": f"ngắt sau '{c['lines'][0].split()[-1]}'"})
    by = {}
    for r in rows:
        by[r["area"]] = by.get(r["area"], 0) + r["points"]
    total = sum(by.values())
    return {"label": label, "cues": len(cues_n), "points": round(total, 2),
            "per_cue": round(total / len(cues_n), 3), "by_area": {k: round(v, 2) for k, v in sorted(by.items())},
            "serious": sum(1 for r in rows if r["severity"] == "serious"), "rows": rows}


def cmd_far(args):
    res = far(args.episode, args.video, args.lang[0], args.label)
    path = sub_dir(args.episode) / f"{args.video}.{args.lang[0]}.far.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["samples"][args.label]["result"] = {k: res[k] for k in ("points", "per_cue", "by_area", "serious")}
    data["samples"][args.label]["result"]["auto_rows"] = [r for r in res["rows"] if r["type"] in ("reading-speed", "line-length") or (r["area"] == "R" and r["type"] == "segmentation" and "ngắt sau" in r.get("note", ""))]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{args.lang[0]} [{res['label']}]: {res['points']} điểm / {res['cues']} cue = {res['per_cue']} điểm/cue "
          f"{res['by_area']}, lỗi nặng: {res['serious']}")
    if args.verbose:
        for r in sorted(res["rows"], key=lambda r: r["cue"]):
            print(f"  {r['cue']:>5} {r['area']} {r['type']:<13} {r['severity']:<8} {r['points']:<4} {r.get('note', '')}")


def cmd_build(args):
    for lang in args.lang:
        out = build(args.episode, args.video, lang)
        res = check(args.episode, args.video, lang)
        print(f"{out.relative_to(REPO)}: {res['cues']} cue, {res['status']}"
              + "".join(f"\n  - {p}" for p in res["problems"] + res["warnings"]))


def cmd_check(args):
    langs = args.lang or sorted({p.name.split(".")[1] for p in sub_dir(args.episode).glob(f"{args.video}.*.json")
                                 if p.name.count(".") == 2 and p.name.split(".")[1] not in {"cues"}})
    bad = False
    for lang in langs:
        res = check(args.episode, args.video, lang)
        bad |= res["status"] == "fail"
        print(f"{lang}: {res['status']} ({res['cues']} cue)" + "".join(f"\n  - {p}" for p in res["problems"] + res["warnings"]))
    sys.exit(1 if bad else 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    for name in ("extract", "build", "check", "far"):
        p = sub.add_parser(name)
        p.add_argument("--episode", required=True)
        p.add_argument("--video", default="V01")
        if name != "extract":
            p.add_argument("--lang", action="append", required=(name in ("build", "far")))
        if name == "far":
            p.add_argument("--label", default="current")
            p.add_argument("--verbose", action="store_true")
    args = ap.parse_args()
    try:
        {"extract": cmd_extract, "build": cmd_build, "check": cmd_check, "far": cmd_far}[args.command](args)
    except ValueError as exc:
        sys.exit(f"ERROR: {exc}")


if __name__ == "__main__":
    main()
