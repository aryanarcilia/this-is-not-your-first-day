"""Shared title look for SCP-6820 project names (user 2026-12-04).

ANTIKILL (P01 S09b and P03 full-frame card) and OVERKILL (P03 reveal, full frame)
use the same lettering so the P03 reveal answers the P01 set-up: a small
letter-spaced "PROJECT" over the name, the name widely tracked.
"""
from PIL import Image, ImageDraw, ImageFilter
import cards


def tracked(text, px, color, track=0.18):
    """RGBA image of `text` with letter spacing `track` * px between glyphs."""
    f = cards.font(px)
    gap = px * track
    w = int(sum(f.getlength(c) for c in text) + gap * (len(text) - 1)) + 4
    asc, desc = f.getmetrics()
    im = Image.new("RGBA", (w, asc + desc + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 2
    for c in text:
        d.text((x, 2), c, font=f, fill=cards.hexrgb(color))
        x += f.getlength(c) + gap
    return im


def title(name, name_px, color, project_px=None, project_color="#C9CED1", glow=False):
    """'PROJECT' above `name`, both tracked; returns RGBA (tight box)."""
    project_px = project_px or max(14, int(name_px * 0.3))
    top = tracked("PROJECT", project_px, project_color, track=0.6)
    main = tracked(name, name_px, color, track=0.16)
    pad = int(name_px * 0.25) if glow else 0
    w = max(top.width, main.width) + 2 * pad
    h = top.height + int(name_px * 0.05) + main.height + 2 * pad
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    im.alpha_composite(top, ((w - top.width) // 2, pad))
    im.alpha_composite(main, ((w - main.width) // 2, pad + top.height + int(name_px * 0.05)))
    if glow:  # soft red bloom behind the letters, for the full-frame reveal
        a = im.getchannel("A").filter(ImageFilter.GaussianBlur(name_px * 0.12))
        bloom = Image.new("RGBA", im.size, cards.hexrgb(color) + (0,))
        bloom.putalpha(a.point(lambda v: int(v * 0.7)))
        im = Image.alpha_composite(bloom, im)
    return im


def place(canvas, im, x, y):
    """Paste `im` centred at (x, y) on an RGBA canvas."""
    canvas.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
    return canvas


# ---- full-frame ANTIKILL card (P01 S09b and P03 M21-003; user 2026-12-04)
# Background: IMG-M04-03, the sphere in its normal state, so the P03 OVERKILL
# reveal over the RAGE-STATE footage answers it. Approved previews:
# capcut/P03_overkill_preview/P01-antikill-v2-B.mp4, P03-antikill-deprecated-v2-over.jpg.
RED = "#C72E33"


def sphere_bg(src, W=1920, H=1080):
    from PIL import ImageEnhance, ImageOps
    im = Image.open(src).convert("RGB")
    im = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(0.5, 0.5))
    im = ImageEnhance.Color(im).enhance(0.45)
    im = ImageEnhance.Brightness(im).enhance(0.42)
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse((-300, -250, W + 300, H + 250), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(220))
    return Image.composite(im, Image.new("RGB", (W, H), (2, 3, 4)), m).convert("RGBA")


def stamp(text="DEPRECATED"):
    txt = tracked(text, 104, RED, track=0.12)
    pad = 36
    st = Image.new("RGBA", (txt.width + 2 * pad, txt.height + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(st).rectangle((3, 3, st.width - 4, st.height - 4), fill=(6, 0, 1, 150),
                                 outline=cards.hexrgb(RED), width=9)
    st.alpha_composite(txt, (pad, pad))
    return st.rotate(-7, expand=True, resample=Image.BICUBIC)


def antikill_card(src, out, red_line=False, stamped=False):
    """PROJECT ANTIKILL over the dimmed sphere. red_line: 'irreversible · universal'
    (P01 draws it as its own timed layer instead). stamped: DEPRECATED across the
    name, the name dimmed to 50 % (P03)."""
    im = sphere_bg(src)
    ti = title("ANTIKILL", 170, "#D9DDDF", project_px=40)
    if stamped:
        ti.putalpha(ti.getchannel("A").point(lambda v: int(v * 0.5)))
    place(im, ti, 960, 470)
    if red_line:
        f = cards.font(56)
        d = ImageDraw.Draw(im)
        a, b, gap = "irreversible", "universal", 60
        wa, wb = f.getlength(a), f.getlength(b)
        x0 = 960 - (wa + gap + wb) / 2
        d.text((x0, 720), a, font=f, fill=cards.hexrgb(RED), anchor="lm")
        d.ellipse((x0 + wa + gap / 2 - 5, 715, x0 + wa + gap / 2 + 5, 725), fill=cards.hexrgb(RED))
        d.text((x0 + wa + gap, 720), b, font=f, fill=cards.hexrgb(RED), anchor="lm")
    if stamped:
        im = Image.alpha_composite(im, Image.new("RGBA", im.size, (0, 0, 0, 60)))
        place(im, stamp(), 960, 500)
    im.convert("RGB").save(out, quality=93)
    return out


def overkill_overlay(out, W=1920, H=1080):
    """Full-frame RGBA: 60 % black over the footage + PROJECT OVERKILL (approved
    capcut/P03_overkill_preview/P03-overkill-title.jpg)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 153))
    place(im, title("OVERKILL", 210, "#ECE6E6", project_px=46, glow=True), 960, 470)
    im.save(out)
    return out
