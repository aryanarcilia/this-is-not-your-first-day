"""Append P05 (M31-M36, Addendum V: Emergency Conference) to the SCP-6820 draft
from P05_CAPCUT_EDIT.md (user-approved 2026-12-10).

- Narrator clean at -14 LUFS. Every role line is inside the video transcript, so each
  role clip carries CapCut Lo-Fi 40 (character_voice_fx.json recorded_dialogue), roles
  normalised to p01.ROLE_LUFS, one clip per line.
- Red note H12 "Epiphany." (P05-M31-002) as H05-H11: sting 0.30 s before, Color Glitch 2
  0.4 s, the word its own clip with Glitchy 100.
- Inserted silences (user 2026-12-10): a 1.2 s lead for the opening card, Q1 +1.2 s
  before P05-M32-011, Q2 +0.7 s after P05-M35-005, Q3 +0.5 s after P05-M36-018, and a
  1.5 s tail so the closing Dark Fade and bunker fade-out end after the last word.
- SFX levels: the user chose them on capcut/P05_sfx_review.html as a MEAN volume (dB,
  ffmpeg volumedetect, mono 24 kHz) against the raw P05 voice. The draft's narrator is
  normalised to -14 LUFS, so each gets the same make-up gain (`off`). Levels sit in the
  clip Volume; files are only trimmed, looped and faded.
- Fixed seconds (bleep gaps, laugh, notification pings, elevator stop) were set on the
  current takes and are pinned to them (PINS).
"""
import json, re, subprocess
from pathlib import Path

import tempfile
from PIL import Image, ImageDraw, ImageFilter
import capcut_draft as cc
import cards
import rednote
from cards import Layer, draw_line
import scp6820_p01 as p01
import scp6820_p03 as p03
from scp6820_p03 import base, blend, read_wav, write_wav, ramp, baked, gain_to
from timeline_times import Times
from timeline_guard import require_fresh, timeline_tool
from handoff_guard import HandoffError, check_placements, check_voice_fx, require_approved

EP = Path(p01.EP)
RED, BORDER, WHITE, BG = p01.RED, p01.BORDER, p01.WHITE, p01.BG
W, H = p01.W, p01.H
PART = 5

# ---------------------------------------------------------------- timing constants
LEAD = 1.2                     # opening card before the first word
TAIL = 1.5                     # after the last word: Dark Fade + bunker fade-out
QUIET = [('P05-M32-010', 'P05-M32-011', 1.2),    # Q1 "The recording goes silent."
         ('P05-M35-005', 'P05-M36-001', 0.7),    # Q2 "For a moment, no one speaks."
         ('P05-M36-018', 'P05-M36-019', 0.5)]    # Q3 after "I've got an anti-idea."
PINS = {'P05-M32-005': 1, 'P05-M32-007': 2, 'P05-M34-003': 1, 'P05-M34-017': 1, 'P05-M36-004': 1}
BLEEPS = [('P05-M32-007', 0.443, 0.843), ('P05-M36-004', 1.051, 1.571)]   # gap after speech start
LAUGH_AT = ('P05-M32-005', 0.153)            # 78.100 s part time
NOTIFY_AT = ('P05-M34-003', 1.103, [0.0, 0.37, 0.65, 1.03])   # 165.35 s, as auditioned (v8)
STOP_AT = ('P05-M34-017', 0.121)             # 284.90 s, as auditioned (v8)
BUNKER_AFTER_STOP = 4.7                       # bunker bed came in at 289.6 s in v6
RED_NOTES = {'H12': ('P05-M31-002', 'P05-H12-epiphany.wav')}
RED_BEATS = {'M31-H12': 'H12'}
NOTE_GAP, GLITCH = 0.30, 0.4
STING_LEN = p03.STING_LEN
_FX = json.loads((Path(p01.REPO) / 'production/character_voice_fx.json').read_text())
RED_FX = _FX['filters'][_FX['context_defaults']['red_note']]
REC_FX = _FX['filters'][_FX['context_defaults']['recorded_dialogue']]
RED_TRACK = f"P05 Chữ đỏ ({RED_FX['capcut']['name']})"
ROLES = {'ROLE_O5_3': 'O5-3', 'ROLE_O5_7': 'O5-7', 'ROLE_O5_10': 'O5-10', 'ROLE_O5_12': 'O5-12',
         'ROLE_GEARS': 'Gears', 'ROLE_GENEVIEVE': 'Genevieve'}
GHOSTS = {'ROLE_O5_7', 'ROLE_O5_10', 'ROLE_O5_12'}     # names in invisible text: labels at 35 %
LABEL = {'ROLE_O5_3': 'O5-3', 'ROLE_O5_7': 'O5-7', 'ROLE_O5_10': 'O5-10', 'ROLE_O5_12': 'O5-12',
         'ROLE_GEARS': 'DIR. GEARS', 'ROLE_GENEVIEVE': 'DIR. GENEVIEVE'}
LABEL_MIN = 2.5
LABEL_PX, GHOST_ALPHA = 52, 0.55          # user r26: names larger; invisible Overseers red, distorted
# r26: the invisible names flicker on the list as the narrator reads them (P05-M31-010)
FLICKER = [('O5-7', 'O5-Seven'), ('O5-10', 'O5-Ten'), ('O5-12', 'O5-Twelve')]
FLICKER_KF = [(0.0, 0.0), (0.06, 0.75), (0.14, 0.05), (0.22, 0.6), (0.34, 0.0), (0.46, 0.45),
              (0.58, 0.1), (0.72, 0.35), (0.9, 0.0)]
