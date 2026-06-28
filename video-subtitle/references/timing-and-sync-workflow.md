# Timing and sync workflow

## Start from the strongest timing source

Use the best available timing source in this order:

1. Existing official lyric/hardsub timing.
2. User-corrected ASS timing.
3. Audio waveform plus known lyrics.
4. Speech/lyric recognition model output.
5. Manual listening and frame-by-frame adjustment.

## Multi-language sync

- Choose one language as the source of truth, usually English guide or user-corrected Vietnamese.
- Match all other languages by cue id, not by line order alone.
- Keep ids stable: `CN-12`, `EN-12`, `VI-12`.
- After manual edits, run an audit to find cue groups where start/end times differ.

## Official lyrics video workflow

1. Extract frames around the disputed section.
2. Crop the subtitle area if needed.
3. Add visible timestamps to contact sheets.
4. Read active lines, not faded previous/next lines.
5. Cross-check against audio waveform for entrances and long holds.
6. Keep fast overlapping chanting readable by merging short cues when needed.

## Hardsub alignment

- When a source video has burned-in English, use it as a visual anchor.
- Account for hardsub fade-in/out; visual text may appear before or after the sung syllable.
- If the user hand-corrects timestamps, treat those as authoritative unless there is a clear mismatch.

## Long or fast lines

- Prefer semantic grouping over per-syllable karaoke unless explicitly requested.
- For fast chants, merge related phrases so the viewer can read them.
- Use shorter fades and avoid excessive blur.
- Keep translation meaning intact when merging lines.
