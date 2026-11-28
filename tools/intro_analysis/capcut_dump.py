"""Read-only dump of a CapCut draft timeline window, recursing into compound clips.
usage: capcut_dump.py <draft_json> <start_s> <end_s>
"""
import json, os, sys

path, W0, W1 = sys.argv[1], float(sys.argv[2]) * 1e6, float(sys.argv[3]) * 1e6
d = json.load(open(path))


def index(draft):
    ix = {}
    for kind, lst in draft.get("materials", {}).items():
        if isinstance(lst, list):
            for m in lst:
                if isinstance(m, dict) and "id" in m:
                    ix[m["id"]] = (kind, m)
    return ix


def label(kind, m):
    if kind == "videos":
        return f"{m.get('type','')}:{os.path.basename(m.get('path','') or m.get('material_name',''))}"
    if kind == "audios":
        return f"{m.get('type','')}:{m.get('name') or os.path.basename(m.get('path',''))}"
    if kind == "texts":
        try:
            c = json.loads(m.get("content", "{}"))
            return "TEXT:" + c.get("text", "")[:80].replace("\n", " / ")
        except Exception:
            return "TEXT:" + str(m.get("content", ""))[:80]
    if kind == "drafts":
        return f"COMPOUND:{m.get('name','')}"
    return m.get("name") or m.get("effect_name") or m.get("type") or kind


def refs(seg, ix):
    out = []
    for r in seg.get("extra_material_refs", []):
        if r not in ix:
            continue
        k, m = ix[r]
        if k in ("speeds",):
            if m.get("speed", 1) != 1 or m.get("mode", 0):
                out.append(f"speed={m.get('speed')}" + (" curve" if m.get("curve_speed") else ""))
        elif k == "transitions":
            out.append(f"TRANSITION:{m.get('name')} {m.get('duration',0)/1e6:.2f}s")
        elif k == "material_animations":
            for a in m.get("animations", []):
                out.append(f"ANIM-{a.get('type')}:{a.get('name')} {a.get('duration',0)/1e6:.2f}s")
        elif k in ("video_effects", "effects"):
            out.append(f"FX:{m.get('name')}")
        elif k == "audio_fades":
            out.append(f"fade in{m.get('fade_in_duration',0)/1e6:.2f}/out{m.get('fade_out_duration',0)/1e6:.2f}")
        elif k == "audio_effects":
            out.append(f"AFX:{m.get('name')}")
        elif k == "beats":
            b = m.get("user_beats") or (m.get("ai_beats") or {}).get("beats_url") and "ai"
            if m.get("user_beats"):
                out.append(f"beats:{len(m['user_beats'])} marked")
        elif k in ("hsl", "color_curves", "primary_color_wheels"):
            out.append(f"COLOR:{k}")
        elif k == "common_mask":
            out.append(f"MASK:{m.get('name') or m.get('resource_type')}")
    return out


def dump(draft, off, w0, w1, depth):
    ix = index(draft)
    for ti, t in enumerate(draft.get("tracks", [])):
        for s in t["segments"]:
            tr = s["target_timerange"]
            a, b = tr["start"], tr["start"] + tr["duration"]
            if b <= w0 or a >= w1:
                continue
            k, m = ix.get(s.get("material_id"), ("?", {}))
            src = s.get("source_timerange") or {}
            extra = []
            if s.get("reverse"): extra.append("REVERSED")
            if s.get("speed", 1) != 1: extra.append(f"x{s['speed']:.2f}")
            if s.get("volume", 1) != 1: extra.append(f"vol={s['volume']:.2f}")
            kf = s.get("common_keyframes") or []
            if kf: extra.append("KF:" + ",".join(sorted({x.get('property_type','')[:18] for x in kf})))
            cl = s.get("clip") or {}
            if cl:
                sc = cl.get("scale", {}); tf = cl.get("transform", {})
                if abs(sc.get("x", 1) - 1) > 0.01 or abs(tf.get("x", 0)) > 0.01 or cl.get("rotation"):
                    extra.append(f"scale={sc.get('x',1):.2f} pos=({tf.get('x',0):.2f},{tf.get('y',0):.2f}) rot={cl.get('rotation',0)}")
            if s.get("render_index") is not None and t["type"] == "video":
                pass
            blend = None
            print(f"{'  '*depth}{(off+a)/1e6:7.2f}-{(off+b)/1e6:7.2f} [{t['type']}#{ti}] {label(k, m)}"
                  f"  src@{src.get('start',0)/1e6:.2f}  {' '.join(extra + refs(s, ix))}")
            dref = [ix[r][1] for r in s.get("extra_material_refs", []) if r in ix and ix[r][0] == "drafts"]
            if (k == "drafts" or dref) and depth < 3:
                inner = (dref[0] if dref else m).get("draft") or {}
                s0 = src.get("start", 0)
                dump(inner, off + a - s0, s0 + (w0 - a if w0 > a else 0), s0 + min(b, w1) - a, depth + 1)


dump(d, 0, W0, W1, 0)
