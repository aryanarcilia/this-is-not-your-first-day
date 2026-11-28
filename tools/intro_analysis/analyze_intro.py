"""Audiovisual breakdown of an intro clip.
usage: analyze_intro.py <ffmpeg> <video> <outdir> [start_s] [end_s]
Outputs: contact sheets, cut frames, audio envelopes, spectrogram, report.json
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

ff, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
t0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
t1 = float(sys.argv[5]) if len(sys.argv) > 5 else None
os.makedirs(out, exist_ok=True)
rng = ["-ss", str(t0)] + (["-to", str(t1)] if t1 else [])
FPS = 30
W, H = 192, 108  # analysis frame size


def run(args, **kw):
    return subprocess.run([ff, "-hide_banner", "-loglevel", "error"] + args, check=True, **kw)


# ---------- video: low-res frames for diff + colour stats ----------
raw = run(rng + ["-i", src, "-vf", f"fps={FPS},scale={W}:{H}", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"],
          capture_output=True).stdout
frames = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.float32)
n = len(frames)
dur = n / FPS
luma = frames @ np.array([0.299, 0.587, 0.114], np.float32)
bright = luma.mean(axis=(1, 2))
diff = np.r_[0, np.abs(np.diff(luma, axis=0)).mean(axis=(1, 2))]
# histogram distance (robust to motion) for cut detection
hists = np.stack([np.histogram(l, 32, (0, 255))[0] for l in luma]).astype(np.float32)
hists /= hists.sum(1, keepdims=True)
hd = np.r_[0, 0.5 * np.abs(np.diff(hists, axis=0)).sum(1)]
score = hd * 0.6 + (diff / 255) * 2.0
med = np.convolve(score, np.ones(15) / 15, mode="same")
cuts = [i for i in range(1, n - 1)
        if score[i] > max(0.12, 3 * med[i]) and score[i] >= score[i - 1] and score[i] >= score[i + 1]]
# merge cuts within 3 frames
merged = []
for c in cuts:
    if merged and c - merged[-1] <= 3:
        if score[c] > score[merged[-1]]:
            merged[-1] = c
    else:
        merged.append(c)
cuts = merged

# dominant hue / saturation per second
def colour(fr):
    img = Image.fromarray(fr.astype(np.uint8)).convert("HSV")
    a = np.asarray(img).astype(np.float32)
    s = a[..., 1] / 255; v = a[..., 2] / 255
    m = (s > 0.25) & (v > 0.15)
    if m.sum() < 50:
        return None, float(s.mean()), float(v.mean())
    hue = np.median(a[..., 0][m]) * 360 / 255
    return float(hue), float(s.mean()), float(v.mean())

def hue_name(h):
    if h is None: return "neutral/dark"
    for lim, nm in [(15, "red"), (45, "orange"), (70, "yellow"), (160, "green"), (200, "cyan"),
                    (260, "blue"), (300, "purple"), (340, "magenta"), (361, "red")]:
        if h < lim: return nm

per_sec = []
for s in range(int(np.ceil(dur))):
    i = min(n - 1, s * FPS + FPS // 2)
    h, sat, val = colour(frames[i])
    per_sec.append({"t": round(t0 + s, 1), "hue": hue_name(h), "sat": round(sat, 2), "val": round(val, 2),
                    "motion": round(float(diff[s * FPS:(s + 1) * FPS].mean()), 2)})

# ---------- audio ----------
SR = 22050
pcm = run(rng + ["-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
y = np.frombuffer(pcm, np.float32)
hop, win = 512, 2048
nfr = 1 + (len(y) - win) // hop
idx = np.arange(win)[None, :] + hop * np.arange(nfr)[:, None]
spec = np.abs(np.fft.rfft(y[idx] * np.hanning(win), axis=1))
freqs = np.fft.rfftfreq(win, 1 / SR)
at = (np.arange(nfr) * hop + win / 2) / SR
db = lambda x: 20 * np.log10(np.maximum(x, 1e-9))
rms = np.sqrt((y[idx] ** 2).mean(1))
band = lambda lo, hi: spec[:, (freqs >= lo) & (freqs < hi)].sum(1)
sub, low, mid, high = band(20, 60), band(60, 160), band(300, 3000), band(4000, 11000)

def onsets(env, min_gap=0.12, k=1.5):
    e = np.log1p(env / (env.mean() + 1e-9) * 10)
    flux = np.maximum(0, np.diff(e, prepend=e[0]))
    th = np.convolve(flux, np.ones(43) / 43, mode="same") * k + flux.std() * 0.5
    pk = [i for i in range(1, len(flux) - 1) if flux[i] > th[i] and flux[i] >= flux[i - 1] and flux[i] >= flux[i + 1]]
    outp = []
    for p in pk:
        if outp and at[p] - at[outp[-1]] < min_gap:
            if flux[p] > flux[outp[-1]]: outp[-1] = p
        else:
            outp.append(p)
    return [(round(float(at[p]), 3), round(float(flux[p]), 3)) for p in outp]

bass_hits = onsets(sub + low, min_gap=0.25, k=2.0)
full_hits = onsets(spec.sum(1), min_gap=0.12, k=1.8)
high_hits = onsets(high, min_gap=0.12, k=2.0)  # transients: glass, clicks, risers

# speech-likeness: share of energy in 300-3000 Hz with modulation
voice_ratio = mid / (spec.sum(1) + 1e-9)

# ---------- correlate cuts with audio hits ----------
def nearest(t, hits):
    if not hits: return None
    d = [h[0] - t for h in hits]
    j = int(np.argmin(np.abs(d)))
    return round(d[j], 3)

cut_rows = []
for c in cuts:
    t = c / FPS
    cut_rows.append({"t": round(t0 + t, 2), "frame": c, "strength": round(float(score[c]), 2),
                     "d_bass": nearest(t, bass_hits), "d_any": nearest(t, full_hits), "d_high": nearest(t, high_hits)})
sync_tol = 2.5 / FPS
on_bass = sum(1 for r in cut_rows if r["d_bass"] is not None and abs(r["d_bass"]) <= sync_tol)
on_any = sum(1 for r in cut_rows if r["d_any"] is not None and abs(r["d_any"]) <= sync_tol)

# ---------- images ----------
# full-res frame at each cut (+2 frames, after transition) and every 2 s
os.makedirs(f"{out}/cuts", exist_ok=True)
for k, r in enumerate(cut_rows):
    t = r["t"] + 2 / FPS
    run(["-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-vf", "scale=960:-2", "-y", f"{out}/cuts/cut{k:02d}_{t:06.2f}.jpg"])

# contact sheets: 2 fps, 6 cols x 5 rows, timestamp + cut markers
cols, rows_, tw, th_ = 6, 5, 320, 180
step = FPS // 2
picks = list(range(0, n, step))
cutset = set(cuts)
per = cols * rows_
for sh in range(0, len(picks), per):
    sheet = Image.new("RGB", (cols * tw, rows_ * (th_ + 18)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for j, i in enumerate(picks[sh:sh + per]):
        thumb = run(["-ss", f"{t0 + i / FPS:.3f}", "-i", src, "-frames:v", "1", "-vf", f"scale={tw}:{th_}",
                     "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        im = Image.frombytes("RGB", (tw, th_), thumb)
        x, yy = (j % cols) * tw, (j // cols) * (th_ + 18)
        sheet.paste(im, (x, yy + 18))
        mark = any(abs(i - c) < step for c in cutset if c <= i)
        d.text((x + 4, yy + 3), f"{t0 + i / FPS:6.1f}s" + ("  <cut" if any(i - step < c <= i for c in cutset) else ""),
               fill=(255, 220, 0) if any(i - step < c <= i for c in cutset) else (200, 200, 200))
    sheet.save(f"{out}/sheet_{sh // per:02d}.jpg", quality=85)

# timeline plot: brightness, motion, cut lines, audio envelopes, onsets
PW, PH = 1800, 700
img = Image.new("RGB", (PW, PH), (16, 16, 20))
d = ImageDraw.Draw(img)
def plot(vals, ts, top, h, col, label):
    v = np.asarray(vals, float)
    v = (v - v.min()) / (np.ptp(v) + 1e-9)
    pts = [(int(t / dur * (PW - 60)) + 50, int(top + h - x * h)) for t, x in zip(ts, v)]
    d.line(pts, fill=col, width=1)
    d.text((2, top), label, fill=col)
ft = np.arange(n) / FPS
plot(bright, ft, 10, 90, (230, 230, 230), "bright")
plot(score, ft, 110, 90, (255, 200, 0), "change")
plot(db(rms), at, 220, 110, (120, 200, 255), "loud")
plot(db(sub + low), at, 340, 110, (255, 90, 90), "bass")
plot(db(high), at, 460, 90, (140, 255, 140), "high")
plot(voice_ratio, at, 560, 80, (220, 140, 255), "voice%")
for c in cuts:
    x = int(c / FPS / dur * (PW - 60)) + 50
    d.line([(x, 100), (x, 210)], fill=(255, 200, 0), width=1)
for t, _ in bass_hits:
    x = int(t / dur * (PW - 60)) + 50
    d.line([(x, 440), (x, 455)], fill=(255, 60, 60), width=2)
for s in range(int(dur) + 1):
    x = int(s / dur * (PW - 60)) + 50
    d.text((x, PH - 14), f"{t0 + s:.0f}", fill=(150, 150, 150))
    d.line([(x, PH - 20), (x, PH - 16)], fill=(150, 150, 150))
img.save(f"{out}/timeline.png")

# spectrogram (log freq up to 8k)
run(rng + ["-i", src, "-lavfi", "showspectrumpic=s=1600x500:legend=1:scale=log:fscale=log:stop=8000", "-y",
           f"{out}/spectrogram.png"])

# loudness per 0.5s
step_a = int(0.5 * SR / hop)
loud = [{"t": round(t0 + float(at[i]), 1), "dB": round(float(db(rms[i:i + step_a].mean())), 1),
         "bass_dB": round(float(db((sub + low)[i:i + step_a].mean())), 1),
         "voice": round(float(voice_ratio[i:i + step_a].mean()), 2)} for i in range(0, nfr, step_a)]

rep = {"source": src, "start": t0, "duration": round(dur, 2), "n_cuts": len(cuts),
       "avg_shot_len": round(dur / (len(cuts) + 1), 2),
       "cuts_on_bass_hit(±2.5f)": on_bass, "cuts_on_any_hit(±2.5f)": on_any,
       "cuts": cut_rows, "bass_hits": [(round(t0 + a, 2), b) for a, b in bass_hits],
       "high_hits": [(round(t0 + a, 2), b) for a, b in high_hits],
       "per_second": per_sec, "loudness_0.5s": loud}
json.dump(rep, open(f"{out}/report.json", "w"), indent=1)
print(json.dumps({k: rep[k] for k in ["duration", "n_cuts", "avg_shot_len", "cuts_on_bass_hit(±2.5f)", "cuts_on_any_hit(±2.5f)"]}))
