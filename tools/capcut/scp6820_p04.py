"""Append P04 (M25-M30, Addendum IV: six termination attempts) to the SCP-6820 draft
from P04_CAPCUT_EDIT.md (user-approved 2026-12-06).

Red notes H06-H11 are standalone lines, handled like P03 H05 "Mutual." (user
2026-12-06): the narrator is not cut, the shared sting starts 0.30 s before the
red-note line, Color Glitch 2 on the screen from the same moment, and the word is
its own clip with CapCut Glitchy 100 (character_voice_fx.json context red_note).
One inserted rest: 0.4 s of silence after "The file was then saved." (M30-005),
before the soil comes in.

SFX levels were auditioned as dB on the original files against the raw P04 voice
(-24.2 LUFS) on capcut/P04_sfx_review.html v1-v2; the draft's narrator is
normalised to -14 LUFS, so every such SFX gets the same make-up gain (`OFF`).
Times follow line IDs (timeline_times). The only fixed seconds are the four
number words of P04-M26-002, measured on take 7 (WORD_PINS).
"""
import json, os, subprocess
from pathlib import Path

import rednote
NOTE_WORDS = {'invariable', 'vain', 'unwelcome', 'reunion', 'unbroken', 'abhorrent'}   # H06-H11

from PIL import Image, ImageDraw, ImageOps
import capcut_draft as cc
import cards
from cards import Layer, draw_line, line_width
import scp6820_p01 as p01
import scp6820_p03 as p03
from scp6820_p03 import base, blend, mono, read_wav, write_wav, ramp, baked, gain_to
from timeline_times import Times
from timeline_guard import require_fresh, timeline_tool
from handoff_guard import HandoffError, check_placements, check_voice_fx, require_approved

EP = Path(p01.EP)
RED, BORDER, WHITE, BG = p01.RED, p01.BORDER, p01.WHITE, p01.BG
W, H = p01.W, p01.H
PART = 4

# Number words "Two. Five. Two. One." in P04-M26-002 (take 7), seconds after its
# speech start, measured on the voice energy 2026-12-06.
WORD_PINS = {'P04-M26-002': 7}
DOTS_AT = [4.91, 5.35, 5.97, 6.51]
RED_NOTES = {   # id: (red-note line, file)
    'H06': ('P04-M25-011', 'P04-H06-invariable.wav'),
    'H07': ('P04-M26-009', 'P04-H07-vain.wav'),
    'H08': ('P04-M27-013', 'P04-H08-unwelcome.wav'),
    'H09': ('P04-M28-009', 'P04-H09-reunion.wav'),
    'H10': ('P04-M29-010', 'P04-H10-unbroken.wav'),
    'H11': ('P04-M30-010', 'P04-H11-abhorrent.wav'),
}
RED_BEATS = {'M25-H06': 'H06', 'M26-H07': 'H07', 'M27-H08': 'H08', 'M28-H09': 'H09',
             'M29-H10': 'H10', 'M30-H11': 'H11'}
NOTE_GAP = 0.30          # sting and glitch start this long before the red-note line (as P03 H05)
STING_LEN = p03.STING_LEN
GLITCH = 0.4
SAVED_LINE, SAVED_NEXT, SAVED_REST = 'P04-M30-005', 'P04-M30-006', 0.4
_FX = json.loads((Path(p01.REPO) / 'production/character_voice_fx.json').read_text())
RED_FX = _FX['filters'][_FX['context_defaults']['red_note']]
RED_TRACK = f"P04 Chữ đỏ ({RED_FX['capcut']['name']})"

# Screen effects named in the edit plan -> CapCut template name in templates.json.
# Shake / Chromatic / Black Fade have no template yet: the user picks them in CapCut
# and they are harvested (skill §5); then map the plan name to the harvested one here.
FX_TEMPLATE = {'Color Glitch 2': 'Color Glitch 2', 'Misaligned Glitch': 'Misaligned Glitch',
               'System Error': 'System Error', 'Fade Out': 'Fade Out',
               # harvested from the user's draft EffectP04 (2026-12-06); Chromatic at intensity 0.70
               'Ramdom Shake': 'Ramdom Shake', 'Camera Shake': 'Camera Shake', 'Subtle Shake': 'Subtle Shake',
               'Nervous Shaking': 'Nervous Shaking', 'Chromatic': 'Chromatic', 'Dark Fade': 'Dark Fade'}
FX_AT = {   # beat: (anchor or None = beat start, seconds)
    'M25-004': (None, 0.4),
    'M25-006': ('P04-M25-006@Moments later', 0.6),
    'M25-009': (None, 0.3),
    'M26-007': ('P04-M26-007@several vaguely-reptilian', 0.5),
    'M26-010': ('P04-M26-010@four of the PH-GOS', 0.6),
    'M27-014': (None, 0.8),
    'M29-004': ('P04-M29-004@Then the inside cameras', 0.6),
    'M30-006': (None, 0.8),
    'M30-009': ('P04-M30-009@And the KATE file is gone', 0.5),
    'M30-011': ('P04-M30-011@January the seventh', 1.0),
}
FADE_OUT_TAIL = 0.5      # Fade Out at the end of a scene, over its last 0.5 s

# Levels: dB on the original file, as chosen on P04_sfx_review v2 (SCENE_ASSET_MAP).
LEVEL_DB = {'SFX-P04-RATTLE': -18, 'SFX-P04-WELD': -29, 'SFX-P04-DRAG': -18, 'SFX-P04-POWERDOWN': -8,
            'SFX-P04-CLOCKWORK': -19, 'AMB-P04-KATE-DREAD': -23.6,
            'SFX-P04-EARTH': -19, 'SFX-P04-TICK': -20}
