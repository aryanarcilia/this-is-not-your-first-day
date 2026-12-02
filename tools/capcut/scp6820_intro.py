"""Build the SCP-6820 opening (ADMONITION ident + P00 + INTRO) as a CapCut draft.

Plan: production/SCP-6820/INTRO_v2.md (heartbeat map = user-approved bed B2,
2026-12-02). Usage (CapCut is quit automatically, Cmd+Q style):

  FFMPEG=... python3 tools/capcut/scp6820_intro.py --name SCP-6820-INTRO-TEST [--stage DIR]

Missing pieces are left out and listed in the result, never faked:
  - P00 narration (production/SCP-6820/voice/.../P00*.wav): skipped -> P = 0
  - music (assets/music/found/MUS-INTRO.*): skipped
  - section images H/G/D/E/F/B: IMG-INTRO-01..05 (generated, user kept 2026-12-02)
"""
import argparse, glob, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capcut_draft as cc
import timeline_guard
from cards import Layer
import scp6820_p01 as p01
from scp6820_p01 import prep, solid, EP, FOUND, GEN

SFX = os.path.join(EP, "assets/sfx/found")
SDER = os.path.join(EP, "assets/sfx/derived")
RED, ALT, OFF, GREY = "#C72E33", "#941618", "#E8DCDD", "#C9CED1"

# ---- global opening (seconds on the video timeline)
IDENT_HIT = 0.75          # main hit inside SFX-INTRO-IDENT (Mixkit 488)
IDENT_END = 8.2
P00_AT = 8.7
GAP_BEFORE_INTRO = 2.0
INTRO_LEN = 47.4          # roar (6 s) after the C59 tail; A2 (user 2026-12-02): +3.4 s

# ---- INTRO local beat map (user-approved bed B2): (time, slot image key, label)
BEATS = [(5.0, "H1", "SECTION H"), (8.2, "H2", None), (11.4, "G1", "SECTION G"),
         (13.8, "D1", "SECTION D"), (16.2, "E1", "SECTION E"), (18.6, "F1", "SECTION F"),
         (20.6, "B1", "SECTION B"), (22.2, "B2", None), (23.6, "X1", None), (24.8, "E2", None),
         (25.8, "F2", None), (26.6, "G2", None), (27.3, "H3", None), (27.9, "B3", None),
         (28.4, "X2", None)]
HINGE = (28.8, 31.0)
# A2 (user 2026-12-02): music cut at TITLE_AT, Mixkit #561 sweep (full 8.59 s) slams with the title,
# roar when its tail has died. Old: riser #790 35.0-36.97, music cut 36.97, roar 37.6.
HERO_AT, WHOOSH_AT, TITLE_AT, HIT_AT = 31.0, 33.85, 35.0, 41.0
SWEEP_LEN = 8.586       # SFX-INTRO-TITLE-RISE2, used whole

# slot crops: (key) -> (source, cx, cy, zoom, red_mult). Cluster red: 0.15 / 0.30 / 0.45
# IMG-INTRO-01..05 (user kept 2026-12-02) have black bars baked in (picture only in
# ~0.09-0.89 of the height): keep every crop inside that band, letterbox + 1.08 push included.
GI = lambda n: os.path.join(GEN, f"IMG-INTRO-0{n}-a02.png")
H_, G_, E_, F_, B_ = (GI(n) for n in range(1, 6))
CH = os.path.join(GEN, "IMG-M04-01-a01.jpg")      # P01 underground chamber (kept)
W01 = os.path.join(FOUND, "IMG-M04-03.jpg")       # wiki ballnew.jpg (syuzhet, CC BY-SA 3.0)
CROPS = {
    "H1": (H_, 0.50, 0.50, 1.0, 0.15), "H2": (H_, 0.74, 0.36, 1.9, 0.15),
    "G1": (G_, 0.50, 0.48, 1.0, 0.15), "D1": (G_, 0.30, 0.45, 2.0, 0.15),
    "E1": (E_, 0.50, 0.49, 1.0, 0.30), "F1": (F_, 0.50, 0.50, 1.0, 0.30),
    "B1": (B_, 0.50, 0.50, 1.0, 0.30), "B2": (B_, 0.55, 0.28, 2.4, 0.30),
    "X1": (CH, 0.30, 0.82, 1.5, 0.45), "E2": (E_, 0.80, 0.50, 2.2, 0.45),
    "F2": (F_, 0.50, 0.30, 2.0, 0.45), "G2": (G_, 0.74, 0.50, 2.4, 0.45),
    "H3": (H_, 0.50, 0.45, 2.4, 0.45), "B3": (B_, 0.20, 0.55, 2.2, 0.45),
    "X2": (CH, 0.50, 0.90, 2.2, 0.45),
    "A":  (W01, 0.50, 0.50, 1.0, 0.12),
}


