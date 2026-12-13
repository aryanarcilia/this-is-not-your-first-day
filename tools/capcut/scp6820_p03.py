"""Append P03 (M20-M24, File 2) to the SCP-6820 draft from P03_CAPCUT_EDIT.md.

Red notes (H01-H05, user v4 2026-12-04): the narrator is cut after "rage-"
(40 ms fade), the shared sting starts 0.03 s before the cut and the red-note
line follows 0.30 s after it. The cut-away "state" / "state event" is not placed.
OVERKILL reveal (edit plan v2, user 2026-12-04): ANTIKILL card on the normal
sphere, DEPRECATED stamped across the name on "deprecated", fade to black, and
on the word "OVERKILL." a cut to the RAGE-STATE footage under PROJECT OVERKILL
with MUS-INTRO and SFX-P03-OVERKILL-HIT; a 1.8 s rest follows the word. Under
the M22 footage the low bed AMB-P03-M22-BED replaces the arc; no Witness rest.
Red-note lines sit on their own clean track: the user tries a CapCut
voice effect there; once reported it goes into character_voice_fx.json and
this builder applies it (decision (b), 2026-12-04).

Times follow line IDs (timeline_times). The only fixed seconds are word
positions measured on the voice energy, stored relative to their line and
pinned to the take they were measured on (WORD_PINS).
"""
import array, json, subprocess, wave
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont
import capcut_draft as cc
import cards
import rednote
from cards import Layer, draw_line, line_width
import scp6820_p01 as p01
import project_title
from timeline_times import Times
from timeline_guard import require_fresh, timeline_tool
from handoff_guard import HandoffError, check_placements, check_voice_fx, require_approved

EP = Path(p01.EP)
RED, BORDER, WHITE, BG = p01.RED, p01.BORDER, p01.WHITE, p01.BG
W, H = p01.W, p01.H
cards.MISSING.add("≤")
MONO = "/System/Library/Fonts/Menlo.ttc"

# Word positions measured on the voice energy (2026-12-04, timeline sha
# d2aee2d0e728), relative to a line, valid only for the take named here.
# Red notes: "rage" onset and the cut after "rage" (cut B), in seconds before the
# preceding line's speech end.
WORD_PINS = {'P03-M22-002': 1, 'P03-M22-006': 1, 'P03-M22-009': 2, 'P03-M24-008': 1, 'P03-M21-003': 2}
RED_NOTES = {   # id: (preceding line, onset before its end, cut before its end, red-note line, file)
    "H01": ("P03-M22-002", 0.56, 0.28, "P03-M22-003", "P03-H01-suffer.wav"),
    "H02": ("P03-M22-006", 0.522, 0.252, "P03-M22-007", "P03-H02-anguish.wav"),
    "H03": ("P03-M22-009", 0.652, 0.362, "P03-M22-010", "P03-H03-witness.wav"),   # t02: rage 233.13-233.41
    "H04": ("P03-M24-008", 1.116, 0.796, "P03-M24-009", "P03-H04-despair.wav"),
    "H05": (None, None, None, "P03-M24-017", "P03-H05-mutual.wav"),
}
NOTE_GAP = 0.30      # red-note line starts this long after the cut (and after the H05 sting)
CUT_FADE = 0.04
STING_LEAD = 0.03
STING_LEN = 0.37     # -23 LUFS, fade out from 0.22 s over 0.15 s
# OVERKILL reveal (P03-M21-003 t02, seconds after its speech start)
OK_LINE, OK_NEXT = 'P03-M21-003', 'P03-M21-011'
WORD_DEPRECATED = 2.53   # "deprecated" 78.97
WORD_OVERKILL = 6.98     # "OVERKILL." 83.42 (cue starts 83.19)
OVERKILL_REST = 1.8      # inserted after "OVERKILL."
BLACK_LEAD = 0.95        # the ANTIKILL card starts fading to black this long before the cut
BLACK_FADE = 0.45
FLASH = 0.12
TITLE_OUT_AFTER = 0.8    # title starts fading 0.8 s after P03-M21-011 starts, over 0.8 s
# Levels relative to the narrator (-14 LUFS), as heard in P03_overkill_review v2 X2
MUS_ONSET = 27.19        # MUS-INTRO downbeat that lands on "OVERKILL."
MUS_PRE = 1.5            # music starts 1.5 s before the downbeat, fading in 1.2 s
MUS_LU = 3.2 - 1.41      # 5 s from the downbeat, against the narrator; −15 % (×0.85) after r15 (user 2026-12-04)
MUS_DIP_DB, MUS_DUCK_DB = -6.0, -11.0
HIT_IMPACT = 2.17        # impact inside SFX-P03-OVERKILL-HIT
HIT_LU = -11.8           # whole-file integrated, against the narrator
BED_LUFS = -30.0         # AMB-P03-M22-BED under the M22 footage
GLITCH = 0.4
# Red-note voices: CapCut Glitchy (user r16 2026-12-04, character_voice_fx.json context red_note),
# each word's clip gained to the filter's input loudness (as the user set H01/H03 by hand).
_FX = json.loads((Path(p01.REPO) / 'production/character_voice_fx.json').read_text())
RED_FX = _FX['filters'][_FX['context_defaults']['red_note']]
RED_TRACK = f"P03 Chữ đỏ ({RED_FX['capcut']['name']})"

