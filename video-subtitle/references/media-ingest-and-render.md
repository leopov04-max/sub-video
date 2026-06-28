# Media ingest and render workflow

## YouTube download

- Use `scripts/download_youtube_media.py` for repeatable project downloads.
- Prefer `--mode video --quality best` when the goal is editing or final burn-in.
- Prefer `--mode mp3` only for translation/timing drafts or audio-only references.
- Keep downloaded media in the project folder, not inside this reusable skill repo.
- If ffmpeg is installed, yt-dlp can merge best video and best audio into MP4. If ffmpeg is missing, expect lower-quality progressive MP4 fallback.

Example:

```powershell
python video-subtitle/scripts/download_youtube_media.py "https://youtu.be/VIDEO_ID" --mode video --quality 1440p --out-dir project_name
python video-subtitle/scripts/download_youtube_media.py "https://youtu.be/VIDEO_ID" --mode mp3 --out-dir project_name
```

## Extract video into frames and audio

- Use frame extraction for OCR, background cleanup, thumbnail selection, and timing comparison.
- Use low FPS such as `1` or `2` for browsing; use higher FPS only around fast subtitle transitions.
- Extract WAV for waveform/recognition work; extract MP3 only for lightweight listening.

Example:

```powershell
python video-subtitle/scripts/extract_media_assets.py input.mp4 --frames-fps 2 --audio-format wav --out-dir extracted
```

## Build video from image and audio

- Use a still image plus audio when the source is a song cover/artwork video.
- Use H.264/AAC MP4 for YouTube.
- Use `-PixFmt yuv420p` for compatibility.
- Use `-CRF 16` to `18` for high-quality uploads; use lower CRF only if file size is acceptable.
- Add `-Ass` only after visual approval of the subtitle layout.

Example:

```powershell
powershell -ExecutionPolicy Bypass -File video-subtitle/scripts/make_youtube_video.ps1 `
  -Image cover.png `
  -Audio song.wav `
  -Ass subtitles.ass `
  -Out final_upload.mp4 `
  -Width 2560 -Height 1440 -Fps 30 -CRF 16
```

## Render final from video and ASS

- Keep the editable `.ass` as the source of truth.
- Render test frames first, then short clips around risky sections, then the full video.
- For full burn-in from an existing video, use ffmpeg with the `ass=` filter and H.264/AAC output.

Example:

```powershell
ffmpeg -i input.mp4 -vf "ass='subtitles.ass'" -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 320k final.mp4
```
