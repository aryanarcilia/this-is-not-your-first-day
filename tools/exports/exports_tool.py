#!/usr/bin/env python3
"""Keep finished video exports out of Google Drive (user 2026-12-02).

A file counts as a finished export, i.e. the whole video or a complete segment of
it, when it is:
  - a video (.mp4 .mov .m4v .webm),
  - NOT registered in production/SCP-XXXX/data/assets.json (every ingredient is
    registered; an unregistered video is a CapCut export),
  - at least MIN_DURATION_S long (or of unknown length: ffprobe missing),
  - outside production/SCP-XXXX/exports/ and not already covered by an exclude
    pattern of studio/media-sync.json,
  - not released by the user (see below).

`sweep --apply` MOVES such files (never deletes or overwrites) to
production/SCP-XXXX/exports/<VIDEO>[-<SPAN>].production.<ext>. That folder and that
name match the default Drive exclude patterns, and .gitignore covers them too.
The span label (V01, V01-INTRO, V01-P01…) comes from exports/spans.json, which the
CapCut builder writes after each build. Each move is recorded in
exports/EXPORTS.json (local).

Release: to put an export on Drive, the user renames it (drops ".production.") or
moves it out of exports/. The next scan sees a file whose md5 was moved before.
It records the md5 under "export_released" in studio/media-sync.json (committed, so
every machine agrees) and never moves that file again.

  scan  --episode SCP-XXXX [--json]           list suspected exports (no changes)
  sweep --episode SCP-XXXX [--apply] [--json] move them (dry run without --apply)

Studio (Sync page) calls `scan --json` to block uploads and `sweep --apply --json`
for its "Đưa vào exports/" button.
"""
import argparse, datetime, hashlib, json, os, re, shutil, subprocess, sys

VIDEO_EXT = {".mp4", ".mov", ".m4v", ".webm"}
MIN_DURATION_S = 10.0
SPAN_TOLERANCE_S = 1.0
SKIP_DIRS = {"data", "exports", "handoff", "node_modules"}  # handoff/: hard link of the export, see youtube_tool.py


def repo_root():
    env = os.environ.get("STUDIO_REPO_ROOT")
    return os.path.abspath(env) if env else os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def read_json(p, default):
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def write_json(p, data):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = f"{p}.{os.getpid()}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp, p)


