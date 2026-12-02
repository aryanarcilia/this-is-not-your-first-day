"""Refuse to build a CapCut draft from a stale or provisional timeline.

The builders read voice stems and SRT made by tools/timeline/timeline_tool.py.
If the script, chosen takes, cast or redaction noise changed after the last
timeline build, those files are out of date: stop and say which part to rebuild
(user 2026-12-02). Bypass only for a deliberate test: STUDIO_ALLOW_STALE=1.
"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "timeline"))
import timeline_tool  # noqa: E402


def require_fresh(episode, *parts):
    bad = []
    for part in parts:
        try:
            doc, stale = timeline_state(episode, part)
        except Exception as exc:  # missing timeline/script
            bad.append(f"P{part:02d}: no timeline ({exc})")
            continue
        if doc.get("provisional"):
            bad.append(f"P{part:02d}: PROVISIONAL (estimated durations, no rendered takes)")
        elif stale:
            bad.append(f"P{part:02d}: STALE")
    if bad and os.environ.get("STUDIO_ALLOW_STALE") != "1":
        raise SystemExit("Timeline not up to date, CapCut draft not built:\n  " + "\n  ".join(bad) +
                         f"\nRun: python3 tools/timeline/timeline_tool.py build --episode {episode} --part N"
                         " (same gap options as before), then build again.")
    return bad


timeline_state = timeline_tool.timeline_state
