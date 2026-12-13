"""Render card text/diagram layers as transparent 1920x1080 PNGs (exact layout).

Uses the same font CapCut uses for its system text (Metropolis, en.ttf), with
Arial Unicode as fallback for glyphs Metropolis lacks (→ · █).
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
FONT = "/Applications/CapCut.app/Contents/Resources/Font/SystemFont/en.ttf"
FALLBACK = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
MISSING = set("→·█")
_cache = {}


def font(px, fb=False):
    k = (px, fb)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(FALLBACK if fb else FONT, px)
    return _cache[k]


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def note_font(px):
    """The red-note font (JetBrainsMonoNL, harvested in templates.json; user 2026-12-13)."""
    import json
    k = ("note", px)
    if k not in _cache:
        t = json.load(open(os.path.join(os.path.dirname(__file__), "templates.json")))
        _cache[k] = ImageFont.truetype(os.path.expanduser(t["fonts"][NOTE_FONT]["font"]["path"]), px)
    return _cache[k]


NOTE_FONT = "JetBrainsMonoNL Bold II"


def _pieces(runs, px):
    """Split colour runs into (text, colour, font) pieces with glyph fallback.
    A run (text, colour, 'note') is drawn in the red-note font."""
    out = []
    for run in runs:
        txt, col = run[0], run[1]
        if len(run) > 2 and run[2] == "note":
            out.append((txt, col, note_font(px)))
            continue
        buf, fb = "", None
        for ch in txt:
            f = ch in MISSING
            if fb is None or f == fb:
                buf += ch
            else:
                out.append((buf, col, font(px, fb)))
                buf = ch
            fb = f
        if buf:
            out.append((buf, col, font(px, bool(fb))))
    return out


def line_width(runs, px):
    return sum(f.getlength(t) for t, _, f in _pieces(runs, px))


def draw_line(d, runs, x, y, px, anchor="m", maxw=1600):
    """Draw one line of colour runs. anchor: 'm' centre, 'l' left. y = vertical centre."""
    while line_width(runs, px) > maxw and px > 12:
        px -= 2
    w = line_width(runs, px)
    cx = x - w / 2 if anchor == "m" else x
    ref = font(px)
    for t, col, f in _pieces(runs, px):
        # align baselines: use the main font's ascent/descent for vertical centring
        asc, desc = ref.getmetrics()
        d.text((cx, y - (asc + desc) / 2 + (asc - f.getmetrics()[0])), t, font=f, fill=hexrgb(col))
        cx += f.getlength(t)
    return px, w


class Layer:
    """One appearing element group. items are drawn in order."""

    def __init__(self, name, start, end, alpha=1.0, fade_in=0.5, fade_out=0.0, shadow=False):
        self.name, self.start, self.end = name, start, end
        self.alpha, self.fade_in, self.fade_out, self.shadow = alpha, fade_in, fade_out, shadow
        self.items = []

    def text(self, runs, x, y, px, anchor="m", maxw=1600):
        if isinstance(runs, str):
            runs = [(runs, "#C9CED1")]
        self.items.append(("text", runs, x, y, px, anchor, maxw))
        return self

    def rect(self, box, color="#C9CED1", width=3):
        self.items.append(("rect", box, color, width))
        return self

    def line(self, pts, color="#C9CED1", width=3):
        self.items.append(("line", pts, color, width))
        return self

    def arrow(self, x0, y0, x1, y1, color="#C9CED1", width=3):
        self.items.append(("arrow", (x0, y0, x1, y1), color, width))
        return self

    def icon(self, path, x, y, size):
        self.items.append(("icon", path, x, y, size))
        return self

    def image(self, im, x, y):
        """Paste a pre-rendered RGBA image centred at (x, y) (e.g. project_title)."""
        self.items.append(("image", im, x, y))
        return self

    def render(self, out_dir):
        p = os.path.join(out_dir, f"{self.name}.png")
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for it in self.items:
            k = it[0]
            if k == "text":
                _, runs, x, y, px, anchor, maxw = it
                draw_line(d, runs, x, y, px, anchor, maxw)
            elif k == "rect":
                d.rectangle(it[1], outline=hexrgb(it[2]), width=it[3])
            elif k == "line":
                d.line(it[1], fill=hexrgb(it[2]), width=it[3])
            elif k == "arrow":
                x0, y0, x1, y1 = it[1]
                c = hexrgb(it[2])
                d.line((x0, y0, x1, y1), fill=c, width=it[3])
                if x0 == x1:
                    s = 1 if y1 > y0 else -1
                    d.polygon([(x1, y1), (x1 - 12, y1 - 20 * s), (x1 + 12, y1 - 20 * s)], fill=c)
                else:
                    s = 1 if x1 > x0 else -1
                    d.polygon([(x1, y1), (x1 - 20 * s, y1 - 12), (x1 - 20 * s, y1 + 12)], fill=c)
            elif k == "image":
                _, img, x, y = it
                im.alpha_composite(img, (int(x - img.width / 2), int(y - img.height / 2)))
            elif k == "icon":
                _, path, x, y, size = it
                ic = Image.open(path).convert("RGBA").resize((size, size), Image.LANCZOS)
                im.alpha_composite(ic, (int(x - size / 2), int(y - size / 2)))
        if self.shadow:  # soft dark halo behind everything for legibility over photos
            a = im.getchannel("A").filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(10))
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            sh.putalpha(a.point(lambda v: int(v * 0.85)))
            im = Image.alpha_composite(sh, im)
        im.save(p)
        self.path = p
        return p


def preview(bg_path, layers, at, out, subtitle=None, sub_px=55):
    """Composite bg + layers active at time `at` (seconds) -> out PNG, for checking."""
    bg = Image.open(bg_path).convert("RGBA").resize((W, H))
    for L in layers:
        if L.start <= at < L.end:
            im = Image.open(L.path)
            if L.alpha < 1:
                im.putalpha(im.getchannel("A").point(lambda v: int(v * L.alpha)))
            bg = Image.alpha_composite(bg, im)
    if subtitle:
        d = ImageDraw.Draw(bg)
        lines = subtitle.split("\n")
        for i, s in enumerate(lines):
            y = 930 + (i - (len(lines) - 1) / 2) * sub_px * 1.25
            draw_line(d, [(s, "#FFFFFF")], 960, y, sub_px)
    bg.convert("RGB").save(out)
    return out
