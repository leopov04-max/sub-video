#!/usr/bin/env python3
"""Download YouTube video or MP3 for subtitle projects using yt-dlp."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path


YTDLP_URL = "https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp.exe"


def configure_console() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def add_winget_links_to_path() -> None:
    local_appdata = os.environ.get("LOCALAPPDATA")
    if not local_appdata:
        return
    winget_links = Path(local_appdata) / "Microsoft" / "WinGet" / "Links"
    if winget_links.exists():
        os.environ["PATH"] = str(winget_links) + os.pathsep + os.environ.get("PATH", "")


def has_ffmpeg() -> bool:
    return shutil.which("ffmpeg") is not None


def ensure_ytdlp(base_dir: Path) -> str:
    existing = shutil.which("yt-dlp") or shutil.which("yt-dlp.exe")
    if existing:
        return existing

    exe = base_dir / "yt-dlp.exe"
    if exe.exists():
        return str(exe)

    print("[*] yt-dlp not found; downloading yt-dlp.exe...")
    req = urllib.request.Request(YTDLP_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=90) as response:
        exe.write_bytes(response.read())
    return str(exe)


def quality_limit(quality: str, ffmpeg_ready: bool) -> str:
    if quality == "auto":
        return "2160" if ffmpeg_ready else "720"
    if quality == "best":
        return "9999"
    return quality.removesuffix("p")


def build_cmd(args: argparse.Namespace, ytdlp: str, ffmpeg_ready: bool) -> list[str] | None:
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = [
        ytdlp,
        args.url,
        "--output",
        str(out_dir / "%(title).180B [%(id)s].%(ext)s"),
        "--windows-filenames",
        "--no-playlist",
        "--concurrent-fragments",
        str(args.concurrent_fragments),
        "--retries",
        "10",
        "--fragment-retries",
        "10",
        "--no-mtime",
    ]

    if args.update:
        cmd.insert(1, "--update")

    if args.mode == "mp3":
        if not ffmpeg_ready:
            print("[-] MP3 extraction requires ffmpeg.")
            return None
        cmd.extend(["-f", "bestaudio/best", "--extract-audio", "--audio-format", "mp3", "--audio-quality", "320K"])
        return cmd

    limit = quality_limit(args.quality, ffmpeg_ready)
    if ffmpeg_ready:
        fmt = (
            f"bv*[height<={limit}][ext=mp4]+ba[ext=m4a]/"
            f"bv*[height<={limit}]+ba/"
            f"b[height<={limit}][ext=mp4]/"
            f"best[height<={limit}]/best"
        )
        cmd.extend(["-f", fmt, "--merge-output-format", "mp4"])
    else:
        fmt = f"best[height<={limit}][ext=mp4]/best[ext=mp4]/best"
        cmd.extend(["-f", fmt])
    return cmd


def main() -> int:
    configure_console()
    add_winget_links_to_path()
    parser = argparse.ArgumentParser(description="Download YouTube media for subtitle projects.")
    parser.add_argument("url")
    parser.add_argument("--mode", choices=["video", "mp3"], default="video")
    parser.add_argument("--quality", choices=["auto", "best", "2160p", "1440p", "1080p", "720p", "480p"], default="best")
    parser.add_argument("--out-dir", type=Path, default=Path("downloads"))
    parser.add_argument("--concurrent-fragments", type=int, default=8)
    parser.add_argument("--update", action="store_true", help="Ask yt-dlp to update before downloading.")
    args = parser.parse_args()

    ytdlp = ensure_ytdlp(Path.cwd())
    ffmpeg_ready = has_ffmpeg()
    cmd = build_cmd(args, ytdlp, ffmpeg_ready)
    if cmd is None:
        return 2

    print("[*] Running:", " ".join(f'"{part}"' if " " in part else part for part in cmd))
    return subprocess.run(cmd).returncode


if __name__ == "__main__":
    raise SystemExit(main())
