#!/usr/bin/env python3
"""Turn an approved generated still into a subtle Ken Burns video segment."""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("output", type=Path, help="Output MP4 path")
    parser.add_argument("--duration", type=float, required=True)
    parser.add_argument("--fps", type=int, default=25)
    parser.add_argument("--width", type=int, default=1920)
    parser.add_argument("--height", type=int, default=1080)
    parser.add_argument("--zoom", type=float, default=1.06)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        sys.exit("FFmpeg not found on PATH.")
    if not args.image.is_file():
        sys.exit(f"Image not found: {args.image}")
    if args.duration <= 0 or args.fps <= 0:
        sys.exit("Duration and fps must be positive.")
    if args.zoom < 1 or args.zoom > 1.2:
        sys.exit("Zoom must be between 1.0 and 1.2.")
    if args.output.exists() and not args.overwrite:
        sys.exit(f"Refusing to overwrite existing file: {args.output}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    frames = round(args.duration * args.fps)
    zoom_step = (args.zoom - 1) / max(frames - 1, 1)
    video_filter = (
        f"scale={args.width}:{args.height}:force_original_aspect_ratio=increase,"
        f"crop={args.width}:{args.height},"
        f"zoompan=z='min(zoom+{zoom_step:.8f},{args.zoom})':"
        f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
        f"d=1:s={args.width}x{args.height}:fps={args.fps},"
        "format=yuv420p"
    )
    command = [
        ffmpeg, "-hide_banner", "-v", "error", "-y" if args.overwrite else "-n",
        "-loop", "1", "-i", str(args.image),
        "-vf", video_filter, "-frames:v", str(frames),
        "-an", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
        "-movflags", "+faststart", str(args.output),
    ]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode:
        sys.exit(f"FFmpeg failed:\n{result.stderr[-2000:]}")
    print(f"Created {args.output} ({frames} frames, {args.duration:.2f}s)")


if __name__ == "__main__":
    main()