ELEV_TRIM_DB = -12.0                      # user r26: the elevator bed was too loud

# ---------------------------------------------------------------- levels
# mean dB (volumedetect, mono 24 kHz) chosen against the raw P05 voice, per review round
MEAN_DB = {'AMB-P05-ELEVATOR': -44.0, 'AMB-P05-BUNKER': -44.0, 'SFX-P05-SIGNAL-LOSS': -30.0,
           'SFX-P05-NOTIFY': -38.0, 'SFX-P05-ELEVATOR-STOP': -38.0, 'SFX-P05-BLEEP': -22.0,
           'SFX-P05-CAMERA-LAUGH': -33.8}
# measured over the same excerpt the preview normalised: (start, length, loop)
MEAN_SPAN = {'AMB-P05-ELEVATOR': (0, 22, True), 'AMB-P05-BUNKER': (0, 22, True),
             'SFX-P05-SIGNAL-LOSS': (0, 1.3, False), 'SFX-P05-NOTIFY': (0, 1.2, False),
             'SFX-P05-ELEVATOR-STOP': (0, 4.2, False)}
LAUGH_SS, LAUGH_LEN = 0.045, 2.25
LAUGH_FILTER = 'highpass=f=300,lowpass=f=3400'      # camera speaker (approximation of round 2)
BLEEP_TONE = 0.25                                   # the tone is the first 0.26 s of the file
SIGNAL_LEN = 1.2
BED_LUFS, ALARM_LUFS, STING_LUFS = -40.0, -36.0, -23.0
BEEP_DB, BEEP_LEAD = 3.0, 0.25                      # SFX-REC-BEEP as P01/P02 (+3 dB)

# ---------------------------------------------------------------- pictures
IMG = {
    'P05-core-dark.jpg': ('IMG-M04-03', {'zoom': 1.05, 'bright': -30, 'sat': -13, 'red_mult': 0.35}),
    'P05-sinks.jpg': ('IMG-M21-01', {}),
    'P05-file2.jpg': ('IMG-M20-01', {'bright': -6, 'sat': -45}),
    'P05-valve.jpg': ('IMG-M22-02', {'sat': -45}),
    'P05-acid.jpg': ('IMG-M22-03', {'sat': -45}),
    'P05-catwalk-alarm.jpg': ('IMG-M22-01', {}),
    'P05-catwalk-alarm-dark.jpg': ('IMG-M22-01', {'bright': -40, 'red_mult': 0.3}),
    'P05-catwalk-dead-end.jpg': ('IMG-M17-01', {}),
    'P05-freight-door.png': ('IMG-INTRO-01', {}),
    'P05-carriage-six.png': ('IMG-M31-01', {}),
    'P05-carriage-six-close.png': ('IMG-M31-01', {'cx': 0.27, 'cy': 0.55, 'zoom': 1.7}),
    'P05-gears-tablet.png': ('IMG-M32-02', {}),
    'P05-feed-wave.png': ('IMG-M32-01', {}),
    'P05-feed-wave-dark.png': ('IMG-M32-01', {'bright': -40, 'red_mult': 0.3}),
    'P05-feed-hall-full.png': ('IMG-M32-01', {'cx': 0.74, 'zoom': 1.9}),
    'P05-feed-wave-low.png': ('IMG-M32-01', {'cx': 0.30, 'cy': 0.72, 'zoom': 2.0}),
    'P05-carriage-empty.png': ('IMG-M32-03', {}),
    'P05-feed-sink.png': ('IMG-M33-01', {}),
    'P05-feed-crowd.png': ('IMG-M33-02', {}),
    'P05-feed-crowd-dark.png': ('IMG-M33-02', {'bright': -38, 'sat': -35}),
    'P05-tablets.png': ('IMG-M34-01', {}),
    'P05-tablets-close.png': ('IMG-M34-01', {'cx': 0.5, 'cy': 0.2, 'zoom': 2.4}),
    'P05-memeplex-dark.jpg': ('IMG-M23-02', {'bright': -30, 'red_mult': 0.35}),
    'P05-vault-door.jpg': ('IMG-M18-01', {}),
    'P05-red-forms.png': ('IMG-M34-02', {}),
    'P05-bunker-open.png': ('IMG-M34-03', {}),
    'P05-bunker-three.png': ('IMG-M35-01', {}),
    'P05-bunker-three-close.png': ('IMG-M35-01', {'cx': 0.5, 'cy': 0.58, 'zoom': 1.7}),
    'P05-core-shell.jpg': ('IMG-M16-04', {}),
    'P05-scp3125.jpg': ('IMG-M34-04', {}),        # user r26: an image instead of the text card
    'P05-desk-erased.jpg': ('IMG-M34-05', {}),
}
# Feeds composited into the projection on the carriage wall of IMG-M32-02 (1672x941 px)
PROJ_BOX = (610, 163, 1145, 419)
PROJ = {'P05-gears-tablet-feed.png': 'wave', 'P05-feed-hall.png': 'hall', 'P05-gears-tablet-static.png': 'static'}
STATIC = ('P05-card-', 'P05-black')
CARD_MOTION = {'M34-008'}                 # "thẻ Zoom In rất chậm"
MOTION = {'M32-004': None, 'M32-011': None, 'M35-005': None}   # held frames
SEQ = {   # main pictures that change inside a beat: (file, from anchor | None | callable)
    'M31-001': [('P05-card-addendum5.png', None), ('P05-core-dark.jpg', 'P05-M31-001')],
    'M31-005': [('P05-valve.jpg', None), ('P05-acid.jpg', ('word', 'P05-M31-005', 'flood'))],
    'M31-008': [('P05-catwalk-alarm-dark.jpg', None), ('P05-black.png', ('end', 'P05-M31-008'))],
    'M31-009': [('P05-freight-door.png', None), ('P05-carriage-six.png', ('after', None, 1.5))],
    'M33-004': [('P05-feed-crowd.png', None), ('P05-black.png', ('end', 'P05-M33-004'))],
    'M36-019': [('P05-card-end.png', None), ('P05-black.png', ('fromend', None, 1.0))],
}
# overlays not starting at the beat start: file -> (from, to); None = beat edge
OVER_AT = {
    'P05-note-epiphany.png': (('note', 'H12'), None),
    'P05-card-begin.png': (None, ('after', None, 3.0)),
    'P05-cap-3125.png': (None, ('after', None, 3.0)),
    'P05-card-attendees.png': ('P05-M31-010@Project Director Gears', None),
    'P05-card-attendees-reveal.png': (('word', 'P05-M34-016', 'written in invisible'), None),
}
# extra overlays described in the plan's Purpose column: (file, from, to)
EXTRA = [
    ('P05-card-attendees-1.png', 'P05-M31-010@O5-Three, O5-Seven', 'P05-M31-010@Project Director Gears'),
    ('P05-feed-hall-full.png', 'P05-M32-005', 'P05-M32-005@and a technician'),
    ('P05-feed-wave-low.png', 'P05-M32-005@and a technician', 'P05-M32-006'),
    ('P05-afterword.png', ('word', 'P05-M36-019', 'see Addendum Six'), ('fromend', None, 1.0)),
]
# CapCut text layers: text -> (from, to, size, y, colour, anim, anim_out)
TEXTS = {
    'RAGE STATE EVENT': ('P05-M31-001', None, 14, 470, RED, 'Typewriter', None),
    'RAGE-STATE': (('word', 'P05-M34-005', 'rage-state'), None, 14, 470, RED, None, None),
    'MEME — spreads': ('P05-M34-009', None, 10, 640, WHITE, 'Typewriter', None),
    'ANTIMEME — hides': (('word', 'P05-M34-009', 'hides like an antimeme'), None, 10, 730, RED, 'Typewriter', None),
    'SCP-055': (None, ('end', 'P05-M36-007'), 16, 470, RED, 'Fade In', 'Fade Out'),
    'what it is not': ('P05-M36-011@The only thing anyone', None, 12, 800, WHITE, 'Typewriter', None),
}
FX_AT = {   # beat: (from, to); None = beat edge
    'M31-006': (None, None),
    'M31-008': (('end-', 'P05-M31-008', SIGNAL_LEN), ('end', 'P05-M31-008')),
    'M33-004': (('end-', 'P05-M33-004', SIGNAL_LEN), ('end', 'P05-M33-004')),
    'M32-004': (None, None), 'M32-005': (None, None), 'M33-002': (None, None), 'M33-003': (None, None),
    'M34-014': ('P05-M34-014@Appendages', ('after', 'P05-M34-014@Appendages', 0.6)),
    'M36-019': (('fromend', None, 1.8), None),
}


