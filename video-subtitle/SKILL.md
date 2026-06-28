---
name: video-subtitle
description: Create, review, sync, style, export, and render subtitles for music videos using ASS/SRT. Use when working on vietsub projects, YouTube downloads, media extraction, image+audio video assembly, multi-language lyrics, Aegisub/libass styling, hardsub alignment, lyrics/subtitle source research, YouTube SRT exports, note/credit placement, preview frames, or final burn-in renders.
---

# Video Subtitle

Use this skill for music-video subtitle work where typography, timing, translation notes, and video-frame layout matter.

## Core workflow

1. Inspect the project folder before editing: identify source video, current `.ass`, lyrics/timing files, final renders, and any prior `.srt`.
2. Acquire or prepare media:
   - Download video/audio with `download_youtube_media.py` when given a YouTube URL.
   - Extract frames/audio with `extract_media_assets.py` when the user needs still images, waveform work, or image-based video assembly.
   - Assemble upload-ready video with `make_youtube_video.ps1` when the project is built from still image(s), audio, and optional ASS/SRT.
3. Decide the subtitle model:
   - Vietnamese-only over existing hardsub.
   - Bilingual English/Vietnamese.
   - Trilingual Chinese/English/Vietnamese.
   - Scene-aware/typeset subtitles that move with the image.
4. Keep timing source-of-truth explicit:
   - If English/hardsub timing is trusted, sync all other languages to that cue id.
   - If official lyrics video exists, cross-check by frame extraction and audio waveform.
   - If translation is incomplete, keep empty target lines with stable timing.
5. Style for the actual background, not in isolation. Render preview frames for bright, dark, crowded, and longest-line scenes.
6. Validate with libass/ffmpeg before handoff.

## Reference routing

- Read `references/project-evolution.md` when choosing a style direction from prior projects.
- Read `references/ass-style-patterns.md` when creating or revising ASS styles.
- Read `references/timing-and-sync-workflow.md` when creating timings or syncing multiple languages.
- Read `references/notes-credits-and-layout.md` when adding notes, title cards, translator credit, or frame-specific placement.
- Read `references/media-ingest-and-render.md` when downloading YouTube videos, extracting frames/audio, building image+audio videos, or rendering upload-ready MP4 files.
- Read `references/lyric-subtitle-sources.md` when researching source lyrics, official captions, hardsub videos, or third-party lyric sites such as kugeci.com.
- Read `references/export-render-checklist.md` before exporting SRT, rendering previews, or burning subtitles into video.

## Scripts

- `scripts/download_youtube_media.py <url> --mode video|mp3 --quality best|2160p|1440p|1080p|720p --out-dir <dir>`: download YouTube media using yt-dlp, auto-fetching `yt-dlp.exe` on Windows if needed.
- `scripts/extract_media_assets.py <video> --frames-fps 1 --audio-format wav --out-dir <dir>`: extract still frames and/or audio with ffmpeg.
- `scripts/make_youtube_video.ps1 -Image <image> -Audio <audio> -Out <mp4> [-Ass <ass>]`: build a high-quality YouTube-ready MP4 from still image, audio, and optional subtitles.
- `scripts/ass_audit.py <file.ass>`: summarize PlayRes, styles, events, comments, cue groups, note markers, and common note mistakes.
- `scripts/ass_to_srt.py <file.ass> --style <StyleName> --out <file.srt>`: export one ASS style to YouTube-friendly SRT.
- `scripts/render_preview_frames.ps1 -Video <video> -Ass <ass> -Times "00:01:06,00:03:58" -OutDir <dir>`: render still frames for visual QA.

## Defaults

- Use UTF-8 files.
- Prefer `ScaledBorderAndShadow: yes`.
- Use `PlayResX/Y` matching the working layout (`1920x1080` for HD, `2560x1440` for 1440p projects).
- Keep ASS comments for source-language guides when useful.
- Do not copy full copyrighted lyrics or source media into reusable templates.
