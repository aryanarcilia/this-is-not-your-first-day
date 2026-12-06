"""Check an approved Markdown edit plan against an assembled CapCut timeline."""
import json
from pathlib import Path


LAYERS = ("Visual", "Voice", "SFX / Ambience", "Music", "VFX")
HEADER = ("Beat", "From", "To", *LAYERS, "Purpose")
TOL = 0.002  # timing quantization only, not a tolerance for missed beats


class HandoffError(ValueError):
    pass


def fields(line):
    return tuple(x.strip() for x in line.strip().strip("|").split("|"))


def require_approved(path):
    path = Path(path)
    if not path.is_file():
        raise HandoffError(f"{path.name}: missing edit plan")
    lines = path.read_text(encoding="utf-8").splitlines()
    receipts = [x for x in lines if x.startswith("Build approval:")]
    if len(receipts) != 1 or not receipts[0].startswith("Build approval: user-approved / "):
        raise HandoffError(f"{path.name}: edit plan not approved by user")
    if not receipts[0].removeprefix("Build approval: user-approved / ").strip():
        raise HandoffError(f"{path.name}: missing approval reference")
    tables = [i for i, line in enumerate(lines) if fields(line) == HEADER]
    if len(tables) != 1:
        raise HandoffError(f"{path.name}: expected one placement table")
    rows = []
    for line in lines[tables[0] + 2:]:
        if not line.strip().startswith("|"):
            break
        cells = fields(line)
        if len(cells) != len(HEADER) or not all(cells):
            raise HandoffError(f"{path.name}: incomplete beat row: {line}")
        rows.append(dict(zip(HEADER, cells)))
    if not rows or len({r["Beat"] for r in rows}) != len(rows):
        raise HandoffError(f"{path.name}: missing or duplicate beats")
    return rows


def _covers(spans, start, end):
    pos = start
    for a, b in sorted(spans):
        if a > pos + TOL:
            break
        pos = max(pos, b)
    return pos >= end - TOL


def check_placements(draft, rows, resolve, start, end):
    """Resolve local line anchors to global time; check against actual segments.

    Visuals must cover each beat. Every named placement must overlap it.
    Precise short cue timing and the rendered look still require playback QA.
    """
    materials = {
        m["id"]: m for k in ("audios", "videos", "video_effects", "texts")
        for m in draft.mats.get(k, [])
    }
    spans = {}
    for (kind, _), track in draft.tracks.items():
        if kind not in {"main", "over", "audio", "fx", "text"}:
            continue
        for seg in track["segments"]:
            m = materials.get(seg["material_id"], {})
            path = m.get("path", "")
            if kind == "text":   # CapCut text layer: named by its text ("text:RAGE STATE")
                name = json.loads(m.get("content") or "{}").get("text", "")
            else:
                name = m.get("name", "") if kind == "fx" else Path(path).name
            if not name:
                continue
            if kind not in {"fx", "text"} and not Path(draft.pending.get(path, path)).is_file():
                continue
            if seg.get("visible") is False or (kind == "audio" and seg.get("volume", 1) <= 0):
                continue
            if kind in {"main", "over"} and (seg.get("clip") or {}).get("alpha", 1) <= 0:
                continue
            tm = seg["target_timerange"]
            a = tm["start"] / 1e6
            spans.setdefault(f"{kind}:{name}", []).append((a, a + tm["duration"] / 1e6))

    pos, errors = start, []
    kinds = ({"main", "over", "text"}, {"audio"}, {"audio"}, {"audio"}, {"fx"})
    for row in rows:
        beat = row["Beat"]
        try:
            a, b = resolve(row["From"]), resolve(row["To"])
        except (KeyError, ValueError) as exc:
            raise HandoffError(f"{beat}: invalid anchor {exc}") from exc
        if abs(a - pos) > TOL or b <= a or b > end + TOL:
            errors.append(f"{beat}: beat ranges must be contiguous and within the part")
        pos = b
        for layer, allowed in zip(LAYERS, kinds):
            raw = row[layer]
            if layer != "Visual" and raw.startswith("None: ") and raw[6:].strip():
                continue
            coverage = []
            for item in map(str.strip, raw.split(";")):
                if item.partition(":")[0] not in allowed:
                    errors.append(f"{beat} / {layer}: invalid placement {item!r}")
                    continue
                hits = [(x, y) for x, y in spans.get(item, []) if x < b and a < y]
                if not hits:
                    errors.append(f"{beat} / {layer}: missing {item}")
                coverage.extend(hits)
            if layer == "Visual" and not _covers(coverage, a, b):
                errors.append(f"{beat}: approved visual does not cover the beat")
    if abs(pos - end) > TOL:
        errors.append("Approved beat ranges do not reach the end of the part")
    if errors:
        raise HandoffError("\n  ".join(errors))


def check_voice_fx(draft, expected):
    """Fail unless every clip on each named role track carries its voice effect.

    expected: {track_name: effect name or None}. None means the clip must stay
    clean (narrator). Builders list every role track here, so a role that is
    left without its recorded-dialogue effect stops the build instead of being
    handed to the user as manual work (SCP-6820 P02 Gears, user 2026-12-04).
    """
    fx = {m["id"]: m.get("name") for m in draft.mats.get("audio_effects", [])}
    found = {}
    for track in draft.tracks.values():
        name = track.get("name") or ""
        if name in expected:
            found[name] = track
    missing = [n for n in expected if n not in found]
    if missing:
        raise HandoffError(f"voice tracks not in draft: {missing}")
    for name, want in expected.items():
        for seg in found[name]["segments"]:
            have = {fx[r] for r in seg.get("extra_material_refs", []) if r in fx}
            if (want is None and have) or (want is not None and want not in have):
                at = seg["target_timerange"]["start"] / 1e6
                raise HandoffError(f"{name} at {at:.2f}s: voice effect {sorted(have)}, expected {want}")
