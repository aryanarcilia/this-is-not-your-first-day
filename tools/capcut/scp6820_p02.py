"""Append P02 to the SCP-6820 draft using current line timings."""
import json
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw
import capcut_draft as cc
from cards import Layer, draw_line
import scp6820_p01 as p01
from timeline_times import Times
from timeline_guard import require_fresh, timeline_tool
from handoff_guard import HandoffError, check_placements, check_voice_fx, require_approved

EP = Path(p01.EP)
PAUSE = 0.72
SFX_LEN = 0.38
# Gears' notes (M19-002..011) are framed like the P01 recording (user,
# 2026-12-03): last narrator word, 1 s, SFX-REC-BEEP, 1 s, Gears; and the
# mirror after his last line. Same beep file and gain as P01.
BEEP_GAP = 1.0
BEEP_LEN = 0.87
NOTES = ('P02-M19-001', 'P02-M19-002', 'P02-M19-011', 'P02-M19-012')

# How each file named in P02_CAPCUT_EDIT.md is made (prep kwargs = approved previews).
VISUALS = {
    'P02-folder.jpg': ('img', 'IMG-M10-01', {'bright': -12}),
    'P02-card-0802.png': ('card', '2 AUGUST 2006'),
    'P02-proposal.jpg': ('img', 'IMG-M11-01', {'bright': -8}),
    'P02-proposal-pages.jpg': ('img', 'IMG-M11-01', {'cx': 0.55, 'zoom': 1.3, 'bright': -10}),
    'P02-archive.jpg': ('img', 'IMG-M11-02', {'bright': -6}),
    'P02-archive-side.jpg': ('img', 'IMG-M11-02', {'cx': 0.3, 'zoom': 1.25, 'bright': -14}),
    'P02-genevieve.jpg': ('img', 'IMG-M05-02', {'bright': -8}),
    'P02-concept.jpg': ('img', 'IMG-M04-02', {'bright': -4, 'sat': -34}),
    'P02-records.jpg': ('img', 'IMG-M11-02', {'bright': -14}),
    'P02-proposal-appendix.jpg': ('img', 'IMG-M11-01', {'cx': 0.55, 'zoom': 1.25, 'bright': -14}),
    'P02-card-0804.png': ('card', '4 AUGUST 2021'),
    'P02-cabin.jpg': ('img', 'IMG-M15-02', {}),
    'P02-dig.jpg': ('img', 'IMG-M15-01', {'bright': -6}),
    'P02-shaft.jpg': ('img', 'IMG-M04-01', {'bright': -10}),
    'P02-core.jpg': ('img', 'IMG-M04-03', {'bright': -24, 'sat': -13}),
    'P02-card-0812.png': ('card', '12 AUGUST 2021'),
    'P02-gears.jpg': ('img', 'IMG-M16-02', {}),
    'P02-table.jpg': ('img', 'IMG-M05-01', {'bright': -10}),
    'P02-gears-reveal.jpg': ('img', 'IMG-M16-02', {}),
    'P02-logs.jpg': ('img', 'IMG-M16-03', {}),
    'P02-shell.jpg': ('img', 'IMG-M16-04', {}),
    'P02-core-detail.jpg': ('img', 'IMG-M04-03', {'cx': 0.52, 'cy': 0.45, 'zoom': 1.12, 'bright': -26, 'sat': -13}),
    'P02-scan.jpg': ('img', 'IMG-M16-01', {}),
    'P02-ratio.png': ('ratio',),
    'P02-shell-dark.jpg': ('img', 'IMG-M16-04', {'cx': 0.6, 'zoom': 1.15, 'bright': -30}),
    'P02-black.png': ('black',),
    'P02-deadend.jpg': ('img', 'IMG-M17-01', {}),
    'P02-archive-dark.jpg': ('img', 'IMG-M11-02', {'bright': -28}),
    'P02-proposal-flag.jpg': ('img', 'IMG-M11-01', {'cx': 0.55, 'zoom': 1.2, 'bright': -14}),
    'P02-deadend-push.jpg': ('img', 'IMG-M17-01', {}),
    'P02-core-out.jpg': ('img', 'IMG-M04-03', {'bright': -34, 'sat': -20}),
    'P02-gears-close.jpg': ('img', 'IMG-M16-02', {'cx': 0.2, 'cy': 0.75, 'zoom': 1.6}),
    'P02-vault.jpg': ('img', 'IMG-M18-01', {'bright': -6}),
    'P02-archive-out.jpg': ('img', 'IMG-M11-02', {'bright': -10}),
    'P02-core-dark.jpg': ('img', 'IMG-M04-03', {'bright': -30, 'sat': -20}),
    'P02-concept-dark.jpg': ('img', 'IMG-M04-02', {'bright': -12, 'sat': -34}),
    'P02-room.jpg': ('img', 'IMG-M05-01', {'bright': -10}),
    'P02-notes.jpg': ('img', 'IMG-M19-01', {}),
    'P02-pen.jpg': ('img', 'IMG-M19-01', {'cx': 0.6, 'cy': 0.45, 'zoom': 1.35}),
    'P02-hand.jpg': ('img', 'IMG-M19-01', {'cx': 0.75, 'zoom': 1.5, 'bright': -6}),
    'P02-room-dark.jpg': ('img', 'IMG-M05-01', {'bright': -20}),
    'P02-grate.jpg': ('img', 'IMG-M19-02', {}),
    'P02-sign.jpg': ('img', 'IMG-M19-01', {'bright': -10}),
    'P02-core-last.jpg': ('img', 'IMG-M04-03', {'cx': 0.52, 'cy': 0.45, 'zoom': 1.12, 'bright': -26, 'sat': -13}),
    'P02-close.jpg': ('img', 'IMG-M10-01', {'bright': -16}),
    'P02-plan-base.png': ('plate', 'base'),
    'P02-plan-dig.png': ('plate', 'dig'),
    'P02-plan-months.png': ('plate', 'months'),
    'P02-plan-A.png': ('plate', 'A'),
    'P02-plan-A2.png': ('plate', 'A'),
    'P02-plan-D.png': ('plate', 'D'),
    'P02-plan-B.png': ('plate', 'B'),
    'P02-plan-read.png': ('plate', 'read'),
    'P02-plan-edit.png': ('plate', 'edit'),
    'P02-plan-AB.png': ('plate', 'pair'),
    'P02-plan-E.png': ('plate', 'E'),
    'P02-plan-F.png': ('plate', 'F'),
    'P02-plan-G.png': ('plate', 'G'),
    'P02-plan-H.png': ('plate', 'H'),
    'P02-plan-C.png': ('plate', 'C'),
    'P02-plan-C-note.png': ('plate', 'C-note'),
}


