# sub-video

Reusable Codex skill and reference notes for creating polished music-video subtitles.

This repository is built from local subtitle projects in `D:\edit_video\project_sub`, ordered from early experiments to the current workflow:

1. `哀鸿`
2. `花葬桃源`
3. `saya`
4. `nikke_outpost_off-duty_tales`
5. `mountain-opus_prism_peak`
6. `nikke_Unbreakable_Sphere_ED_Theme`
7. `Tess_Happily_Ever_After_Snowbreak`
8. `Arknights_Endfield_Burning_Butterfly`

The repo intentionally contains only reusable instructions, templates, and helper scripts. It does not include source videos, audio, full lyrics, or finished subtitle files from the original projects.

## Contents

- `video-subtitle/SKILL.md` — main Codex skill.
- `video-subtitle/references/` — detailed workflow notes.
- `video-subtitle/assets/templates/` — safe placeholder ASS templates.
- `video-subtitle/scripts/` — helpers for YouTube download, media extraction, ASS auditing, SRT export, preview rendering, and upload-ready video assembly.

## Quick checks

```powershell
python C:/Users/Admin/.codex/skills/.system/skill-creator/scripts/quick_validate.py video-subtitle
python video-subtitle/scripts/ass_audit.py ../Arknights_Endfield_Burning_Butterfly/Butterfly_in_Ashes.3lang.ass
python video-subtitle/scripts/download_youtube_media.py "https://youtu.be/VIDEO_ID" --mode video --quality 1440p --out-dir downloads
python video-subtitle/scripts/extract_media_assets.py input.mp4 --frames-fps 1 --audio-format wav --out-dir assets_out
```