class Timing(Times):
    """Part time -> edited time with the approved silences inserted."""

    def __init__(self):
        require_fresh('SCP-6820', PART)
        store = timeline_tool.store
        registry = store.load('SCP-6820', 'episode')
        if not any(p['part'] == 'P05' and p['status'] == 'approved' for p in registry['parts']):
            raise HandoffError('P05: script not approved')
        script = store.load('SCP-6820', 'script_part', PART)
        takes = store.load('SCP-6820', 'voice_part', PART)['lines']
        cast = store.load('SCP-6820', 'voice_cast')
        pending = [l['id'] for l in script['lines']
                   if store.voice_state(l, takes.get(l['id']), cast) != 'approved']
        if pending:
            raise HandoffError('P05: voice takes not approved: ' + ', '.join(pending))
        super().__init__('SCP-6820', PART)
        changed = [k for k, tk in PINS.items() if self.lines[k]['take'] != tk]
        if changed:
            raise HandoffError(f'P05 takes changed since the fixed seconds were set: {changed}; measure again')
        self.duration = self.doc['audio']['duration_s']
        self.notes = {h: dict(start=self.lines[l]['speech_start_s'], end=self.lines[l]['end_s'], file=f)
                      for h, (l, f) in RED_NOTES.items()}
        self.inserts = [(0.0, LEAD)]
        for prev, nxt, g in QUIET:
            cue_end = max(c['end_s'] for c in self.doc['subtitles'] if c['line_id'] == prev)
            x = max(cue_end, (self.line(prev, end=True) + self.line(nxt)) / 2)
            if x >= self.line(nxt):
                raise HandoffError(f'no gap after {prev} for the inserted silence')
            self.inserts.append((x, g))
        self.inserts.append((self.duration, TAIL))

    def word(self, line_id, words):
        """Estimated start of `words` inside a subtitle cue (by character position)."""
        want = ' '.join(words.split()).lower()
        for c in self.doc['subtitles']:
            t = ' '.join(c['text'].split())
            if c['line_id'] == line_id and want in t.lower():
                body = re.sub(r'^[A-Z0-9 .\-]+:\s*', '', t)     # drop a "GEARS:" speaker tag
                i = body.lower().find(want)
                return c['start_s'] + (c['end_s'] - c['start_s']) * i / max(1, len(body))
        raise KeyError(f'{line_id}: no subtitle cue contains {words!r}')

    def shift(self, at):
        return at + sum(g for x, g in self.inserts if at >= x)

    def pieces(self, skip):
        out, pos = [], 0.0
        for a, b in sorted(skip):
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