# How each file named in P03_CAPCUT_EDIT.md is made.
IMG = {
    'P03-file2.jpg': ('IMG-M20-01', {}),
    'P03-shaft.jpg': ('IMG-M04-01', {'bright': -10}),
    'P03-core.jpg': ('IMG-M04-03', {'bright': -24, 'sat': -13}),
    'P03-core-seams.jpg': ('IMG-M04-03', {'cx': 0.52, 'cy': 0.45, 'zoom': 1.3, 'bright': -22, 'sat': -13}),
    'P03-core-seams2.jpg': ('IMG-M04-03', {'cx': 0.48, 'cy': 0.55, 'zoom': 1.45, 'bright': -22, 'sat': -13}),
    'P03-core-seams2-dark.jpg': ('IMG-M04-03', {'cx': 0.48, 'cy': 0.55, 'zoom': 1.45, 'bright': -42, 'sat': -13, 'red_mult': 0.35}),
    'P03-core-bright.jpg': ('IMG-M04-03', {'zoom': 1.1, 'bright': -6, 'sat': -5}),
    'P03-core-out.jpg': ('IMG-M04-03', {'bright': -34, 'sat': -20}),
    'P03-shell.jpg': ('IMG-M16-04', {}),
    'P03-vault.jpg': ('IMG-M18-01', {'bright': -6}),
    'P03-sinks.jpg': ('IMG-M21-01', {}),
    'P03-sinks-dim.jpg': ('IMG-M21-01', {'bright': -22}),
    'P03-sink.jpg': ('IMG-INTRO-05', {'zoom': 1.14}),   # source is letterboxed
    'P03-sink-wide.jpg': ('IMG-INTRO-05', {'cx': 0.35, 'zoom': 1.2, 'bright': -8}),
    'P03-sink-b.jpg': ('IMG-INTRO-05', {'cx': 0.65, 'zoom': 1.25, 'bright': -10}),
    'P03-repair.jpg': ('IMG-M21-02', {}),
    'P03-repair-close.jpg': ('IMG-M21-02', {'cx': 0.55, 'cy': 0.45, 'zoom': 1.35}),
    'P03-datahall.jpg': ('IMG-INTRO-02', {'zoom': 1.12, 'bright': -6}),
    'P03-sectionD.jpg': ('IMG-INTRO-02', {'cx': 0.7, 'zoom': 1.3, 'bright': -8}),
    'P03-datahall-dead.jpg': ('IMG-INTRO-02', {'zoom': 1.12, 'bright': -22, 'sat': -30}),
    'P03-logs.jpg': ('IMG-M16-03', {}),
    'P03-abandon.jpg': ('IMG-M22-01', {}),
    'P03-abandon-dark.jpg': ('IMG-M22-01', {'bright': -32, 'red_mult': 0.3}),
    'P03-valve.jpg': ('IMG-M22-02', {}),
    'P03-acid.jpg': ('IMG-M22-03', {}),
    'P03-acid-close.jpg': ('IMG-M22-03', {'cx': 0.5, 'cy': 0.6, 'zoom': 1.35}),
    'P03-acid-dark.jpg': ('IMG-M22-03', {'bright': -32, 'red_mult': 0.3}),
    'P03-acid-flash.jpg': ('IMG-M22-03', {'zoom': 1.15, 'bright': 5}),
    'P03-grate.jpg': ('IMG-M19-02', {}),
    'P03-auto.jpg': ('IMG-M23-01', {}),
    'P03-noosphere.jpg': ('IMG-M04-02', {'bright': -4, 'sat': -34}),
    'P03-noosphere-red.jpg': ('IMG-M04-02', {'bright': -6, 'sat': -34}, 'specks'),
    'P03-noosphere-split.jpg': ('IMG-M04-02', {'bright': -6, 'sat': -34}, 'half'),
    'P03-noosphere-tear.jpg': ('IMG-M04-02', {'bright': -6, 'sat': -34, 'dark_circle': (960, 520, 300)}),
    'P03-noosphere-edge.jpg': ('IMG-M04-02', {'bright': -8, 'sat': -34, 'flip': True, 'dark_circle': (180, 540, 760)}),
    'P03-meeting.jpg': ('IMG-M05-01', {'bright': -10, 'sat': -70}),
    'P03-genevieve.jpg': ('IMG-M05-02', {'bright': -8}),
    'P03-memeplex.jpg': ('IMG-M23-02', {}),
    'P03-memeplex-slice.jpg': ('IMG-M23-02', {'zoom': 1.4, 'bright': -18}),
    'P03-memeplex-dark.jpg': ('IMG-M23-02', {'bright': -30}),
    'P03-scan.jpg': ('IMG-M16-01', {}),
    'P03-gears.jpg': ('IMG-M16-02', {}),
    'P03-archive.jpg': ('IMG-M11-02', {'bright': -6}),
    'P03-cables.jpg': ('IMG-M24-01', {}),
    'P03-warp.jpg': ('IMG-M24-02', {}),
}
VIDEO = {'P03-phgos-mk2.mp4': ('CLIP-M21-01', 1.0), 'P03-ragestate.mp4': ('CLIP-M22-01', 0.7)}
# Full-frame cards drawn by project_title (shared with P01 S09b).
TITLE_CARDS = {'P03-card-antikill.png', 'P03-stamp-deprecated.png', 'P03-overkill-title.png', 'P03-white.png'}
# Overlays that start at a phrase inside their beat (else: the beat start).
OVER_AT = {
    'P03-cap-delta.png': 'P03-M21-008@Extra-Universal Backup',
    'P03-cap-18weeks.png': 'P03-M21-010@The limit it gives',
    'P03-cap-class9.png': 'P03-M23-003@and that alone ranks',
    'P03-quote-lifedeath.png': 'P03-M23-010@it can be described',
    'P03-cap-inconclusive.png': 'P03-M23-019@Gears marked it',
    'P03-quote-prejudicial.png': 'P03-M24-010@they are',
}
# Screen effects that start at a phrase (else: the beat start; red notes: the cut).
FX_AT = {
    'M23-006': ('P03-M23-006@By SCP-6820-A', 0.4),
    'M24-003': ('P03-M24-003@tore it out', 0.5),
    'M24-011': ("P03-M24-011@Site One's secure database", 0.6),
    'M24-014': (None, 0.3),
}
# RAGE-STATE on screen at the red notes: CapCut text, not a picture (user r15 2026-12-04),
# so the user can restyle/animate it in CapCut; their settings are harvested back here.
RS_TEXT = {'RAGE STATE': 16, 'RAGE STATE EVENT': 14}   # text: CapCut font size
RS_ANIM = 'Typewriter'
NOTE_WORDS = {'suffer', 'anguish', 'despair', 'mutual'}   # H01, H02, H04, H05 (H03 sits in the caption)
RED_BEATS = {'M22-H01': 'H01', 'M22-H02': 'H02', 'M22-H03': 'H03', 'M24-H04': 'H04', 'M24-H05': 'H05'}


