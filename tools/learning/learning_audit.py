#!/usr/bin/env python3
"""Learning-loop audit: which approved milestones have not fed the project's lessons yet.

The project learns only through files (exemplars, TTS notes, edit lessons, rules).
This tool makes the loop checkable instead of relying on memory:

  audit   per project and part: which milestones are reached (script approved,
          every voice line approved by the user, CapCut edit plan approved) and
          whether a learning record exists for each; plus every correction
          signal (revised/removed lines, retakes, user notes, pronunciation
          overrides) not yet mentioned in a lesson file or acknowledged in a record.
  digest  print the raw material for one part (before/after wording, retakes,
          user notes) so the harvest starts from facts, not from recollection.
  record  append a learning record after the harvest was done (or deliberately
          skipped), listing the signal IDs it covered.

Records live in knowledge/learning_log.json (cross-project, append-only).
Procedure: .agents/skills/scp-english-narration/SKILL.md §4 (narration + TTS)
and production/EDIT_LESSONS.md (edit/picture/sound taste).
"""

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LOG = REPO / "knowledge" / "learning_log.json"
LESSON_FILES = [
    ".agents/skills/scp-english-narration/references/EXEMPLARS.md",
    ".agents/skills/scp-english-narration/references/TTS_NOTES.md",
    "knowledge/NARRATOR_MOVES_EN.md",
    "production/EDIT_LESSONS.md",
]
PHASES = ("script", "voice", "edit")
# QC flags that mean something went wrong (number/very_short are only "listen first" tags).
PROBLEM_FLAGS = {"silent", "short", "clipped", "failed"}
# Review notes that only record an approval carry no lesson.
APPROVAL_ONLY = re.compile(r"^\s*(user\s+)?(ok|duyệt|nghe)\b|duyệt nhanh|^user ok|^user duyệt", re.I)


