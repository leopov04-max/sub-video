# Lyric and subtitle source research

Use sources for discovery and cross-checking only. Always verify lyrics against the official audio/video, especially for game OSTs, fan uploads, and songs with fast chants.

## Best first sources

- Official YouTube upload: description, pinned comment, embedded captions, or visible hardsub.
- Official music video / official lyric video.
- Publisher/game website, album page, soundtrack page, or streaming metadata.
- Existing project files in the local workspace.

## Chinese lyric sources

- `https://www.kugeci.com/` — 酷歌词, searchable Chinese lyric database. Good for finding Hanzi lyrics when official text is absent.
- NetEase Cloud Music, QQ Music, Kugou, Kuwo — useful for lyric display and metadata when accessible in the editor's region/account.
- YouTube lyric videos with Chinese/Pinyin/English overlays — useful for timing and romanization, but verify against audio.
- Search query patterns:
  - `"song title" 歌词`
  - `"song title" pinyin lyrics`
  - `"artist" "song title" lyrics`
  - `"song title" site:kugeci.com`

## English/Japanese/Korean lyric sources

- Official captions and descriptions first.
- Genius, Musixmatch, VocaDB/LyricWiki-style fandom pages, Lyrical Nonsense, AnimeLyrics, or game/community wikis may help, but treat them as secondary.
- For Japanese/Korean romanization, cross-check syllable timing by audio; romanized lyric pages often segment differently from sung phrasing.

## Subtitles and captions

- Use `yt-dlp --list-subs <url>` to see manual and automatic YouTube captions.
- Download official captions when available and keep them as timing references, not necessarily final text.
- Automatic captions are useful for rough timing but unreliable for lyrics, names, and non-native language lines.

## Verification rules

- Do not trust one lyric website blindly.
- Compare at least two sources when lyrics are not official.
- Preserve uncertain lines as comments or TODOs until checked.
- For chants/mantras, prefer visual official lyric timing plus audio waveform over speech recognition alone.