class Timing(Times):
    """Part time -> edited time: cut-away "state" removed, rest after "OVERKILL." inserted."""

    def __init__(self):
        require_fresh('SCP-6820', 3)
        store = timeline_tool.store
        registry = store.load('SCP-6820', 'episode')
        if not any(p['part'] == 'P03' and p['status'] == 'approved' for p in registry['parts']):
            raise HandoffError('P03: script not approved')
        script = store.load('SCP-6820', 'script_part', 3)
        takes = store.load('SCP-6820', 'voice_part', 3)['lines']
        cast = store.load('SCP-6820', 'voice_cast')
        pending = [l['id'] for l in script['lines']
                   if store.voice_state(l, takes.get(l['id']), cast) != 'approved']
        if pending:
            raise HandoffError('P03: voice takes not approved: ' + ', '.join(pending))
        super().__init__('SCP-6820', 3)
        changed = [k for k, tk in WORD_PINS.items() if self.lines[k]['take'] != tk]
        if changed:
            raise HandoffError(f'P03 takes changed since word positions were measured: {changed}; measure again')
        self.duration = self.doc['audio']['duration_s']
        self.notes = {}
        self.removed = []
        for h, (prev, on, cut, line, fname) in RED_NOTES.items():
            l = self.lines[line]
            e = self.line(prev, end=True) if prev else None
            onset, cut = (e - on, e - cut) if prev else (None, None)
            self.notes[h] = dict(onset=onset, cut=cut, start=l['speech_start_s'], end=l['end_s'], file=fname)
            if cut is not None:
                self.removed.append((cut, l['speech_start_s'] - NOTE_GAP))
        s0 = self.line(OK_LINE)
        self.deprecated, self.overkill = s0 + WORD_DEPRECATED, s0 + WORD_OVERKILL
        self.overkill_end = self.line(OK_LINE, end=True)
        cue_end = max(c['end_s'] for c in self.doc['subtitles'] if c['line_id'] == OK_LINE)
        x = max(cue_end, (self.overkill_end + self.line(OK_NEXT)) / 2)
        if x >= self.line(OK_NEXT):
            raise HandoffError('no gap after "OVERKILL." for the rest')
        self.inserts = [(x, OVERKILL_REST)]

    def shift(self, at):
        out = at
        for a, b in self.removed:
            out -= max(0.0, min(at, b) - a)
        return out + sum(g for x, g in self.inserts if at >= x)

    def pieces(self, skip):
        """Narrator pieces (a, b) of the unshifted part: no removed span, no red
        note (`skip`), none crossing an insert."""
        cuts = sorted([(a, b) for a, b in self.removed] + list(skip))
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
def mono(px):
    return ImageFont.truetype(MONO, px)


def blend(col, a):
    c, b = cards.hexrgb(col), cards.hexrgb(BG)
    return '#%02x%02x%02x' % tuple(round(x * a + y * (1 - a)) for x, y in zip(c, b))


def base():
    im = Image.new('RGB', (W, H), BG)
    ImageDraw.Draw(im).rectangle((60, 60, W - 61, H - 61), outline=BORDER, width=2)
    return im


ICONS = {k: f"{p01.DER}/{f}" for k, f in dict(thaum="IMG-M02-02-PNG.png", dry="IMG-M02-03-LIGHT.png",
                                               ekhi="IMG-M02-04-LIGHT.png", caut="IMG-M02-05-LIGHT.png",
                                               apo="IMG-M02-06-PNG.png", amida="IMG-M02-07-LIGHT.png",
                                               crit="IMG-M02-08-LIGHT.png").items()}
LABELS = ['CLEARANCE', 'CONTAINMENT', 'SECONDARY', 'DISRUPTION', 'RISK']
OLD = [('LEVEL 4', WHITE, None), ('THAUMIEL', WHITE, 'thaum'), ('DRYGIONI', WHITE, 'dry'),
       ('EKHI', WHITE, 'ekhi'), ('CAUTION', WHITE, 'caut')]
NEW = [('LEVEL 6', RED, None), ('THAUMIEL', WHITE, 'thaum'), ('APOLLYON', RED, 'apo'),
       ('AMIDA', RED, 'amida'), ('CRITICAL', RED, 'crit')]   # icons: user 2026-12-04