def load_json(path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default


def load_log(repo=REPO):
    return load_json(repo / "knowledge" / "learning_log.json", {"schema_version": 1, "records": []})


def projects(repo=REPO):
    return sorted(p.parent.parent.name for p in (repo / "production").glob("SCP-*/data/episode.json"))


def lesson_text(repo=REPO):
    return "\n".join((repo / f).read_text(encoding="utf-8") for f in LESSON_FILES if (repo / f).exists())


def part_number(part):
    return int(part[1:])


def milestones(project, part, repo=REPO):
    """Which approval milestones a part has reached (derived from data, never stored)."""
    data = repo / "production" / project / "data"
    episode = load_json(data / "episode.json", {})
    status = next((p.get("status") for p in episode.get("parts", []) if p.get("part") == part), None)
    reached = {}
    if status == "approved":
        reached["script"] = "part approved"
    script = load_json(data / "script" / f"part{part_number(part):02d}.json")
    voice = load_json(data / "voice" / f"part{part_number(part):02d}.json")
    if script and voice:
        vlines = voice.get("lines", {})
        ids = [l["id"] for l in script["lines"]]
        ok = [i for i in ids if (vlines.get(i, {}).get("review") or {}).get("status") == "approved"
              and (vlines.get(i, {}).get("review") or {}).get("actor") == "user"]
        if ids and len(ok) == len(ids):
            reached["voice"] = f"{len(ok)}/{len(ids)} lines user-approved"
    edit = repo / "production" / project / f"{part}_CAPCUT_EDIT.md"
    if edit.exists() and re.search(r"^Build approval:\s*user-approved", edit.read_text(encoding="utf-8"), re.M):
        reached["edit"] = f"{edit.name} user-approved"
    return reached


def signals(project, part, repo=REPO):
    """Correction signals: the evidence a learning pass should look at."""
    data = repo / "production" / project / "data"
    out = []
    script = load_json(data / "script" / f"part{part_number(part):02d}.json")
    if script:
        for l in script["lines"]:
            history = l.get("text_history") or []
            if history:
                for h in history:
                    out.append({"id": l["id"], "phase": "script", "kind": "revised",
                                "after_approval": h.get("part_status") == "approved",
                                "before": h["text"], "after": l["text"], "at": h["replaced_at"]})
            elif l.get("text_changed_at"):
                out.append({"id": l["id"], "phase": "script", "kind": "revised", "after_approval": None,
                            "before": None, "after": l["text"], "at": l["text_changed_at"]})
        for r in script.get("removed", []):
            out.append({"id": r["id"], "phase": "script", "kind": "removed",
                        "after_approval": r.get("part_status") == "approved" if "part_status" in r else None,
                        "before": r["text"], "after": None, "at": r.get("removed_at")})
    voice = load_json(data / "voice" / f"part{part_number(part):02d}.json")
    live = {l["id"]: l for l in (script or {}).get("lines", [])}
    if voice:
        for lid, v in sorted(voice.get("lines", {}).items()):
            if lid not in live:
                continue                      # takes of a removed line: the script signal covers it
            takes = v.get("takes", [])
            current = [t for t in takes if t.get("text_hash") == live[lid]["text_hash"]]
            flags = sorted({f for t in current for f in (t.get("qc") or {}).get("flags", []) if f in PROBLEM_FLAGS})
            notes = sorted({r["notes"] for r in v.get("review_history", []) + [v.get("review") or {}]
                            if r.get("actor") == "user" and r.get("notes") and not APPROVAL_ONLY.search(r["notes"])})
            notes += sorted({t["notes"] for t in takes if t.get("notes")})
            if len(current) > 1 or flags or notes:
                out.append({"id": lid, "phase": "voice", "kind": "retake" if len(current) > 1 else "note",
                            "takes": len(current), "qc_flags": flags, "user_notes": notes,
                            "chosen": (v.get("review") or {}).get("chosen_take"),
                            "at": max((t.get("created_at") or "" for t in takes), default=None)})
    return out


def pronunciation_signals(project, repo=REPO):
    cast = load_json(repo / "production" / project / "data" / "voice_cast.json", {})
    return [{"id": f"PRON:{k}", "phase": "voice", "kind": "pronunciation", "written": k, "spoken": v}
            for k, v in (cast.get("pronunciations") or {}).items()]


def covered(sig, lessons, acknowledged, reviewed_until=None):
    """A signal is covered when a lesson file mentions it, a record lists it, or a learning
    record for its part and phase was made after it happened (the pass looked at it)."""
    if sig["id"] in acknowledged:
        return True
    if reviewed_until and sig.get("at") and sig["at"] <= reviewed_until.get(sig["phase"], ""):
        return True
    if sig["id"].startswith("PRON:"):
        return sig["written"] in lessons
    short = sig["id"].split("-", 1)[1] if "-" in sig["id"] else sig["id"]   # P02-M16-010 -> M16-010
    if sig["id"] in lessons or re.search(rf"\b{re.escape(short)}\b", lessons):
        return True
    for text in (sig.get("before"), sig.get("after")):
        if text and len(text) > 12 and text[:40] in lessons:
            return True
    return False


def audit(repo=REPO, project_filter=None):
    log = load_log(repo)
    lessons = lesson_text(repo)
    report = []
    for project in projects(repo):
        if project_filter and project != project_filter:
            continue
        episode = load_json(repo / "production" / project / "data" / "episode.json", {})
        acknowledged = {i for r in log["records"] if r["project"] == project for i in r.get("covered_ids", [])}
        recorded = {(r["part"], r["phase"]) for r in log["records"] if r["project"] == project}
        until = reviewed_until(log, project)
        for p in episode.get("parts", []):
            part = p["part"]
            reached = milestones(project, part, repo)
            sigs = signals(project, part, repo)
            report.append({
                "project": project, "part": part,
                "milestones": {ph: {"reached": reached.get(ph), "recorded": (part, ph) in recorded} for ph in PHASES},
                "uncovered": [s for s in sigs if not covered(s, lessons, acknowledged, until.get(part))],
                "signals": len(sigs),
            })
        pron = [s for s in pronunciation_signals(project, repo) if not covered(s, lessons, acknowledged)]
        if pron:
            report.append({"project": project, "part": "*", "milestones": {}, "uncovered": pron, "signals": len(pron)})
    return report


def reviewed_until(log, project):
    """part -> phase -> time of the latest learning record (signals up to then were reviewed)."""
    out = {}
    for r in log["records"]:
        if r["project"] == project:
            ph = out.setdefault(r["part"], {})
            ph[r["phase"]] = max(ph.get(r["phase"], ""), r["recorded_at"])
    return out


def gaps(report):
    n = 0
    for row in report:
        n += sum(1 for m in row["milestones"].values() if m["reached"] and not m["recorded"])
        n += len(row["uncovered"])
    return n


def cmd_audit(args):
    report = audit(project_filter=args.project)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=1))
    else:
        for row in report:
            marks = []
            for ph, m in row["milestones"].items():
                if not m["reached"]:
                    marks.append(f"{ph}: -")
                else:
                    marks.append(f"{ph}: {'OK' if m['recorded'] else 'CHƯA HỌC'}")
            print(f"{row['project']} {row['part']}  " + " | ".join(marks) +
                  f"  | tín hiệu sửa: {row['signals']}, chưa vào bài học: {len(row['uncovered'])}")
            for s in row["uncovered"]:
                print("    - " + describe(s))
        total = gaps(report)
        print(f"\nTổng chỗ hở: {total}" + ("" if total else " (vòng học đã đủ)"))
    if args.strict and gaps(report):
        sys.exit(1)