P00_GAP = 0.5             # pause between P00 lines (timeline edit, not TTS text)


def p00_clip(stage):
    """P00 narrator stem from tools/timeline (same workflow as P01), levelled like the
    P01 narrator (-14 LUFS). None until the timeline for part 0 is built."""
    raw = os.path.join(EP, "voice/assembled/stems/part00/part00.NARRATOR.wav")
    return p01.narrator_stem(stage, raw) if os.path.exists(raw) else None


# cinematic look (user 2026-12-02): desaturate, crush, red shadows, vignette; baked per image
def cine(stage, out, src, cx, cy, zoom, red):
    from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter
    p = os.path.join(stage, out)
    if os.path.exists(p):
        return p
    im = p01.cover(Image.open(src).convert("RGB"), cx, cy, zoom)
    im = ImageEnhance.Color(im).enhance(0.45)
    im = ImageEnhance.Contrast(im).enhance(1.25)
    im = ImageEnhance.Brightness(im).enhance(0.78)
    tint = ImageChops.multiply(im, Image.new("RGB", im.size, (0xC7, 0x2E, 0x33)))
    lum = im.convert("L").point(lambda v: 255 - v)            # tint the shadows more than highlights
    im = Image.composite(tint, im, lum.point(lambda v: int(v * red)))
    im = Image.blend(im, ImageChops.multiply(im, Image.new("RGB", im.size, (0xC7, 0x2E, 0x33))), red * 0.6)
    vg = Image.new("L", im.size, 0)
    ImageDraw.Draw(vg).ellipse((-260, -200, im.width + 260, im.height + 200), fill=255)
    vg = vg.filter(ImageFilter.GaussianBlur(220))
    im = Image.composite(im, Image.new("RGB", im.size, (4, 0, 1)), vg)
    im.save(p, quality=93)
    return p


def letterbox(stage):
    from PIL import Image, ImageDraw
    p = os.path.join(stage, "letterbox.png")
    if not os.path.exists(p):
        im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 1919, 131), fill=(0, 0, 0, 255))
        d.rectangle((0, 948, 1919, 1079), fill=(0, 0, 0, 255))
        im.save(p)
    return p


SHAKE = [(0.00, 0.0, 0.0), (0.04, 0.035, -0.03), (0.09, -0.03, 0.025), (0.15, 0.022, -0.016),
         (0.22, -0.012, 0.01), (0.32, 0.005, -0.004), (0.42, 0.0, 0.0)]   # heavy-impact jolt


def motion_kf(dur, push_in, shake):
    """Slow push in/out (scale 1.08 <-> 1.14, never shows edges while shaking) + optional jolt."""
    a, b = (1.08, 1.14) if push_in else (1.14, 1.08)
    k = {"KFTypeScaleX": [(0, a), (dur, b)]}
    if shake:
        k["KFTypePositionX"] = [(t, x) for t, x, _ in SHAKE if t < dur]
        k["KFTypePositionY"] = [(t, y) for t, _, y in SHAKE if t < dur]
    return k


def logo_card(stage):
    """1920x1080 near-black card with the light SCP logo (620 px), dimmed, faint red glow."""
    from PIL import Image, ImageFilter
    p = os.path.join(stage, "P00-logo-card.png")
    if os.path.exists(p):
        return p
    bg = Image.new("RGBA", (1920, 1080), (6, 0, 1, 255))
    lg = Image.open(os.path.join(EP, "assets/visuals/derived/IMG-P00-SCP-LOGO-LIGHT.png")).convert("RGBA").resize((620, 620), Image.LANCZOS)
    glow = Image.new("RGBA", lg.size, (0x94, 0x16, 0x18, 0))
    glow.putalpha(lg.getchannel("A").filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.6)))
    lg.putalpha(lg.getchannel("A").point(lambda v: int(v * 0.55)))
    for im in (glow, lg):
        bg.alpha_composite(im, (650, 230))
    bg.convert("RGB").save(p)
    return p