DIM = 0.28
CLASS = {   # row i: (new value?, alpha)
    'old': [(0, 1), (0, 1), (0, 1), (0, 1), (0, 1)],
    'thaumiel': [(1, DIM), (1, 1), (0, DIM), (0, DIM), (0, DIM)],
    'drygioni': [(1, DIM), (1, DIM), (0, 1), (0, DIM), (0, DIM)],
    'apollyon': [(1, DIM), (1, DIM), (1, 1), (0, DIM), (0, DIM)],
    'amida': [(1, DIM), (1, DIM), (1, DIM), (1, 1), (0, DIM)],
    'critical': [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1)],
}


def class_card(out, state):
    """Classification bar as in P01 C2: icon, red label, value; unread rows dim."""
    im = base().convert('RGBA')
    d = ImageDraw.Draw(im)
    for i, (new, a) in enumerate(CLASS[state]):
        y = 215 + i * 110
        val, col, icon = (NEW if new else OLD)[i]
        if icon:
            ic = Image.open(ICONS[icon]).convert('RGBA').resize((78, 78), Image.LANCZOS)
            ic.putalpha(ic.getchannel('A').point(lambda v: int(v * a)))
            im.alpha_composite(ic, (470 - 39, y - 39))
        draw_line(d, [(LABELS[i], blend(RED, a))], 540, y, 46, anchor='l', maxw=760)
        draw_line(d, [(val, blend(col, a))], 1350, y, 46, anchor='l', maxw=460)
    im.convert('RGB').save(out)


LIST = ['a theoretical process for large-scale localized entropy inversion;',
        'the particular physical properties of hatred;',
        'the molecular structure of hydrochloric acid;',
        'the quality of "adaptiveness";',
        'the state of being "vaguely-reptilian."']
PARA = ["...localized reality-restructuring operations which are both highly adaptive",
        "and directly prejudicial to life. Irreparable corruption of Site-01's Secure",
        "Database files regularly occurs concurrently with these adaptations."]
# the broken line: (text, monospace?) pieces with wide gaps, as the source spaces it
BROKEN = [[("When perceived at the correct angle,", False), ("SCP-6820-A", True), ("is", False)],
          [("loathsome, disgusting,", True), ("and malevolent.", False)]]


def page(out, step):
    """M24-013..016 file page. step 1: words switch type; 2: the line read;
    3: room to the right below; 4: 'It must be destroyed.' at the right edge."""
    im = base()
    d = ImageDraw.Draw(im)
    pa = 1.0 if step == 1 else 0.38
    for k, s in enumerate(PARA):
        draw_line(d, [(s, blend(WHITE, pa))], 220, 230 + k * 62, 40, anchor='l', maxw=1500)
    la = {1: 1.0, 2: 1.0, 3: 0.6, 4: 0.6}[step]
    for k, row in enumerate(BROKEN):
        x, y = 220, 450 + k * 80
        for text, is_mono in row:
            m = is_mono or step == 2
            f = mono(40) if m else cards.font(40)
            d.text((x, y - 24), text, font=f, fill=cards.hexrgb(blend(WHITE, la)))
            x += f.getlength(text) + (110 if k == 0 else 140)
    if step == 4:
        s = 'It must be destroyed.'
        f = mono(44)
        d.text((W - 200 - f.getlength(s), 690), s, font=f, fill=cards.hexrgb(WHITE))
    im.save(out)


def specks(im):
    """A few particle clusters turn red (M23-006 'partly corrupted')."""
    import random
    rnd = random.Random(6820)
    m = Image.new('L', im.size, 0)
    md = ImageDraw.Draw(m)
    for _ in range(9):
        x, y, r = rnd.randint(200, 1720), rnd.randint(150, 800), rnd.randint(50, 110)
        md.ellipse((x - r, y - r, x + r, y + r), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(30))
    lum = im.convert('L').point(lambda v: min(255, v * 5))
    from PIL import ImageChops
    m = ImageChops.multiply(m, lum)
    red = Image.new('RGB', im.size, cards.hexrgb(RED))
    return Image.composite(red, im, m.point(lambda v: int(v * 0.85)))


def half(im):
    """Right half sinks to black (alive / dead)."""
    m = Image.linear_gradient('L').rotate(-90, expand=True).resize(im.size)   # 255 left -> 0 right
    m = m.point(lambda v: 255 if v > 150 else int(v * 255 / 150))
    return Image.composite(im, Image.new('RGB', im.size, (3, 0, 1)), m)


