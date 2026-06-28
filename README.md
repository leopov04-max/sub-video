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
- `video-subtitle/scripts/` — small helpers for ASS auditing, SRT export, and preview rendering.

## Quick checks

```powershell
python C:/Users/Admin/.codex/skills/.system/skill-creator/scripts/quick_validate.py video-subtitle
python video-subtitle/scripts/ass_audit.py ../Arknights_Endfield_Burning_Butterfly/Butterfly_in_Ashes.3lang.ass
```
