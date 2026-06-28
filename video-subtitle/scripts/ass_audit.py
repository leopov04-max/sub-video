#!/usr/bin/env python3
"""Audit ASS subtitle files for style, cue, and note hygiene."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path


EVENT_RE = re.compile(r"^(Dialogue|Comment):\s*(.*)$")
STYLE_RE = re.compile(r"^Style:\s*([^,]+),")
NOTE_MARKER_RE = re.compile(r"\[(\d+)\]")
NOTE_TEXT_RE = re.compile(r"\((\d+)\.")
CUE_NAME_RE = re.compile(r"^([A-Za-z]+)-(\d+)$")
LYRIC_CUE_PREFIXES = {"CN", "EN", "VI", "ZH", "JP", "KR"}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def split_ass_event(payload: str) -> list[str]:
    """Split ASS event payload into 10 fields, preserving commas in Text."""
    return payload.split(",", 9)


def parse_file(path: Path) -> dict:
    text = path.read_text(encoding="utf-8-sig")
    lines = text.splitlines()

    info = {}
    styles = []
    events = []

    for lineno, line in enumerate(lines, 1):
        if ":" in line and line.split(":", 1)[0] in {
            "PlayResX",
            "PlayResY",
            "WrapStyle",
            "ScaledBorderAndShadow",
        }:
            key, value = line.split(":", 1)
            info[key.strip()] = value.strip()

        style_match = STYLE_RE.match(line)
        if style_match:
            styles.append(style_match.group(1))

        event_match = EVENT_RE.match(line)
        if event_match:
            kind, payload = event_match.groups()
            fields = split_ass_event(payload)
            if len(fields) == 10:
                layer, start, end, style, name, ml, mr, mv, effect, body = fields
                events.append(
                    {
                        "lineno": lineno,
                        "kind": kind,
                        "layer": layer,
                        "start": start,
                        "end": end,
                        "style": style,
                        "name": name,
                        "text": body,
                    }
                )

    return {"info": info, "styles": styles, "events": events}


def audit(path: Path) -> int:
    parsed = parse_file(path)
    info = parsed["info"]
    styles = parsed["styles"]
    events = parsed["events"]

    print(f"File: {path}")
    print(f"PlayRes: {info.get('PlayResX', '?')}x{info.get('PlayResY', '?')}")
    print(f"WrapStyle: {info.get('WrapStyle', '?')}")
    print(f"ScaledBorderAndShadow: {info.get('ScaledBorderAndShadow', '?')}")
    print(f"Styles ({len(styles)}): {', '.join(styles)}")

    by_kind = Counter(event["kind"] for event in events)
    by_style = Counter(event["style"] for event in events if event["kind"] == "Dialogue")
    print(f"Events: {len(events)}  Dialogue: {by_kind['Dialogue']}  Comment: {by_kind['Comment']}")
    print("Dialogue by style:")
    for style, count in by_style.most_common():
        print(f"  {style}: {count}")

    cue_groups: dict[str, dict[str, tuple[str, str, int]]] = defaultdict(dict)
    for event in events:
        match = CUE_NAME_RE.match(event["name"])
        if match:
            lang, number = match.groups()
            if lang.upper() not in LYRIC_CUE_PREFIXES:
                continue
            cue_groups[number][lang] = (event["start"], event["end"], event["lineno"])
    if cue_groups:
        print(f"Cue groups: {len(cue_groups)}")
        mismatches = []
        for number, langs in sorted(cue_groups.items(), key=lambda item: int(item[0])):
            timings = {(start, end) for start, end, _ in langs.values()}
            if len(timings) > 1:
                mismatches.append((number, langs))
        if mismatches:
            print("Cue timing mismatches:")
            for number, langs in mismatches[:20]:
                detail = ", ".join(
                    f"{lang}={start}->{end}@L{lineno}"
                    for lang, (start, end, lineno) in sorted(langs.items())
                )
                print(f"  {number}: {detail}")
        else:
            print("Cue timing mismatches: none")

    lyric_markers = defaultdict(list)
    note_texts = defaultdict(list)
    for event in events:
        text = event["text"]
        if event["style"].lower().startswith("note"):
            for marker in NOTE_TEXT_RE.findall(text):
                note_texts[marker].append(event)
        else:
            for marker in NOTE_MARKER_RE.findall(text):
                lyric_markers[marker].append(event)

    warnings = []
    all_markers = sorted(set(lyric_markers) | set(note_texts), key=int)
    if all_markers:
        print("Notes:")
        for marker in all_markers:
            lyric_count = len(lyric_markers.get(marker, []))
            note_count = len(note_texts.get(marker, []))
            print(f"  [{marker}] lyric markers={lyric_count}, note explanations={note_count}")
            if lyric_count == 0:
                warnings.append(f"note ({marker}.) has no lyric marker")
            if note_count == 0:
                warnings.append(f"lyric marker [{marker}] has no Note explanation")

    standalone_note_markers = [
        event
        for event in events
        if event["style"].lower().startswith("note")
        and re.fullmatch(r"\{[^}]*\}\s*\[\d+\]\s*", event["text"])
    ]
    for event in standalone_note_markers:
        warnings.append(f"standalone note marker at line {event['lineno']}: {event['text']}")

    if warnings:
        print("Warnings:")
        for warning in warnings:
            print(f"  - {warning}")
        return 1

    print("Warnings: none")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit ASS subtitle structure.")
    parser.add_argument("ass", type=Path)
    args = parser.parse_args()
    return audit(args.ass)


if __name__ == "__main__":
    raise SystemExit(main())