def overlay(name, out_dir):
    L = lambda: Layer(name[:-4], 0, 1, shadow=True)
    t = {
        'P03-cap-mk2.png': lambda: L().text('PH-GOS, Mk. II', 960, 770, 46),
        'P03-cap-delta.png': lambda: L().text('EXTRA-UNIVERSAL BACKUP MECHANISM DELTA', 960, 200, 56),
        'P03-cap-further.png': lambda: L().text('Further.', 960, 470, 120),
        'P03-cap-18weeks.png': lambda: L().text([('≤ 18 WEEKS', RED)], 960, 260, 104),
        'P03-cap-caption.png': lambda: L().text([('SCP-6820, Section A in ', WHITE), ('RAGE-STATE', RED), ('.', WHITE)],
                                                 960, 770, 48),   # RAGE-STATE red (user r16)
        'P03-note-witness.png': lambda: L().text([('SCP-6820, Section A in ', WHITE), ('witness', RED, 'note')], 960, 770, 48),
        'P03-cap-footage.png': lambda: L().text([('SCP-6820, Section A in ', WHITE), ('witness', RED, 'note'),
                                                 (', recent footage.', WHITE)], 960, 770, 48),
        'P03-cap-class9.png': lambda: L().text([('CLASS 9 ', RED), ('REALITY-BENDER', WHITE)], 960, 220, 72),
        'P03-cap-inconclusive.png': lambda: L().text([('INCONCLUSIVE', RED)], 960, 220, 96).rect(
            (960 - line_width([('INCONCLUSIVE', RED)], 96) / 2 - 36, 150,
             960 + line_width([('INCONCLUSIVE', RED)], 96) / 2 + 36, 290), RED, 4),
        'P03-quote-dense.png': lambda: L().text('“an extremely dense thought”', 960, 200, 60),
        'P03-quote-lifedeath.png': lambda: L().text('“the difference between life and death”', 960, 300, 60),
        'P03-quote-predators.png': lambda: L().text('“foreign ideatic predators”', 960, 220, 66),
        'P03-quote-prejudicial.png': lambda: L().text('“directly prejudicial to life”', 960, 220, 66),
        'P03-rs-word.png': lambda: L().text([('RAGE-STATE', RED)], 960, 470, 140),
        'P03-rs-event.png': lambda: L().text([('RAGE-STATE EVENT', RED)], 960, 470, 120),
        'P03-recap-notes.png': lambda: L().text([('suffer', RED, 'note')], 1010, 330, 66, anchor='l').text(
            [('anguish', RED, 'note')], 1010, 460, 66, anchor='l').text([('witness', RED, 'note')], 1010, 590, 66, anchor='l'),
    }
    if name.startswith('P03-note-') and name not in t:
        word = name[len('P03-note-'):-4]
        return L().text([(word, RED)], 960, 470, 130).render(out_dir)
    if name == 'P03-dark-mass.png':   # dark mass at the frame edge, like P01 S20
        m = Image.new('L', (W, H), 0)
        ImageDraw.Draw(m).ellipse((-760, -200, 640, 1280), fill=235)
        m = m.filter(ImageFilter.GaussianBlur(160))
        im = Image.new('RGBA', (W, H), (3, 0, 1, 0))
        im.putalpha(m)
        p = Path(out_dir) / name
        im.save(p)
        return str(p)
    return t[name]().render(out_dir)


def make_card(name, out):
    key = name[len('P03-'):-4].removeprefix('card-')
    if key.startswith('class-'):
        class_card(out, key[len('class-'):])
    elif key == 'level':
        im = base()
        d = ImageDraw.Draw(im)
        draw_line(d, [('CLEARANCE', RED)], 960, 400, 60)
        draw_line(d, [('LEVEL 4', blend(WHITE, 0.35)), ('   →   ', WHITE), ('LEVEL 6', RED)], 960, 540, 90)
        im.save(out)
    elif key == 'overkill':
        im = base()
        d = ImageDraw.Draw(im)
        draw_line(d, [('PROJECT ANTIKILL', blend(WHITE, 0.5))], 960, 300, 72)
        draw_line(d, [('DEPRECATED', RED)], 960, 410, 56)
        d.rectangle((960 - 230, 410 - 45, 960 + 230, 410 + 45), outline=cards.hexrgb(RED), width=4)
        d.line((960, 485, 960, 585), fill=cards.hexrgb(WHITE), width=3)
        d.polygon([(960, 605), (948, 585), (972, 585)], fill=cards.hexrgb(WHITE))
        draw_line(d, [('PROJECT ', WHITE), ('OVERKILL', RED)], 960, 680, 84)
        im.save(out)
    elif key == 'recap':
        im = base()
        d = ImageDraw.Draw(im)
        for i in range(3):
            draw_line(d, [('RAGE STATE', WHITE)], 960 - 60 - line_width([('RAGE STATE', WHITE)], 70), 330 + i * 130,
                      70, anchor='l')
        im.save(out)
    elif key == 'question':
        im = base()
        draw_line(ImageDraw.Draw(im), [('1. ', RED), ('What was SCP-6820-A?', WHITE)], 960, 500, 72)
        im.save(out)
    elif key.startswith('list-'):
        n = int(key[5:])
        im = base()
        d = ImageDraw.Draw(im)
        draw_line(d, [('SCP-6820-A · MEMEPLEX', RED)], 960, 170, 58)
        draw_line(d, [('including, but not limited to:', blend(WHITE, 0.6))], 960, 240, 38)
        for i in range(n):
            draw_line(d, [(f'{i + 1}   ', RED), (LIST[i], WHITE)], 250, 330 + i * 82, 44, anchor='l', maxw=1450)
        if n == 5:
            draw_line(d, [('…', blend(WHITE, 0.6))], 250, 330 + 5 * 82, 44, anchor='l')
        im.save(out)
    elif key.startswith('page-'):
        page(out, int(key[5:]))
    else:
        raise KeyError(name)
    return out


