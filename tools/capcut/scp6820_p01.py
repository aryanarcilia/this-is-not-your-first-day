"""Build the SCP-6820 P01 CapCut draft from production/SCP-6820/P01_CAPCUT_EDIT.md.

Usage (CapCut closed):  python3 tools/capcut/scp6820_p01.py [--name SCP-6820-P01] [--dry]

Prepared images (16:9 crop, grade, flips, baked overlays) are written to a
staging folder and copied into the draft's media/ folder. Repo assets are never
modified. L2 is NOT added (user picks it while editing).
"""
import argparse, json, os, re, shutil, subprocess, sys, wave
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capcut_draft as cc
import timeline_guard
from timeline_times import Times
from cards import Layer
import project_title

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EP = os.path.join(REPO, "production", "SCP-6820")
FOUND = os.path.join(EP, "assets/visuals/found")
GEN = os.path.join(EP, "assets/visuals/generated")
DER = os.path.join(EP, "assets/visuals/derived")
RED, BORDER, WHITE, BG = "#C72E33", "#941618", "#C9CED1", "#060001"
W, H = 1920, 1080


# Recording-start pause (user, 2026-12-01): narration ends 06:15.70, then
# 1 s silence, a beep slot, 1 s silence, then the meeting transcript. Every
# time >= SHIFT_AT moves later by SHIFT. The WAV/SRT stay as rendered.
# Hand-set times below were written against the P01 timeline of 2026-11-30
# (scp6820_p01_ref_timeline.json). remap() carries them onto the current
# timeline when takes change (e.g. the Placeholder rename, 2026-12-02): inside a
# line it interpolates between the line's old and new start/end; in a gap it
# keeps the distance from the previous line's end.
_REF = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "scp6820_p01_ref_timeline.json")))["lines"]
_NOW = {l["line_id"]: l for l in json.load(open(os.path.join(EP, "data/timeline/part01.json")))["lines"]}
_ANCH = [(r["start_s"], r["end_s"], _NOW[r["line_id"]]["start_s"], _NOW[r["line_id"]]["end_s"])
         for r in _REF if r["line_id"] in _NOW]


def remap(x):
    """Seconds on the 2026-11-30 P01 timeline -> seconds on the current one."""
    prev = None
    for os_, oe, ns, ne in _ANCH:
        if x < os_:
            break
        if x <= oe:
            return ns + (x - os_) * ((ne - ns) / (oe - os_) if oe > os_ else 1.0)
        prev = (oe, ne)
    return x + (prev[1] - prev[0]) if prev else x


SHIFT_AT = remap(375.9)   # 06:15.9 old, inside the gap after the last pre-meeting narration
SHIFT = 2.42              # new transcript start = narration end + 1 s + 0.87 s beep + 1 s (gap was 0.45 s)
BEEP_AT = remap(375.70) + 1.0   # SFX-REC-BEEP 1 s after narration ends (shifted timeline)
# Recording-end pause (user, 2026-12-02), mirror of the start: last role line
# (Genevieve) ends 09:27.28 old, ~1 s room tone, the same beep (room tone
# stops with it), 1 s silence, then narration "That closes the conference
# transcript." (was 09:28.61 old, now 1 s after the beep).
SHIFT2_AT = remap(567.9)  # 09:27.9 old, inside the gap 09:27.28-09:28.61
SHIFT2 = 1.54             # 1.0 + 0.87 + 1.0 - 1.33 original gap
END_BEEP_AT = remap(567.28) + SHIFT + 1.0
SHIFTS = [(SHIFT_AT, SHIFT), (SHIFT2_AT, SHIFT2)]

# S09b (user v2 2026-12-04): cut to the ANTIKILL card on the word "ANTIKILL"
# (speech 242.94 after "Project" 241.60-242.19; same on the 2026-11-30 timeline),
# with SFX-P01-ANTIKILL-HIT: impact 0.13 s into the file, lowpass 700 Hz, gain as
# heard in P03_overkill_review v2 "B" (-6.5 LU against the narrator).
ANTIKILL_AT = "04:02.92"
ANTIKILL_HIT_IMPACT = 0.13
ANTIKILL_HIT_LU = -6.5

# Recorded-meeting voice treatment "E" (user pick 2026-12-01): small-room
# recorder. Applied to the four role stems only; narrator stays clean. Each
# filtered stem is normalised to ROLE_LUFS (user: E sounded too quiet).
ROLE_CHAIN = ("highpass=f=150,lowpass=f=7000,aecho=0.8:0.6:28|47|71:0.25|0.18|0.12,"
              "acompressor=threshold=0.12:ratio=2.5")
# Delivery loudness (user, 2026-12-01: v3 at ~-24 LUFS was too quiet). YouTube
# plays back around -14 LUFS and turns loud uploads down but generally does not
# turn quiet ones up, so the mix itself must sit near -14 LUFS, true peak <= -1.5.
NARR_LUFS = -14.0
ROLE_LUFS = -13.5         # filtered voices read thinner; keep them ~0.5 dB above narrator
TRUE_PEAK = -1.5
OLD_ROLE_LUFS = -23.0     # level the room tone was auditioned against
ROOM_SPAN = ("06:16.0", "09:27.9")   # original times: first to last role line
ROOM_NOISE = "anoisesrc=c=pink:a=0.0015:r=24000,highpass=f=200,lowpass=f=3000"


def sh(x):
    return x + sum(d for at, d in SHIFTS if x >= at)


