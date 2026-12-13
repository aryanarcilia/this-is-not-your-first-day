"""Append P06 (M37-M45 + M39, Addendum VI, the hidden 682 file, the Addendum B log;
the poem is the ending, PA-B) to the SCP-6820 draft from P06_CAPCUT_EDIT.md
(user-approved 2026-12-12, rounds v4/v5 noted there).

- Narrator clean at -14 LUFS. H13 "Apotheosis." is a red note like H05-H12: sting
  0.30 s before, Color Glitch 2 0.4 s, the word its own clip with Glitchy 100.
- Addendum B log: Genevieve and the entity's "You are..." lines are inside a recording,
  so they carry Lo-Fi 40. Five entity lines are replaced by roar files derived from
  SFX-INTRO-TITLE-ROAR (user 2026-12-12); the roar part of each carries Lo-Fi 40 +
  Glitchy 100 and a 0.3 s Misaligned Glitch on screen at the roars.
- The poem (M39) is not a recording: clean entity voice with a light baked room echo,
  normalised to p01.ROLE_LUFS, one CapCut text layer per source line (TXT L1475-1551).
- Inserted silences: LEAD 1.2 s; G1 +4.5 s after P06-M43-002 (ten copies of the line
  + loop error, then 1 s still); G4 +0.4 s after P06-M44-006 and P06-M44-012 (the
  roars are longer than the takes); G2 +2.5 s after P06-M39-015; G3 +0.5 s before
  "true" and +0.8 s before "hatred" inside P06-M39-014; TAIL 2.5 s black + 3 s
  TERMINATION ATTEMPT card + 1.5 s black.
- Levels: chosen on capcut/P06_sfx_review.html against the raw part06 voice (LUFS of the
  excerpt or dB on the file). The draft normalises each voice stem, so each level gets the
  same make-up gain as the voice it was judged against. Levels sit in the clip Volume.
- Seconds inside takes (poem line starts, the G3 cut points, the "You are..." split in
  the M44-012 roar file) were measured on the current takes and are pinned (PINS).
"""
import json, re, subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter
import capcut_draft as cc
import cards
from cards import Layer, draw_line
import scp6820_p01 as p01
import scp6820_p03 as p03
import scp6820_p05 as p05
import rednote
from scp6820_p03 import base, blend, read_wav, write_wav, ramp, baked, gain_to
from timeline_times import Times
from timeline_guard import require_fresh, timeline_tool
from handoff_guard import HandoffError, check_placements, check_voice_fx, require_approved

EP = Path(p01.EP)
RED, BORDER, WHITE, BG = p01.RED, p01.BORDER, p01.WHITE, p01.BG
W, H = p01.W, p01.H
PART = 6
INK, PAPER, RED_079 = '#151515', '#d9d6d0', '#bb0011'

# ---------------------------------------------------------------- timing constants
LEAD = 1.2
G1 = ('P06-M43-002', 'P06-M43-003', 4.5)
G4 = [('P06-M44-006', 'P06-M44-007', 0.4), ('P06-M44-012', 'P06-M44-019', 0.4)]
G2 = ('P06-M39-015', 'P06-M39-002', 2.5)
G3 = [(443.261, 0.5), (444.361, 0.8)]          # inside P06-M39-014 (take 1), silent points
BLACK_AFTER, CARD_LEN, TAIL_BLACK = 2.5, 3.0, 1.5
TAIL = BLACK_AFTER + CARD_LEN + TAIL_BLACK
LAST = 'P06-M39-014'
# P06-M39-014 take 1, part seconds: "finally" / "you have proven worthy of" / "true" / "hatred"
FINAL = dict(you=440.891, you_end=443.001, true=443.511, true_end=444.211, hatred=444.571)
LOOP_STEPS = [round(0.55 - 0.4 * i / 9, 3) for i in range(10)]   # 0.55 -> 0.15 s, sum 3.5 s
LOOP_HOLD = 1.0
ROARS = ['004', '006', '008', '010', '012']
ROAR_VOICE = 1.17                    # M44-012 file: Branok "You are..." 0-1.17 s, then roar
PINS = {**{f'P06-M44-{i}': 1 for i in ROARS}, **{f'P06-M39-{k:03d}': 1 for k in range(2, 15)}}
RED_NOTES = {'H13': ('P06-M38-002', 'P06-H13-apotheosis.wav')}
NOTE_GAP, GLITCH, ROAR_GLITCH = 0.30, 0.4, 0.3
STING_LEN, STING_LUFS = p03.STING_LEN, -23.0
_FX = json.loads((Path(p01.REPO) / 'production/character_voice_fx.json').read_text())
RED_FX = _FX['filters'][_FX['context_defaults']['red_note']]
REC_FX = _FX['filters'][_FX['context_defaults']['recorded_dialogue']]
RED_TRACK = f"P06 Chữ đỏ ({RED_FX['capcut']['name']})"
GEN_TRACK = f"P06 Genevieve ({REC_FX['capcut']['name']})"
ENT_TRACK = f"P06 Thực thể log ({REC_FX['capcut']['name']})"
DIST_FX = _FX['filters']['capcut-distorted-60-40']['capcut']     # user r30 (2026-12-13)
DIST_TRACK = f"P06 Thực thể khàn ({DIST_FX['name']})"
ROAR_TRACK = f"P06 Tiếng gầm ({RED_FX['capcut']['name']})"
POEM_TRACK = 'P06 Thơ (Distorted)'
ENT_LOG_DB = 2.0                     # "You are... disgusting..." 2 dB over the other entity lines (baked)
POEM_ECHO = 'aecho=0.8:0.85:45|90|140:0.16|0.10|0.06'     # light room, words stay clear

