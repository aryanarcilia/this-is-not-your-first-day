"""Mix a CapCut draft's audio tracks (clip volumes, source trims, placement) and
measure EBU R128 loudness / true peak, or render the mix to a WAV.

CapCut-side processing (voice changers like David, voice filters like Lo-Fi,
CapCut effects) is NOT simulated: report that next to the numbers.

Usage:  python3 tools/capcut/mix_measure.py <draft name> [--ffmpeg PATH] [--out mix.wav]
"""
import argparse, json, os, shutil, subprocess

ap = argparse.ArgumentParser()
ap.add_argument("name")
ap.add_argument("--ffmpeg", default=os.environ.get("FFMPEG") or shutil.which("ffmpeg") or "ffmpeg")
ap.add_argument("--out")
a = ap.parse_args()
root = os.path.expanduser(f"~/Movies/CapCut/User Data/Projects/com.lveditor.draft/{a.name}")
d = json.load(open(os.path.join(root, "draft_info.json")))
A = {m["id"]: m["path"] for m in d["materials"]["audios"]}
ins, fl = [], []
for t in d["tracks"]:
    if t["type"] != "audio":
        continue
    for s in t["segments"]:
        p = A[s["material_id"]]
        if "_draftpath_placeholder_" in p:          # CapCut rewrites paths after opening
            p = os.path.join(root, p.split("_##/", 1)[1])
        i = len(ins) // 2
        ins += ["-i", p]
        ss, du = s["source_timerange"]["start"] / 1e6, s["source_timerange"]["duration"] / 1e6
        st = s["target_timerange"]["start"] / 1e6
        fl.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim={ss}:{ss + du},asetpts=PTS-STARTPTS,"
                  f"volume={s['volume']},adelay={int(st * 1000)}:all=1[a{i}]")
n = len(fl)
mix = ";".join(fl) + ";" + "".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0"
if a.out:
    subprocess.run([a.ffmpeg, "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", mix + "[o]", "-map", "[o]", a.out], check=True)
    print(a.out)
else:
    r = subprocess.run([a.ffmpeg, "-nostdin", "-nostats", *ins, "-filter_complex", mix + ",ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True, text=True).stderr.splitlines()
    k = max((i for i, l in enumerate(r) if "Summary" in l), default=len(r) - 20)
    print("\n".join(r[k:]))
