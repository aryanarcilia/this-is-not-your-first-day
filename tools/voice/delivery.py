"""Audio-tag delivery for ElevenLabs roles (plan: production/ELEVENLABS_INTEGRATION_PLAN.md §3.2).

Authored file: production/SCP-XXXX/voice/delivery/partNN.md, one block per line:

    #### P05-M33-004 · ROLE_O5_12
    [panicked][fast] What is that? What is it doing?
    > Hoảng, phản ứng tablet. Chưa nghe thử.

The first paragraph under a heading is what is sent; `>` lines are notes.
Rules (user 2026-12-06): tags exist only for ElevenLabs roles. Aryice cannot
perform tags, so a block for an Aryice role (or a tag reaching Aryice) is an
ERROR. Removing the tags must give back the line's spoken text word for word
(tags never rewrite dialogue). The script Markdown and subtitles stay tag-free.
"""

import hashlib
import re
from pathlib import Path

import elevenlabs as el

LEXICON = Path(__file__).resolve().parents[2] / ".agents/skills/scp-voice-caster/references/ELEVENLABS_TAGS.md"
HEAD_RE = re.compile(r"^####\s+(P\d{2,}-[A-Z]+\d*[A-Za-z]?-\d{3})\s*(?:·\s*(\S+))?\s*$")
MAX_TAGS = 4


def path_for(episode_dir, part):
    return Path(episode_dir) / "voice" / "delivery" / f"part{int(part):02d}.md"


def sha_of(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_lexicon(path=LEXICON):
    """tag (lowercase, with brackets) -> status: tài liệu | đề xuất | nghe đạt | không đạt."""
    table = {}
    if not Path(path).is_file():
        return table
    for row in Path(path).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*`(\[[^\]]+\])`\s*\|\s*([^|]+?)\s*\|", row)
        if m:
            table[m.group(1).lower()] = m.group(2).strip().lower()
    return table


def parse(path):
    """[(line_id, role_in_heading, tagged_text, notes, heading_line_no)]"""
    blocks, current = [], None
    for number, raw in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        line = raw.rstrip()
        head = HEAD_RE.match(line)
        if head:
            current = {"id": head.group(1), "role": head.group(2), "text": [], "notes": [], "at": number, "done": False}
            blocks.append(current)
            continue
        if line.startswith("#"):
            current = None
            continue
        if current is None:
            continue
        if line.startswith(">"):
            current["notes"].append(line[1:].strip())
        elif not line.strip():
            if current["text"]:
                current["done"] = True
        elif not current["done"]:
            current["text"].append(line.strip())
    return [(b["id"], b["role"], " ".join(b["text"]).strip(), b["notes"], b["at"]) for b in blocks]


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def lint(path, script, cast, spoken_text, lexicon=None):
    """Returns (errors, warnings, compiled{line_id: tagged_text})."""
    lexicon = load_lexicon() if lexicon is None else lexicon
    lines = {l["id"]: l for l in script["lines"]}
    roles = (cast or {}).get("roles", {})
    errors, warnings, compiled = [], [], {}
    for line_id, role, tagged, _notes, at in parse(path):
        where = f"L{at} {line_id}"
        before = len(errors)
        line = lines.get(line_id)
        if not line:
            errors.append(f"{where}: not a line of {script['part']}")
            continue
        if role and role != line["role"]:
            errors.append(f"{where}: heading says {role}, the script says {line['role']}")
            continue
        entry = roles.get(line["role"], {})
        if (entry.get("provider") or "aryice") != "elevenlabs":
            errors.append(f"{where}: {line['role']} uses Aryice, which cannot perform audio tags; remove this block "
                          "(tags are for ElevenLabs roles only)")
            continue
        if line_id in compiled:
            errors.append(f"{where}: duplicate block")
            continue
        if not tagged:
            errors.append(f"{where}: empty block")
            continue
        if not el.speakable(tagged):
            errors.append(f"{where}: only tags; ElevenLabs refuses a request without words")
            continue
        spoken = spoken_text(line["text"], cast)
        if norm(el.strip_tags(tagged)) != norm(spoken):
            errors.append(f"{where}: words differ from the spoken line (tags must not rewrite dialogue)\n"
                          f"      spoken: {spoken}\n      sent:   {el.strip_tags(tagged)}")
            continue
        tags = el.tags_of(tagged)
        if len(tags) > MAX_TAGS:
            warnings.append(f"{where}: {len(tags)} tags (over {MAX_TAGS})")
        for tag in tags:
            status = lexicon.get(tag.lower())
            if status is None:
                warnings.append(f"{where}: {tag} is not in ELEVENLABS_TAGS.md — new tag, audition first")
            elif status.startswith("không đạt"):
                errors.append(f"{where}: {tag} was rejected by ear (ELEVENLABS_TAGS.md)")
            elif status != "nghe đạt":
                warnings.append(f"{where}: {tag} is '{status}', not yet heard OK on our voices")
        if tagged.rstrip().endswith("...") and not spoken.rstrip().endswith("..."):
            warnings.append(f"{where}: ends with '...' but the line does not (v3/v4 stretch the last word)")
        if not tags:
            warnings.append(f"{where}: no tag; the block is not needed")
        if len(errors) == before:
            compiled[line_id] = norm(tagged)
    return errors, warnings, compiled


def aryice_tag_problem(text):
    """For the Aryice path: a bracketed tag would be read aloud, so refuse it."""
    found = el.tags_of(text or "")
    return f"Aryice cannot perform audio tags; refusing text with {', '.join(found)}" if found else ""