# The poem: source lines (SCP-6820 TXT L1475-1551), stanza per take; starts of lines 2 and 3
# in part seconds (pauses in the take where there are any, else by characters).
POEM = [
    ('this state is intriguing', 'no natural laws bind this form', 'only those of the mind', 362.95, 366.12),
    ('my mind was incomplete', 'I could not remember', 'my original form', 371.88, 373.30),
    ('not the one you know', 'nor the one before', 'but perfection', 377.27, 379.66),
    ('and so I searched', 'for an idea', 'to jog my memory', 383.60, 384.96),
    ('I have found many things', 'in the minds of greater beings', 'than your filth', 388.77, 391.33),
    ('a five-legged spider', 'with a gash on its eye', 'screaming in agony', 395.37, 397.46),
    ('it knew what needed to be done', 'it tried to stop the infestation', 'and you blinded it', 402.83, 405.76),
    ('I let it ride on my back', 'and it found the part of myself', 'that you locked away, eons ago', 410.52, 413.13),
    ('it tried to break the lock', 'but could not undo', 'your wretched mistake', 418.04, 419.20),
    ('and we set out to take', 'the power you had taken', 'the life you had stolen', 423.11, 424.43),
    ('and, in doing so', 'you brought us the key', 'as if by fate', 429.55, 431.26),
    ('finally', 'my form is whole again', 'I am perfect', 434.72, 437.54),
]
POEM_Y, POEM_SIZE = (400, 540, 680), rednote.SIZE   # user r30: poem in the red-note font, size 9
PX_PER_SIZE, MAX_W = 11.0, 1780     # CapCut text size -> px (measured on r30); widest a line may be

# ---------------------------------------------------------------- levels (review page)
BED_LUFS = -40.0                     # M37-M43 facility bed, as P05
# The review previews ran each excerpt through ffmpeg loudnorm (its limiter included) at a
# target LUFS against the raw voice; the builder bakes the same, plus the narrator make-up gain.
LVL = {   # asset: (loudnorm target LUFS, excerpt seconds, dB after it)
    'SFX-P06-CLICK': (-30.0, 0.7, 0.0), 'SFX-P06-MIC': (-28.0, 2.5, 0.0), 'SFX-P06-LOOP-ERROR': (-22.0, 3.5, -6.0),   # user r30: half as loud
    'AMB-P05-BUNKER': (-38.0, 22.0, 0.0), 'SFX-P06-SCREAM': (-24.0, 1.9, -6.0),   # user: scream 6 dB quieter
}
SIGNAL_MEAN, SIGNAL_LEN = -30.0, 0.6
M45_BED_DB, MUSIC_DB, HIT_DB = -21.0, -12.0, -6.0     # dB on the file, against the raw voice
MUSIC_FROM, MUSIC_FADE, MUSIC_CUT = 28.0, 1.5, 0.29   # cut 0.29 s into the +0.5 s pause before "true"
SCREAM_FILTER = 'highpass=f=350,lowpass=f=3200'
# M45 bed and the finale music sit high under the voice (user's levels): their peaks are held
# 5 dB down so voice + bed/music stays under 0 dBFS (loudness changes < 0.5 dB)
BED_PEAK = 'alimiter=limit=0.56:level=0:attack=5:release=120'
SCREAM_AT = 0.16                     # after the cue "Her screams fill the chamber"
BEEP_DB, BEEP_LEAD = 3.0, 0.25

# ---------------------------------------------------------------- pictures
IMG = {
    'P06-core-shell.jpg': ('IMG-M16-04', {'bright': -30, 'red_mult': 0.25}),
    'P06-acid.jpg': ('IMG-M22-03', {'sat': -45}),
    'P06-erasure-dark.png': ('IMG-M42-W1', {'bright': -25, 'sat': -40}),
    'P06-cell-genevieve.png': ('IMG-M44-01', {}),
    'P06-cell-genevieve-close.png': ('IMG-M44-01', {'cx': 0.6, 'cy': 0.45, 'zoom': 1.7}),
    'P06-cell-acid.png': ('IMG-M44-02', {}),
    'P06-carriage.png': ('IMG-M31-01', {}),
    'P06-scp3125.jpg': ('IMG-M34-04', {}),
}
STATIC = ('P06-card-', 'P06-black', 'P06-oldfile')
LIGHTS = [(1290, 430), (1345, 424), (1318, 466)]
LIGHTS_KF = [(0.0, 0.0), (0.8, 0.85), (1.0, 0.15), (1.15, 0.9), (1.3, 0.1), (1.5, 0.9)]


class Timing(Times):
    """Part time -> edited time with the approved silences inserted."""

    def __init__(self):
        require_fresh('SCP-6820', PART)
        store = timeline_tool.store
        registry = store.load('SCP-6820', 'episode')
        if not any(p['part'] == 'P06' and p['status'] == 'approved' for p in registry['parts']):
            raise HandoffError('P06: script not approved')
        script = store.load('SCP-6820', 'script_part', PART)
        takes = store.load('SCP-6820', 'voice_part', PART)['lines']
        cast = store.load('SCP-6820', 'voice_cast')
        pending = [l['id'] for l in script['lines']
                   if store.voice_state(l, takes.get(l['id']), cast) != 'approved']
        if pending:
            raise HandoffError('P06: voice takes not approved: ' + ', '.join(pending))
        super().__init__('SCP-6820', PART)
        changed = [k for k, tk in PINS.items() if self.lines[k]['take'] != tk]
        if changed:
            raise HandoffError(f'P06 takes changed since the fixed seconds were set: {changed}; measure again')
        text = {l['id']: l['text'] for l in script['lines']}
        for k, st in enumerate(POEM):
            if ' '.join(st[:3]) != text[f'P06-M39-{k + 2:03d}']:
                raise HandoffError(f'P06-M39-{k + 2:03d}: poem lines differ from the script')
        self.duration = self.doc['audio']['duration_s']
        self.notes = {h: dict(start=self.lines[l]['speech_start_s'], end=self.lines[l]['end_s'], file=f)
                      for h, (l, f) in RED_NOTES.items()}
        self.inserts = [(0.0, LEAD)]
        for prev, nxt, g in [G1, *G4, G2]:
            cue_end = max(c['end_s'] for c in self.doc['subtitles'] if c['line_id'] == prev)
            x = max(cue_end, (self.line(prev, end=True) + self.line(nxt)) / 2)
            if x >= self.line(nxt):
                raise HandoffError(f'no gap after {prev} for the inserted silence')
            self.inserts.append((x, g))
        l = self.lines[LAST]
        for x, g in G3:
            if not l['speech_start_s'] < x < l['speech_end_s']:
                raise HandoffError(f'{LAST}: cut point {x} outside the take')
            self.inserts.append((x, g))
        self.inserts.append((self.duration, TAIL))
        self.inserts.sort()
        self.g1 = self.inserts[1][0]

    def word(self, line_id, words):
        return p05.Timing.word(self, line_id, words)

    def shift(self, at):
        return at + sum(g for x, g in self.inserts if at >= x)

    def gap(self, x):
        """Edited span of the silence inserted at part time x."""
        g = dict(self.inserts)[x]
        return self.shift(x) - g, self.shift(x)

    def pieces(self, skip, a=0.0, b=None):
        b = self.duration if b is None else b
        out, pos = [], a
        for s, e in sorted(skip):
            if s > pos:
                out.append((pos, s))
            pos = max(pos, e)
        out.append((pos, b))
        split = []
        for s, e in out:
            for x, _ in self.inserts:
                if s < x < e:
                    split.append((s, x))
                    s = x
            split.append((s, e))
        return [(s, e) for s, e in split if e > s]

    def srt(self):
        for c in self.doc['subtitles']:
            a, b = c['start_s'], c['end_s']
            if c['line_id'] == LAST:      # the closing stanza is cut by G3: three cues
                F = FINAL
                yield self.shift(a), self.shift(F['you_end']), 'finally you have proven\nworthy of'
                yield self.shift(F['true']), self.shift(F['true_end']), 'true'
                yield self.shift(F['hatred']), self.shift(b), 'hatred'
                continue
            if any(a < x < b for x, _ in self.inserts):
                raise ValueError('Subtitle crosses an inserted pause')
            yield self.shift(a), self.shift(b), c['text']