def describe(s):
    if s["kind"] == "pronunciation":
        return f"{s['id']} → \"{s['spoken']}\""
    if s["phase"] == "voice":
        bits = [f"{s['takes']} take cùng lời, chọn t{s['chosen']}"]
        if s["qc_flags"]:
            bits.append("QC " + ",".join(s["qc_flags"]))
        if s["user_notes"]:
            bits.append("user: " + " / ".join(s["user_notes"]))
        return f"{s['id']} voice {s['kind']}: " + "; ".join(bits)
    when = {True: "sau duyệt", False: "trước duyệt", None: "không rõ lúc nào"}[s["after_approval"]]
    if s["kind"] == "removed":
        return f"{s['id']} bị bỏ ({when}): \"{s['before']}\""
    before = f"\"{s['before']}\"" if s["before"] else "(lời cũ không lưu)"
    return f"{s['id']} sửa ({when}): {before} → \"{s['after']}\""


def cmd_digest(args):
    part = f"P{int(args.part):02d}"
    print(f"# Nguyên liệu học: {args.project} {part}")
    print("Milestones: " + json.dumps(milestones(args.project, part), ensure_ascii=False))
    lessons, log = lesson_text(), load_log()
    acknowledged = {i for r in log["records"] if r["project"] == args.project for i in r.get("covered_ids", [])}
    until = reviewed_until(log, args.project).get(part)
    for s in signals(args.project, part) + (pronunciation_signals(args.project) if args.with_pron else []):
        mark = "đã có" if covered(s, lessons, acknowledged, until) else "MỚI"
        print(f"[{mark}] " + describe(s))


def cmd_record(args):
    log = load_log()
    part = args.part if args.part == "*" else f"P{int(args.part):02d}"
    record = {"date": args.date or dt.date.today().isoformat(),
              "recorded_at": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
              "project": args.project, "part": part,
              "phase": args.phase, "summary_vi": args.summary, "covered_ids": args.covered or [],
              "files": args.files or []}
    log["records"].append(record)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    tmp = LOG.with_suffix(".tmp")
    tmp.write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tmp.replace(LOG)
    print(f"Recorded {args.project} {part} {args.phase} ({len(record['covered_ids'])} ids)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit")
    a.add_argument("--project")
    a.add_argument("--json", action="store_true")
    a.add_argument("--strict", action="store_true", help="exit 1 when anything is unlearned")
    a.set_defaults(func=cmd_audit)
    d = sub.add_parser("digest")
    d.add_argument("--project", required=True)
    d.add_argument("--part", required=True)
    d.add_argument("--with-pron", action="store_true")
    d.set_defaults(func=cmd_digest)
    r = sub.add_parser("record")
    r.add_argument("--project", required=True)
    r.add_argument("--part", required=True, help="number, or * for project-wide")
    r.add_argument("--phase", required=True, choices=PHASES)
    r.add_argument("--summary", required=True, help="Vietnamese: what was added/promoted, or why nothing was")
    r.add_argument("--covered", nargs="*", help="signal IDs reviewed (line IDs, PRON:<written>)")
    r.add_argument("--files", nargs="*")
    r.add_argument("--date")
    r.set_defaults(func=cmd_record)
    args = ap.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
