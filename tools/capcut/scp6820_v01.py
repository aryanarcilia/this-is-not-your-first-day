"""Build the whole SCP-6820 video V01 as ONE CapCut draft and its English SRT.

Order: opening (ADMONITION ident + P00 + INTRO, scp6820_intro.py) then P01
(scp6820_p01.py) placed right after the INTRO. Subtitles are NOT burned in
(user 2026-12-02): they are written to production/SCP-6820/subtitles/V01.en.srt
with the exact timeline offsets used in the draft, for upload to YouTube.

Usage:  FFMPEG=... python3 tools/capcut/scp6820_v01.py [--name SCP-6820-V01] [--stage DIR] [--srt-only]
"""
import argparse, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capcut_draft as cc
import scp6820_intro as intro
import scp6820_p01 as p01

SUBS = os.path.join(p01.EP, "subtitles")


def ts(x):
    ms = int(round(x * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def write_srt(T0_end, out):
    """P00 cues at P00_AT; P01 cues after the INTRO, with P01's internal beep shifts (p01.srt)."""
    cues = [(intro.P00_AT + a, intro.P00_AT + b, t) for a, b, t in p01.srt(os.path.join(SUBS, "part00.en.srt"))]
    P = T0_end + p01.LEAD
    cues += [(P + a, P + b, t) for a, b, t in p01.srt(os.path.join(SUBS, "part01.en.srt"))]
    cues.sort()
    for (a, b, _), (c, _, _) in zip(cues, cues[1:]):
        assert b <= c + 1e-6, f"overlapping cues at {ts(a)}"
    with open(out, "w", encoding="utf-8") as f:
        for i, (a, b, t) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n")
    return len(cues)


def build(name, stage, srt_only=False):
    D = cc.Draft(name)
    r = intro.build(name, os.path.join(stage, "intro"), into=D)
    n = write_srt(r["end"], os.path.join(SUBS, "V01.en.srt"))
    if srt_only:
        return dict(srt_cues=n, p01_at=r["end"] + p01.LEAD)
    e = p01.build(name, os.path.join(stage, "p01"), into=D, offset=r["end"] + p01.LEAD, lead=p01.LEAD)
    out = D.save()
    out.update(p01_at=r["end"] + p01.LEAD, end=e["end"], srt_cues=n, missing=r["missing"])
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", default="SCP-6820-V01")
    ap.add_argument("--stage", default=os.path.expanduser("~/Movies/CapCut/User Data/Projects/draft-staging/SCP-6820-V01"))
    ap.add_argument("--srt-only", action="store_true")
    a = ap.parse_args()
    print(build(a.name, a.stage, a.srt_only))