# ---------------------------------------------------------------- picture makers
def projected(base_src, kind, feed_src, out):
    """IMG-M32-02 with a feed thrown on its blank wall projection, to the box edges."""
    im = Image.open(base_src).convert('RGB')
    x0, y0, x1, y1 = PROJ_BOX
    bw, bh = x1 - x0, y1 - y0
    if kind == 'static':
        feed = Image.effect_noise((bw // 3, bh // 3), 55).resize((bw, bh), Image.NEAREST).convert('RGB')
        feed = Image.blend(feed, Image.new('RGB', feed.size, (110, 40, 40)), 0.25)
    else:
        cx = 0.40 if kind == 'wave' else 0.74
        zoom = 1.0 if kind == 'wave' else 1.9
        src = Image.open(feed_src).convert('RGB')
        # crop the source to the box aspect around cx
        sw, sh = src.size
        cw = min(sw, sh * bw / bh) / zoom
        ch = cw * bh / bw
        left = min(max(0, sw * cx - cw / 2), sw - cw)
        top = (sh - ch) / 2
        feed = src.crop((int(left), int(top), int(left + cw), int(top + ch))).resize((bw, bh), Image.LANCZOS)
        feed = feed.point(lambda v: min(255, int(v * 1.15 + 12)))     # thrown light: lifted blacks
    feed = feed.filter(ImageFilter.GaussianBlur(0.8))
    wall = im.crop(PROJ_BOX)
    feed = Image.blend(feed, wall, 0.12)                                 # a little wall texture through
    im.paste(feed, (x0, y0))
    im.save(out)
    return out


def dark9(sinks_prepped, out):
    """Overlay: the Sinks graded dark except four glowing columns (nine of thirteen fail)."""
    im = Image.open(sinks_prepped).convert('RGB')
    dark = Image.blend(im.convert('L').convert('RGB'), Image.new('RGB', im.size, (3, 0, 1)), 0.62)
    keep = Image.new('L', im.size, 0)
    d = ImageDraw.Draw(keep)
    for a, b in [(0.46, 0.57), (0.67, 0.70), (0.75, 0.78), (0.86, 0.88)]:
        d.rectangle((a * W, 0.12 * H, b * W, 0.75 * H), fill=255)
    keep = keep.filter(ImageFilter.GaussianBlur(18))
    alpha = keep.point(lambda v: 255 - v)
    dark.putalpha(alpha)
    dark.save(out)
    return out


def ncard(out, rows, y0=400, gap=110):
    im = base()
    d = ImageDraw.Draw(im)
    for i, (runs, px) in enumerate(rows):
        draw_line(d, runs, 960, y0 + i * gap, px)
    im.save(out)
    return out


ATT_ROWS = [('PARTIES PRESENT:', RED, 0), ('Partial Overseer Council', WHITE, 0), ('O5-3', WHITE, 1),
            (None, 'O5-7', 1), (None, 'O5-10', 1), (None, 'O5-12', 1),
            ('Project Director C. Gears', WHITE, 0), ('Essophysics Director H. Genevieve', WHITE, 0)]
ATT_X, ATT_Y, ATT_STEP, ATT_PX = 560, 250, 74, 40


FLICK_ROWS = {f'flick-{n}': n for n, _ in FLICKER}


def glitch_text(text, px, seed=0, col=RED):
    """Red text torn into horizontal slices with a dark-red ghost: the invisible names."""
    import random
    rnd = random.Random(6820 + seed)
    w = int(cards.line_width([(text, col)], px)) + 40
    h = int(px * 2)
    t = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    draw_line(ImageDraw.Draw(t), [(text, col)], 20, h // 2, px, anchor='l')
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ghost = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(ghost)
    draw_line(gd, [(text, '#7A0E12')], 29, h // 2 + 3, px, anchor='l')
    out.alpha_composite(ghost)
    y = 0
    while y < h:
        sh = rnd.randint(2, 7)
        dx = rnd.choice([0, rnd.randint(-16, 16), rnd.randint(-6, 6)])
        out.alpha_composite(t.crop((0, y, w, min(h, y + sh))), (max(0, dx), y))
        y += sh
    return out


def attendees(out, stage):
    """Attendance list on a dark panel. stage 1: up to the council, 2: all, 'reveal': the
    three invisible names selected (highlighted) so they show."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if stage in (1, 2):
        d.rectangle((480, 180, 1440, 870), fill=cards.hexrgb(BG) + (232,), outline=cards.hexrgb(BORDER), width=2)
    for i, (t, col, ind) in enumerate(ATT_ROWS):
        y = ATT_Y + i * ATT_STEP
        x = ATT_X + ind * 60
        if t is None:
            if stage == 'reveal':
                w = cards.line_width([(col, WHITE)], ATT_PX)
                d.rectangle((x - 8, y - 30, x + w + 14, y + 30), fill=(0x2B, 0x5F, 0xD9, 70),
                            outline=(0x2B, 0x5F, 0xD9, 200), width=2)
                im.alpha_composite(glitch_text(col, ATT_PX, seed=i), (int(x - 20), int(y - ATT_PX)))
            elif stage in FLICK_ROWS and FLICK_ROWS[stage] == col:
                im.alpha_composite(glitch_text(col, ATT_PX, seed=i), (int(x - 20), int(y - ATT_PX)))
            continue
        if stage == 'reveal' or stage in FLICK_ROWS or (stage == 1 and i > 5):
            continue
        draw_line(d, [(t, col)], x, y, ATT_PX, anchor='l')
    im.save(out)
    return out


def make_card(name, out, stage):
    k = name[4:-4]
    if k == 'card-addendum5':
        im = base()
        d = ImageDraw.Draw(im)
        draw_line(d, [('ADDENDUM 6820.V', RED)], 960, 400, 84)
        draw_line(d, [('Emergency Conference', WHITE)], 960, 510, 60)
        draw_line(d, [('VIDEO TRANSCRIPT OVERKILL/13  ·  2022/01/07', blend(WHITE, 0.6))], 960, 640, 34)
        im.save(out)
        return out
    if k == 'card-shaft':
        return ncard(out, [([('ACCESS SHAFT', WHITE)], 90), ([('SEALED', RED)], 70)], 430, 130)
    if k in ('card-attendees', 'card-attendees-1', 'card-attendees-reveal'):
        return attendees(out, {'card-attendees': 2, 'card-attendees-1': 1, 'card-attendees-reveal': 'reveal'}[k])
    if k.startswith('card-attendees-flick-'):
        return attendees(out, k[len('card-attendees-'):])
    if k == 'card-3125':
        return ncard(out, [([('SCP-3125', RED)], 150)], 400)
    if k == 'card-3125-erase':
        return ncard(out, [([('SCP-3125', RED)], 90), ([('attacked', WHITE)], 56),
                           ([('at least partially physical', WHITE)], 56)], 330, 140)
    if k == 'card-3125-blank':
        return ncard(out, [([('SCP-3125', RED)], 90)], 330)
    if k == 'card-055':
        return ncard(out, [([('SCP-055', RED)], 150), ([('a self-keeping secret', WHITE)], 56)], 400, 150)
    if k == 'card-antimemetics':
        return ncard(out, [([('ANTIMEMETICS DIVISION', WHITE)], 72)], 490)
    if k == 'card-end':
        return ncard(out, [([('END TRANSCRIPT', RED)], 64)], 440)
    if k == 'black':
        Image.new('RGB', (W, H), '#000000').save(out)
        return out
    raise KeyError(name)


def overlay(name, out_dir):
    L = lambda: Layer(name[:-4], 0, 1, shadow=True)
    if name == 'P05-note-epiphany.png':
        return L().text([('epiphany', RED)], 960, 470, 130).render(out_dir)
    if name == 'P05-card-begin.png':
        return L().text([('BEGIN TRANSCRIPT', RED)], 960, 160, 52).render(out_dir)
    if name == 'P05-cap-3125.png':
        return L().text('SCP-3125', 960, 735, 76).render(out_dir)
    if name == 'P05-afterword.png':
        return L().text([('AFTERWORD: ', blend(WHITE, 0.7)), ('See ADDENDUM 6820.VI.', WHITE)], 960, 600, 44).render(out_dir)
    if name.startswith('P05-label-'):
        role = name[len('P05-label-'):-4]
        if role in GHOSTS:
            g = glitch_text(LABEL[role], LABEL_PX, seed=len(role))
            return L().image(g, 90 + g.width / 2, 905).render(out_dir)
        return L().text([(LABEL[role], WHITE)], 110, 905, LABEL_PX, anchor='l').render(out_dir)
    raise KeyError(name)


def motion_of(text):
    hits = [(text.find(m), m) for m in ('Zoom In', 'Zoom Out', 'Pan Left', 'Pan Right') if m in text]
    return min(hits)[1] if hits else 'Zoom In'


def mean_db(f, ss=0.0, length=None, loop=False):
    """Mean volume as the review previews measured it: mono 24 kHz excerpt, volumedetect."""
    pre = ['-stream_loop', '-1'] if loop else []
    t = ['-t', f'{length:.3f}'] if length else []
    with tempfile.TemporaryDirectory() as d:
        m = str(Path(d) / 'm.wav')
        subprocess.run([p01.FFMPEG, '-nostdin', '-v', 'error', '-y', *pre, '-i', f, '-af', 'aresample=24000',
                        '-ac', '1', '-ss', f'{ss:.3f}', *t, m], check=True)
        err = subprocess.run([p01.FFMPEG, '-nostdin', '-hide_banner', '-i', m, '-af', 'volumedetect',
                              '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'mean_volume: (-?[\d.]+)', err)[-1])


def build(name, stage, into=None, offset=0, timing=None, handoff=None, save=True):
    if handoff is None:
        handoff = require_approved(EP / 'P05_CAPCUT_EDIT.md')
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

    def local(key, a=None, b=None):
        """Local edited time. key: anchor string, or a tuple (word|end|end-|after|fromend|note)."""
        if key is None:
            return a
        if isinstance(key, str):
            return anchor(key) - offset
        k = key[0]
        if k == 'word':
            return S(T.word(key[1], key[2]))
        if k == 'end':
            return S(T.line(key[1], end=True))
        if k == 'end-':
            return S(T.line(key[1], end=True) - key[2])
        if k == 'after':
            return (a if key[1] is None else local(key[1])) + key[2]
        if k == 'fromend':
            return b - key[2]
        if k == 'note':
            return S(N[key[1]]['start'])
        raise KeyError(key)

    def make(fname):
        out = stage / fname
        if out.exists():
            return str(out)
        if fname in IMG:
            asset, kw = IMG[fname]
            return p01.prep(str(stage), fname, path(asset), **kw)
        if fname in PROJ:
            tmp = stage / ('_' + fname)
            if not tmp.exists():
                projected(path('IMG-M32-02'), PROJ[fname], path('IMG-M32-01'), str(tmp))
            return p01.prep(str(stage), fname, str(tmp))
        if fname == 'P05-sinks-dark9.png':
            return dark9(make('P05-sinks.jpg'), str(out))
        if fname.startswith(STATIC) and fname != 'P05-card-begin.png':
            return make_card(fname, str(out), stage)
        return overlay(fname, str(stage))

    def fx(nm, x, y):
        if nm not in cc.T['video_effects']:
            raise HandoffError(f'P05: no CapCut template for effect {nm}')
        D.effect(nm, x, y)

    def place_main(fname, a, b, motion, beat, lane=0, kf=None):
        still = fname.startswith(STATIC) and beat not in CARD_MOTION
        D.photo(D.add_media(make(fname)), a, b, lane=lane, motion=None if (still or kf) else motion, kf=kf,
                fade_in=0.6 if fname == 'P05-card-addendum5.png' else 0.0)

    for row in handoff:
        a, b = local(row['From']), local(row['To'])
        beat = row['Beat']
        motion = MOTION[beat] if beat in MOTION else motion_of(row['VFX'] + ' ' + row['Purpose'])
        items = [(k, f) for k, _, f in (i.partition(':') for i in map(str.strip, row['Visual'].split(';')))]
        if beat in SEQ:
            seq = SEQ[beat]
            for i, (f, at) in enumerate(seq):
                x = a if at is None else local(at, a, b)
                y = b if i == len(seq) - 1 else local(seq[i + 1][1], a, b)
                place_main(f, x, y, motion, beat)
        for kind, f in items:
            if kind == 'text' and f == 'epiphany':        # red note H12 as CapCut text (user 2026-12-13)
                rednote.place(D, f, local(('note', 'H12')), b)
                continue
            if kind == 'text':
                at, to, size, y, col, anim, anim_out = TEXTS[f]
                x = local(at, a, b) if at is not None else a
                z = local(to, a, b) if to is not None else b
                D.text([(f, col)], x, z, x=960, y=y, size=size, anim=anim, anim_out=anim_out)
            elif kind == 'over':
                fr, to = OVER_AT.get(f, (None, None))
                x, z = local(fr, a, b), local(to, a, b) if to is not None else b
                if f == 'P05-feed-hall.png':      # same span and motion as the wall it sits on
                    D.photo(D.add_media(make(f)), a, b, kind='over', motion=motion)
                elif f == 'P05-sinks-dark9.png':
                    D.photo(D.add_media(make(f)), a, b, kind='over',
                            kf={'KFTypeAlpha': [(0.0, 0.0), (min(2.4, b - a), 1.0)]})
                else:
                    D.photo(D.add_media(make(f)), x, z, kind='over', fade_in=0.35,
                            fade_out=0.35 if f in ('P05-card-begin.png', 'P05-cap-3125.png') else 0.0)
            elif kind == 'main' and beat not in SEQ:
                kf = None
                if f == 'P05-card-055.png':     # the card fades while the memory leaks away
                    kf = {'KFTypeAlpha': [(0.0, 1.0), (b - a, 0.3)]}
                place_main(f, a, b, motion, beat, kf=kf)
        for item in map(str.strip, row['VFX'].split(';')):
            if not item.startswith('fx:'):
                continue
            nm = item[3:]
            h = RED_BEATS.get(beat)
            if h:
                x = S(N[h]['start']) - NOTE_GAP
                fx(nm, x, x + GLITCH)
            elif beat in FX_AT:
                fr, to = FX_AT[beat]
                fx(nm, local(fr, a, b), local(to, a, b) if to is not None else b)
            else:
                fx(nm, a, a + GLITCH)

    for f, fr, to in EXTRA:
        D.photo(D.add_media(make(f)), local(fr), local(to, b=end) if not (isinstance(to, tuple) and to[0] == 'fromend')
                else end - to[2], kind='over', fade_in=0.0 if f.startswith('P05-feed-') else 0.35)

    # role labels: first line of each speaker; the three invisible Overseers on each line at 35 %
    seen = set()
    for l in T.doc['lines']:
        r = l['role']
        if r not in ROLES or (r in seen and r not in GHOSTS):
            continue
        seen.add(r)
        x = S(l['speech_start_s'])
        z = max(S(l['speech_end_s']), x + LABEL_MIN)
        D.photo(D.add_media(make(f'P05-label-{r}.png')), x, z, kind='over',
                alpha=GHOST_ALPHA if r in GHOSTS else 1.0, fade_in=0.3, fade_out=0.3)

    for n, spoken in FLICKER:
        x = S(T.word('P05-M31-010', spoken))
        D.photo(D.add_media(make(f'P05-card-attendees-flick-{n}.png')), x, x + FLICKER_KF[-1][0], kind='over',
                kf={'KFTypeAlpha': FLICKER_KF})

    # ---------------- voice
    voice_dir = EP / 'voice/assembled/stems/part05'
    raw = str(voice_dir / 'part05.NARRATOR.wav')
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
        D.audio(media, S(x), y - x, track_name='P05 Narrator', src_start=x, mat_dur=T.duration, lane=ln)
    ln = lane()
    for hh, n in N.items():
        D.audio(D.add_media(notes[hh]), S(n['start']), n['end'] - n['start'], track_name=RED_TRACK, lane=ln,
                voice_filters=[RED_FX['capcut']], gain_db=round(RED_FX['input_lufs'] - p01.lufs(notes[hh]), 2))
    role_tracks = {}
    for role in ROLES:
        src = str(voice_dir / f'part05.{role}.wav')
        norm = p01.loudnorm(src, str(voice_stage / 'voice' / f'part05.{role}.{p01.ROLE_LUFS:g}.st.wav'), p01.ROLE_LUFS)
        media, ln = D.add_media(norm), lane()
        track = f"P05 {ROLES[role]} ({REC_FX['capcut']['name']})"
        role_tracks[track] = REC_FX['capcut']['name']
        for l in T.doc['lines']:
            if l['role'] == role:
                x, y = l['start_s'], l['end_s']
                D.audio(media, S(x), y - x, track_name=track, src_start=x, mat_dur=T.duration, lane=ln,
                        voice_filters=[REC_FX['capcut']], gain_db=REC_FX.get('clip_gain_db', 0.0))

    # ---------------- sound
    snd = stage / 'sound'
    snd.mkdir(exist_ok=True)

    def dur_of(f):
        return float(json.loads(subprocess.run(
            ['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'json', f],
            capture_output=True, text=True, check=True).stdout)['format']['duration'])

    def vol(db):
        return round(db, 1)

    def mean_gain(asset, src=None):
        s0, n, loop = MEAN_SPAN[asset]
        return MEAN_DB[asset] - mean_db(src or path(asset), s0, n, loop) + off

    def bake(asset, length, extra, tag, loop=False, src=None):
        f = baked(snd, src or path(asset), f'{asset}{tag}.wav', length, 0.0, extra, loop=loop)
        return D.add_media(f, name=f'p05/{asset}{tag}/{asset}.wav')

    def excerpt(asset):
        """Beds loop only the stretch that was auditioned (the files get louder later)."""
        s0, n, _ = MEAN_SPAN[asset]
        f = snd / f'{asset}-excerpt{n:g}s.wav'
        if not f.exists():
            subprocess.run([p01.FFMPEG, '-nostdin', '-v', 'error', '-y', '-ss', f'{s0}', '-i', path(asset),
                            '-t', f'{n}', '-af', 'afade=t=in:d=0.15,afade=t=out:st=%.3f:d=0.15' % (n - 0.15),
                            '-ar', '48000', str(f)], check=True)
        return str(f)

    def put(asset, at, length, track, gain, extra='', tag='', loop=False, src=None):
        D.audio(bake(asset, length, extra, tag, loop, src), at, length, track_name=track, lane=lane(), gain_db=vol(gain))

    # red-note sting
    sting_src = path('SFX-P03-REDNOTE')
    sting = baked(snd, sting_src, 'SFX-P03-REDNOTE.wav', STING_LEN, 0.0, f'afade=t=out:st=0.22:d={STING_LEN - 0.22:.2f}')
    sm, ln = D.add_media(sting, name='p05/SFX-P03-REDNOTE.wav'), lane()
    for n in N.values():
        D.audio(sm, S(n['start']) - NOTE_GAP, STING_LEN, track_name='P05 Sting chữ đỏ', lane=ln,
                gain_db=vol(gain_to(sting_src, STING_LUFS)))

    # before the elevator: the facility bed, cut with the line
    dead1 = S(T.line('P05-M31-008', end=True))
    n = dead1
    put('AMB-P03-M22-BED', 0.0, n, 'P05 Nền cơ sở (M31)', gain_to(path('AMB-P03-M22-BED'), BED_LUFS),
        f'afade=t=in:d=1.0,afade=t=out:st={n - 0.03:.3f}:d=0.03', '-m31', loop=True)
    a0, a1 = local('P05-M31-006'), local('P05-M31-008')
    fo = a1 - local('P05-M31-007')
    put('SFX-P03-ALARM', a0, a1 - a0, 'P05 Còi sơ tán', gain_to(path('SFX-P03-ALARM'), ALARM_LUFS),
        f'afade=t=in:d=0.8,afade=t=out:st={a1 - a0 - fo:.3f}:d={fo:.3f}', '-m31', loop=True)
    # signal loss: static under the last 1.2 s, hard cut at the line end
    for line in ('P05-M31-008', 'P05-M33-004'):
        y = S(T.line(line, end=True))
        put('SFX-P05-SIGNAL-LOSS', y - SIGNAL_LEN, SIGNAL_LEN, 'P05 Mất tín hiệu', mean_gain('SFX-P05-SIGNAL-LOSS'),
            f'afade=t=in:d=0.15', f'-{line[-7:]}')
    # recording beeps at «BEGIN TRANSCRIPT» and «END TRANSCRIPT»
    beep_src = path('SFX-REC-BEEP')
    bf = baked(snd, beep_src, 'SFX-REC-BEEP.wav', dur_of(beep_src), 0.0)
    bm, ln = D.add_media(bf, name='p05/SFX-REC-BEEP/SFX-REC-BEEP.wav'), lane()
    for line in ('P05-M31-009', 'P05-M36-019'):
        D.audio(bm, local(line) - BEEP_LEAD, dur_of(beep_src), track_name='P05 Beep bản ghi', lane=ln, gain_db=BEEP_DB)
    # elevator: from «BEGIN TRANSCRIPT» to the two disappearances (silently)
    e0, e1 = local('P05-M31-009'), local('P05-M34-015@Both of them disappear')
    put('AMB-P05-ELEVATOR', e0, e1 - e0, 'P05 Nền thang máy', mean_gain('AMB-P05-ELEVATOR', excerpt('AMB-P05-ELEVATOR')) + ELEV_TRIM_DB,
        f'afade=t=in:d=1.5,afade=t=out:st={e1 - e0 - 0.03:.3f}:d=0.03', loop=True, src=excerpt('AMB-P05-ELEVATOR'))
    # laugh through the camera speaker
    line, dt = LAUGH_AT
    laugh_src = path('SFX-P05-CAMERA-LAUGH')
    lf = snd / 'SFX-P05-CAMERA-LAUGH.wav'
    if not lf.exists():
        subprocess.run([p01.FFMPEG, '-nostdin', '-v', 'error', '-y', '-ss', f'{LAUGH_SS}', '-i', laugh_src,
                        '-t', f'{LAUGH_LEN}', '-af', f'aresample=48000,aformat=channel_layouts=stereo,{LAUGH_FILTER},'
                        f'afade=t=in:d=0.02,afade=t=out:st={LAUGH_LEN - 0.08}:d=0.08',
                        '-ar', '48000', '-c:a', 'pcm_s16le', str(lf)], check=True)
    D.audio(D.add_media(str(lf), name='p05/SFX-P05-CAMERA-LAUGH/SFX-P05-CAMERA-LAUGH.wav'),
            S(T.line(line) + dt), LAUGH_LEN, track_name='P05 Tiếng cười camera', lane=lane(),
            gain_db=vol(MEAN_DB['SFX-P05-CAMERA-LAUGH'] - mean_db(str(lf)) + off))
    # bleeps: the tone looped to fill each gap the take leaves
    bl_src = path('SFX-P05-BLEEP')
    tone = snd / 'SFX-P05-BLEEP-tone.wav'
    if not tone.exists():
        subprocess.run([p01.FFMPEG, '-nostdin', '-v', 'error', '-y', '-i', bl_src, '-t', f'{BLEEP_TONE}',
                        '-ar', '48000', str(tone)], check=True)
    bl_gain = MEAN_DB['SFX-P05-BLEEP'] - mean_db(str(tone), 0, 0.6, True) + off
    ln = lane()
    for i, (line, x, y) in enumerate(BLEEPS):
        n = y - x
        f = baked(snd, str(tone), f'SFX-P05-BLEEP-{i}.wav', n, 0.0,
                  f'afade=t=in:d=0.01,afade=t=out:st={n - 0.02:.3f}:d=0.02', loop=True)
        D.audio(D.add_media(f, name=f'p05/SFX-P05-BLEEP-{i}/SFX-P05-BLEEP.wav'), S(T.line(line) + x), n,
                track_name='P05 Bleep', lane=ln, gain_db=vol(bl_gain))
    # notifications: four tablets, staggered
    line, dt, steps = NOTIFY_AT
    nf = bake('SFX-P05-NOTIFY', 1.2, 'afade=t=out:st=1.1:d=0.1', '')
    ng, ln = mean_gain('SFX-P05-NOTIFY'), lane()
    for s_ in steps:
        D.audio(nf, S(T.line(line) + dt) + s_, 1.2, track_name='P05 Thông báo', lane=ln, gain_db=vol(ng))
    # the elevator stops; the bunker bed comes in after it
    line, dt = STOP_AT
    st = S(T.line(line) + dt)
    sl = 4.2
    put('SFX-P05-ELEVATOR-STOP', st, sl, 'P05 Thang dừng', mean_gain('SFX-P05-ELEVATOR-STOP'),
        f'afade=t=in:d=0.05,afade=t=out:st={sl - 0.8:.3f}:d=0.8')
    b0 = st + BUNKER_AFTER_STOP
    put('AMB-P05-BUNKER', b0, end - b0, 'P05 Nền bunker', mean_gain('AMB-P05-BUNKER', excerpt('AMB-P05-BUNKER')),
        f'afade=t=in:d=2.0,afade=t=out:st={end - b0 - 1.5:.3f}:d=1.5', loop=True, src=excerpt('AMB-P05-BUNKER'))

    check_placements(D, handoff, anchor, offset, offset + end)
    check_voice_fx(D, {'P05 Narrator': None, RED_TRACK: RED_FX['capcut']['name'], **role_tracks})
    marks = {hh: (offset + S(n['start']), n['end'] - n['start']) for hh, n in N.items()}
    pins = dict(bleeps=[offset + S(T.line(l) + x) for l, x, _ in BLEEPS],
                laugh=offset + S(T.line(LAUGH_AT[0]) + LAUGH_AT[1]),
                quiet=[offset + S(x) - g for x, g in T.inserts[1:-1]], sfx_offset_db=round(off, 2))
    if into is not None or not save:
        return dict(end=offset + end, red_notes=marks, pins=pins, draft=D)
    return D.save()
