---
name: video-subtitle
description: Create, review, sync, style, export, and render subtitles for music videos using ASS/SRT. Use when working on vietsub projects, multi-language lyrics, Aegisub/libass styling, hardsub alignment, YouTube SRT exports, note/credit placement, preview frames, or final burn-in renders.
---

# Video Subtitle

Use this skill for music-video subtitle work where typography, timing, translation notes, and video-frame layout matter.

## Core workflow

1. Inspect the project folder before editing: identify source video, current `.ass`, lyrics/timing files, final renders, and any prior `.srt`.
2. Decide the subtitle model:
   - Vietnamese-only over existing hardsub.
   - Bilingual English/Vietnamese.
   - Trilingual Chinese/English/Vietnamese.
   - Scene-aware/typeset subtitles that move with the image.
3. Keep timing source-of-truth explicit:
   - If English/hardsub timing is trusted, sync all other languages to that cue id.
   - If official lyrics video exists, cross-check by frame extraction and audio waveform.
   - If translation is incomplete, keep empty target lines with stable timing.
4. Style for the actual background, not in isolation. Render preview frames for bright, dark, crowded, and longest-line scenes.
5. Validate with libass/ffmpeg before handoff.

## Reference routing

- Read `references/project-evolution.md` when choosing a style direction from prior projects.
- Read `references/ass-style-patterns.md` when creating or revising ASS styles.
- Read `references/timing-and-sync-workflow.md` when creating timings or syncing multiple languages.
- Read `references/notes-credits-and-layout.md` when adding notes, title cards, translator credit, or frame-specific placement.
- Read `references/export-render-checklist.md` before exporting SRT, rendering previews, or burning subtitles into video.

## Scripts

- `scripts/ass_audit.py <file.ass>`: summarize PlayRes, styles, events, comments, cue groups, note markers, and common note mistakes.
- `scripts/ass_to_srt.py <file.ass> --style <StyleName> --out <file.srt>`: export one ASS style to YouTube-friendly SRT.
- `scripts/render_preview_frames.ps1 -Video <video> -Ass <ass> -Times "00:01:06,00:03:58" -OutDir <dir>`: render still frames for visual QA.

## Defaults

- Use UTF-8 files.
- Prefer `ScaledBorderAndShadow: yes`.
- Use `PlayResX/Y` matching the working layout (`1920x1080` for HD, `2560x1440` for 1440p projects).
- Keep ASS comments for source-language guides when useful.
- Do not copy full copyrighted lyrics or source media into reusable templates.