def clip(stage, name, length, src, speed):
    """Pre-render footage to the edit's exact length: 1080p, graded, speed baked
    in (ping-pong if it must run longer than the source), 30 fps, no audio."""
    out = stage / f'{name[:-4]}.{length:.3f}.mp4'
    if out.exists():
        return str(out)
    grade = 'eq=brightness=-0.03:saturation=0.85'
    v = f'setpts=PTS/{speed},' if speed != 1.0 else ''
    fc = (f'[0:v]{v}scale=1920:1080:flags=lanczos,setsar=1,{grade},fps=30,split[f][r];'
          f'[r]reverse[b];[f][b]concat=n=2:v=1:a=0,loop=loop=-1:size=32767,trim=0:{length:.3f},setpts=PTS-STARTPTS[o]')
    subprocess.run([p01.FFMPEG, '-nostdin', '-v', 'error', '-y', '-i', src, '-filter_complex', fc, '-map', '[o]',
                    '-an', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', '-preset', 'medium', str(out)],
                   check=True)
    return str(out)


# ---------------------------------------------------------------- sound
def read_wav(path):
    w = wave.open(str(path))
    assert w.getsampwidth() == 2
    p = (w.getnchannels(), w.getframerate())
    a = array.array('h', w.readframes(w.getnframes()))
    w.close()
    return a, p


def write_wav(path, a, p):
    w = wave.open(str(path), 'wb')
    w.setnchannels(p[0]); w.setsampwidth(2); w.setframerate(p[1])
    w.writeframes(a.tobytes())
    w.close()
    return str(path)


def ramp(a, p, t0, t1, up):
    ch, sr = p
    i0, i1 = int(t0 * sr), int(t1 * sr)
    n = max(1, i1 - i0)
    for i in range(i0, i1):
        g = (i - i0) / n
        g = g if up else 1 - g
        for c in range(ch):
            k = i * ch + c
            if k < len(a):
                a[k] = int(a[k] * g)


def baked(stage, src, out, length, gain_db, extra='', loop=False):
    out = stage / out
    if not out.exists():
        pre = ['-stream_loop', '-1'] if loop else []
        af = f'aresample=48000,aformat=channel_layouts=stereo,volume={gain_db:.2f}dB' + (',' + extra if extra else '')
        subprocess.run([p01.FFMPEG, '-nostdin', '-v', 'error', '-y', *pre, '-i', src, '-t', f'{length:.3f}',
                        '-af', af, '-ar', '48000', '-c:a', 'pcm_s16le', str(out)], check=True)
    return str(out)


def gain_to(src, target, chain='aresample=48000,aformat=channel_layouts=stereo'):
    return target - p01.lufs(src, chain)


def build(name, stage, into=None, offset=0, timing=None, handoff=None):
    if handoff is None:
        handoff = require_approved(EP / 'P03_CAPCUT_EDIT.md')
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

    N = T.notes
    S = T.shift
    anchors = {'START': offset, 'END': offset + end}

    def anchor(key):
        if key in anchors:
            return anchors[key]
        if key.endswith(':end'):
            return offset + S(T.line(key[:-4], end=True))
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
            tmp = p01.prep(str(stage), '_' + fname, path(asset), **kw)
            im = Image.open(tmp).convert('RGB')
            im = {'specks': specks, 'half': half}[post[0]](im)
            im.save(out, quality=93)
            return str(out)
        if fname in TITLE_CARDS:
            sphere = path('IMG-M04-03')
            if fname == 'P03-card-antikill.png':
                return project_title.antikill_card(sphere, str(out))
            if fname == 'P03-stamp-deprecated.png':
                return project_title.antikill_card(sphere, str(out), stamped=True)
            if fname == 'P03-overkill-title.png':
                return project_title.overkill_overlay(str(out))
            Image.new('RGB', (W, H), '#FFFFFF').save(out)
            return str(out)
        if fname == 'P03-black.png':
            Image.new('RGB', (W, H), '#000000').save(out)
            return str(out)
        if fname.startswith(('P03-card-', 'P03-page-')):
            return make_card(fname, str(out))
        return overlay(fname, str(stage))

    def red_span(h, fname):
        """Red-note overlays: the word RAGE-STATE from 'rage' to the cut, then the note."""
        n = N[h]
        if h == 'H05':
            return None
        if fname in ('P03-rs-word.png', 'P03-rs-event.png') or fname in RS_TEXT:
            return S(n['onset']), S(n['cut'])
        if fname == 'P03-cap-caption.png':
            return None, S(n['cut'])
        if fname.startswith('P03-note-'):
            return S(n['cut']), None
        return None

    # A clip named in consecutive beats plays once, continuously, across them.
    runs, open_ = [], {}
    for row in handoff:
        names = {item.partition(':')[2] for item in map(str.strip, row['Visual'].split(';'))} & set(VIDEO)
        a, b = local(row['From']), local(row['To'])
        if row['Beat'] == 'M21-003c':
            a = S(T.overkill)                       # the cut lands on the word, not the cue
        for fname in list(open_):
            if fname not in names:
                runs.append((fname, *open_.pop(fname)))
        for fname in names:
            x, _ = open_.get(fname, (a, b))
            open_[fname] = (x, b)
    runs += [(f, x, y) for f, (x, y) in open_.items()]
    longest = {}
    for fname, a, b in runs:
        longest[fname] = max(longest.get(fname, 0.0), b - a)
    media = {f: D.add_media(make(f, n), name=f) for f, n in longest.items()}   # one file per clip
    for fname, a, b in runs:                                                  # each run from its start
        D.video(media[fname], a, b, lane=0, fade_out=0.5 if fname == 'P03-ragestate.mp4' else 0.0)

    for row in handoff:
        a, b = local(row['From']), local(row['To'])
        beat = row['Beat']
        h = RED_BEATS.get(beat)
        cue = row['VFX'] + ' ' + row['Purpose']
        motion = next((m for m in ('Zoom In', 'Zoom Out', 'Pan Left', 'Pan Right') if m in cue), None)
        fade = 0.35 if 'Fade 0,35' in row['VFX'] else 0.0
        for item in map(str.strip, row['Visual'].split(';')):
            kind, _, fname = item.partition(':')
            if kind == 'text' and fname in NOTE_WORDS:   # red note as CapCut text (user 2026-12-13)
                n = N[h]
                rednote.place(D, fname, a if h == 'H05' else max(a, S(n['cut'])), b)
                continue
            if kind == 'text':   # CapCut text layer (user r15: editable, animated, no hyphen)
                x, y = red_span(h, fname) if h else (a, b)
                D.text([(fname, RED)], x, y, x=960, y=470, size=RS_TEXT[fname], anim=RS_ANIM)
                continue
            if fname in VIDEO or (beat == 'M21-003' and fname in TITLE_CARDS):
                continue
            if beat == 'M21-003c' and fname in TITLE_CARDS:
                continue
            media = D.add_media(make(fname))
            if kind == 'over':
                x, y = a, b
                if fname in OVER_AT:
                    x = local(OVER_AT[fname])
                span = red_span(h, fname) if h else None
                if span:
                    x = a if span[0] is None else max(a, span[0])
                    y = b if span[1] is None else min(b, span[1])
                instant = fname.startswith(('P03-note-', 'P03-rs-')) or fname == 'P03-cap-footage.png'
                D.photo(media, x, y, kind='over', fade_in=0.0 if instant else 0.35)
            else:
                still = fname.startswith(('P03-card-', 'P03-page-')) or fname == 'P03-black.png'
                kf = None
                if fname == 'P03-sinks-dim.jpg':          # lights die over the last 2 s
                    kf = {'KFTypeAlpha': [(max(0.0, b - a - 2.0), 1.0), (b - a, 0.35)]}
                elif fname == 'P03-datahall-dead.jpg':    # lights die across the beat
                    kf = {'KFTypeAlpha': [(0.0, 1.0), (b - a, 0.3)]}
                D.photo(media, a, b, lane=0, motion=None if (still or kf) else motion,
                        fade_in=fade, fade_out=fade if fname == 'P03-card-question.png' else 0.0, kf=kf)
        if beat == 'M21-003':   # ANTIKILL card -> DEPRECATED -> black, up to the word "OVERKILL."
            cut, blk = S(T.overkill), S(T.overkill) - BLACK_LEAD
            card = D.add_media(make('P03-card-antikill.png'))
            stamp = D.add_media(make('P03-stamp-deprecated.png'))
            D.photo(card, a, cut, lane=0, kf={'KFTypeAlpha': [(0.0, 0.0), (0.6, 1.0), (blk - a, 1.0),
                                                              (blk - a + BLACK_FADE, 0.0)]})
            x = S(T.deprecated)
            D.photo(stamp, x, cut, kind='over', kf={'KFTypeAlpha': [(0.0, 1.0), (blk - x, 1.0),
                                                                    (blk - x + BLACK_FADE, 0.0)]})
        if beat == 'M21-003c':  # PROJECT OVERKILL over the footage, white flash on the cut
            cut = S(T.overkill)
            t_out = S(T.line(OK_NEXT)) + TITLE_OUT_AFTER
            D.photo(D.add_media(make('P03-overkill-title.png')), cut, t_out + 0.8, kind='over', fade_out=0.8,
                    kf={'KFTypeScaleX': [(0.0, 1.06), (0.25, 1.0)]})
            D.photo(D.add_media(make('P03-white.png')), cut, cut + FLASH, kind='over',
                    kf={'KFTypeAlpha': [(0.0, 1.0), (FLASH, 0.0)]})
        if beat == 'M22-012':   # the three notes appear beside RAGE-STATE as the voice says so
            x = local('P03-M22-012@And each time, beside it')
            D.photo(D.add_media(overlay('P03-recap-notes.png', str(stage))), x, b, kind='over', fade_in=0.35)
        for item in map(str.strip, row['VFX'].split(';')):
            if not item.startswith('fx:'):
                continue
            fx = item[3:]
            if fx == 'Fade Out':
                D.effect('Fade Out', end - 0.8, end)
            elif h == 'H05':
                x = S(N['H05']['start']) - NOTE_GAP
                D.effect(fx, x, x + GLITCH)
            elif h:
                D.effect(fx, S(N[h]['cut']), S(N[h]['cut']) + GLITCH)
            elif beat in FX_AT:
                at, dur = FX_AT[beat]
                x = local(at) if at else a
                D.effect(fx, x, x + dur)
            else:
                D.effect(fx, a, a + GLITCH)

    # ---------------- voice
    voice_dir = EP / 'voice/assembled/stems/part03'
    voice_stage = stage / T.doc['audio']['sha256'][:12]
    (voice_stage / 'cut').mkdir(parents=True, exist_ok=True)
    narr_norm = p01.narrator_stem(str(voice_stage), str(voice_dir / 'part03.NARRATOR.wav'))
    a_, prm = read_wav(narr_norm)
    for n in N.values():
        if n['cut'] is not None:
            ramp(a_, prm, n['cut'] - CUT_FADE, n['cut'], up=False)
    narr_cut = write_wav(voice_stage / 'cut' / Path(narr_norm).name, a_, prm)
    a_, prm = read_wav(narr_norm)
    ch, sr = prm
    notes = {}
    for h, n in N.items():
        seg = a_[int(n['start'] * sr) * ch:int(n['end'] * sr) * ch]
        L = len(seg) / ch / sr
        ramp(seg, prm, 0, 0.005, up=True)
        ramp(seg, prm, L - 0.01, L, up=False)
        notes[h] = write_wav(voice_stage / n['file'], seg, prm)

    def lane():
        return max((n for kind, n in D.tracks if kind == 'audio'), default=-1) + 1

    skip = [(n['start'], n['end']) for n in N.values()]
    media, ln = D.add_media(narr_cut), lane()
    for a, b in T.pieces(skip):
        if b - a < 0.31:   # the silent 0.30 s before a red note: nothing to place
            continue
        D.audio(media, S(a), b - a, track_name='P03 Narrator', src_start=a, mat_dur=T.duration, lane=ln)
    ln = lane()
    for h, n in N.items():
        D.audio(D.add_media(notes[h]), S(n['start']), n['end'] - n['start'], track_name=RED_TRACK, lane=ln,
                voice_filters=[RED_FX['capcut']], gain_db=round(RED_FX['input_lufs'] - p01.lufs(notes[h]), 2))

    # ---------------- sound (levels as heard in v3/v4)
    snd = stage / 'sound'
    snd.mkdir(exist_ok=True)
    sting_src = path('SFX-P03-REDNOTE')
    sting = baked(snd, sting_src, 'SFX-P03-REDNOTE.wav', STING_LEN, gain_to(sting_src, -23.0),
                  f'afade=t=out:st=0.22:d={STING_LEN - 0.22:.2f}')
    sm, ln = D.add_media(sting), lane()
    for h, n in N.items():
        x = S(n['cut']) - STING_LEAD if n['cut'] is not None else S(n['start']) - NOTE_GAP
        D.audio(sm, x, STING_LEN, track_name='P03 Sting chữ đỏ', lane=ln)

    al_a, al_b = S(T.line('P03-M22-002')), S(N['H01']['cut'])
    al_src = path('SFX-P03-ALARM')
    alarm = baked(snd, al_src, 'SFX-P03-ALARM.wav', al_b - al_a,
                  gain_to(al_src, -38.0, f'atrim=0:{al_b - al_a:.3f},aresample=48000,aformat=channel_layouts=stereo'),
                  f'afade=t=in:d=0.6,afade=t=out:st={al_b - al_a - 1.0:.3f}:d=1.0')
    D.audio(D.add_media(alarm), al_a, al_b - al_a, track_name='P03 Báo động xa', lane=lane())

    # M22: low bed under the RAGE-STATE footage (C14, replaces the arc; user 2026-12-04)
    bd_a, bd_b = S(T.line('P03-M22-009')), S(T.line('P03-M22-012'))
    bd_src = path('AMB-P03-M22-BED')
    bd = baked(snd, bd_src, 'AMB-P03-M22-BED.wav', bd_b - bd_a, gain_to(bd_src, BED_LUFS),
               f'afade=t=in:d=1,afade=t=out:st={bd_b - bd_a - 1.0:.3f}:d=1.0', loop=True)
    D.audio(D.add_media(bd), bd_a, bd_b - bd_a, track_name='P03 Nền trầm (RAGE-STATE)', lane=lane())

    # OVERKILL: MUS-INTRO downbeat on the word, dip under it, duck under M21-011 (X2)
    cut = S(T.overkill)
    mu_a = cut - MUS_PRE
    mu_b = S(T.lines[OK_NEXT]['end_s']) + 0.3
    mu_src = path('MUS-INTRO')
    win = f'atrim={MUS_ONSET:.3f}:{MUS_ONSET + 5:.3f},aresample=48000,aformat=channel_layouts=stereo'
    g = gain_to(mu_src, p01.NARR_LUFS + MUS_LU, win)
    d0, d1, du = cut - mu_a, S(T.overkill_end) - mu_a, S(T.line(OK_NEXT)) - mu_a
    dip, duck = 10 ** (MUS_DIP_DB / 20), 10 ** (MUS_DUCK_DB / 20)
    env = (f"volume='if(lt(t,{du:.3f}),1,if(lt(t,{du + 0.5:.3f}),1-{1 - duck:.4f}*(t-{du:.3f})/0.5,{duck:.4f}))"
           f"*if(between(t,{d0:.3f},{d1:.3f}),{dip:.4f},if(between(t,{d1:.3f},{d1 + 0.35:.3f}),"
           f"{dip:.4f}+{1 - dip:.4f}*(t-{d1:.3f})/0.35,1))':eval=frame,"
           f"afade=t=in:d=1.2,afade=t=out:st={mu_b - mu_a - 1.2:.3f}:d=1.2,"
           f"alimiter=limit=0.63:level=0")   # -4 dBFS peaks: music + narrator stay under true-peak -1.5
    mus = baked(snd, mu_src, 'MUS-INTRO-overkill.wav', mu_b - mu_a, g,
                f'atrim=start={MUS_ONSET - MUS_PRE:.3f},asetpts=PTS-STARTPTS,' + env)
    D.audio(D.add_media(mus), mu_a, mu_b - mu_a, track_name='P03 Nhạc OVERKILL', lane=lane())
    hit_src = path('SFX-P03-OVERKILL-HIT')
    hit = baked(snd, hit_src, 'SFX-P03-OVERKILL-HIT.wav', 7.9, gain_to(hit_src, p01.NARR_LUFS + HIT_LU))
    hw = wave.open(hit); hdur = hw.getnframes() / hw.getframerate(); hw.close()
    D.audio(D.add_media(hit), cut - HIT_IMPACT, hdur, track_name='P03 Hit OVERKILL', lane=lane())

    m_a, m_b = S(T.line('P03-M21-001')), S(T.line('P03-M24-013'))
    m_src = path('AMB-P03-MACHINE')
    bed = baked(snd, m_src, 'AMB-P03-MACHINE.wav', m_b - m_a, gain_to(m_src, -42.0),
                f'afade=t=in:d=2,afade=t=out:st={m_b - m_a - 1.0:.3f}:d=1.0', loop=True)
    D.audio(D.add_media(bed), m_a, m_b - m_a, track_name='P03 Nền máy', lane=lane())

    check_placements(D, handoff, anchor, offset, offset + end)
    check_voice_fx(D, {'P03 Narrator': None, RED_TRACK: RED_FX['capcut']['name']})
    marks = {h: (offset + S(n['start']), n['end'] - n['start']) for h, n in N.items()}
    return dict(end=offset + end, red_notes=marks) if into is not None else D.save()
