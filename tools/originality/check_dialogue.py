#!/usr/bin/env python3
"""Check that type 1 dialogue in a review script is verbatim from the primary text.

usage: check_dialogue.py <script.md> <primary.txt> --source-lines 721-806 --scenes M05,M06
           --speaker "O5-8=ROLE_O5_8" [--speaker ...] [--report out.md]

Source turns are the "Speaker: text" lines inside the given line range of the primary
text. Script turns are the **ROLE_X:** lines of the given scenes. Consecutive lines of
one speaker are joined on both sides, so a long turn may be split into several script
lines or scenes; narrator lines are ignored here (review them for coherence).

Only these differences are ignored (EDITORIAL_CONTRACT "Source dialogue: two types"):
redaction bars <-> [REDACTION SFX], < action > text, a leading interruption dash,
curly/straight quotes, dash style and whitespace. Anything else is reported, including
punctuation, capitals and diacritics. Italics are not checked.

Run it once per type 1 exchange. Exit 0 = all turns verbatim, 1 = differences,
2 = the input could not be parsed completely (nothing is silently skipped).
"""
import argparse
import difflib
import re
import sys
from pathlib import Path

CUE = "[REDACTION SFX]"


class ParseError(ValueError):
    pass


def normalise(text):
    text = re.sub(r"<[^<>]*>", " ", text)
    text = text.replace(CUE, "█")
    text = re.sub(r"█+(?:-█+)*", "█", text)
    for old, new in (("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"')):
        text = text.replace(old, new)
    text = re.sub(r"\s*(?:—|–|--)\s*", " — ", text)
    text = " ".join(text.split())
    return re.sub(r"^— ?", "", text)


def join_turns(items):
    turns = []
    for role, text in items:
        if turns and turns[-1][0] == role:
            turns[-1][1] += " " + text
        else:
            turns.append([role, text])
    return [(role, normalise(text)) for role, text in turns]


def source_turns(text, first, last, speakers):
    items, stray = [], []
    for number, line in enumerate(text.split("\n")[first - 1:last], first):
        line = line.strip()
        if not line or re.fullmatch(r"<.*>", line) or re.fullmatch(r"«.*»", line):
            continue
        name = next((n for n in speakers if line.startswith(n + ":")), None)
        if name:
            items.append((speakers[name], line[len(name) + 1:].strip()))
        elif items:
            stray.append(f"line {number}: {line[:80]}")
    if stray:
        raise ParseError("source lines after the first turn that are not a mapped speaker "
                         "(add --speaker or narrow --source-lines):\n  " + "\n  ".join(stray))
    if not items:
        raise ParseError("no dialogue turns found in that source range")
    return join_turns(items)


def script_turns(text, scenes):
    items, seen, scene = [], set(), None
    for line in text.split("\n"):
        line = line.strip()
        head = re.match(r"##\s+([A-Z]+[0-9]+[A-Za-z]?)\b", line)
        if head:
            scene = head.group(1)
            continue
        if scene not in scenes:
            continue
        seen.add(scene)
        found = re.match(r"\*\*(ROLE_[A-Z0-9_]+):\*\*\s*(.*)", line)
        if found:
            if not found.group(2):
                raise ParseError(f"{scene}: {found.group(1)} has no text on the same line")
            items.append((found.group(1), found.group(2)))
    if set(scenes) - seen:
        raise ParseError(f"scenes not found in the script: {', '.join(sorted(set(scenes) - seen))}")
    return join_turns(items)


def compare(source, script):
    """[(status, source_turn|None, script_turn|None)] aligned by speaker order."""
    matcher = difflib.SequenceMatcher(a=[r for r, _ in source], b=[r for r, _ in script], autojunk=False)
    rows = []
    for tag, a0, a1, b0, b1 in matcher.get_opcodes():
        if tag == "equal":
            for s, t in zip(source[a0:a1], script[b0:b1]):
                rows.append(("OK" if s[1] == t[1] else "DIFF", s, t))
        else:
            rows += [("MISSING", s, None) for s in source[a0:a1]]
            rows += [("EXTRA", None, t) for t in script[b0:b1]]
    return rows


def report(rows):
    cell = lambda turn: turn[1].replace("|", "/") if turn else "—"
    bad = sum(status != "OK" for status, _, _ in rows)
    out = [f"{len(rows)} turns, {len(rows) - bad} verbatim, {bad} different", "",
           "| # | Role | Status | Primary text | Script |", "|---|---|---|---|---|"]
    for n, (status, s, t) in enumerate(rows, 1):
        out.append(f"| {n} | {(s or t)[0]} | {status} | {cell(s)} | {cell(t)} |")
    return "\n".join(out) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("script")
    parser.add_argument("primary")
    parser.add_argument("--source-lines", required=True, help="first-last, 1-based, in the primary text")
    parser.add_argument("--scenes", required=True, help="comma-separated scene IDs")
    parser.add_argument("--speaker", action="append", required=True, help='"Name in source=ROLE_ID"')
    parser.add_argument("--report", help="also write the table to this file")
    args = parser.parse_args(argv)
    try:
        first, last = (int(v) for v in args.source_lines.split("-"))
        speakers = dict(v.split("=", 1) for v in args.speaker)
        rows = compare(source_turns(Path(args.primary).read_text(encoding="utf-8"), first, last, speakers),
                       script_turns(Path(args.script).read_text(encoding="utf-8"), args.scenes.split(",")))
    except (ParseError, ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    table = report(rows)
    print(table, end="")
    if args.report:
        Path(args.report).write_text(table, encoding="utf-8")
    return 0 if all(status == "OK" for status, _, _ in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
