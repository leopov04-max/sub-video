# Notes, credits, and layout

## Translation notes

- Put the marker in the lyric itself: `... Lan nhân [1]`.
- Put the explanation in a `Note` dialogue with the same or covering timing:
  - `(1. Lan Nhân Nhứ Quả / 兰因絮果: mối tình khởi đầu đẹp đẽ nhưng kết thúc tan tác, chia ly)`
- Do not show a standalone `[1]` without explanation.
- Do not show a glossary at the start unless the user explicitly wants one.
- Number notes in chronological order of first appearance.
- If a note applies to a whole chorus, time the `Note` event over that chorus and attach the marker to the first relevant lyric line.

## Credits

- Add only credits that are useful and not already obvious in the source video.
- Keep translator/group credit short:
  - `Nhóm dịch: Observer Team`
  - `Bản dịch tiếng Việt bởi: Askarefr`
- If a source video already has official staff credits, avoid duplicating all of them unless requested.
- Title/credit overlays should not compete with lyrics.

## Layout

- Design around the actual background zones:
  - keep subtitles inside intended white/empty frames,
  - avoid faces,
  - avoid existing hardsubs,
  - avoid UI text or game logos.
- Render still previews at the longest line, brightest frame, darkest frame, and any note frame.
- For 3-language stacks, keep the hierarchy clear:
  - Chinese/source line at top,
  - English middle and smaller,
  - Vietnamese bottom and most readable.

## When to comment instead of delete

- Comment out optional title/credit overlays if the user may want to restore them.
- Delete obsolete note lines when they are misleading.
- Keep timing/source guide comments if they aid future editing.