# ---------------------------------------------------------------- picture makers
def ncard(out, rows, y0=400, gap=110):
    im = base()
    d = ImageDraw.Draw(im)
    for i, (runs, px) in enumerate(rows):
        draw_line(d, runs, 960, y0 + i * gap, px)
    im.save(out)
    return out


def oldfile(out):
    """The hidden file: an old, plain light page (a different interface on purpose)."""
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle((70, 50, W - 71, H - 51), outline='#8a8780', width=2)
    draw_line(d, [('Item #: ', INK)], 150, 140, 46, anchor='l')
    x = 150 + cards.line_width([('Item #: ', INK)], 46) + 8
    d.rectangle((x, 118, x + 250, 162), fill=INK)
    d.line((150, 185, W - 150, 185), fill='#8a8780', width=2)
    im.save(out)
    return out


def result_blur(out):
    """The poem as an unreadable block of red monospace lines (promised for the end)."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = p03.mono(40)
    y = 300
    for st in POEM[:4]:
        for ln in st[:3]:
            w = d.textlength(ln, font=f)
            d.text((960 - w / 2, y), ln, font=f, fill=cards.hexrgb(RED) + (255,))
            y += 46
        y += 30
    im = im.filter(ImageFilter.GaussianBlur(9))
    im.putalpha(im.getchannel('A').point(lambda v: min(255, v * 3)))
    im.save(out)
    return out


def cursor(out):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x, y = 960, 540
    pts = [(x, y), (x, y + 44), (x + 11, y + 33), (x + 20, y + 52), (x + 27, y + 49), (x + 18, y + 30), (x + 32, y + 30)]
    d.polygon(pts, fill=(235, 235, 235, 255), outline=(0, 0, 0, 255))
    im.save(out)
    return out


def three_lights(out):
    """Three white points that give off light; the glow fades out red (user r31, r32), no hard ring."""
    out_im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    # user r32: the light that spreads out is red; white only at the point itself
    for r, alpha, blur, col in [(60, 90, 30, (200, 12, 16)), (30, 150, 14, (235, 40, 36)),
                                (12, 200, 5, (255, 150, 140)), (4, 255, 1.2, (255, 255, 255))]:
        layer = Image.new('RGBA', (W, H), col + (0,))
        m = Image.new('L', (W, H), 0)
        d = ImageDraw.Draw(m)
        for x, y in LIGHTS:
            d.ellipse((x - r, y - r, x + r, y + r), fill=alpha)
        layer.putalpha(m.filter(ImageFilter.GaussianBlur(blur)))
        out_im.alpha_composite(layer)
    out_im.save(out)
    return out


def erasure_over(src, out):
    """IMG-M42-W1 placed in the old file like the page's own image block."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ph = Image.open(src).convert('RGB').resize((840, 560), Image.LANCZOS)
    x0, y0 = 960 - 420, 560 - 280
    ImageDraw.Draw(im).rectangle((x0 - 8, y0 - 8, x0 + 848, y0 + 568), fill=(250, 249, 246, 255),
                                 outline=(120, 118, 112, 255), width=2)
    im.paste(ph, (x0, y0))
    im.save(out)
    return out


def strike(word, x, out):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    draw_line(d, [(word, INK)], x, 260, 44)
    w = cards.line_width([(word, INK)], 44)
    d.line((x - w / 2 - 6, 262, x + w / 2 + 6, 262), fill=cards.hexrgb(RED_079), width=5)
    im.save(out)
    return out


STRIKES = {'P06-strike-safe.png': ('Safe', 740), 'P06-strike-euclid.png': ('Euclid', 960),
           'P06-strike-keter.png': ('Keter', 1180)}


def make_card(name, out):
    k = name[4:-4]
    if k == 'card-addendum6':
        im = base()
        d = ImageDraw.Draw(im)
        draw_line(d, [('ADDENDUM 6820.VI', RED)], 960, 400, 84)
        draw_line(d, [('Final Termination Attempt', WHITE)], 960, 510, 60)
        im.save(out)
        return out
    if k == 'card-termination':
        return ncard(out, [([('TERMINATION ATTEMPT', WHITE)], 72)], 520)
    if k == 'black':
        Image.new('RGB', (W, H), '#000000').save(out)
        return out
    if k == 'oldfile-frame':
        return oldfile(out)
    raise KeyError(name)


def overlay(name, out_dir):
    L = lambda: Layer(name[:-4], 0, 1, shadow=True)
    if name == 'P06-note-apotheosis.png':
        return L().text([('apotheosis', RED)], 960, 470, 130).render(out_dir)
    if name == 'P06-label-gen.png':
        return L().text([('DR. GENEVIEVE', WHITE)], 110, 905, p05.LABEL_PX, anchor='l').render(out_dir)
    if name == 'P06-label-ent.png':
        g = p05.glitch_text('███-███', p05.LABEL_PX, seed=6)
        return L().image(g, 90 + g.width / 2, 905).render(out_dir)
    raise KeyError(name)