def music_file():
    c = sorted(glob.glob(os.path.join(EP, "assets/music/found/MUS-INTRO.*")))
    return c[0] if c else None


def build(name, stage, into=None):
    """into: an existing cc.Draft to fill (not saved here; returns the INTRO end time)."""
    timeline_guard.require_fresh("SCP-6820", 0)   # stale voice/SRT -> stop
    os.makedirs(stage, exist_ok=True)
    D = into if into is not None else cc.Draft(name)
    M = lambda p: D.add_media(p)
    missing = []

    p00 = p00_clip(stage)
    P = p01.wave.open(p00).getnframes() / p01.wave.open(p00).getframerate() if p00 else 0.0
    if not p00:
        missing.append("P00 narration (not rendered): P = 0, INTRO follows the ident directly")
    T0 = (P00_AT + P if p00 else IDENT_END) + GAP_BEFORE_INTRO
    END = T0 + INTRO_LEN

    # ---- main picture track (contiguous)
    black = M(solid(stage, "black.png", (0, 0, 0)))
    nearblack = M(solid(stage, "near-black.png", (6, 0, 1)))
    RED_STEP = {0.15: 0.60, 0.30: 0.80, 0.45: 1.00, 0.12: 0.45}   # red = series colour (user 2026-12-02)           # cluster -> shadow tint strength
    img = {k: M(cine(stage, f"INTRO-cine4-{k}.jpg", s, cx, cy, z, RED_STEP[r])) for k, (s, cx, cy, z, r) in CROPS.items()}
    D.photo(black, 0.0, T0 + 5.0, kind="main", lane=0)          # ident, P00, gap, NOTICE card on black
    for i, (at, key, label) in enumerate(BEATS):
        nxt = BEATS[i + 1][0] if i + 1 < len(BEATS) else HINGE[0]
        D.photo(img[key], T0 + at, T0 + nxt, kind="main", lane=0,
                kf=motion_kf(nxt - at, i % 2 == 0, shake=bool(label)))
    D.photo(black, T0 + HINGE[0], T0 + HERO_AT, kind="main", lane=0)
    D.photo(img["A"], T0 + HERO_AT, T0 + TITLE_AT, kind="main", lane=0, kf=motion_kf(TITLE_AT - HERO_AT, True, True))
    D.photo(nearblack, T0 + TITLE_AT, T0 + HIT_AT, kind="main", lane=0)
    D.photo(black, T0 + HIT_AT, END, kind="main", lane=0)
    # film grain + 2.39:1 bars over the picture part of the INTRO
    D.effect("Noise", T0 + 5.0, T0 + TITLE_AT)
    D.effect("Red Alarm Flash", T0 + HERO_AT, T0 + TITLE_AT)
    D.photo(M(letterbox(stage)), T0 + 5.0, T0 + TITLE_AT, kind="over")

    # ---- P00 background (user 2026-12-02): SCP logo, slow zoom + CapCut "Noise" grain
    if p00:
        logo = M(logo_card(stage))
        a, b = P00_AT - 0.3, P00_AT + P + 0.6
        D.photo(logo, a, b, kind="over", motion="Zoom In", fade_in=1.2, fade_out=1.0)
        D.effect("Noise", a, b)

    # ---- text cards as exact PNG layers
    L = []
    lay = lambda n, a, b, **k: (L.append(Layer(n, a, b, **k)), L[-1])[1]
    lay("ident", IDENT_HIT, 7.8, fade_in=0.15, fade_out=1.0).text(
        [("A D M O N I T I O N", RED)], 960, 520, 120).line((700, 600, 1220, 600), ALT, 2)
    n = lay("notice", T0 + 0.3, T0 + 4.8, fade_in=0.3, fade_out=0.3)
    n.text([("NOTICE", RED)], 960, 440, 56).text([("Documents received from another timeline.", OFF)], 960, 530, 46)
    n.text([("Distributed as a warning.", OFF)], 960, 600, 46)
    labs = []   # big centred section stamps, slammed in on the beat (scale punch + jolt)
    for i, (at, key, label) in enumerate(BEATS):
        if label:
            nxt = BEATS[i + 1][0] if i + 1 < len(BEATS) else HINGE[0]
            labs.append(Layer(f"lab-{label[-1]}", T0 + at, T0 + nxt, fade_out=0.25, shadow=True).text(
                [(" ".join(label.replace("SECTION ", "SECTION_")).replace("_", "   "), GREY)], 960, 800, 128))
    labs.append(Layer("lab-A", T0 + HERO_AT, T0 + HERO_AT + 2.4, fade_out=0.4, shadow=True).text(
        [(" ".join("SECTION_A").replace("_", "   "), GREY)], 960, 800, 128))
    tt = lay("title", T0 + TITLE_AT, T0 + HIT_AT, fade_in=0.0)
    tt.text([("SCP-6820", GREY)], 960, 480, 168).text([("TERMINATION ATTEMPT", RED)], 960, 620, 74)
    ldir = os.path.join(stage, "layers")
    os.makedirs(ldir, exist_ok=True)
    for x in L:
        D.photo(M(x.render(ldir)), x.start, x.end, kind="over", alpha=x.alpha, fade_in=x.fade_in, fade_out=x.fade_out)
    PUNCH = [(0.0, 1.55), (0.10, 0.96), (0.17, 1.02), (0.24, 1.0)]
    for x in labs:
        d = x.end - x.start
        k = {"KFTypeScaleX": [(t, v) for t, v in PUNCH] + [(d, 1.04)],
             "KFTypePositionX": [(t, px) for t, px, _ in SHAKE], "KFTypePositionY": [(t, py) for t, _, py in SHAKE]}
        D.photo(M(x.render(ldir)), x.start, x.end, kind="over", fade_out=x.fade_out, kf=k)

    # ---- P00 subtitles: same style as P01 parts (size 5, y 930, black stroke)
    if p00 and p01.BURN_SUBS:
        for a, b, txt in p01.srt(os.path.join(EP, "subtitles/part00.en.srt")):
            D.text(txt, P00_AT + a, P00_AT + b, x=960, y=930, size=5, kind="sub", anim=None, stroke=True, lane=0)

    # ---- audio (each cue on its own named track)
    def aud(path, at, dur, track, src=0.0, gain=0.0, mat_dur=None):
        D.audio(M(path), at, dur, track_name=track, src_start=src, lane=len([k for k in D.tracks if k[0] == "audio"]),
                gain_db=gain, mat_dur=mat_dur)
    aud(os.path.join(SFX, "SFX-INTRO-IDENT.wav"), 0.0, 8.1, "IDENT sting", gain=-3)
    if p00:
        aud(p00, P00_AT, P, "NARRATOR P00")
    aud(os.path.join(SDER, "SFX-INTRO-HEARTBEAT.wav"), T0, 33.85, "HEARTBEAT (B2)", gain=-2)
    aud(os.path.join(SFX, "SFX-INTRO-WHOOSH.wav"), T0 + WHOOSH_AT, 1.2, "WHOOSH", gain=-6)
    aud(os.path.join(SFX, "SFX-INTRO-TITLE-RISE2.wav"), T0 + TITLE_AT, SWEEP_LEN, "TITLE sweep (Mixkit 561, full)", gain=-4)
    # title cut = monster roar, an easter egg for SCP readers (user 2026-12-02; EPISODE_BRIEF exception)
    aud(os.path.join(SFX, "SFX-INTRO-TITLE-ROAR.wav"), T0 + HIT_AT, 6.0, "TITLE roar (Wild beast roar echo)", gain=-3)
    mus = os.path.join(EP, "assets/music/derived/MUS-INTRO-EDIT.wav")   # build + climax, INTRO-local 0-41 s
    if os.path.exists(mus):
        aud(mus, T0, TITLE_AT, "MUSIC (Final Boss, Myuu)", mat_dur=41.0)   # cut at the title (A2)
    else:
        missing.append("music MUS-INTRO-EDIT (user to find MUS-INTRO; brief INTRO_v2 §6)")
    if into is not None:
        return dict(T0=T0, end=END, P=P, missing=missing)
    r = D.save()
    r.update(T0=T0, end=END, P=P, missing=missing)
    return r


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", default="SCP-6820-INTRO-TEST")
    ap.add_argument("--stage", default=os.path.expanduser(
        "~/Movies/CapCut/User Data/Projects/draft-staging/SCP-6820-INTRO"))
    a = ap.parse_args()
    print(build(a.name, a.stage))