class Timing(Times):
    def __init__(self):
        require_fresh('SCP-6820', 2)
        store = timeline_tool.store
        registry = store.load('SCP-6820', 'episode')
        if not any(p['part'] == 'P02' and p['status'] == 'approved' for p in registry['parts']):
            raise HandoffError('P02: script not approved')
        script = store.load('SCP-6820', 'script_part', 2)
        takes = store.load('SCP-6820', 'voice_part', 2)['lines']
        cast = store.load('SCP-6820', 'voice_cast')
        pending = [l['id'] for l in script['lines']
                   if store.voice_state(l, takes.get(l['id']), cast) != 'approved']
        if pending:
            raise HandoffError('P02: voice takes not approved: ' + ', '.join(pending))
        super().__init__('SCP-6820', 2)
        self.sfx = self.line('P02-M17-001', end=True) + 0.025
        self.cut = (self.sfx + self.line('P02-M17-002')) / 2
        self.duration = self.doc['audio']['duration_s']
        # (cut in part seconds, inserted seconds); every time >= cut moves later.
        self.cuts = [(self.cut, PAUSE)]
        before, start, last, after = NOTES
        for a, b in [(self.line(before, end=True), self.line(start)),
                     (self.line(last, end=True), self.line(after))]:
            self.cuts.append(((a + b) / 2, 2 * BEEP_GAP + BEEP_LEN - (b - a)))
        self.beeps = [self.shift(self.line(before, end=True)) + BEEP_GAP,
                      self.shift(self.line(last, end=True)) + BEEP_GAP]

    def shift(self, at):
        return at + sum(gap for cut, gap in self.cuts if at >= cut)

    def spans(self):
        """(start, end) pieces of the unshifted part between inserted gaps."""
        bounds = [0.0] + [c for c, _ in self.cuts] + [self.duration]
        return list(zip(bounds, bounds[1:]))

    def at(self, short_id):
        return self.shift(self.line('P02-' + short_id))

    def srt(self):
        for c in self.doc['subtitles']:
            a, b = c['start_s'], c['end_s']
            if any(a < cut < b for cut, _ in self.cuts):
                raise ValueError('Subtitle crosses an inserted pause')
            yield self.shift(a), self.shift(b), c['text']