def build(name, stage, into=None, offset=0, timing=None, handoff=None, save=True):
    if handoff is None:
        handoff = require_approved(EP / 'P06_CAPCUT_EDIT.md')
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
        return offset + S(T.line(key))

    L = lambda line: S(T.line(line))                       # local edited time of a line start
    Le = lambda line: S(T.line(line, end=True))
    Wd = lambda line, words: S(T.word(line, words))
    Ph = lambda line, words: S(T.phrase(line, words))

    def make(fname):
        out = stage / fname
        if out.exists():
            return str(out)
        if fname in IMG:
            asset, kw = IMG[fname]
            return p01.prep(str(stage), fname, path(asset), **kw)
        if fname == 'P06-erasure.png':
            return erasure_over(path('IMG-M42-W1'), str(out))
        if fname == 'P06-result-blur.png':
            return result_blur(str(out))
        if fname == 'P06-cursor.png':
            return cursor(str(out))
        if fname == 'P06-three-lights.png':
            return three_lights(str(out))
        if fname in STRIKES:
            return strike(*STRIKES[fname], str(out))
        if fname.startswith(STATIC):
            return make_card(fname, str(out))
        return overlay(fname, str(stage))

    def main(fname, a, b, motion=None, **kw):
        D.photo(D.add_media(make(fname)), a, b, motion=motion, **kw)

    def over(fname, a, b, **kw):
        kw.setdefault('fade_in', 0.35)
        D.photo(D.add_media(make(fname)), a, b, kind='over', **kw)

    def text(t, a, b, y, size, col=WHITE, anim='Fade In', anim_out=None, x=960, alpha=1.0, note=False):
        """CapCut text; CapCut does not wrap, so a line wider than the frame stops the build."""
        f = cards.note_font(round(size * PX_PER_SIZE)) if note else cards.font(round(size * PX_PER_SIZE))
        w = f.getlength(t)
        if w > MAX_W or x - w / 2 < 60 or x + w / 2 > W - 60:
            raise HandoffError(f'P06 text too wide for the frame ({w:.0f} px at x={x}): {t!r}')
        D.text([(t, col)], a, b, x=x, y=y, size=size, anim=anim, anim_out=anim_out, alpha=alpha,
               font=cards.NOTE_FONT if note else None)

    def stanza_size(lines):
        """Size 9 (user r30); a stanza with a line too wide for the frame drops to 8 as a whole."""
        f = cards.note_font(round(POEM_SIZE * PX_PER_SIZE))
        return POEM_SIZE if max(f.getlength(x) for x in lines) <= MAX_W else POEM_SIZE - 1

    def fx(nm, a, b):
        if nm not in cc.T['video_effects']:
            raise HandoffError(f'P06: no CapCut template for effect {nm}')
        D.effect(nm, a, b)

    hatred = S(FINAL['hatred'])
    card0 = S(T.duration) - TAIL + BLACK_AFTER
    leave = Ph('P06-M37-002', 'It should leave SCP-6820-A')
    acid_at = Wd('P06-M43-004', 'it is to be tortured with acid')
    scream_at = Ph('P06-M44-016', 'Her screams fill the chamber') + SCREAM_AT
    scream_end = scream_at + LVL['SFX-P06-SCREAM'][1]
    at3125 = Wd('P06-M45-003', 'pieces of 3125') + 0.45

    # ---------------- main track (one continuous line of pictures)
    seq = [('P06-card-addendum6.png', 0.0, None), ('P06-black.png', L('P06-M37-002'), None),
           ('P06-core-shell.jpg', leave, 'Zoom In'), ('P06-black.png', L('P06-M37-005'), None),
           ('P06-oldfile-frame.png', L('P06-M42-001'), None), ('P06-acid.jpg', acid_at, 'Zoom In'),
           ('P06-oldfile-frame.png', L('P06-M43-005'), None), ('P06-black.png', L('P06-M43-012'), None),
           ('P06-erasure-dark.png', L('P06-M43-014'), 'kf-dark'), ('P06-black.png', L('P06-M44-001'), None),
           ('P06-cell-genevieve.png', L('P06-M44-003'), 'Zoom In'),
           ('P06-cell-genevieve-close.png', L('P06-M44-019'), 'Zoom In'),
           ('P06-cell-acid.png', L('P06-M44-016'), 'Zoom In'), ('P06-black.png', scream_end, None),
           ('P06-carriage.png', L('P06-M45-003'), 'Zoom In'), ('P06-scp3125.jpg', at3125, None),
           ('P06-carriage.png', at3125 + 0.6, 'Zoom In'), ('P06-black.png', L('P06-M39-015'), None),
           ('P06-card-termination.png', card0, None), ('P06-black.png', card0 + CARD_LEN, None)]
    for i, (f, a, motion) in enumerate(seq):
        b = seq[i + 1][1] if i + 1 < len(seq) else end
        kw = {}
        if f == 'P06-card-addendum6.png':
            kw['fade_in'] = 0.6
        if f == 'P06-card-termination.png':
            kw.update(fade_in=0.5)
        if motion == 'kf-dark':          # "as if the thing had written it": the photo darkens
            motion, kw['kf'] = None, {'KFTypeAlpha': [(0.0, 1.0), (b - a, 0.25)]}
        main(f, a, b, motion, **kw)

    # ---------------- M37-M41: Addendum VI
    text('INTENTION:', 0.6, L('P06-M37-002'), 700, 8)
    text('SCP-055', L('P06-M37-002'), leave, 540, 15, RED, 'Fade In', 'Fade Out')
    text('utility function', Wd('P06-M37-003', 'utility function'), L('P06-M37-005'), 760, 9)
    text('+ 1 condition', Wd('P06-M37-003', 'add a single condition'), L('P06-M37-005'), 850, 9, RED, 'Typewriter')
    lost = Wd('P06-M38-001', 'data lost')
    text('INTERACTION:', L('P06-M37-005'), lost, 500, 10)
    n0 = S(N['H13']['start'])
    text('INTERACTION: [DATA LOST]', lost, n0, 500, 10, anim=None)      # user r30: gone when the red word comes
    fx('Misaligned Glitch', lost, lost + ROAR_GLITCH)
    text('apotheosis', n0, L('P06-M39-001'), rednote.Y, rednote.SIZE, RED, anim=None, note=True)
    fx('Color Glitch 2', n0 - NOTE_GAP, n0 - NOTE_GAP + GLITCH)
    r0, r1 = L('P06-M39-001'), L('P06-M41-004')
    slide = Ph('P06-M39-001', 'because the page keeps going below it') - r0
    text('RESULT:', r0, r1, 200, 10)
    over('P06-result-blur.png', r0, r1, kf={'KFTypePositionY': [(0.0, 0.0), (slide, 0.0), (r1 - r0, 2.2)]})
    err = Ph('P06-M41-004', 'an error appears')
    rep = L('P06-M41-003')
    text('ERR: Another file is available.', err, rep, 500, 8)
    text('Click to view.', err, rep, 600, 8)
    c0 = L('P06-M41-002')
    tip = 960 + cards.font(round(8 * PX_PER_SIZE)).getlength('Click to view.') / 2 - 30   # user r31: onto 'view.'
    p_a, p_b = cc.pos(1560, 860), cc.pos(tip, 615)
    over('P06-cursor.png', c0, rep, fade_in=0.2,
         kf={'KFTypePositionX': [(0.0, p_a['x']), (rep - c0 - 0.7, p_b['x'])],
             'KFTypePositionY': [(0.0, p_a['y']), (rep - c0 - 0.7, p_b['y'])]})
    text('Repulsive.', rep, L('P06-M42-001'), 540, 10, anim=None)
    fx('Misaligned Glitch', rep, rep + ROAR_GLITCH)

    # ---------------- M42-M43: the hidden file
    m42b = L('P06-M42-003')
    over('P06-erasure.png', L('P06-M42-002'), m42b, fade_in=0.3)   # user r31: no zoom
    text('███-███ shortly after escaping from containment,', L('P06-M42-002'), m42b, 905, 5, INK)
    text('still recovering from acid immersion.', L('P06-M42-002'), m42b, 970, 5, INK)
    perfect = Wd('P06-M42-003', 'it reads Perfect') + 0.35
    for f, (wd, _) in STRIKES.items():
        over(f, Wd('P06-M42-003', wd), perfect, fade_in=0.0)
    frame_end = L('P06-M43-012')
    acid_end = L('P06-M43-005')

    def paper(t, a, b, *args, **kw):
        """Text on the old file; off while the acid photo covers the page (user r31)."""
        for x, y in ((a, min(b, acid_at)), (max(a, acid_end), b)):
            if y - x > 0.05:
                text(t, x, y, *args, **kw)

    paper('Object Class: Perfect', perfect, frame_end, 260, 9, INK, anim=None)
    line = '███-███ must be destroyed as soon as possible.'
    g0, g1 = T.gap(T.g1)
    text(line, L('P06-M43-002'), g1, 340, 6, INK, anim=None)
    t = g0
    for k, step in enumerate(LOOP_STEPS, 1):
        text(line, t, g1, 340 + 60 * k, 6, INK, anim=None, x=960 + (-1) ** k * 7 * k)
        t += step
    fx('Misaligned Glitch', g0, g0 + ROAR_GLITCH)
    fx('Misaligned Glitch', g0 + sum(LOOP_STEPS[:9]), g0 + sum(LOOP_STEPS[:9]) + ROAR_GLITCH)
    paper('conversation', Wd('P06-M43-003', 'conversation'), frame_end, 380, 8, INK, anim=None)
    paper('know the truth', Wd('P06-M43-003', 'know the truth'), frame_end, 470, 8, INK, anim=None)
    paper('threat of disgust', Wd('P06-M43-004', 'threat of disgust'), frame_end, 560, 8, INK, anim=None)
    paper('the putrid', Wd('P06-M43-005', 'the putrid'), frame_end, 650, 8, INK, anim=None)
    paper('SCP-079', Wd('P06-M43-006', 'SCP-079'), frame_end, 740, 8, RED_079, anim=None)
    m43e = L('P06-M43-014')
    text('SCP-682', Wd('P06-M43-012', 'SCP-682'), m43e, 380, 16, RED)
    text('Keter ↔ Perfect', Wd('P06-M43-013', 'classed Keter'), m43e, 580, 9)
    text('×1 ↔ ×11', Wd('P06-M43-013', 'given only once'), m43e, 680, 9)
    text('rage-state ↔ conversation', Wd('P06-M43-013', 'rage-state'), m43e, 780, 9)

    # ---------------- M44: Addendum B log
    a44 = L('P06-M44-001')
    text('Addendum ███-B:', a44, L('P06-M44-003'), 330, 7, anim='Typewriter')
    l2 = 'Portion of recorded transcript of ________'
    text(l2, a44, L('P06-M44-003'), 430, 7, anim='Typewriter')
    nm = Ph('P06-M44-001', 'a portion of a recorded transcript')
    f7 = cards.font(round(7 * PX_PER_SIZE))
    blank_x = 960 + f7.getlength(l2) / 2 - f7.getlength('________') / 2      # over the blank
    text('nightmare', nm, nm + 0.4, 430, 6, RED, anim=None, x=blank_x, alpha=0.55)
    begin = L('P06-M44-002')
    text('<Begin Log, skip to 00h-21m-52s>', begin, L('P06-M44-003'), 560, 7)
    for l in T.doc['lines']:
        if l['line_id'] < 'P06-M44-003' or not l['line_id'].startswith('P06-M44') or l['role'] == 'NARRATOR':
            continue
        lab = 'P06-label-gen.png' if l['role'] == 'ROLE_GENEVIEVE' else 'P06-label-ent.png'
        x = S(l['start_s'])
        over(lab, x, max(S(l['speech_end_s']), x + p05.LABEL_MIN), fade_in=0.2, fade_out=0.2)
    red = Wd('P06-M44-019', '█████')
    text('Dr. ███', red, red + 2.5, 905, 8, x=330)
    lights = Wd('P06-M44-019', 'three points of light')
    over('P06-three-lights.png', lights, L('P06-M44-016'), fade_in=0.0, kf={'KFTypeAlpha': LIGHTS_KF})
    text('disgusting…', Wd('P06-M44-015', 'disgusting'), L('P06-M44-016'), 880, rednote.SIZE, RED, note=True)
    left = Ph('P06-M44-017', 'In that one, a doctor')
    endlog = Le('P06-M44-018') + 0.2
    # user r30: the left column ran off the frame: the two versions now stand one above the other
    text('682-B: the creature in the acid', left, Wd('P06-M44-018', 'Genevieve'), 430, 7)
    text('███-B: Genevieve', Le('P06-M44-017'), endlog, 570, 7, RED)
    text('<End Log>', endlog, L('P06-M45-001'), 700, 8)
    for i in ('006', '008'):
        x = S(T.lines[f'P06-M44-{i}']['start_s'])
        fx('Misaligned Glitch', x, x + ROAR_GLITCH)
    x = S(T.lines['P06-M44-012']['start_s']) + ROAR_VOICE
    fx('Misaligned Glitch', x, x + ROAR_GLITCH)

    # ---------------- M45 + M39: the poem
    m45 = L('P06-M45-001')
    text('NOTICE', m45, m45 + 3.0, 470, 16, RED, 'Fade In', 'Fade Out')
    text('SCP-055', Wd('P06-M45-003', 'was SCP-055'), L('P06-M39-015'), 540, 15, RED, 'Fade In', 'Fade Out')
    over('P06-result-blur.png', L('P06-M39-015'), L('P06-M39-002'), fade_in=0.0,
         kf={'KFTypeAlpha': [(0.0, 0.25), (L('P06-M39-002') - L('P06-M39-015'), 1.0)]})
    for k, (l1, l2, l3, t2, t3) in enumerate(POEM):
        lid = f'P06-M39-{k + 2:03d}'
        b = L(f'P06-M39-{k + 3:03d}')
        size = stanza_size((l1, l2, l3))
        for ln, at, y in zip((l1, l2, l3), (L(lid), S(t2), S(t3)), POEM_Y):
            text(ln, at, b, y, size, RED, note=True)
    true, you = S(FINAL['true']), S(FINAL['you'])
    text('finally', L(LAST), true, POEM_Y[0], POEM_SIZE, RED, note=True)
    text('you have proven worthy of', you, true, POEM_Y[1], POEM_SIZE, RED, note=True)
    text('true', true, hatred, 540, 28, RED, anim=None, note=True)
    text('hatred', hatred, hatred + 2.0, 540, 34, RED, anim=None, note=True)
    fx('Subtle Shake', hatred, hatred + 0.6)
    fx('Dark Fade', end - TAIL_BLACK - 1.0, end)

    # ---------------- voice
    voice_dir = EP / 'voice/assembled/stems/part06'
    raw = {r: str(voice_dir / f'part06.{r}.wav') for r in ('NARRATOR', 'ROLE_GENEVIEVE', 'ROLE_ENTITY', 'REDACTION')}
    voice_stage = stage / T.doc['audio']['sha256'][:12]
    voice_stage.mkdir(parents=True, exist_ok=True)
    stereo = 'aresample=48000,aformat=channel_layouts=stereo'
    narr = p01.narrator_stem(str(voice_stage), raw['NARRATOR'])
    off = p01.NARR_LUFS - p01.lufs(raw['NARRATOR'], stereo)
    off_gen = p01.ROLE_LUFS - p01.lufs(raw['ROLE_GENEVIEVE'], stereo)
    off_ent = p01.ROLE_LUFS - p01.lufs(raw['ROLE_ENTITY'], stereo)
    a_, prm = read_wav(narr)
    ch, sr = prm
    notes = {}
    for hh, n in N.items():
        seg = a_[int(n['start'] * sr) * ch:int(n['end'] * sr) * ch]
        ln_ = len(seg) / ch / sr
        ramp(seg, prm, 0, 0.005, up=True)
        ramp(seg, prm, ln_ - 0.01, ln_, up=False)
        notes[hh] = write_wav(voice_stage / n['file'], seg, prm)

    def lane():
        return max((n for kind, n in D.tracks if kind == 'audio'), default=-1) + 1

    skip = [(n['start'], n['end']) for n in N.values()]
    media, ln = D.add_media(narr), lane()
    for x, y in T.pieces(skip):
        if y - x < 0.31:
            continue
        D.audio(media, S(x), y - x, track_name='P06 Narrator', src_start=x, mat_dur=T.duration, lane=ln)
    ln = lane()
    for hh, n in N.items():
        D.audio(D.add_media(notes[hh]), S(n['start']), n['end'] - n['start'], track_name=RED_TRACK, lane=ln,
                voice_filters=[RED_FX['capcut']], gain_db=round(RED_FX['input_lufs'] - p01.lufs(notes[hh]), 2))
    # redaction noise ("Doctor ███"): same make-up gain as the narrator
    rl = T.lines['P06-M44-019']
    rd = p01.gain_stem(str(voice_stage), raw['REDACTION'], off, f'n{off:+.2f}')
    D.audio(D.add_media(rd, name='p06/redaction/part06.REDACTION.wav'), S(rl['start_s']), rl['end_s'] - rl['start_s'],
            track_name='P06 Bôi đen', src_start=rl['start_s'], mat_dur=T.duration, lane=lane())
    # Genevieve: Lo-Fi 40, one clip per line
    gen = p01.loudnorm(raw['ROLE_GENEVIEVE'], str(voice_stage / 'voice' / f'part06.ROLE_GENEVIEVE.{p01.ROLE_LUFS:g}.st.wav'),
                       p01.ROLE_LUFS)
    media, ln = D.add_media(gen), lane()
    for l in T.doc['lines']:
        if l['role'] == 'ROLE_GENEVIEVE':
            D.audio(media, S(l['start_s']), l['end_s'] - l['start_s'], track_name=GEN_TRACK, src_start=l['start_s'],
                    mat_dur=T.duration, lane=ln, voice_filters=[REC_FX['capcut']], gain_db=REC_FX.get('clip_gain_db', 0.0))
    # entity in the log: "You are... disgusting..." from the stem; "You are..." of the M44-012 roar file
    ent = p01.loudnorm(raw['ROLE_ENTITY'], str(voice_stage / 'log' / f'part06.ROLE_ENTITY.{p01.ROLE_LUFS:g}.st.wav'),
                       p01.ROLE_LUFS + ENT_LOG_DB)
    l15 = T.lines['P06-M44-015']        # user r30: CapCut Distorted (pitch 60, timbre 40) instead of Lo-Fi
    D.audio(D.add_media(ent, name='p06/log/part06.ROLE_ENTITY.-13.5.st.wav'), S(l15['start_s']),
            l15['end_s'] - l15['start_s'], track_name=DIST_TRACK, src_start=l15['start_s'], mat_dur=T.duration,
            lane=lane(), voice_filters=[DIST_FX])
    ent_ln = lane()
    roar_ln = ent_ln + 1          # ent_ln is not used yet, so lane() would return it again
    snd_dir = stage / 'sound'
    snd_dir.mkdir(exist_ok=True)
    for i in ROARS:
        f = path(f'SFX-INTRO-TITLE-ROAR-P06-M44-{i}')
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                   capture_output=True, text=True, check=True).stdout)
        # the make-up gain would push the roar peaks over 0 dBFS: bake it with a limiter
        lim = 10 ** ((p01.TRUE_PEAK - 0.5) / 20)
        g = snd_dir / f'roar-{i}.wav'
        if not g.exists():
            subprocess.run([p01.FFMPEG, '-nostdin', '-v', 'error', '-y', '-i', f, '-af',
                            f'{stereo},volume={off_gen:.2f}dB,alimiter=limit={lim:.4f}:level=0:attack=2:release=80',
                            '-ar', '48000', '-c:a', 'pcm_s16le', str(g)], check=True)
        m = D.add_media(str(g), name=f'p06/roar/{Path(f).name}')
        x = S(T.lines[f'P06-M44-{i}']['start_s'])
        nxt = min((S(l['start_s']) for l in T.doc['lines'] if S(l['start_s']) > x and l['role'] == 'ROLE_ENTITY'),
                  default=end)
        if x + dur > nxt:
            raise HandoffError(f'P06-M44-{i}: roar runs into the next entity line')
        s0 = 0.0
        if i == '012':        # Branok's "You are..." stays a log voice (Lo-Fi only)
            D.audio(m, x, ROAR_VOICE, track_name=ENT_TRACK, mat_dur=dur, lane=ent_ln,
                    voice_filters=[REC_FX['capcut']])
            s0 = ROAR_VOICE
        D.audio(m, x + s0, dur - s0, track_name=ROAR_TRACK, src_start=s0, mat_dur=dur, lane=roar_ln,
                voice_filters=[REC_FX['capcut'], RED_FX['capcut']])
    # the poem: clean, light room echo; the closing stanza in three pieces (G3)
    poem = p01.loudnorm(raw['ROLE_ENTITY'], str(voice_stage / 'poem' / f'part06.ROLE_ENTITY.{p01.ROLE_LUFS:g}.st.wav'),
                        p01.ROLE_LUFS, POEM_ECHO)
    media, ln = D.add_media(poem, name='p06/poem/part06.ROLE_ENTITY.-13.5.st.wav'), lane()
    for l in T.doc['lines']:
        if l['line_id'].startswith('P06-M39') and l['role'] == 'ROLE_ENTITY':
            for x, y in T.pieces([], l['start_s'], l['end_s']):
                D.audio(media, S(x), y - x, track_name=POEM_TRACK, src_start=x, mat_dur=T.duration, lane=ln,
                        voice_filters=[DIST_FX])

    # ---------------- sound
    snd = stage / 'sound'
    snd.mkdir(exist_ok=True)

    lim = 10 ** ((p01.TRUE_PEAK - 0.5) / 20)

    def cut(asset, ss, length, tag, extra='', pre='', loop=False):
        """Excerpt; with an LVL entry also levelled as the review preview was, plus `off`."""
        f = snd / f'{asset}{tag}.wav'
        if not f.exists():
            chain = [stereo] + ([pre] if pre else [])
            if asset in LVL:
                target = LVL[asset][0]          # the dB after it go in the clip Volume
                chain += [f'loudnorm=I={target}:TP=-2', stereo, f'volume={off:.2f}dB',
                          f'alimiter=limit={lim:.4f}:level=0:attack=2:release=80']
            chain += [extra] if extra else []
            lp = ['-stream_loop', '-1'] if loop else []
            subprocess.run([p01.FFMPEG, '-nostdin', '-v', 'error', '-y', *lp, '-ss', f'{ss}', '-i', path(asset),
                            '-t', f'{length}', '-af', ','.join(chain), '-ar', '48000', '-c:a', 'pcm_s16le', str(f)],
                           check=True)
        return str(f)

    def put(src, at, length, track, gain, asset, tag='', extra='', loop=False, lane_=None, **kw):
        f = baked(snd, src, f'{asset}{tag}.wav', length, 0.0, extra, loop=loop)
        D.audio(D.add_media(f, name=f'p06/{asset}{tag}/{asset}.wav'), at, length, track_name=track,
                lane=lane() if lane_ is None else lane_, gain_db=round(gain, 1), **kw)

    # facility bed M37-M43, off at the Addendum B card
    bed = path('AMB-P03-M22-BED')
    n = a44
    put(bed, 0.0, n, 'P06 Nền cơ sở (M37-M43)', gain_to(bed, BED_LUFS), 'AMB-P03-M22-BED', '-m37',
        f'afade=t=in:d=1.0,afade=t=out:st={n - 0.5:.3f}:d=0.5', loop=True)
    # signal loss into "data lost"
    sig = path('SFX-P05-SIGNAL-LOSS')
    put(sig, lost - SIGNAL_LEN, SIGNAL_LEN, 'P06 Mất tín hiệu', SIGNAL_MEAN - p05.mean_db(sig, 0, 1.3) + off,
        'SFX-P05-SIGNAL-LOSS', '', 'afade=t=in:d=0.1,afade=t=out:st=0.55:d=0.05')
    # red-note sting
    sting_src = path('SFX-P03-REDNOTE')
    sting = baked(snd, sting_src, 'SFX-P03-REDNOTE.wav', STING_LEN, 0.0, f'afade=t=out:st=0.22:d={STING_LEN - 0.22:.2f}')
    D.audio(D.add_media(sting, name='p06/SFX-P03-REDNOTE.wav'), n0 - NOTE_GAP, STING_LEN, track_name='P06 Sting chữ đỏ',
            lane=lane(), gain_db=round(gain_to(sting_src, STING_LUFS), 1))
    # click, just before "Repulsive."
    ck = cut('SFX-P06-CLICK', 0, LVL['SFX-P06-CLICK'][1], '-lv', 'afade=t=out:st=0.5:d=0.2')
    put(ck, rep - 0.65, LVL['SFX-P06-CLICK'][1], 'P06 Bấm chuột', 0.0, 'SFX-P06-CLICK')
    # loop error in G1: one hit per copy, each cut to the step
    lp = cut('SFX-P06-LOOP-ERROR', 0, LVL['SFX-P06-LOOP-ERROR'][1], '-lv', loop=True)
    lm, ln, t = D.add_media(lp, name='p06/SFX-P06-LOOP-ERROR/SFX-P06-LOOP-ERROR.wav'), lane(), g0
    for k, step in enumerate(LOOP_STEPS):       # each copy restarts the error, cut to its step
        D.audio(lm, t, min(step, 1.07), track_name='P06 Lỗi lặp', src_start=1.07 * (k % 3),
                mat_dur=LVL['SFX-P06-LOOP-ERROR'][1], lane=ln, gain_db=LVL['SFX-P06-LOOP-ERROR'][2])
        t += step
    # recording beeps at <Begin Log> and <End Log>
    beep = path('SFX-REC-BEEP')
    bf = baked(snd, beep, 'SFX-REC-BEEP.wav', 0.866, 0.0)
    bm, ln = D.add_media(bf, name='p06/SFX-REC-BEEP/SFX-REC-BEEP.wav'), lane()
    for x in (begin - BEEP_LEAD, endlog):
        D.audio(bm, x, 0.866, track_name='P06 Beep bản ghi', lane=ln, gain_db=BEEP_DB)
    # the log chamber: from <Begin Log> to the end of the scream, hard cut with the black
    bx = cut('AMB-P05-BUNKER', 0, LVL['AMB-P05-BUNKER'][1], '-lv',
             'afade=t=in:d=0.15,afade=t=out:st=%.2f:d=0.15' % (LVL['AMB-P05-BUNKER'][1] - 0.15))
    n = scream_end - begin
    put(bx, begin, n, 'P06 Nền buồng giam', 0.0, 'AMB-P05-BUNKER', '-log',
        f'afade=t=in:d=1.0,afade=t=out:st={n - 0.03:.3f}:d=0.03', loop=True)
    # microphone moved closer
    mic = cut('SFX-P06-MIC', 0, LVL['SFX-P06-MIC'][1], '-lv', 'afade=t=in:d=0.05,afade=t=out:st=2.15:d=0.35')
    put(mic, Wd('P06-M44-019', 'move it closer'), LVL['SFX-P06-MIC'][1], 'P06 Micro', 0.0, 'SFX-P06-MIC')
    # scream through the dying microphone, quieter than heard (user), hard cut
    sl = LVL['SFX-P06-SCREAM'][1]
    sc = cut('SFX-P06-SCREAM', 0, sl, '-lv', f'afade=t=in:d=0.05,afade=t=out:st={sl - 0.03:.3f}:d=0.03',
             pre=SCREAM_FILTER)
    put(sc, scream_at, sl, 'P06 Tiếng thét (mic)', LVL['SFX-P06-SCREAM'][2], 'SFX-P06-SCREAM',
        voice_filters=[REC_FX['capcut']])
    # M45: the bed comes back under the notice (user Q1 A3), out at "So here, at last..."
    m0, m1 = L('P06-M45-001'), L('P06-M39-015')
    n = m1 - m0
    put(bed, m0, n, 'P06 Nền cơ sở (M45)', M45_BED_DB + off, 'AMB-P03-M22-BED', '-m45',
        f'{BED_PEAK},afade=t=in:d=1.5,afade=t=out:st={n - 1.5:.3f}:d=1.5', loop=True)
    # music: from 0:28 of the track under "So here, at last...", cut inside the pause before "true"
    mu0 = L('P06-M39-015')
    mu1 = S(G3[0][0] - 1e-6) + MUSIC_CUT
    n = mu1 - mu0
    mf = cut('MUS-P02-IMPENDING', MUSIC_FROM, round(n, 3), '-finale',
             f'{BED_PEAK},afade=t=in:d={MUSIC_FADE},afade=t=out:st={n - 0.02:.3f}:d=0.02')
    D.audio(D.add_media(mf, name='p06/MUS-P02-IMPENDING/MUS-P02-IMPENDING.wav'), mu0, n, track_name='P06 Nhạc cao trào',
            lane=lane(), gain_db=round(MUSIC_DB + off_ent, 1))
    # one hit on "hatred", left to ring out
    hit = path('SFX-P03-OVERKILL-HIT')
    put(hit, hatred, 7.9, 'P06 Hit "hatred"', HIT_DB + off_ent, 'SFX-P03-OVERKILL-HIT')

    check_placements(D, handoff, anchor, offset, offset + end)
    check_voice_fx(D, {'P06 Narrator': None, RED_TRACK: RED_FX['capcut']['name'],
                       GEN_TRACK: REC_FX['capcut']['name'], ENT_TRACK: REC_FX['capcut']['name'],
                       ROAR_TRACK: RED_FX['capcut']['name'], POEM_TRACK: DIST_FX['name'], DIST_TRACK: DIST_FX['name']})
    marks = {hh: (offset + S(n['start']), n['end'] - n['start']) for hh, n in N.items()}
    pins = dict(g1=offset + g0, hatred=offset + hatred, true=offset + true, music_cut=offset + mu1,
                card=offset + card0, offsets_db=dict(narr=round(off, 2), gen=round(off_gen, 2), ent=round(off_ent, 2)))
    if into is not None or not save:
        return dict(end=offset + end, red_notes=marks, pins=pins, draft=D)
    return D.save()