KATE_CLIP_DB = -4.0       # the user's own -4.0 dB on the KATE bed in V01-r21, now added into its clip Volume
CLOCK_SMALL_DB = -6      # CLOCKWORK under M29-001 and M29-004, 6 dB under its full level
REVIEW_VOICE_LUFS = -24.2
MACHINE_LUFS, BED_LUFS, BED_END_LUFS, STING_LUFS = -42.0, -36.0, -38.0, -23.0
# Trims on the chosen levels (user r22, 2026-12-06): POWERDOWN keeps the loudness heard in r22
# (the old peak limiter took 3.4 LU off it); RATTLE, DRAG, EARTH 3 dB lower for peaks.
TRIM_DB = {'SFX-P04-RATTLE': -3.0, 'SFX-P04-DRAG': -3.0, 'SFX-P04-EARTH': -3.0}
# POWERDOWN as heard in r22: its file is peak-limited at -9.2 dBFS (unity gain), clip Volume +2.2 dB
# (= r22's +2.2 dB then -7 dBFS limiter); unlimited it hits 0 dBFS under the voice.
PEAK_IN_FILE = {'SFX-P04-POWERDOWN': -9.2}
ROAR_LU = -14.0          # SFX-INTRO-TITLE-ROAR, integrated, against the narrator (user 2026-12-04)

IMG = {   # file named in the edit plan: (asset, prep kwargs[, post])
    'P04-core.jpg': ('IMG-M04-03', {'bright': -24, 'sat': -13}),
    'P04-core-red.jpg': ('IMG-M04-03', {'zoom': 1.1, 'bright': -30, 'sat': -13, 'red_mult': 0.35}),
    'P04-core-red-dark.jpg': ('IMG-M04-03', {'zoom': 1.1, 'bright': -46, 'sat': -13, 'red_mult': 0.4}),
    'P04-core-out.jpg': ('IMG-M04-03', {'bright': -34, 'sat': -20}),
    'P04-glyph-red.png': ('IMG-M25-W1-V2', {}),
    'P04-glyph-projected.png': ('IMG-M25-W1-V1', {}),
    'P04-glyph-welded.png': ('IMG-M25-W1-V4', {}),
    'P04-glyph-unseen.png': ('IMG-M25-W1-V3', {}),
    'P04-glyph-unseen-dark.png': ('IMG-M25-W1-V3', {'bright': -42, 'red_mult': 0.3}),
    'P04-hatch.jpg': ('IMG-M25-02', {}),
    'P04-march.jpg': ('IMG-M25-03', {}),
    'P04-weld.jpg': ('IMG-M25-04', {}),
    'P04-o5-hand.jpg': ('IMG-M05-03', {'bright': -6}),
    'P04-black-desk.jpg': ('IMG-M05-01', {'bright': -10}),
    'P04-empty-chair.jpg': ('IMG-M10-01', {'bright': -6}),
    'P04-datahall.jpg': ('IMG-INTRO-02', {'zoom': 1.12, 'bright': -6}),
    'P04-datahall-2.jpg': ('IMG-INTRO-02', {'cx': 0.32, 'zoom': 1.3, 'bright': -8}),
    'P04-datahall-dead.jpg': ('IMG-INTRO-02', {'zoom': 1.12, 'bright': -22, 'sat': -30}),
    'P04-datahall-dead-dark.jpg': ('IMG-INTRO-02', {'zoom': 1.12, 'bright': -44, 'sat': -40, 'red_mult': 0.3}),
    'P04-black-cloud.jpg': ('IMG-M26-01', {}),
    'P04-tentacles.jpg': ('IMG-M26-02', {}),
    'P04-2521-doc.png': ('IMG-M26-W1', {}, 'panel'),
    'P04-2521-test.png': ('IMG-M26-W2', {}, 'panel'),
    'P04-antinoosphere.jpg': ('IMG-M04-02', {'bright': -4, 'sat': -34}, 'invert'),
    'P04-inside-out.jpg': ('IMG-M27-01', {}),
    'P04-burnt-logs.jpg': ('IMG-M16-03', {}),
    'P04-079.jpg': ('IMG-M28-01', {}),
    'P04-079-dark.jpg': ('IMG-M28-01', {'bright': -36}),
    'P04-sinks.jpg': ('IMG-M21-01', {}),
    'P04-white-chamber.jpg': ('IMG-M28-02', {}),
    'P04-white-chamber-bright.jpg': ('IMG-M28-02', {'zoom': 1.08, 'bright': 18, 'sat': -40}),
    'P04-white-chamber-dark.jpg': ('IMG-M28-02', {'zoom': 1.08, 'bright': -42, 'red_mult': 0.3}),
    'P04-gear-ring.jpg': ('IMG-M29-01', {}),
    'P04-gear-ring-dark.jpg': ('IMG-M29-01', {'bright': -42, 'red_mult': 0.3}),
    'P04-acid.jpg': ('IMG-M22-03', {}),
    'P04-buried.jpg': ('IMG-M30-01', {}),
    'P04-buried-close.jpg': ('IMG-M30-01', {'cx': 0.5, 'cy': 0.65, 'zoom': 1.4}),
    'P04-excavator.jpg': ('IMG-M30-02', {'cx': 0.6, 'zoom': 1.12}),   # boom top-left cropped
}
VIDEO = {'P04-gears.mp4': ('CLIP-M29-01', 0.8)}
CLIP_GRADE = ('eq=brightness=-0.06:contrast=1.06:saturation=0.35,'
              'colorchannelmixer=rr=0.80:gg=0.42:bb=0.40')   # 3D render: darker, desaturated, red
