"""Build the whole SCP-6820 video V01 as ONE CapCut draft and its English SRT.

Order: opening (ADMONITION ident + P00 + INTRO), P01, P02, P03, P04, P05, then P06.
Subtitles are NOT burned in
(user 2026-12-02): they are written to production/SCP-6820/subtitles/V01.en.srt
with the exact timeline offsets used in the draft, for upload to YouTube.

Usage:  FFMPEG=... python3 tools/capcut/scp6820_v01.py [--name SCP-6820-V01] [--stage DIR] [--srt-only]
"""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capcut_draft as cc
import scp6820_intro as intro
import scp6820_p01 as p01
import scp6820_p02 as p02
import scp6820_p03 as p03
import scp6820_p04 as p04
import scp6820_p05 as p05
import scp6820_p06 as p06
from handoff_guard import HandoffError, require_approved

SUBS = os.path.join(p01.EP, "subtitles")


def ts(x):
    ms = int(round(x * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def write_srt(T0_end, p02_at, timing, out, p03_at=None, timing3=None, p04_at=None, timing4=None,
              p05_at=None, timing5=None, p06_at=None, timing6=None):
    cues = [(intro.P00_AT + a, intro.P00_AT + b, t) for a, b, t in p01.srt(os.path.join(SUBS, "part00.en.srt"))]
    P = T0_end + p01.LEAD
    cues += [(P + a, P + b, t) for a, b, t in p01.srt(os.path.join(SUBS, "part01.en.srt"))]
    cues += [(p02_at + a, p02_at + b, t) for a, b, t in timing.srt()]
    if timing3 is not None:
        cues += [(p03_at + a, p03_at + b, t) for a, b, t in timing3.srt()]
    if timing4 is not None:
        cues += [(p04_at + a, p04_at + b, t) for a, b, t in timing4.srt()]
    if timing5 is not None:
        cues += [(p05_at + a, p05_at + b, t) for a, b, t in timing5.srt()]
    if timing6 is not None:
        cues += [(p06_at + a, p06_at + b, t) for a, b, t in timing6.srt()]
    cues.sort()
    for (a, b, _), (c, _, _) in zip(cues, cues[1:]):
        assert b <= c + 1e-6, f"overlapping cues at {ts(a)}"
    with open(out, "w", encoding="utf-8") as f:
        for i, (a, b, t) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n")
    return len(cues)


def write_spans(draft, r, p02_at, p03_at, p04_at, p05_at, p06_at, end):
    """exports/spans.json: lengths of the whole video and its segments, so
    tools/exports/exports_tool.py can name an export (V01, V01-INTRO...) and keep it
    off Drive (user 2026-12-02). Local only: exports/ is git- and Drive-excluded."""
    p01_at = r["end"] + p01.LEAD
    spans = [("V01", 0.0, end), ("V01-OPENING", 0.0, r["end"]), ("V01-INTRO", r["T0"], r["end"]),
             ("V01-P01", r["end"], p02_at), ("V01-P02", p02_at, p03_at), ("V01-P03", p03_at, p04_at), ("V01-P04", p04_at, p05_at),
             ("V01-P05", p05_at, p06_at), ("V01-P06", p06_at, end)]
    if r.get("P"):
        spans.append(("V01-P00", intro.P00_AT, intro.P00_AT + r["P"]))
    doc = {"video": "V01", "draft": draft, "p01_voice_at": round(p01_at, 3), "p02_voice_at": round(p02_at, 3),
           "p03_voice_at": round(p03_at, 3), "p04_voice_at": round(p04_at, 3),
           "p05_voice_at": round(p05_at, 3), "p06_voice_at": round(p06_at, 3),
           "spans": [{"label": l, "start_s": round(a, 3), "end_s": round(b, 3), "duration_s": round(b - a, 3)}
                     for l, a, b in spans]}
    out = os.path.join(p01.EP, "exports", "spans.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
    return out


def build(name, stage, srt_only=False):
    handoff = require_approved(p02.EP / "P02_CAPCUT_EDIT.md")
    handoff3 = require_approved(p03.EP / "P03_CAPCUT_EDIT.md")
    handoff4 = require_approved(p04.EP / "P04_CAPCUT_EDIT.md")
    handoff5 = require_approved(p05.EP / "P05_CAPCUT_EDIT.md")
    handoff6 = require_approved(p06.EP / "P06_CAPCUT_EDIT.md")
    timing = p02.Timing()
    timing3 = p03.Timing()
    timing4 = p04.Timing()
    timing5 = p05.Timing()
    timing6 = p06.Timing()
    D = cc.Draft(name)
    if not srt_only and os.path.exists(D.dst):
        raise SystemExit(f"exists, refusing to overwrite: {D.dst}")
    r = intro.build(name, os.path.join(stage, "intro"), into=D)
    e = p01.build(name, os.path.join(stage, "p01"), into=D, offset=r["end"] + p01.LEAD, lead=p01.LEAD)
    p = p02.build(name, os.path.join(stage, "p02"), into=D, offset=e["end"],
                  timing=timing, handoff=handoff)
    q = p03.build(name, os.path.join(stage, "p03"), into=D, offset=p["end"],
                  timing=timing3, handoff=handoff3)
    s = p04.build(name, os.path.join(stage, "p04"), into=D, offset=q["end"],
                  timing=timing4, handoff=handoff4)
    t = p05.build(name, os.path.join(stage, "p05"), into=D, offset=s["end"],
                  timing=timing5, handoff=handoff5)
    u = p06.build(name, os.path.join(stage, "p06"), into=D, offset=t["end"],
                  timing=timing6, handoff=handoff6)
    srt = os.path.join(SUBS, "V01.en.srt")
    if srt_only:
        return dict(srt_cues=write_srt(r["end"], e["end"], timing, srt, p["end"], timing3, q["end"], timing4,
                                       s["end"], timing5, t["end"], timing6),
                    p01_at=r["end"] + p01.LEAD, p02_at=e["end"], p03_at=p["end"], p04_at=q["end"], p05_at=s["end"],
                    p06_at=t["end"])
    out = D.save()
    n = write_srt(r["end"], e["end"], timing, srt, p["end"], timing3, q["end"], timing4, s["end"], timing5,
                  t["end"], timing6)
    write_spans(name, r, e["end"], p["end"], q["end"], s["end"], t["end"], u["end"])
    out.update(p01_at=r["end"] + p01.LEAD, p02_at=e["end"], p03_at=p["end"], p04_at=q["end"], p05_at=s["end"],
               p06_at=t["end"], end=u["end"], srt_cues=n, missing=r["missing"],
               red_notes={**q["red_notes"], **s["red_notes"], **t["red_notes"], **u["red_notes"]},
               p05_pins=t["pins"], p06_pins=u["pins"])
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", default="SCP-6820-V01")
    ap.add_argument("--stage", default=os.path.expanduser("~/Movies/CapCut/User Data/Projects/draft-staging/SCP-6820-V01"))
    ap.add_argument("--srt-only", action="store_true")
    a = ap.parse_args()
    try:
        print(build(a.name, a.stage, a.srt_only))
    except HandoffError as exc:
        raise SystemExit(f"CapCut handoff blocked:\n  {exc}") from exc