def t(s):
    """'mm:ss.s' (2026-11-30 timeline) -> seconds on the current, shifted timeline."""
    m, x = s.split(":")
    return sh(remap(int(m) * 60 + float(x)))


# ---------------------------------------------------------------- images
def cover(im, cx=0.5, cy=0.5, zoom=1.0):
    """Crop to 16:9 around (cx, cy) (fractions of source), zoom >= 1, resize to 1920x1080."""
    iw, ih = im.size
    cw = min(iw, ih * 16 / 9) / zoom
    ch = cw * 9 / 16
    x0 = min(max(cx * iw - cw / 2, 0), iw - cw)
    y0 = min(max(cy * ih - ch / 2, 0), ih - ch)
    return im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)


def grade(im, bright=0, sat=0):
    """CapCut-like slider values (-100..100), approximated."""
    if bright:
        im = ImageEnhance.Brightness(im).enhance(1 + bright / 100)
    if sat:
        im = ImageEnhance.Color(im).enhance(1 + sat / 100)
    return im


def prep(stage, out, src, cx=0.5, cy=0.5, zoom=1.0, bright=0, sat=0, flip=False,
         red_mult=0.0, dark_circle=None):
    p = os.path.join(stage, out)
    if os.path.exists(p):
        return p
    im = Image.open(src).convert("RGB")
    if flip:
        im = ImageOps.mirror(im)
    im = cover(im, cx, cy, zoom)
    im = grade(im, bright, sat)
    if red_mult:
        from PIL import ImageChops
        red = Image.new("RGB", im.size, (0x94, 0x16, 0x18))
        mult = ImageChops.multiply(im, red)
        im = Image.blend(im, mult, red_mult)
    if dark_circle:  # (cx, cy, r) in px: solid dark disc, feathered ~40 %
        cxp, cyp, r = dark_circle
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).ellipse((cxp - r, cyp - r, cxp + r, cyp + r), fill=255)
        m = m.filter(ImageFilter.GaussianBlur(r * 0.2))
        im = Image.composite(Image.new("RGB", im.size, (3, 0, 1)), im, m)
    im.save(p, quality=93)
    return p


def card(stage, out, divider=False, diagram=0):
    """Card background #060001 with thin #941618 frame. diagram: C6 stage 1-3."""
    p = os.path.join(stage, out)
    if os.path.exists(p):
        return p
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle((60, 60, W - 61, H - 61), outline=BORDER, width=2)
    if divider:
        d.line((960, 200, 960, 720), fill=BORDER, width=2)
    col = (0xC9, 0xCE, 0xD1)

    def arrow(x0, y0, x1, y1):
        d.line((x0, y0, x1, y1), fill=col, width=3)
        if x0 == x1:  # vertical down
            d.polygon([(x1, y1), (x1 - 12, y1 - 20), (x1 + 12, y1 - 20)], fill=col)
        else:  # horizontal right
            d.polygon([(x1, y1), (x1 - 20, y1 - 12), (x1 - 20, y1 + 12)], fill=col)

    if diagram >= 1:
        d.rectangle((410, 430, 830, 580), outline=col, width=3)          # SCP-6820
    if diagram >= 2:
        arrow(850, 505, 1080, 505)                                        # neutralizes
        d.rectangle((1100, 430, 1520, 580), outline=col, width=2)         # SCP-6820-A (empty)
    if diagram >= 3:
        d.rectangle((410, 200, 830, 290), outline=col, width=3)           # PROJECT ANTIKILL
        arrow(620, 295, 620, 420)                                         # built
    im.save(p)
    return p


def solid(stage, out, color):
    p = os.path.join(stage, out)
    if not os.path.exists(p):
        Image.new("RGB", (W, H), color).save(p)
    return p


# ---------------------------------------------------------------- voice
FFMPEG = os.environ.get("FFMPEG") or shutil.which("ffmpeg") or "ffmpeg"


