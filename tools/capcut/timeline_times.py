"""Times on a part's timeline by line ID (and phrase), for CapCut builders.

Use these instead of hard-coded "mm:ss.s" so cards, images and effects follow
the voice when takes or gaps change (user 2026-12-02; P01 card text drifted
because its times were written for an older take). Every time is in the
part's own seconds, before any builder offset or P01-style SHIFTS.

    T = Times("SCP-6820", 2)
    T.line("P02-M11-003")                     # line start (speech start)
    T.line("P02-M11-003", end=True)           # line end
    T.phrase("P02-M11-003", "under Statement") # start of the subtitle cue holding it
"""
import json, os

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


class Times:
    def __init__(self, episode, part):
        p = os.path.join(REPO, "production", episode, "data", "timeline", f"part{part:02d}.json")
        self.doc = json.load(open(p, encoding="utf-8"))
        self.lines = {l["line_id"]: l for l in self.doc["lines"]}

    def line(self, line_id, end=False):
        l = self.lines[line_id]
        return l["speech_end_s"] if end else l["speech_start_s"]

    def phrase(self, line_id, text, end=False):
        """Start (or end) of the first subtitle cue of `line_id` whose text contains `text`."""
        want = " ".join(text.split()).lower()
        for c in self.doc["subtitles"]:
            if c["line_id"] == line_id and want in " ".join(c["text"].split()).lower():
                return c["end_s"] if end else c["start_s"]
        raise KeyError(f"{line_id}: no subtitle cue contains {text!r}")