def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def probe_duration(path):
    """Seconds, or None when ffprobe is missing or cannot read the file."""
    exe = os.environ.get("FFPROBE") or shutil.which("ffprobe")
    if not exe:
        return None
    try:
        out = subprocess.run([exe, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                             capture_output=True, text=True, timeout=30).stdout.strip()
        return float(out) if out else None
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None


# ---------------------------------------------------------------- exclude patterns
# Same syntax as studio/server/src/sync/exclude.ts (kept in step by tests).

def _glob_re(glob):
    out, i = "", 0
    while i < len(glob):
        c = glob[i]
        if c == "*":
            if glob[i + 1:i + 2] == "*":
                if glob[i + 2:i + 3] == "/":
                    out += "(?:.*/)?"; i += 3; continue
                out += ".*"; i += 2; continue
            out += "[^/]*"
        elif c == "?":
            out += "[^/]"
        else:
            out += re.escape(c)
        i += 1
    return out


def compile_exclude(patterns):
    rules = []
    for p in patterns or []:
        p = re.sub(r"^\.?/+", "", str(p).strip())
        if not p or p.startswith("#"):
            continue
        d = p.endswith("/")
        body = p.rstrip("/")
        core = _glob_re(body)
        tail = "(?:/.*)?" if d else ""
        rx = f"^{core}{tail}$" if "/" in body else f"(?:^|/){core}{tail}$"
        rules.append((p, re.compile(rx, re.I)))
    return rules


def excluded_by(rules, rel):
    for p, rx in rules:
        if rx.search(rel):
            return p
    return None


# ---------------------------------------------------------------- scan

class Ctx:
    def __init__(self, episode, root=None):
        self.root = root or repo_root()
        self.episode = episode
        self.ep = f"production/{episode}"
        self.ep_abs = os.path.join(self.root, self.ep)
        if not os.path.isdir(self.ep_abs):
            raise SystemExit(f"no such episode folder: {self.ep}")
        self.cfg_path = os.path.join(self.root, "studio", "media-sync.json")
        self.cfg = read_json(self.cfg_path, {})
        self.rules = compile_exclude(self.cfg.get("exclude", []))
        self.released = {r.get("md5") for r in self.cfg.get("export_released", []) if isinstance(r, dict)}
        assets = read_json(os.path.join(self.ep_abs, "data", "assets.json"), {}).get("assets", [])
        self.registered = {os.path.normpath(a["path"]) for a in assets if a.get("path")}
        self.exports_dir = os.path.join(self.ep_abs, "exports")
        self.log_path = os.path.join(self.exports_dir, "EXPORTS.json")
        self.log = read_json(self.log_path, {"moves": []})
        self.moved_md5 = {m.get("md5") for m in self.log.get("moves", [])}
        self.spans = read_json(os.path.join(self.exports_dir, "spans.json"), {})


def walk_videos(ctx):
    for dp, dn, fn in os.walk(ctx.ep_abs):
        rel_dir = os.path.relpath(dp, ctx.ep_abs)
        top = rel_dir.split(os.sep)[0]
        dn[:] = [d for d in dn if not d.startswith(".") and not (rel_dir == "." and d in SKIP_DIRS)]
        if top in SKIP_DIRS:
            continue
        for f in fn:
            if f.startswith(".") or os.path.splitext(f)[1].lower() not in VIDEO_EXT:
                continue
            yield os.path.relpath(os.path.join(dp, f), ctx.root).replace(os.sep, "/")


def label_for(ctx, duration):
    if duration is None:
        return None
    best = None
    for s in ctx.spans.get("spans", []):
        d = abs(float(s.get("duration_s", -1)) - duration)
        if d <= SPAN_TOLERANCE_S and (best is None or d < best[0]):
            best = (d, s["label"])
    return best[1] if best else None


def scan(ctx, release=True):
    """Suspected exports, plus the files newly recognised as released by the user."""
    suspects, released_now = [], []
    for rel in walk_videos(ctx):
        if os.path.normpath(rel) in ctx.registered or excluded_by(ctx.rules, rel):
            continue
        abs_p = os.path.join(ctx.root, rel)
        dur = probe_duration(abs_p)
        if dur is not None and dur < MIN_DURATION_S:
            continue
        md5 = md5_of(abs_p)
        if md5 in ctx.released:
            continue
        if md5 in ctx.moved_md5:  # user took it out of exports/ (or renamed it): release
            released_now.append({"md5": md5, "path": rel, "released_at": now()})
            continue
        suspects.append({"path": rel, "size": os.path.getsize(abs_p), "duration_s": dur, "md5": md5,
                         "label": label_for(ctx, dur)})
    if release and released_now:
        cfg = read_json(ctx.cfg_path, {})
        cfg.setdefault("export_released", []).extend(released_now)
        write_json(ctx.cfg_path, cfg)
        ctx.released |= {r["md5"] for r in released_now}
    return suspects, released_now


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def target_name(ctx, s):
    ext = os.path.splitext(s["path"])[1].lower()
    video = ctx.spans.get("video") or "V01"
    if s["label"]:
        base = s["label"]
    else:
        base = f"{video}-export-{datetime.datetime.now().strftime('%Y%m%d-%H%M%S')}"
    name, n = f"{base}.production{ext}", 2
    while os.path.exists(os.path.join(ctx.exports_dir, name)):
        name, n = f"{base}-{n}.production{ext}", n + 1
    return name


def sweep(ctx, apply=False):
    suspects, released = scan(ctx, release=apply)
    moves = []
    for s in suspects:
        dst_rel = f"{ctx.ep}/exports/{target_name(ctx, s)}"
        moves.append({**s, "to": dst_rel})
        if apply:
            dst = os.path.join(ctx.root, dst_rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.exists(dst):
                raise SystemExit(f"refusing to overwrite {dst_rel}")
            os.rename(os.path.join(ctx.root, s["path"]), dst)
            ctx.log.setdefault("moves", []).append({"from": s["path"], "to": dst_rel, "md5": s["md5"],
                                                    "size": s["size"], "duration_s": s["duration_s"],
                                                    "label": s["label"], "moved_at": now()})
            write_json(ctx.log_path, ctx.log)
    return moves, released


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("scan", "sweep"):
        p = sub.add_parser(name)
        p.add_argument("--episode", required=True)
        p.add_argument("--json", action="store_true")
        if name == "sweep":
            p.add_argument("--apply", action="store_true")
    a = ap.parse_args(argv)
    ctx = Ctx(a.episode)
    if a.cmd == "scan":
        suspects, released = scan(ctx)
        out = {"ok": True, "episode": a.episode, "suspects": suspects, "released": released}
    else:
        moves, released = sweep(ctx, a.apply)
        out = {"ok": True, "episode": a.episode, "applied": a.apply, "moves": moves, "released": released}
    if a.json:
        print(json.dumps(out, ensure_ascii=False))
        return
    for r in out.get("released", []):
        print(f"released by user (kept, may sync): {r['path']}")
    rows = out.get("suspects") or out.get("moves") or []
    if not rows:
        print("no unexcluded video exports found")
    for r in rows:
        d = f"{r['duration_s']:.1f}s" if r["duration_s"] is not None else "?s"
        tail = f" -> {r['to']}" if "to" in r else ""
        print(f"{'MOVED' if out.get('applied') else 'export?'} {r['path']} ({d}, {r['label'] or 'no span match'}){tail}")
    if a.cmd == "sweep" and not a.apply and rows:
        print("dry run: add --apply to move")


if __name__ == "__main__":
    main()
