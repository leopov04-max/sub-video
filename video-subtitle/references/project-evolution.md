# Project evolution notes

These notes summarize reusable lessons from completed local subtitle projects. Use them as a taste map, not as files to copy wholesale.

## 1. 哀鸿 — basic Vietnamese lyric + useful notes

- Simple 1080p Vietnamese subtitle baseline.
- `Default`, `Singer`, and `Note` styles are enough for a first complete project.
- Cultural notes work best when the lyric line contains a marker like `[1]` and a `Note` event at the same timing contains the explanation.
- Avoid detached note markers; notes must visually attach to a specific lyric.

## 2. 花葬桃源 — title/credit and literary notes

- Adds stronger title/credit treatment with `Credit` and `CreditTitle`.
- Keeps notes as part of the lyric experience, not a separate glossary.
- Uses short fades to soften lyric transitions without hiding timing issues.
- Good model for literary allusions and poem/source explanations.

## 3. saya — bilingual hierarchy

- Uses paired English/Vietnamese dialogue with different styles.
- English is smaller/secondary; Vietnamese is primary.
- Useful for songs where both original/English and Vietnamese should be visible without crowding.
- Consistent paired timings reduce review effort.

## 4. nikke_outpost_off-duty_tales — scene-aware typesetting

- Uses fixed positions and a template comment for mirrored/vertical text.
- Good model when the original video has strong on-screen typography or character framing.
- Positioning can be more important than centered karaoke-style subtitles.
- Preserve helper comments explaining geometry formulas.

## 5. mountain-opus_prism_peak — bold title and large readable bilingual text

- Uses large, high-contrast typography and clear hierarchy.
- Good model for cinematic title/credit sequences.
- `WrapStyle: 2` and strong margins help with lyric length.
- Large Vietnamese lines can still look polished if outline and spacing are tuned.

## 6. nikke_Unbreakable_Sphere_ED_Theme — hardsub alignment and YouTube deliverables

- Uses English `Comment` lines as timing guides.
- Vietnamese lines align to existing hardsub and audio.
- Produces both ASS for review and SRT for YouTube upload.
- Good model when the final video has burned-in English and the Vietnamese layer must sit above or near it.

## 7. Tess_Happily_Ever_After_Snowbreak — soft romantic styling

- Uses title and credit centered on screen.
- Uses gentle fonts, outlines, fades, and bilingual pairing.
- Good model for image-based or soft montage videos.
- Final deliverables include rendered video and separate English/Vietnamese SRT.

## 8. Arknights_Endfield_Burning_Butterfly — trilingual, notes, and frame-aware layout

- Uses Chinese, English, and Vietnamese stacked inside a visible white frame.
- Uses note markers attached to lyrics and explanatory `Note` events.
- Cross-checks official lyrics video, frame extraction, and audio timing.
- Good model for high-complexity projects: multiple languages, fast chanting, note semantics, and strict layout boundaries.
