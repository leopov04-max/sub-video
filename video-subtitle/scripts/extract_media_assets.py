#!/usr/bin/env python3
"""Extract frames and/or audio from a video with ffmpeg."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path


def require_ffmpeg() -> None:
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg not found. Install it first, e.g. winget install Gyan.FFmpeg")


def run(cmd: list[str], dry_run: bool) -> None:
    print(" ".join(f'"{part}"' if " " in part else part for part in cmd))
    if not dry_run:
        subprocess.run(cmd, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract frames/audio for subtitle timing and video assembly.")
    parser.add_argument("video", type=Path)
    parser.add_argument("--out-dir", type=Path, default=Path("extracted"))
    parser.add_argument("--frames-fps", type=float, default=0, help="Extract frames at this FPS. 0 disables frames.")
    parser.add_argument("--audio-format", choices=["wav", "mp3", "none"], default="wav")
    parser.add_argument("--start", default=None, help="Optional start time, e.g. 00:03:44")
    parser.add_argument("--to", default=None, help="Optional end time, e.g. 00:04:19")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    require_ffmpeg()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    common = ["ffmpeg", "-y", "-v", "error"]
    if args.start:
        common.extend(["-ss", args.start])
    if args.to:
        common.extend(["-to", args.to])
    common.extend(["-i", str(args.video)])

    if args.frames_fps and args.frames_fps > 0:
        frame_dir = args.out_dir / "frames"
        frame_dir.mkdir(parents=True, exist_ok=True)
        run(common + ["-vf", f"fps={args.frames_fps}", str(frame_dir / "frame_%06d.jpg")], args.dry_run)

    if args.audio_format != "none":
        out_audio = args.out_dir / f"{args.video.stem}.{args.audio_format}"
        if args.audio_format == "wav":
            cmd = common + ["-vn", "-ac", "1", "-ar", "48000", str(out_audio)]
        else:
            cmd = common + ["-vn", "-codec:a", "libmp3lame", "-b:a", "320k", str(out_audio)]
        run(cmd, args.dry_run)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
