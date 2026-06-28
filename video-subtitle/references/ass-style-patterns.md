# ASS style patterns

## General rules

- Match `PlayResX/Y` to the intended layout. Do not blindly keep `1920x1080` for 1440p art.
- Use `ScaledBorderAndShadow: yes`.
- Keep all fonts available on the editing/render machine or choose safe Windows fonts.
- Prefer readable typography over decorative typography for final lyric lines.
- Preview on representative frames before deciding final sizes.

## Layering

- Use higher layers for notes, titles, or credits that must appear over lyrics.
- Use consistent layer ordering:
  - source/top language above,
  - English guide/secondary language middle,
  - Vietnamese primary line bottom,
  - notes or title overlays higher.

## Font and outline heuristics

- Bright backgrounds need stronger outline and subtle shadow.
- Dark backgrounds can use thinner outline but still need contrast.
- Soft/romantic videos work well with Cambria, Palatino Linotype, or similar serif fonts.
- Futuristic/game UI videos can use Chakra Petch, Segoe UI, Bahnschrift, or Microsoft YaHei UI.
- Chinese should use a CJK-capable font such as Microsoft YaHei UI or Noto Serif/Sans CJK.

## Size and spacing

- Tune size from the final frame, not from the ASS editor alone.
- For stacked 3-language layouts, keep enough vertical separation that outlines do not merge.
- Use `MarginV` for stable global placement, and `\pos` only when scene-specific placement is required.
- For very long Vietnamese lines, prefer light `\fscx85`–`\fscx95` before breaking into two lines if the design expects one line.

## Fade and blur

- Use short fades (`80–160ms`) for fast lyrics and chanting.
- Use longer fades (`300–500ms`) for slow ballads, title cards, or cinematic credits.
- Keep blur small (`\blur0.3`–`\blur0.5`) when used; too much blur reduces readability.

## Comments and guide lines

- Store source lyrics or English guide lines as `Comment` events when they aid review.
- Do not burn guide comments into final video.
- Keep cue ids stable (`EN-01`, `VI-01`, `CN-01`) when syncing languages mechanically.
