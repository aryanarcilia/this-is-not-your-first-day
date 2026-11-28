# Intro analysis tools

Read-only tools to break an INTRO into data an assistant can inspect.
They do not modify videos or CapCut projects. Outputs go to a scratch folder.

Setup (once, in a scratch dir): `python3 -m venv venv && ./venv/bin/pip install imageio-ffmpeg numpy pillow`
then link the ffmpeg binary from `venv/lib/python*/site-packages/imageio_ffmpeg/binaries/`.

| Script | Input | Output |
|---|---|---|
| `analyze_intro.py <ffmpeg> <video> <outdir> [start] [end]` | exported video + time range (no need to cut the file) | 2 fps contact sheets with cut markers, frame at each cut, timeline.png (brightness, change, loudness, bass, highs, voice-band), spectrogram.png, report.json (cuts vs bass/transient hits, per-second colour, loudness per 0.5 s) |
| `dense_sheet.py <ffmpeg> <video> <out.jpg> <start> <end> <fps>` | short range | dense contact sheet for fast passages (rewinds, glitch bursts) |
| `tempo.py <ffmpeg> <video> <start> <end>` | range | dominant beat periods / BPM by onset autocorrelation |
| `phrases.py <ffmpeg> <video> <start> <end> [min_gap]` | range with speech | spoken-phrase segments, pauses between them, relative level (whisper vs normal) |
| `capcut_dump.py <draft_content.json or draft_info.json> <start> <end>` | CapCut draft | every layer in the window, recursing into compound clips: media names, text, effects, transitions, animations, speed/reverse, volume, keyframed properties, masks |

CapCut drafts: `~/Movies/CapCut/User Data/Projects/com.lveditor.draft/<name>/draft_info.json`
or `/Volumes/PLExt/Capcut/CapCut Drafts/<name>/draft_content.json`.
A draft can be newer than the exported video; compare its order with the
export before trusting its timings.

Limits: these measure signals; they do not "hear" timbre or emotion. Speech
transcription needs a separate tool (e.g. whisper.cpp), not installed.
