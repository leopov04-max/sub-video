# Export and render checklist

## Before handoff

- Confirm file encoding is UTF-8.
- Run libass/ffmpeg syntax check.
- Confirm no detached note markers remain.
- Confirm all cue groups in multi-language ASS share intended timing.
- Render preview frames for:
  - longest Vietnamese line,
  - note line,
  - bright background,
  - dark background,
  - title/credit frame,
  - final chorus or chant.

## SRT export

- Export one SRT per language/style for YouTube.
- Strip ASS override tags.
- Convert `\N` to newline.
- Do not include style-only comments.
- Use source-of-truth timing requested by the user.

## Burn-in render

- Use ASS burn-in with ffmpeg/libass after visual approval.
- Keep source video codec/quality goals explicit.
- For upload-ready videos, prefer a sane H.264/AAC MP4 unless the user requests otherwise.
- Keep `.ass` as the primary editable deliverable.

## Repository hygiene

- Do not commit source videos, audio, rendered videos, raw frames, or OCR crops to reusable skill repos.
- Commit only scripts, templates, and reference material.
- Keep generated preview frames temporary.