def lufs(path, chain=None):
    af = (chain + ",ebur128") if chain else "ebur128"
    err = subprocess.run([FFMPEG, "-nostats", "-i", path, "-af", af, "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    vals = re.findall(r"I:\s+(-?[0-9.]+) LUFS", err)
    return float(vals[-1])


# Speech leveller: gentle compression, make-up gain, true-peak-safe limiter.
VOICE_COMP = "acompressor=threshold=0.1:ratio=3:attack=5:release=150:knee=4"


def loudnorm(src, out, target, pre=None):
    """Bring a voice stem to `target` LUFS integrated with peaks <= TRUE_PEAK.

    Iterates make-up gain (measure -> correct) because the limiter eats some
    loudness. Limiter ceiling sits 0.5 dB under TRUE_PEAK for inter-sample peaks.
    """
    if os.path.exists(out):
        return out
    os.makedirs(os.path.dirname(out), exist_ok=True)
    # resample first so the limiter works at the delivery rate (no overshoot after it)
    # stereo (dual-mono) so the measured loudness is what CapCut plays; mono
    # placement in a stereo timeline is app-dependent (-3 dB or 0 dB per side)
    head = "aresample=48000," + ((pre + ",") if pre else "") + "aformat=channel_layouts=stereo,"
    lim = 10 ** ((TRUE_PEAK - 0.5) / 20)
    gain = target - lufs(src, head + VOICE_COMP)
    for _ in range(4):
        af = f"{head}{VOICE_COMP},volume={gain:.2f}dB,alimiter=limit={lim:.4f}:level=0:attack=2:release=60"
        got = lufs(src, af)
        if abs(got - target) < 0.3:
            break
        gain += target - got
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", src, "-af", af, "-ar", "48000", out], check=True)
    return out


def recorded_stem(stage, src):
    """Role stem: ROLE_CHAIN (treatment E), normalised to ROLE_LUFS."""
    out = os.path.join(stage, "voice", os.path.basename(src).replace(".wav", f".recE{ROLE_LUFS:g}.st.wav"))
    return loudnorm(src, out, ROLE_LUFS, ROLE_CHAIN)


def fade_in(stage, src, d):
    out = src.replace(".st.wav", f".fi{d:g}.st.wav")
    if not os.path.exists(out):
        subprocess.run([FFMPEG, "-v", "error", "-y", "-i", src, "-af", f"afade=t=in:st=0:d={d}", out], check=True)
    return out


def narrator_stem(stage, src):
    out = os.path.join(stage, "voice", os.path.basename(src).replace(".wav", f".{NARR_LUFS:g}.st.wav"))
    return loudnorm(src, out, NARR_LUFS)


def gain_stem(stage, src, gain_db, tag):
    """Fixed gain + true-peak limiter (redaction noise follows the narrator gain)."""
    base = os.path.splitext(os.path.basename(src))[0]
    out = os.path.join(stage, "voice", f"{base}.{tag}.st.wav")
    if not os.path.exists(out):
        os.makedirs(os.path.dirname(out), exist_ok=True)
        lim = 10 ** ((TRUE_PEAK - 0.5) / 20)
        subprocess.run([FFMPEG, "-v", "error", "-y", "-i", src, "-af",
                        f"aresample=48000,aformat=channel_layouts=stereo,volume={gain_db:.2f}dB,"
                        f"alimiter=limit={lim:.3f}:level=0",
                        "-ar", "48000", out], check=True)
    return out


def room_tone(stage, dur):
    out = os.path.join(stage, "voice", f"P01-rec-room-tone{ROLE_LUFS:g}.{dur:.2f}s.st.wav")
    if not os.path.exists(out):
        os.makedirs(os.path.dirname(out), exist_ok=True)
        subprocess.run([FFMPEG, "-v", "error", "-y", "-f", "lavfi", "-t", f"{dur:.3f}", "-i", ROOM_NOISE,
                        "-af", f"aformat=channel_layouts=stereo,volume={ROLE_LUFS - OLD_ROLE_LUFS:.2f}dB,afade=t=in:d=0.3,"
                               f"afade=t=out:st={dur - 0.15:.3f}:d=0.15",   # stops with the end beep
                        "-ar", "48000", out], check=True)
    return out


GLITCH_LEN = 0.6


def speech_regions(path, thresh_db=-50, pad=0.3, merge_gap=0.8, hop_s=0.02):
    """[(start, end)] seconds of speech in a role stem, padded; never straddles SHIFT_AT."""
    import array, math
    w = wave.open(path)
    sr = w.getframerate()
    a = array.array("h", w.readframes(w.getnframes()))[::w.getnchannels()]
    hop = int(sr * hop_s)
    th = 32768 * 10 ** (thresh_db / 20)
    regs = []
    for i in range(0, len(a), hop):
        if max((abs(x) for x in a[i:i + hop]), default=0) > th:
            t0 = i / sr
            if regs and t0 - regs[-1][1] <= merge_gap:
                regs[-1][1] = t0 + hop_s
            else:
                regs.append([t0, t0 + hop_s])
    dur = len(a) / sr
    out = []
    for r0, r1 in regs:
        r0, r1 = max(0.0, r0 - pad), min(dur, r1 + pad)
        for at, _ in SHIFTS:
            if r0 < at <= r1:
                r0 = at if r1 - at > at - r0 else r0
                r1 = r1 if r0 == at else at
        out.append((round(r0, 3), round(r1, 3)))
    return out


# ---- voice-changer bake (pass 2): CapCut renders a voice changer into
# <draft>/Resources/audioAlg/*.mp3 for each clip; we harvest those, rebuild a
# full-length stem, then apply the context filter (E) and loudness on top.
PLAIN_ROLES = os.environ.get("PLAIN_ROLES") == "1"   # roles without rec-room-E (user adds a CapCut effect)
VC_FROM_DRAFT = os.environ.get("VC_FROM_DRAFT", "")   # e.g. SCP-6820-P01-v8


def harvest_vc(draft_name, role):
    """[(src_start_s, mp3_path)] rendered by CapCut for clips of `role` in draft_name."""
    root = os.path.join(cc.ROOT, draft_name)
    d = json.load(open(os.path.join(root, "draft_info.json")))
    got = []

    def scan(dd):
        M_ = dd["materials"]
        auds = {x["id"]: x for x in M_.get("audios", [])}
        vcs = {x["id"]: x for x in M_.get("audio_effects", [])}
        for tr in dd.get("tracks", []):
            for sg in tr.get("segments", []):
                a = auds.get(sg.get("material_id"))
                if not a or role not in a.get("name", "") + a.get("path", ""):
                    continue
                for r in sg.get("extra_material_refs", []):
                    v = vcs.get(r)
                    if v and v.get("production_path"):
                        p = re.sub(r"##_draftpath_placeholder_[^#]*_##", root, v["production_path"])
                        if os.path.exists(p):
                            got.append((v["time_range"]["start"] / cc.SEC, p))
        for sub in M_.get("drafts", []):
            scan(sub["draft"])
    scan(d)
    return sorted(set(got))


def baked_vc_stem(stage, role):
    """Full-length stem = harvested voice-changer renders placed at their source
    times, then rec-room-E + ROLE_LUFS. None until a draft has been rendered."""
    if not VC_FROM_DRAFT:
        return None
    parts = harvest_vc(VC_FROM_DRAFT, role)
    if not parts:
        raise SystemExit(f"no rendered voice-changer audio for {role} in {VC_FROM_DRAFT}: "
                         "open it in CapCut and play the lines once")
    out = os.path.join(stage, "voice", f"part01.{role}.vc-recE{ROLE_LUFS:g}.st.wav")
    if os.path.exists(out):
        return out
    full = os.path.join(stage, "voice", f"part01.{role}.vc-raw.wav")
    ins, fl = [], []
    for i, (st, p) in enumerate(parts):
        ins += ["-i", p]
        fl.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=mono,adelay={int(st * 1000)}:all=1[a{i}]")
    fc = ";".join(fl) + ";" + "".join(f"[a{i}]" for i in range(len(parts))) + \
        f"amix=inputs={len(parts)}:normalize=0,apad=whole_dur=600"
    subprocess.run([FFMPEG, "-v", "error", "-y", *ins, "-filter_complex", fc, full], check=True)
    return loudnorm(full, out, ROLE_LUFS, ROLE_CHAIN)


def redaction_onsets(path, thresh=500, hop_s=0.02, min_gap=0.7):
    """Start times (s) of the fixed redaction noise in its own stem."""
    import array
    w = wave.open(path)
    sr = w.getframerate()
    a = array.array("h", w.readframes(w.getnframes()))
    hop = int(sr * hop_s)
    out, last_on = [], -9.0
    on = False
    for i in range(0, len(a), hop):
        loud = max((abs(x) for x in a[i:i + hop]), default=0) > thresh
        tt = i / sr
        if loud and not on and tt - last_on >= min_gap:
            out.append(round(tt, 2))
            last_on = tt
        on = loud
    return out


# ---------------------------------------------------------------- srt
def srt(path):
    txt = open(path, encoding="utf-8").read().strip()
    out = []
    for blk in re.split(r"\n\s*\n", txt):
        lines = blk.strip().splitlines()
        a, b = lines[1].split(" --> ")
        f = lambda s: int(s[:2]) * 3600 + int(s[3:5]) * 60 + float(s[6:].replace(",", "."))
        out.append((sh(f(a)), sh(f(b)), "\n".join(lines[2:])))
    return out


# ---------------------------------------------------------------- build
PREVIEW_AT = [42.0, 80.0, 100.0, 125.0, 210.0, 250.0, 264.0, 340.0, 366.5]

# Subtitles are a separate SRT uploaded to YouTube, not burned in (user 2026-12-02:
# several languages later). BURN_SUBS=1 restores the old burned-in track.
BURN_SUBS = os.environ.get("BURN_SUBS") == "1"


# V01 (user 2026-12-02): the NOTICE card is on screen LEAD s before the narrator speaks
LEAD = 1.2
VOICE_FADE_IN = 0.6       # narrator fades in at the start of P01 (no startle)


def build(name, stage, dry=False, into=None, offset=0.0, lead=0.0):
    """into: an existing cc.Draft to append to (P01 placed `offset` s later); not saved here.
    lead: seconds of NOTICE card (fading in) before P01 time 0; needs offset >= lead."""
    timeline_guard.require_fresh("SCP-6820", 1)   # stale voice/SRT -> stop
    os.makedirs(stage, exist_ok=True)
    D = cc.Shifted(into, offset) if into is not None else cc.Draft(name)
    M = lambda p: D.add_media(p)

    wav = os.path.join(EP, "voice/assembled/part01.wav")
    w = wave.open(wav)
    vdur = w.getnframes() / w.getframerate()
    END = max(t("09:58.8"), sh(vdur))

    # images (prepared copies)
    bg = M(card(stage, "P01-card.png"))
    bg_div = M(card(stage, "P01-card-divider.png", divider=True))
    black = M(solid(stage, "P01-black.png", "#000000"))
    dark = M(solid(stage, "P01-dark.png", "#000000"))
    i_m0201 = M(prep(stage, "S04-M02-01.jpg", f"{FOUND}/IMG-M02-01.jpg", bright=-20))
    i_m0301 = M(prep(stage, "S05-M03-01.jpg", f"{FOUND}/IMG-M03-01.jpg", bright=-35, sat=-40))
    i_m0401w = M(prep(stage, "S08-M04-01.jpg", f"{GEN}/IMG-M04-01-a01.jpg"))
    i_antikill = M(project_title.antikill_card(f"{FOUND}/IMG-M04-03.jpg", os.path.join(stage, "S09b-antikill.jpg")))
    i_core = M(prep(stage, "S11-M04-03-crop.jpg", f"{FOUND}/IMG-M04-03.jpg", cx=0.40, cy=0.30,
                    zoom=1.65, bright=-30))
    i_dust = M(prep(stage, "S12-M04-02.jpg", f"{FOUND}/IMG-M04-02.jpg"))
    i_m0401r = M(prep(stage, "S13-M04-01-red.jpg", f"{GEN}/IMG-M04-01-a01.jpg", cy=0.72,
                      zoom=1.4, red_mult=0.30))
    i_room = M(prep(stage, "M05-01.jpg", f"{GEN}/IMG-M05-01-a07.jpg"))
    i_room_phmd = M(prep(stage, "S16d-M05-01-phmd.jpg", f"{GEN}/IMG-M05-01-a07.jpg",
                         cx=0.52, cy=0.33, zoom=1.3))
    i_room_gp = M(prep(stage, "S21-M05-01-gp.jpg", f"{GEN}/IMG-M05-01-a07.jpg",
                       cx=0.40, cy=0.50, zoom=1.4))
    i_hand = M(prep(stage, "M05-03.jpg", f"{GEN}/IMG-M05-03-a03.png"))
    i_file = M(prep(stage, "M05-02.jpg", f"{GEN}/IMG-M05-02-a02.png"))
    i_file120 = M(prep(stage, "S19a-M05-02-120.jpg", f"{GEN}/IMG-M05-02-a02.png", zoom=1.2))
    i_ink = M(prep(stage, "S18a-M06-01.jpg", f"{FOUND}/IMG-M06-01.jpg"))
    i_glass = M(prep(stage, "S19d-M07-01.jpg", f"{GEN}/IMG-M07-01-a02.png"))
    i_dust_dark = M(prep(stage, "S20-M04-02-flip-dark.jpg", f"{FOUND}/IMG-M04-02.jpg", flip=True,
                         zoom=1.15, dark_circle=(260, 540, 980)))
    i_closed = M(prep(stage, "S23-M10-01.jpg", f"{GEN}/IMG-M10-01-a01.png", bright=-10))
    ic = {k: f"{DER}/{f}" for k, f in dict(thaum="IMG-M02-02-PNG.png", dry="IMG-M02-03-LIGHT.png",
                                               ekhi="IMG-M02-04-LIGHT.png",
                                               caut="IMG-M02-05-LIGHT.png").items()}

    # ---- main track (contiguous)
    main = [
        ("00:00.0", "00:43.1", bg, None),                 # S01 C1
        ("00:43.1", "01:34.2", bg, None),                 # S02 C2
        ("01:34.2", "01:45.3", bg_div, None),             # S03 C3
        ("01:45.3", "02:11.3", i_m0201, "Zoom In"),       # S04
        ("02:11.3", "03:37.5", i_m0301, "Pan Right"),     # S05-S07
        ("03:37.5", "03:54.2", i_m0401w, "Zoom Out"),     # S08
        ("03:54.2", ANTIKILL_AT, bg, None),               # S09 C6 (two boxes)
        (ANTIKILL_AT, "04:11.8", i_antikill, None),       # S09b full-frame ANTIKILL card (v2)
        ("04:11.8", "04:25.2", bg, None),                 # S10 C7
        ("04:25.2", "04:45.4", i_core, "Zoom In"),        # S11
        ("04:45.4", "05:07.2", i_dust, "Zoom Out"),       # S12
        ("05:07.2", "05:28.1", i_m0401r, "Pan Left"),     # S13
        ("05:28.1", "05:42.1", bg, None),                 # S14 C8
        ("05:42.1", "06:16.1", i_room, "Zoom In"),        # S15
        ("06:16.1", "06:23.1", i_hand, "Zoom In"),        # S16a
        ("06:23.1", "06:31.2", i_room, "Pan Right"),      # S16b
        ("06:31.2", "06:37.4", i_hand, "Zoom Out"),       # S16c
        ("06:37.4", "06:39.6", i_room_phmd, "Zoom In"),   # S16d
        ("06:39.6", "06:43.4", i_hand, "Pan Left"),       # S16e
        ("06:43.4", "06:45.7", i_room, "Zoom Out"),       # S16f
        ("06:45.7", "07:02.5", i_file, "Zoom In"),        # S17
        ("07:02.5", "07:33.3", i_ink, "Zoom Out"),        # S18a
        ("07:33.3", "07:49.2", i_file, "Pan Left"),       # S18b
        ("07:49.2", "08:04.1", i_file120, "Zoom Out"),    # S19a
        ("08:04.1", "08:10.6", i_room, "Zoom In"),        # S19b
        ("08:10.6", "08:19.4", i_hand, "Pan Right"),      # S19c
        ("08:19.4", "08:22.4", i_glass, "Zoom In"),       # S19d
        ("08:22.4", "08:27.7", i_hand, "Zoom Out"),       # S19e
        ("08:27.7", "08:53.4", i_dust_dark, "Zoom In"),   # S20
        ("08:53.4", "09:25.3", i_room_gp, "Pan Left"),    # S21
        ("09:25.3", "09:28.5", black, None),              # S22
        ("09:28.5", None, i_closed, "Zoom Out"),          # S23
    ]
    if lead:
        D.photo(bg, -lead, 0.0, kind="main", lane=0)
    for a, b, img, mot in main:
        D.photo(img, t(a), END if b is None else t(b), kind="main", motion=mot, lane=0)

    # ---- overlays: S06-S07 dark 60 % under C5
    D.photo(dark, t("02:26.1"), t("03:37.5"), kind="over", alpha=0.6)

    # ---- screen effects: Black Fades, glitches, chromatic stand-in
    D.effect("Fade In", -lead, -lead + 0.8)
    for a, b, n in [("03:36.7", "03:37.5", "Fade Out"),
                    ("03:37.5", "03:38.3", "Fade In"), ("04:11.8", "04:12.6", "Fade In"),
                    ("04:24.4", "04:25.2", "Fade Out"), ("05:28.1", "05:28.9", "Fade In"),
                    ("05:41.3", "05:42.1", "Fade Out"), ("05:42.1", "05:42.9", "Fade In")]:
        D.effect(n, t(a), t(b))
    D.effect("Fade Out", END - 0.8, END)
    # Every redaction gets a glitch (user, 2026-12-01, whole SCP-6820; was first per
    # scene only). Effect + length picked from SCP-6820-GLITCH-TEST: Misaligned
    # Glitch, 0.6 s. Onsets are read from the REDACTION stem, so they follow the voice.
    for a in redaction_onsets(os.path.join(EP, "voice/assembled/stems/part01/part01.REDACTION.wav")):
        D.effect("Misaligned Glitch", sh(a), sh(a) + GLITCH_LEN)
    D.effect("Color Glitch 2", t("04:42.6"), t("04:42.6") + 0.3)  # stand-in for "Chromatic"

    # ---- cards: rendered as transparent PNG layers (exact layout), see cards.py
    L = []

    def lay(name, a, b, **k):
        x = Layer(name, t(a) if isinstance(a, str) else a, t(b) if isinstance(b, str) else b, **k)
        L.append(x)
        return x

    # C1 NOTICE (S01)
    e = "00:43.1"
    lay("C1-1", -lead + 0.5 if lead else t("00:00.5"), e).text([("NOTICE", RED)], 960, 220, 120)
    lay("C1-2", "00:01.3", e).text("Received from another timeline", 960, 340, 54)
    lay("C1-3", "00:02.6", e).text("Multi-Foundation Coalition Agreement (1981) · Statement 3.1", 960, 420, 38)
    lay("C1-4", "00:19.6", e).text("XK-CLASS EVENT", 960, 530, 66)
    lay("C1-5", "00:23.1", e).text([("IRREPARABLE", RED)], 960, 640, 100)
    lay("C1-6", "00:39.5", e).text("File 1 — SCP-6820", 960, 760, 38)

    # C2 classification (S02): row dim 25 % until read, then 100 %
    s2a, s2b = t("00:43.1"), t("01:34.2")
    rows = [("CLEARANCE", "LEVEL 4", None, "00:43.2"),
            ("CONTAINMENT", "THAUMIEL", "thaum", "00:50.1"),
            ("UNDER COUNCIL INVESTIGATION", "DRYGIONI", "dry", "01:01.7"),
            ("DISRUPTION", "EKHI", "ekhi", "01:16.9"),
            ("RISK", "CAUTION", "caut", "01:26.7")]
    for i, (lab, val, icon, at) in enumerate(rows):
        y = 215 + i * 110

        def row(layer):
            if icon:
                layer.icon(ic[icon], 470, y, 78)
            layer.text([(lab, RED)], 540, y, 46, anchor="l", maxw=760)
            layer.text([(val, WHITE)], 1350, y, 46, anchor="l", maxw=460)
        on = max(t(at), s2a)
        if on - s2a > 0.2:
            row(lay(f"C2-{i}-dim", s2a, on, alpha=0.25, fade_in=0.4))
        row(lay(f"C2-{i}", on, s2b, fade_in=0.4))

    # C3 two columns (S03), divider is in the background card
    for j, (x, icon, head, l1, l2) in enumerate([
            (560, "ekhi", "EKHI", "disruption", "city → country → world"),
            (1360, "caut", "CAUTION", "risk", "one person · mild to moderate")]):
        (lay(f"C3-{j}", "01:34.3", "01:45.3").icon(ic[icon], x, 270, 120)
         .text([(head, RED)], x, 420, 80, maxw=720).text(l1, x, 515, 46, maxw=720)
         .text(l2, x, 590, 42, maxw=720))

    # C4 sites (S04, over the building photo)
    e = "02:11.3"
    lay("C4-1", "01:45.4", e, shadow=True).text([("SITES  ", RED), ("01 · 02 · 19", WHITE)], 960, 240, 66)
    lay("C4-2", "01:49.1", e, shadow=True).text([("LEADS  ", RED), ("O5-8 · DIR. GEARS", WHITE)], 960, 340, 50)
    c4 = lay("C4-3", "01:57.4", e, shadow=True)
    for k, s_ in enumerate(["Artificial Intelligence · Essophysics · Mathematics",
                            "Metaphysics · Noosphere · Reality Manipulation",
                            "Temporal Anomalies · Xenobiology"]):
        c4.text(s_, 960, 470 + k * 60, 40)
    c4.text("+ specialist sections, Site-43", 960, 680, 34)

    # C5 five questions (S06-S07, over darkened drawers)
    e = "03:37.5"
    lay("C5-0", "02:26.1", e).text([("FIVE QUESTIONS", RED)], 960, 180, 72)
    qs = [("1. What was SCP-6820-A?", "02:29.3"),
          ("2. Why decommission it irreversibly?", "02:39.0"),
          ("3. Why spend so much to neutralize it?", "02:54.3"),
          ("4. Why create ANTIKILL — and run it for decades?", "02:59.3")]
    for i, (q, at) in enumerate(qs):
        lay(f"C5-{i + 1}", at, e, shadow=True).text(q, 960, 300 + i * 90, 48)
    y5 = 300 + 4 * 90
    lay("C5-5", "03:15.5", "03:23.6", shadow=True).text("5. Why was hatred of it universal?", 960, y5, 48)
    lay("C5-5red", "03:23.6", e, fade_in=0, shadow=True).text(
        [("5. Why was ", WHITE), ("hatred", RED), (" of it universal?", WHITE)], 960, y5, 48)

    # C6 two-box diagram (S09), then the full-frame ANTIKILL card (S09b; user v2 2026-12-04)
    e = ANTIKILL_AT
    (lay("C6-1", "03:54.2", e).rect((380, 420, 860, 590))
     .text("SCP-6820", 620, 480, 56, maxw=440).text("the weapon", 620, 548, 36))
    (lay("C6-2", "03:58.5", e).arrow(880, 505, 1080, 505).text("neutralizes", 980, 470, 32, maxw=190)
     .rect((1100, 420, 1580, 590), width=2).text("SCP-6820-A", 1340, 380, 46))
    lay("C6-4", "04:06.7", "04:11.8").text([("irreversible · universal", RED)], 960, 720, 56)

    # C7 dates (S10)
    e = "04:25.2"
    lay("C7-1", "04:11.8", e).text("1968", 400, 470, 110, maxw=300)
    for k in range(4):  # the bar grows left -> right
        x1 = 600 + (k + 1) * 95
        lay(f"C7-bar{k}", t("04:14.6") + k * 0.25, t("04:14.6") + (k + 1) * 0.25 if k < 3 else t(e),
            fade_in=0.0).line((600, 470, x1, 470), width=4)
    lay("C7-3", "04:18.0", e).text("05.08.2021", 1400, 470, 110, maxw=700)
    lay("C7-4", "04:22.0", e).text([("ACTIVATED", RED)], 1400, 580, 50)

    # C8 (S14)
    lay("C8", "05:35.0", "05:42.1").text("06.06.2006", 960, 470, 140)

    # C9 role names (S15, over the meeting room), ~3 s each
    # name cards follow the subtitle cue that says each name (timeline_times; the
    # line was re-rendered for the Placeholder rename 2026-12-02)
    TT = Times("SCP-6820", 1)
    o58 = TT.phrase("P01-M05-002", "O5-Eight, the project advisor")
    cards9 = [("O5-8 · Special Projects Advisor", o58),
              ("Dir. Gears", o58 + 1.5),          # same cue, second sentence (old spacing)
              ("Placeholder · M.D., Ph.D.", TT.phrase("P01-M05-002", "Placeholder, M.D., Ph.D.")),
              ("Dir. Genevieve · Essophysics", TT.phrase("P01-M05-002", "And Genevieve, director"))]
    for i, (s_, at) in enumerate(cards9):
        lay(f"C9-{i}", sh(at), sh(at) + 3.0, fade_in=0.4, fade_out=0.5, shadow=True).text(
            s_, 110, 560 + i * 55, 36, anchor="l")

    ldir = os.path.join(stage, "layers")
    os.makedirs(ldir, exist_ok=True)
    for x in L:
        D.photo(M(x.render(ldir)), x.start, x.end, kind="over", alpha=x.alpha,
                fade_in=x.fade_in, fade_out=x.fade_out)
    build.layers = L

    # ---- subtitles
    for a, b, s in srt(os.path.join(EP, "subtitles/part01.en.srt")):
        if BURN_SUBS:
            D.text(s, a, b, x=960, y=930, size=5, kind="sub", anim=None, stroke=True, lane=0)

    # ---- voice
    sd = os.path.join(EP, "voice/assembled/stems/part01")
    fx = json.load(open(os.path.join(REPO, "production/character_voice_fx.json")))
    by_role = {c["role_ids"].get("SCP-6820"): (k, c) for k, c in fx["characters"].items()}
    for role, label in [("NARRATOR", "NARRATOR"), ("REDACTION", "REDACTION noise"),
                        ("ROLE_O5_8", "O5-8"), ("ROLE_GENEVIEVE", "GENEVIEVE"),
                        ("ROLE_GEARS", "GEARS"), ("ROLE_PHMD", "PLACEHOLDER")]:
        raw = os.path.join(sd, f"part01.{role}.wav")
        lane = len([k for k in D.tracks if k[0] == "audio"])
        if not role.startswith("ROLE_"):
            if role == "NARRATOR":
                src = M(fade_in(stage, narrator_stem(stage, raw), VOICE_FADE_IN))
            else:  # REDACTION noise: same gain the narrator received
                g = NARR_LUFS - lufs(os.path.join(sd, "part01.NARRATOR.wav"),
                                     "aresample=48000,aformat=channel_layouts=stereo," + VOICE_COMP)
                src = M(gain_stem(stage, raw, g, f"n{NARR_LUFS:g}"))
            cuts = [0.0] + [at for at, _ in SHIFTS] + [vdur]
            for i, (c0, c1) in enumerate(zip(cuts, cuts[1:])):
                D.audio(src, sh(c0), c1 - c0, track_name=label if i == 0 else "", src_start=c0,
                        mat_dur=vdur, lane=lane)
            continue
        # roles: one short clip per line (speech regions of the stem, padded), so
        # voice changers never see long silences (David invents noise there, v7)
        char = by_role.get(role)
        vc = char[1].get("capcut_voice_changer") if char else None
        baked = vc and baked_vc_stem(stage, role)
        filt = fx["filters"][fx.get("context_defaults", {}).get("recorded_dialogue", "rec-room-E")]
        capf = filt.get("kind") == "capcut_voice_filter" and not PLAIN_ROLES
        if capf:  # CapCut filter (Lo-Fi): plain stem, CapCut stacks voice character + filter
            src = M(loudnorm(raw, os.path.join(stage, "voice", f"part01.{role}.plain{ROLE_LUFS:g}.st.wav"),
                             ROLE_LUFS, None))
            gain = (char[1].get("clip_gain_db", {}) if char else {}).get(
                fx.get("context_defaults", {})["recorded_dialogue"], filt.get("clip_gain_db", 0.0))
            label += (f" ({vc['name']} + " if vc else " (") + f"{filt['capcut']['name']})"
            for r0, r1 in speech_regions(raw):
                D.audio(src, sh(r0), r1 - r0, track_name=label, src_start=r0, mat_dur=vdur, lane=lane,
                        voice_changer=vc, voice_filters=[filt["capcut"]], gain_db=gain)
            continue
        if PLAIN_ROLES or (vc and not baked):
            # pass 1: David runs on the plain voice; E is added after harvesting (pass 2)
            src = M(loudnorm(raw, os.path.join(stage, "voice", f"part01.{role}.plain{ROLE_LUFS:g}.st.wav"),
                             ROLE_LUFS, None))
            label += f" ({vc['name']}, E pending)" if vc else " (plain, add CapCut effect)"
            if vc and char[1].get("reminder_vi"):
                print(f"[NHẮC] {char[0]}: {char[1]['reminder_vi']}")
        else:
            src = M(baked or recorded_stem(stage, raw))
            label += f" ({vc['name']} + rec E)" if baked else " (rec E)"
        for r0, r1 in speech_regions(raw):
            D.audio(src, sh(r0), r1 - r0, track_name=label, src_start=r0, mat_dur=vdur, lane=lane,
                    voice_changer=vc if (vc and not baked) else None)

    # recorded-meeting room tone + beep
    r0, r1 = t(ROOM_SPAN[0]), END_BEEP_AT   # room tone stops with the end beep
    rt = M(room_tone(stage, r1 - r0))
    D.audio(rt, r0, r1 - r0, track_name="REC room tone", lane=len([k for k in D.tracks if k[0] == "audio"]))
    beep = os.path.join(EP, "assets/sfx/found/SFX-REC-BEEP.mp3")
    # beep measures -20.1 LUFS / -6 dBFS peak; +3 dB puts it ~3 dB under the voices
    beep = gain_stem(stage, beep, 3.0, "p3")
    bl = len([k for k in D.tracks if k[0] == "audio"])
    D.audio(M(beep), BEEP_AT, 0.87, track_name="BEEP", lane=bl)
    D.audio(M(beep), END_BEEP_AT, 0.87, lane=bl)   # same file at the end of the recording

    # S09b ANTIKILL hit (user v2 2026-12-04)
    hit_src = os.path.join(EP, "assets/sfx/found/SFX-P01-ANTIKILL-HIT.wav")
    hit = os.path.join(stage, "voice", "SFX-P01-ANTIKILL-HIT.st.wav")
    if not os.path.exists(hit):
        os.makedirs(os.path.dirname(hit), exist_ok=True)
        g = NARR_LUFS + ANTIKILL_HIT_LU - lufs(hit_src)
        subprocess.run([FFMPEG, "-v", "error", "-y", "-i", hit_src, "-af",
                        f"aresample=48000,aformat=channel_layouts=stereo,volume={g:.2f}dB,lowpass=f=700",
                        "-ar", "48000", hit], check=True)
    hl = len([k for k in D.tracks if k[0] == "audio"])
    hd = wave.open(hit); hdur = hd.getnframes() / hd.getframerate(); hd.close()
    D.audio(M(hit), t(ANTIKILL_AT) - ANTIKILL_HIT_IMPACT, hdur, track_name="SFX ANTIKILL", lane=hl)

    if dry:
        from cards import preview
        from PIL import Image as _I
        subs = srt(os.path.join(EP, "subtitles/part01.en.srt"))
        pdir = os.path.join(stage, "preview")
        os.makedirs(pdir, exist_ok=True)
        outs = []
        for at in PREVIEW_AT:
            bgp = next(D.pending[img] for a, b, img, _ in main
                       if t(a) <= at < (END if b is None else t(b)))
            if t("02:26.1") <= at < t("03:37.5"):
                im = _I.open(bgp).convert("RGB")
                bgp2 = os.path.join(pdir, "_dark.jpg")
                _I.blend(im, _I.new("RGB", im.size, (0, 0, 0)), 0.6).save(bgp2)
                bgp = bgp2
            sub = next((x[2] for x in subs if x[0] <= at < x[1]), None)
            outs.append(preview(bgp, L, at, os.path.join(pdir, f"{at:07.1f}.png"), subtitle=sub))
        return dict(dry=True, previews=outs, tracks=[(k, len(v["segments"])) for k, v in D.tracks.items()],
                    media=len(D.pending), duration=D.duration)
    if False:
        return dict(dry=True, tracks=[(k, len(v["segments"])) for k, v in D.tracks.items()],
                    media=len(D.pending), duration=D.duration)
    if into is not None:
        return dict(end=offset + END)
    return D.save()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", default="SCP-6820-P01")
    ap.add_argument("--stage", default=os.path.expanduser(
        "~/Movies/CapCut/User Data/Projects/draft-staging/SCP-6820-P01"))
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    print(build(a.name, a.stage, a.dry))