STATIC = ('P04-card-', 'P04-rule-', 'P04-log-2719', 'P04-table-', 'P04-kate-page', 'P04-black')
# Main pictures that change inside one beat: (file, from anchor or None = beat start)
SEQ = {
    'M25-013': [('P04-card-o5-8.png', None), ('P04-o5-hand.jpg', 'P04-M25-013@The Overseer'),
                ('P04-black-desk.jpg', 'P04-M25-013@The advisor at that black desk')],
    'M26-003': [('P04-2521-doc.png', None), ('P04-2521-test.png', "P04-M26-003@In the file's drawings")],
    'M27-003': [('P04-rule-title.png', None), ('P04-rule-2.png', 'P04-M27-004'),
                ('P04-rule-3.png', 'P04-M27-004@If it goes inside')],
    'M27-008': [('P04-table-2719-1a.png', None), ('P04-table-2719-1.png', 'P04-M27-008@Then they aim at SCP-6820-A')],
    'M27-009': [('P04-table-2719-2a.png', None), ('P04-table-2719-2.png', 'P04-M27-009@The title leaves the weapon')],
    'M27-011': [('P04-table-2719-3a.png', None), ('P04-table-2719-3b.png', 'P04-M27-016'),
                ('P04-table-2719-3.png', 'P04-M27-017')],
    'M28-005': [('P04-datahall.jpg', None), ('P04-sinks.jpg', 'P04-M28-005@on a strictly timed schedule')],
    'M29-008': [('P04-card-branches-0.png', None), ('P04-card-branches.png', 'P04-M29-008@Orthodox Cogwork')],
    'M30-001': [('P04-card-kate.png', None), ('P04-kate-page.png', 'P04-M30-002')],
    'M30-011': [('P04-core-out.jpg', None), ('P04-card-date-2022.png', 'P04-M30-011@January the seventh')],
}
OVER_AT = {   # overlays named in the plan that start at a phrase (else: the beat start)
    'P04-cap-daevite.png': 'P04-M25-010@of effect manage',
    'P04-cap-60h.png': 'P04-M26-005@takes more than sixty hours',
    'P04-cap-217.png': 'P04-M29-002',
}
# Overlays described in the plan's Purpose column: (file, from, to)
EXTRA = [
    ('P04-cap-2140.png', 'P04-M25-003', 'P04-M25-004'),
    ('P04-cap-dclass.png', 'P04-M25-004@If it works', 'P04-M25-005'),
    ('P04-metadata-hl.png', 'P04-M25-012@SCP-6820 occupies', 'P04-M25-013'),
    ('P04-2719-modes.png', 'P04-M27-002@The target becomes inside', 'P04-M27-003'),
    ('P04-log-1.png', 'P04-M27-005@In one test', 'P04-M27-007'),
    ('P04-log-2.png', 'P04-M27-005@In another', 'P04-M27-007'),
    ('P04-log-3.png', 'P04-M27-006@They aimed it at chronology', 'P04-M27-007'),
    ('P04-footnote-mark.png', 'P04-M26-012@It corrupts document metadata', 'P04-M27-001'),
    ('P04-footnote-big.png', 'P04-M26-013', 'P04-M27-001'),
    ('P04-cap-omni.png', 'P04-M30-001@A footnote explains', 'P04-M30-002'),
    ('P04-kate-s1.png', 'P04-M30-004', 'P04-M30-006'),
    ('P04-kate-s2.png', 'P04-M30-004@The area physically occupied', 'P04-M30-006'),
]
# Corner labels (not read, 3 s): attempt, section, anchor
CORNER = [(1, 'INTENTION', 'P04-M25-002@The first time'), (2, 'INTENTION', 'P04-M26-001'),
          (2, 'INTERACTION', 'P04-M26-006'), (2, 'RESULT', 'P04-M26-012'), (3, 'INTENTION', 'P04-M27-001'),
          (3, 'RESULT', 'P04-M27-014'), (4, 'INTENTION', 'P04-M28-001'), (4, 'RESULT', 'P04-M28-007'),
          (5, 'INTENTION', 'P04-M29-001'), (5, 'INTERACTION', 'P04-M29-005'), (5, 'RESULT', 'P04-M29-008'),
          (6, 'INTENTION', 'P04-M30-001'), (6, 'RESULT', 'P04-M30-006@More than fifty million')]
CORNER_LEN = 3.0
# CapCut text layers (user may restyle them in CapCut): text -> (from anchor or None, size, y)
TEXTS = {'RAGE STATE EVENT': ('P04-M26-008@The weapon returns an error', 14, 470),
         'OUTSIDE': ('P04-M27-012@The result comes back in capitals', 22, 470),
         'HATEFUL': (None, 22, 470),
         'WAN': ('P04-M29-008@and calls that broken god WAN', 14, 745)}
TEXT_ANIM = 'Typewriter'
TICKS = ['P04-M26-012@It corrupts document metadata', 'P04-M27-004', 'P04-M27-004@If it goes inside',
         'P04-M27-008', 'P04-M27-008@Then they aim at SCP-6820-A', 'P04-M27-009',
         'P04-M27-009@The title leaves the weapon', 'P04-M27-011', 'P04-M27-016', 'P04-M27-017',
         'P04-M29-008@Orthodox Cogwork', 'P04-M29-008@HANSARP']


class Timing(Times):
    """Part time -> edited time: one rest inserted after "The file was then saved."."""

    def __init__(self):
        require_fresh('SCP-6820', PART)
        store = timeline_tool.store
        registry = store.load('SCP-6820', 'episode')
        if not any(p['part'] == 'P04' and p['status'] == 'approved' for p in registry['parts']):
            raise HandoffError('P04: script not approved')
        script = store.load('SCP-6820', 'script_part', PART)
        takes = store.load('SCP-6820', 'voice_part', PART)['lines']
        cast = store.load('SCP-6820', 'voice_cast')
        pending = [l['id'] for l in script['lines']
                   if store.voice_state(l, takes.get(l['id']), cast) != 'approved']
        if pending:
            raise HandoffError('P04: voice takes not approved: ' + ', '.join(pending))
        super().__init__('SCP-6820', PART)
        changed = [k for k, tk in WORD_PINS.items() if self.lines[k]['take'] != tk]
        if changed:
            raise HandoffError(f'P04 takes changed since word positions were measured: {changed}; measure again')
        self.duration = self.doc['audio']['duration_s']
        self.notes = {h: dict(start=self.lines[l]['speech_start_s'], end=self.lines[l]['end_s'], file=f)
                      for h, (l, f) in RED_NOTES.items()}
        cue_end = max(c['end_s'] for c in self.doc['subtitles'] if c['line_id'] == SAVED_LINE)
        x = max(cue_end, (self.line(SAVED_LINE, end=True) + self.line(SAVED_NEXT)) / 2)
        if x >= self.line(SAVED_NEXT):
            raise HandoffError('no gap after "The file was then saved." for the rest')
        self.inserts = [(x, SAVED_REST)]
        self.dots = [self.line('P04-M26-002') + t for t in DOTS_AT]

    def shift(self, at):
        return at + sum(g for x, g in self.inserts if at >= x)

    def pieces(self, skip):
        cuts = sorted(skip)
        out, pos = [], 0.0
        for a, b in cuts:
            if a > pos:
                out.append((pos, a))
            pos = max(pos, b)
        out.append((pos, self.duration))
        split = []
        for a, b in out:
            for x, _ in self.inserts:
                if a < x < b:
                    split.append((a, x))
                    a = x
            split.append((a, b))
        return split

    def srt(self):
        for c in self.doc['subtitles']:
            a, b = c['start_s'], c['end_s']
            if any(a < x < b for x, _ in self.inserts):
                raise ValueError('Subtitle crosses an inserted pause')
            yield self.shift(a), self.shift(b), c['text']