def build(name, stage, into=None, offset=0, timing=None, handoff=None):
    if handoff is None:
        handoff = require_approved(EP / 'P02_CAPCUT_EDIT.md')
    T = timing or Timing()
    stage = Path(stage)
    stage.mkdir(parents=True, exist_ok=True)
    D = cc.Shifted(into, offset) if into is not None else cc.Draft(name)
    end = T.shift(T.duration)
    assets = {a['id']: a for a in json.loads((EP / 'data/assets.json').read_text())['assets']}

    def path(asset):
        a = assets[asset]
        if a['status'] not in {'cleared', 'generated', 'inspected'}:
            raise ValueError(f'{asset}: not ready for editing')
        return str(Path(p01.REPO) / a['path'])

    anchors = {'START': offset, 'END': offset + end}
    def anchor(key):
        # 'START'/'END', 'P02-M17-C06' (the glitch cut), a line ID, 'LINE:end'
        # (speech end), or 'LINE@first words' (start of that subtitle cue).
        if key in anchors:
            return anchors[key]
        if key.endswith(':end'):
            return offset + T.shift(T.line(key[:-4], end=True))
        if key == 'P02-M17-C06':
            return offset + T.sfx
        if '@' in key:
            line, words = key.split('@', 1)
            return offset + T.shift(T.phrase(line, words))
        return offset + T.shift(T.line(key))
    # Visuals follow the approved table row by row (P02 v9-v12, user 2026-12-03):
    # each Visual item names a file; VISUALS says how that file is made.
    plates = EP / 'capcut/P02_edit_v6_plates'

    def make(name):
        kind, *arg = VISUALS[name]
        out = stage / name
        if out.exists():
            return str(out)
        if kind == 'img':
            asset, kw = arg
            return p01.prep(str(stage), name, path(asset), **kw)
        if kind == 'plate':   # approved v6 schematic plates (1280x720), shown still
            Image.open(plates / f'{arg[0]}.png').convert('RGB').resize((1920, 1080), Image.Resampling.LANCZOS).save(out)
        elif kind == 'card':  # date card, P01 style: large text on #060001
            im = Image.new('RGB', (1920, 1080), '#060001')
            draw_line(ImageDraw.Draw(im), [(arg[0], '#d9dedf')], 960, 540, 78)
            im.save(out)
        elif kind == 'black':
            Image.new('RGB', (1920, 1080), '#000000').save(out)
        elif kind == 'ratio':
            return Layer(name[:-4], 0, 1, shadow=True).text('1/32,768', 245, 745, 66, anchor='l').render(str(stage))
        return str(out)

    for row in handoff:
        a, b = anchor(row['From']) - offset, anchor(row['To']) - offset
        note = row['Purpose']
        motion = next((m for m in ('Zoom In', 'Zoom Out', 'Pan Left', 'Pan Right') if m in note), None)
        for item in map(str.strip, row['Visual'].split(';')):
            kind, _, name = item.partition(':')
            media = D.add_media(make(name))
            if kind == 'over':
                D.photo(media, a, b, kind='over', fade_in=0.35)
            else:
                card = VISUALS[name][0] == 'card'
                D.photo(media, a, b, lane=0, motion=None if card else motion,
                        fade_in=0.35 if card else 0.0, fade_out=0.35 if card else 0.0)
    D.effect('Fade Out', end - 0.8, end)
    # Every redaction gets the P01 glitch (whole SCP-6820, user 2026-12-01).
    for x in p01.redaction_onsets(str(EP / 'voice/assembled/stems/part02/part02.REDACTION.wav')):
        D.effect('Misaligned Glitch', T.shift(x), T.shift(x) + p01.GLITCH_LEN)

    voice_dir = EP / 'voice/assembled/stems/part02'
    voice_stage = stage / T.doc['audio']['sha256'][:12]
    voice_stage.mkdir(exist_ok=True)
    narr = voice_dir / 'part02.NARRATOR.wav'
    red = voice_dir / 'part02.REDACTION.wav'
    gears = voice_dir / 'part02.ROLE_GEARS.wav'
    narr_norm = p01.narrator_stem(str(voice_stage), str(narr))
    g = p01.NARR_LUFS - p01.lufs(str(narr), 'aresample=48000,aformat=channel_layouts=stereo,' + p01.VOICE_COMP)
    red_norm = p01.gain_stem(str(voice_stage), str(red), g, 'P02')
    gears_norm = p01.loudnorm(str(gears), str(voice_stage / 'P02-Gears-level.wav'), p01.ROLE_LUFS)

    def lane():
        return max((n for kind, n in D.tracks if kind == 'audio'), default=-1) + 1

    for src, label in [(narr_norm, 'P02 Narrator'), (red_norm, 'P02 Redactions')]:
        media, n = D.add_media(src), lane()
        for a, b in T.spans():
            D.audio(media, T.shift(a), b - a, track_name=label, src_start=a, mat_dur=T.duration, lane=n)

    # Gears' notes are framed like the P01 recording (beeps), so they take the
    # same recorded-dialogue voice filter as P01's roles: CapCut Lo-Fi (context_defaults), no
    # David (that is Placeholder's). One clip per line, so the effect never
    # runs over long silences (user 2026-12-04).
    fx = json.loads((Path(p01.REPO) / 'production/character_voice_fx.json').read_text())
    filt = fx['filters'][fx['context_defaults']['recorded_dialogue']]
    media, n = D.add_media(gears_norm), lane()
    for line in T.lines.values():
        if line['role'] == 'ROLE_GEARS':
            a, b = line['start_s'], line['end_s']
            D.audio(media, T.shift(a), b - a, track_name=f"P02 Gears ({filt['capcut']['name']})",
                    src_start=a, mat_dur=T.duration, lane=n,
                    voice_filters=[filt['capcut']], gain_db=filt.get('clip_gain_db', 0.0))

    # Match the brief auditioned burst, with a short edge fade to avoid clicks.
    c06 = stage / 'P02-M17-C06-edit.wav'
    subprocess.run([p01.FFMPEG, '-nostdin', '-v', 'error', '-y', '-i', path('SFX-P02-M17-RUPTURE'),
                    '-t', str(SFX_LEN), '-af', 'afade=t=in:d=0.008,afade=t=out:st=0.32:d=0.06', str(c06)], check=True)
    D.audio(D.add_media(str(c06)), T.sfx, SFX_LEN, track_name='P02 Section C glitch', gain_db=-11, lane=lane())
    # Same beep as the P01 recording start/end; P01 measured it and set +3 dB.
    beep = D.add_media(p01.gain_stem(str(stage), path('SFX-REC-BEEP'), 3.0, 'p3'), name='P02-REC-BEEP.p3.st.wav')  # P01 ships the same file under its own name
    n = lane()
    for at_ in T.beeps:
        D.audio(beep, at_, BEEP_LEN, track_name='P02 Gears notes beep', lane=n)
    check_placements(D, handoff, anchor, offset, offset + end)
    check_voice_fx(D, {'P02 Narrator': None, f"P02 Gears ({filt['capcut']['name']})": filt['capcut']['name']})
    return dict(end=offset + end) if into is not None else D.save()