# ---------------------------------------------------------------- pictures
def panel(im_path, out):
    """A wiki drawing (white ground) as a lit panel on the dark card."""
    im = base()
    src = Image.open(im_path).convert('RGB')
    s = min(1500 / src.width, 820 / src.height)
    src = src.resize((int(src.width * s), int(src.height * s)), Image.LANCZOS)
    im.paste(src, ((W - src.width) // 2, (H - src.height) // 2 - 20))
    im.save(out, quality=93)
    return out


def invert(im):
    """Anti-Noosphere: the Noosphere inverted (dark on light), with its name."""
    im = ImageOps.invert(im.convert('RGB'))
    im = Image.blend(im, Image.new('RGB', im.size, (0x9A, 0x92, 0x90)), 0.25)   # less glare
    d = ImageDraw.Draw(im)
    draw_line(d, [('Anti-Noösphere', '#1A0506')], 960, 170, 64)
    return im


def ncard(out, rows, y0=400, gap=110):
    """Plain card: rows of (runs, px)."""
    im = base()
    d = ImageDraw.Draw(im)
    for i, (runs, px) in enumerate(rows):
        draw_line(d, runs, 960, y0 + i * gap, px)
    im.save(out)
    return out


GROUPS = [2, 5, 2, 1]
DOT_R, DOT_STEP, BAR_GAP = 24, 70, 56


def dots(out, lit, overlay=False):
    """●● | ●●●●● | ●● | ● with the first `lit` groups lit."""
    n = sum(GROUPS)
    width = n * DOT_STEP + (len(GROUPS) - 1) * BAR_GAP
    if overlay:
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    else:
        im = base().convert('RGBA')
    d = ImageDraw.Draw(im)
    x, y = (W - width) / 2 + DOT_STEP / 2, 470
    for g, k in enumerate(GROUPS):
        on = g < lit
        col = cards.hexrgb(WHITE) if on else cards.hexrgb(blend(WHITE, 0.22))
        for _ in range(k):
            if on or not overlay:
                d.ellipse((x - DOT_R, y - DOT_R, x + DOT_R, y + DOT_R), fill=col)
            x += DOT_STEP
        if g < len(GROUPS) - 1:
            bx = x - DOT_STEP / 2 + BAR_GAP / 2
            if not overlay:
                d.line((bx, y - 60, bx, y + 60), fill=cards.hexrgb(blend(WHITE, 0.4)), width=4)
            x += BAR_GAP
    im.save(out)
    return out


BOX_Y, BOX_W, BOX_H = 560, 230, 150
BOX_X = [560, 960, 1360]


def tag(d, x, y, px=34):
    w = line_width([('INSIDE', RED)], px)
    d.rectangle((x - w / 2 - 18, y - px * 0.8, x + w / 2 + 18, y + px * 0.8), outline=cards.hexrgb(RED), width=3)
    draw_line(d, [('INSIDE', RED)], x, y, px)


def rule(out, state):
    """M27-003/004: three blank things; INSIDE as a title on one of them.
    1: on A. 2: became inside -> the title jumps to B. 3: C goes inside B."""
    im = base()
    d = ImageDraw.Draw(im)
    holder = 0 if state == 1 else 1
    for i, x in enumerate(BOX_X):
        if state == 3 and i == 2:
            continue
        a = 0.45 if (state >= 2 and i == 0) else 1.0
        d.rectangle((x - BOX_W / 2, BOX_Y - BOX_H / 2, x + BOX_W / 2, BOX_Y + BOX_H / 2),
                    outline=cards.hexrgb(blend(WHITE, a)), width=4)
    if state == 3:   # C is now inside B
        x = BOX_X[1]
        d.rectangle((x - 60, BOX_Y - 40, x + 60, BOX_Y + 40), outline=cards.hexrgb(WHITE), width=4)
        d.rectangle((BOX_X[2] - BOX_W / 2, BOX_Y - BOX_H / 2, BOX_X[2] + BOX_W / 2, BOX_Y + BOX_H / 2),
                    outline=cards.hexrgb(blend(WHITE, 0.18)), width=2)
    tag(d, BOX_X[holder], BOX_Y - BOX_H / 2 - 70)
    im.save(out)
    return out


TABLE = [('SCP-6820', [('Became inside.', WHITE)]),
         ('SCP-6820-A', [('Went inside.', WHITE)]),
         ('Anti-Noösphere', [('Became inside.', WHITE)]),
         ('SCP-6820-A', [('Went further inside.', WHITE)]),
         ('SCP-6820-A', [('Went further inside.', WHITE)]),
         ('SCP-6820-A', [('Found "', WHITE), ('Inside', RED), ('".', WHITE)]),
         ('Inside', [('OUTSIDE', RED)])]
TX0, TX1, TY0, TSTEP = 470, 1010, 250, 70


def table(out, n, holder, dim_before=0, dark=False):
    """Verbatim POINTER / OUTCOME table (IV03), first n rows; INSIDE tag beside row `holder`."""
    im = base()
    d = ImageDraw.Draw(im)
    draw_line(d, [('POINTER', RED)], TX0, TY0, 36, anchor='l')
    draw_line(d, [('OUTCOME', RED)], TX1, TY0, 36, anchor='l')
    d.line((TX0, TY0 + 32, 1500, TY0 + 32), fill=cards.hexrgb(BORDER), width=2)
    for i in range(n):
        y = TY0 + 80 + i * TSTEP
        a = 0.35 if i < dim_before else 1.0
        p, o = TABLE[i]
        draw_line(d, [(p, blend(WHITE, a))], TX0, y, 40, anchor='l')
        draw_line(d, [(t, blend(c, a)) for t, c in o], TX1, y, 40, anchor='l')
    if holder is not None:
        tag(d, 1600, TY0 + 80 + holder * TSTEP, 26)
    if dark:
        im = Image.blend(im, Image.new('RGB', (W, H), (3, 0, 1)), 0.55)
    im.save(out)
    return out


def card_footnote(out):
    im = base()
    d = ImageDraw.Draw(im)
    for i, w in enumerate([1180, 1320, 900]):   # plain body text, unreadable bars
        d.rectangle((300, 250 + i * 46, 300 + w, 266 + i * 46), fill=cards.hexrgb(blend(WHITE, 0.16)))
    draw_line(d, [('...corrupting document metadata by addition of footnotes', WHITE)], 300, 470, 44, anchor='l')
    draw_line(d, [('and highlighting of self-supplementary ideatic structures.', WHITE)], 300, 540, 44, anchor='l')
    for i, w in enumerate([1250, 1050]):
        d.rectangle((300, 640 + i * 46, 300 + w, 656 + i * 46), fill=cards.hexrgb(blend(WHITE, 0.16)))
    im.save(out)
    return out


def kate_page(out):
    im = base()
    d = ImageDraw.Draw(im)
    d.rectangle((310, 150, 1610, 790), fill=(0xE6, 0xE2, 0xD8))
    d.text((350, 172), 'SCP-001 · KATE', font=cards.font(28, fb=True), fill=(0x55, 0x52, 0x4C))
    d.line((350, 214, 1570, 214), fill=(0xB8, 0xB2, 0xA6), width=2)
    im.save(out)
    return out


KATE_S1 = ['AKF-A, SCP-6820, and SCP-6820-A will immediately and',
           'entirely be removed from existence upon the saving of',
           'this document.']
KATE_S2 = ['The area physically occupied by AKF-A and SCP-6820 will',
           'be filled with the material that was excavated from it.']


def kate_lines(out, lines, y0):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, s in enumerate(lines):
        d.text((360, y0 + i * 54), s, font=mono(34), fill=(0x1A, 0x18, 0x16, 255))
    im.save(out)
    return out


def corner(out, n, section):
    return Layer(Path(out).stem, 0, 1, shadow=True).text(
        [(f'ATTEMPT {n}', RED), ('  ·  ' + section, blend(WHITE, 0.8))], 110, 115, 34, anchor='l').render(
        str(Path(out).parent))


def make_card(name, out):
    k = name[4:-4]
    if k == 'card-addendum4':
        return ncard(out, [([('ADDENDUM 6820.IV', RED)], 80), ([('Termination Attempts', WHITE)], 60)], 470)
    if k == 'card-metadata':
        im = base()
        d = ImageDraw.Draw(im)
        draw_line(d, [('SCP-6820 · METADATA', RED)], 960, 260, 52)
        draw_line(d, [('it occupies, and has always occupied,', blend(WHITE, 0.3))], 960, 470, 56)
        draw_line(d, [('the position of O5-8', blend(WHITE, 0.3))], 960, 550, 56)
        im.save(out)
        return out
    if k == 'card-o5-8':
        return ncard(out, [([('O5-8', RED)], 200)], 490)
    if k == 'card-eclass':
        im = base()
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((500, 300, 1420, 740), radius=24, outline=cards.hexrgb(WHITE), width=4)
        d.rectangle((620, 380, 840, 640), outline=cards.hexrgb(blend(WHITE, 0.5)), width=3)   # no photo
        draw_line(d, [('E-CLASS', RED)], 900, 460, 76, anchor='l')
        draw_line(d, [('CLEARANCE LEVEL 0', WHITE)], 900, 560, 40, anchor='l')
        im.save(out)
        return out
    if k == 'card-dots':
        return dots(out, 0)
    if k == 'card-scp2521':
        return ncard(out, [([('SCP-2521', RED)], 170)], 490)
    if k == 'card-footnote':
        return card_footnote(out)
    if k == 'card-2719':
        return ncard(out, [([('SCP-2719', RED)], 120), ([('POINTER', WHITE)], 56)], 380, 130)
    if k.startswith('rule-'):
        return rule(out, {'rule-title': 1, 'rule-2': 2, 'rule-3': 3}[k])
    if k == 'log-2719':
        return ncard(out, [([('SCP-2719 · TEST LOG', RED)], 52)], 240)
    if k.startswith('table-2719-'):
        s = k[len('table-2719-'):]
        n, holder, dim, dark = {'1a': (1, 0, 0, False), '1': (2, 0, 0, False), '2a': (3, 0, 0, False),
                                '2': (3, 2, 0, False), '3a': (4, 2, 0, False), '3b': (5, 2, 0, False),
                                '3': (6, 2, 0, False), '4': (7, 2, 6, False), 'dark': (7, 2, 6, True)}[s]
        return table(out, n, holder, dim, dark)
    if k == 'card-16min':
        return ncard(out, [([('16 MIN', WHITE)], 170)], 490)
    if k == 'card-goi004':
        return ncard(out, [([('GoI-004', RED)], 110), ([('Church of the Broken God', WHITE)], 64)], 420, 130)
    if k in ('card-branches', 'card-branches-0'):
        im = base()
        d = ImageDraw.Draw(im)
        draw_line(d, [('GoI-004', RED)], 960, 180, 48)
        if k == 'card-branches':
            for i, s in enumerate(['Orthodox Cogwork', 'The United Church', 'The Sanctuary of the Holistic',
                                   'HANSARP', 'The Church of Maxwellism']):
                draw_line(d, [(s, WHITE)], 960, 290 + i * 76, 48)
        im.save(out)
        return out
    if k == 'card-kate':
        return ncard(out, [([('SCP-001', RED)], 110), ([('KATE', WHITE)], 90)], 400, 140)
    if k == 'kate-page':
        return kate_page(out)
    if k == 'card-date-2022':
        return ncard(out, [([('7 JANUARY 2022', WHITE)], 120)], 490)
    if k == 'black':
        Image.new('RGB', (W, H), '#000000').save(out)
        return out
    raise KeyError(name)


def overlay(name, out_dir):
    out = str(Path(out_dir) / name)
    L = lambda: Layer(name[:-4], 0, 1, shadow=True)
    if name.startswith('P04-note-'):
        return L().text([(name[len('P04-note-'):-4], RED)], 960, 470, 130).render(out_dir)
    if name.startswith('P04-dots-'):
        return dots(out, int(name[len('P04-dots-'):-4]), overlay=True)
    if name.startswith('P04-corner-'):
        n, sec = name[len('P04-corner-'):-4].split('-', 1)
        return corner(out, int(n), sec)
    if name == 'P04-kate-s1.png':
        return kate_lines(out, KATE_S1, 270)
    if name == 'P04-kate-s2.png':
        return kate_lines(out, KATE_S2, 500)
    if name in ('P04-log-1.png', 'P04-log-2.png', 'P04-log-3.png'):
        i = int(name[8]) - 1
        s = [('D-5802', 'Went inside. Inside distressed.'),
             ('Containment Unit 2719-A', 'Went inside. Inside dies.'),
             ('Chronology', 'Outside. (Worth a shot.)')][i]
        return L().text([(s[0], RED), ('   ' + s[1], WHITE)], 960, 400 + i * 110, 46).render(out_dir)
    if name == 'P04-metadata-hl.png':
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle((200, 425, 1720, 595), fill=cards.hexrgb(BG) + (255,))
        draw_line(d, [('it occupies, and has always occupied,', WHITE)], 960, 470, 56)
        draw_line(d, [('the position of ', WHITE), ('O5-8', RED)], 960, 550, 56)
        im.save(out)
        return out
    if name == 'P04-footnote-mark.png':
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        x = 300 + line_width([('...corrupting document metadata by addition of footnotes', WHITE)], 44)
        draw_line(d, [('1', RED)], x + 8, 448, 30, anchor='l')
        d.rectangle((296, 566, 300 + line_width([('and highlighting of self-supplementary ideatic structures.',
                                                  WHITE)], 44), 572), fill=cards.hexrgb(RED) + (255,))
        im.save(out)
        return out
    t = {
        'P04-cap-2140.png': lambda: L().text('SCP-2140', 960, 735, 76),   # SCP names larger (user r21: 079 too small)
        'P04-cap-dclass.png': lambda: L().text([('D-CLASS', RED)], 960, 780, 52),
        'P04-cap-daevite.png': lambda: L().text([('Archaic Daevite', WHITE), ('  ·  “one who sees”', RED)],
                                                960, 780, 46),
        'P04-cap-60h.png': lambda: L().text([('60+ HOURS', RED)], 960, 230, 96),
        'P04-cap-079.png': lambda: L().text('SCP-079', 960, 735, 76),
        'P04-cap-217.png': lambda: L().text('SCP-217', 960, 735, 76),
        'P04-cap-minerals.png': lambda: L().text('minerals · organic compounds', 960, 780, 46),
        'P04-cap-omni.png': lambda: L().text([('“omnikinetic”', RED)], 960, 720, 52),
        'P04-2719-modes.png': lambda: L().text([('becomes inside', WHITE), ('     /     ', RED),
                                                ('goes inside', WHITE)], 960, 700, 52),
        'P04-footnote-big.png': lambda: L().text([('1', RED)], 1600, 300, 220),
    }
    return t[name]().render(out_dir)


def clip(stage, name, length, src, speed):
    out = stage / f'{name[:-4]}.{length:.3f}.mp4'
    if out.exists():
        return str(out)
    v = f'setpts=PTS/{speed},' if speed != 1.0 else ''
    fc = (f'[0:v]{v}scale=1920:1080:flags=lanczos,setsar=1,{CLIP_GRADE},fps=30,split[f][r];'
          f'[r]reverse[b];[f][b]concat=n=2:v=1:a=0,loop=loop=-1:size=32767,trim=0:{length:.3f},setpts=PTS-STARTPTS[o]')
    subprocess.run([p01.FFMPEG, '-nostdin', '-v', 'error', '-y', '-i', src, '-filter_complex', fc, '-map', '[o]',
                    '-an', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'medium', str(out)],
                   check=True)
    return str(out)


def motion_of(text):
    hits = [(text.find(m), m) for m in ('Zoom In', 'Zoom Out', 'Pan Left', 'Pan Right') if m in text]
    return min(hits)[1] if hits else 'Zoom In'


def missing_fx(rows):
    names = {i.strip()[3:] for r in rows for i in r['VFX'].split(';') if i.strip().startswith('fx:')}
    return sorted(n for n in names if FX_TEMPLATE.get(n) not in cc.T['video_effects'])


def build(name, stage, into=None, offset=0, timing=None, handoff=None, save=True, skip_missing_fx=False):
    if handoff is None:
        handoff = require_approved(EP / 'P04_CAPCUT_EDIT.md')
    lack = missing_fx(handoff)
    if lack and not skip_missing_fx:
        raise HandoffError(f'P04: CapCut effects without a template (harvest them first): {lack}')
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

    N, S = T.notes, T.shift
    anchors = {'START': offset, 'END': offset + end}

    def anchor(key):
        if key in anchors:
            return anchors[key]
        if '@' in key:
            line, words = key.split('@', 1)
            return offset + S(T.phrase(line, words))
        return offset + S(T.line(key))

    def local(key):
        return anchor(key) - offset

    def make(fname, length=None):
        out = stage / fname
        if fname in VIDEO:
            asset, speed = VIDEO[fname]
            return clip(stage, fname, length, path(asset), speed)
        if out.exists():
            return str(out)
        if fname in IMG:
            asset, kw, *post = IMG[fname]
            if not post:
                return p01.prep(str(stage), fname, path(asset), **kw)
            if post[0] == 'panel':
                return panel(path(asset), str(out))
            tmp = p01.prep(str(stage), '_' + fname, path(asset), **kw)
            invert(Image.open(tmp)).save(out, quality=93)
            return str(out)
        if fname.startswith(STATIC):
            return make_card(fname, str(out))
        return overlay(fname, str(stage))

    def fx(nm, x, y):
        tpl = FX_TEMPLATE.get(nm)
        if tpl in cc.T['video_effects']:
            D.effect(tpl, x, y)

    # footage: a clip in consecutive beats plays once across them; separate runs start at the file start
    runs, open_ = [], {}
    for row in handoff:
        names = {i.partition(':')[2] for i in map(str.strip, row['Visual'].split(';'))} & set(VIDEO)
        a, b = local(row['From']), local(row['To'])
        for f in list(open_):
            if f not in names:
                runs.append((f, *open_.pop(f)))
        for f in names:
            x, _ = open_.get(f, (a, b))
            open_[f] = (x, b)
    runs += [(f, x, y) for f, (x, y) in open_.items()]
    longest = {}
    for f, a, b in runs:
        longest[f] = max(longest.get(f, 0.0), b - a)
    vmedia = {f: D.add_media(make(f, n), name=f) for f, n in longest.items()}
    for f, a, b in runs:
        fade = 0.6 if f == 'P04-gears.mp4' and abs(b - local('P04-M29-005')) < 0.01 else 0.0
        D.video(vmedia[f], a, b, lane=0, fade_out=fade)

    def place_main(fname, a, b, motion, fade_in=0.0, lane=0):
        still = fname.startswith(STATIC)
        kf = None
        if fname in ('P04-sinks.jpg', 'P04-datahall-dead.jpg'):   # lights die across the shot
            kf = {'KFTypeAlpha': [(0.0, 1.0), (b - a, 0.3)]}
        D.photo(D.add_media(make(fname)), a, b, lane=lane, motion=None if (still or kf) else motion,
                fade_in=fade_in, kf=kf)

    for row in handoff:
        a, b = local(row['From']), local(row['To'])
        beat = row['Beat']
        h = RED_BEATS.get(beat)
        motion = motion_of(row['VFX'] + ' ' + row['Purpose'])
        items = [(k, f) for k, _, f in (i.partition(':') for i in map(str.strip, row['Visual'].split(';')))]
        if beat in SEQ:
            seq = SEQ[beat]
            for i, (f, at) in enumerate(seq):
                x = a if at is None else local(at)
                y = b if i == len(seq) - 1 else local(seq[i + 1][1])
                place_main(f, x, y, motion)
        elif beat == 'M26-011':   # black cloud dissolves into the core (Cross Dissolve 1 s)
            mid = (a + b) / 2
            place_main('P04-black-cloud.jpg', a, b, 'Zoom Out')
            place_main('P04-core.jpg', mid, b, None, fade_in=1.0, lane=1)
        for kind, f in items:
            if kind == 'text' and f in NOTE_WORDS:     # red note as CapCut text (user 2026-12-13)
                rednote.place(D, f, a, b)
                continue
            if kind == 'text':
                at, size, y = TEXTS[f]
                x = a if at is None else local(at)
                D.text([(f, RED)], x, b, x=960, y=y, size=size, anim=TEXT_ANIM)
            elif kind == 'over':
                x = local(OVER_AT[f]) if f in OVER_AT else a
                if f == 'P04-glyph-welded.png':   # the weld becomes the welded insignia, second half
                    x = (a + b) / 2
                    D.photo(D.add_media(make(f)), x, b, kind='over', motion='Zoom In')
                    continue
                instant = f.startswith('P04-note-')
                D.photo(D.add_media(make(f)), x, b, kind='over', fade_in=0.0 if instant else 0.35)
            elif kind == 'main' and beat not in SEQ and beat != 'M26-011' and f not in VIDEO:
                place_main(f, a, b, motion)
        for item in map(str.strip, row['VFX'].split(';')):
            if not item.startswith('fx:'):
                continue
            nm = item[3:]
            if h:
                x = S(N[h]['start']) - NOTE_GAP
                fx(nm, x, x + GLITCH)
            elif nm == 'Fade Out' and beat not in FX_AT:
                fx(nm, b - FADE_OUT_TAIL, b)
            elif beat in FX_AT:
                at, dur = FX_AT[beat]
                x = a if at is None else local(at)
                fx(nm, x, x + dur)
            else:
                fx(nm, a, a + GLITCH)

    for f, x0, y0 in EXTRA:
        D.photo(D.add_media(make(f)), local(x0), local(y0), kind='over', fade_in=0.35)
    for i, x in enumerate(T.dots, 1):
        D.photo(D.add_media(make(f'P04-dots-{i}.png')), S(x), local('P04-M26-014'), kind='over')
    for n, sec, at in CORNER:
        x = local(at)
        D.photo(D.add_media(make(f'P04-corner-{n}-{sec}.png')), x, x + CORNER_LEN, kind='over',
                fade_in=0.35, fade_out=0.35)

    # ---------------- voice
    voice_dir = EP / 'voice/assembled/stems/part04'
    raw = str(voice_dir / 'part04.NARRATOR.wav')
    voice_stage = stage / T.doc['audio']['sha256'][:12]
    voice_stage.mkdir(parents=True, exist_ok=True)
    narr = p01.narrator_stem(str(voice_stage), raw)
    off = p01.NARR_LUFS - p01.lufs(raw, 'aresample=48000,aformat=channel_layouts=stereo')
    a_, prm = read_wav(narr)
    ch, sr = prm
    notes = {}
    for hh, n in N.items():
        seg = a_[int(n['start'] * sr) * ch:int(n['end'] * sr) * ch]
        L = len(seg) / ch / sr
        ramp(seg, prm, 0, 0.005, up=True)
        ramp(seg, prm, L - 0.01, L, up=False)
        notes[hh] = write_wav(voice_stage / n['file'], seg, prm)

    def lane():
        return max((n for kind, n in D.tracks if kind == 'audio'), default=-1) + 1

    skip = [(n['start'], n['end']) for n in N.values()]
    media, ln = D.add_media(narr), lane()
    for x, y in T.pieces(skip):
        if y - x < 0.31:
            continue
        D.audio(media, S(x), y - x, track_name='P04 Narrator', src_start=x, mat_dur=T.duration, lane=ln)
    ln = lane()
    for hh, n in N.items():
        D.audio(D.add_media(notes[hh]), S(n['start']), n['end'] - n['start'], track_name=RED_TRACK, lane=ln,
                voice_filters=[RED_FX['capcut']], gain_db=round(RED_FX['input_lufs'] - p01.lufs(notes[hh]), 2))

    # ---------------- sound
    snd = stage / 'sound'
    snd.mkdir(exist_ok=True)

    def dur_of(f):
        return float(json.loads(subprocess.run(
            ['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'json', f],
            capture_output=True, text=True, check=True).stdout)['format']['duration'])

    # Levels live in the CapCut clip Volume, not in the file (user r22, 2026-12-06): files keep
    # their own level (only trim, loop and fades are baked), so the editor sees and can change them.
    def vol(db):
        return round(db, 1)

    def sfx(asset, at, track, length=None, extra_db=0.0, extra='', tag='', loop=False):
        src = path(asset)
        n = length or dur_of(src)
        if asset in PEAK_IN_FILE:
            lim = f'alimiter=limit={10 ** (PEAK_IN_FILE[asset] / 20):.4f}:level=0:attack=1:release=50'
            extra = (extra + ',' if extra else '') + lim
        f = baked(snd, src, f'{asset}{tag}.wav', n, 0.0, extra, loop=loop)
        D.audio(D.add_media(f, name=f'p04/{asset}{tag}/{asset}.wav'), at, n, track_name=track, lane=lane(),
                gain_db=vol(LEVEL_DB[asset] + off + extra_db + TRIM_DB.get(asset, 0.0)))

    sting_src = path('SFX-P03-REDNOTE')
    sting = baked(snd, sting_src, 'SFX-P03-REDNOTE.wav', STING_LEN, 0.0, f'afade=t=out:st=0.22:d={STING_LEN - 0.22:.2f}')
    sm, ln = D.add_media(sting, name='p04/SFX-P03-REDNOTE.wav'), lane()
    for n in N.values():
        D.audio(sm, S(n['start']) - NOTE_GAP, STING_LEN, track_name='P04 Sting chữ đỏ', lane=ln,
                gain_db=vol(gain_to(sting_src, STING_LUFS)))

    def bed(asset, a, b, lufs, tag, fin=1.0, fout=1.0):
        src = path(asset)
        f = baked(snd, src, f'{asset}{tag}.wav', b - a, 0.0,
                  f'afade=t=in:d={fin},afade=t=out:st={b - a - fout:.3f}:d={fout}', loop=True)
        D.audio(D.add_media(f, name=f'p04/{asset}{tag}/{asset}.wav'), a, b - a, track_name=f'P04 {tag[1:]}', lane=lane(),
                gain_db=vol(gain_to(src, lufs)))

    out_at = local('P04-M28-006@Then it sets off')
    bed('AMB-P03-MACHINE', 0.0, out_at, MACHINE_LUFS, '-may1', fin=2.0, fout=0.05)     # cut by the outage
    bed('AMB-P03-M22-BED', local('P04-M28-007'), local('P04-M29-001'), BED_LUFS, '-buongtrang')
    bed('AMB-P03-MACHINE', local('P04-M29-001'), local('P04-M30-003'), MACHINE_LUFS, '-may2', fin=1.5)
    bed('AMB-P03-M22-BED', local('P04-M30-007'), end, BED_END_LUFS, '-ketthuc', fout=1.5)

    sfx('SFX-P04-RATTLE', local('P04-M25-006'), 'P04 SFX vỏ lõi rung')
    w0, w1 = local('P04-M25-008@Together they weld'), local('P04-M25-008@When they finish')
    sfx('SFX-P04-WELD', w0, 'P04 SFX hàn (nền)', length=w1 - w0 + 0.8, extra=f'afade=t=out:st={w1 - w0:.3f}:d=0.8')
    roar_src = path('SFX-INTRO-TITLE-ROAR')
    roar = baked(snd, roar_src, 'SFX-INTRO-TITLE-ROAR.wav', dur_of(roar_src), 0.0)
    D.audio(D.add_media(roar, name='p04/SFX-INTRO-TITLE-ROAR.wav'), local('P04-M26-007@several vaguely-reptilian'), dur_of(roar_src),
            track_name='P04 Gầm (INTRO)', lane=lane(), gain_db=vol(gain_to(roar_src, p01.NARR_LUFS + ROAR_LU)))
    sfx('SFX-P04-DRAG', local('P04-M26-010@four of the PH-GOS'), 'P04 SFX tua kéo')
    sfx('SFX-P04-POWERDOWN', out_at, 'P04 SFX mất điện')
    c0, c1 = local('P04-M29-001'), local('P04-M29-003')
    sfx('SFX-P04-CLOCKWORK', c0, 'P04 Bánh răng', length=c1 - c0, extra_db=CLOCK_SMALL_DB,
        extra=f'afade=t=in:d=1.5,afade=t=out:st={c1 - c0 - 1.0:.3f}:d=1.0', tag='-nho1', loop=True)
    c0, c1 = local('P04-M29-004'), local('P04-M29-005')
    sfx('SFX-P04-CLOCKWORK', c0, 'P04 Bánh răng', length=c1 - c0, extra_db=CLOCK_SMALL_DB,
        extra=f'afade=t=in:d=1.0,afade=t=out:st={c1 - c0 - 1.0:.3f}:d=1.0', tag='-nho2', loop=True)
    c0, c1 = local('P04-M29-006'), local('P04-M29-007') + 1.0
    sfx('SFX-P04-CLOCKWORK', c0, 'P04 Bánh răng', length=c1 - c0,
        extra=f'afade=t=in:d=1.0,afade=t=out:st={c1 - c0 - 1.0:.3f}:d=1.0', tag='-day', loop=True)
    k0, k1 = local('P04-M30-003'), local('P04-M30-005')
    sfx('AMB-P04-KATE-DREAD', k0, 'P04 Nền KATE', length=k1 - k0,
        extra=f'afade=t=in:d=2,afade=t=out:st={k1 - k0 - 0.03:.3f}:d=0.03', loop=True, extra_db=KATE_CLIP_DB)
    sfx('SFX-P04-EARTH', local('P04-M30-006'), 'P04 SFX đất sụp')
    ticks = [S(x) for x in T.dots] + [local(k) for k in TICKS]
    tick_src = path('SFX-P04-TICK')
    tf = baked(snd, tick_src, 'SFX-P04-TICK.wav', dur_of(tick_src), 0.0)
    tm, ln = D.add_media(tf, name='p04/SFX-P04-TICK.wav'), lane()
    for x in sorted(ticks):
        D.audio(tm, x, dur_of(tick_src), track_name='P04 Tick', lane=ln,
                gain_db=vol(LEVEL_DB['SFX-P04-TICK'] + off))

    if lack:   # test only: the guard would report the missing effects
        handoff = [dict(r, VFX='None: (test) ' + r['VFX']) if any(f'fx:{m}' in r['VFX'] for m in lack) else r
                   for r in handoff]
    check_placements(D, handoff, anchor, offset, offset + end)
    check_voice_fx(D, {'P04 Narrator': None, RED_TRACK: RED_FX['capcut']['name']})
    marks = {hh: (offset + S(n['start']), n['end'] - n['start']) for hh, n in N.items()}
    if into is not None or not save:
        return dict(end=offset + end, red_notes=marks, sfx_offset_db=round(off, 2), draft=D)
    return D.save()
