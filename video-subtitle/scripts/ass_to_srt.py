#!/usr/bin/env python3
"""Export one ASS style to an SRT file."""

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path


EVENT_RE = re.compile(r"^(Dialogue|Comment):\s*(.*)$")
TAG_RE = re.compile(r"\{[^}]*\}")


def split_ass_event(payload: str) -> list[str]:
    return payload.split(",", 9)


def ass_time_to_srt(value: str) -> str:
    match = re.fullmatch(r"(\d+):(\d{2}):(\d{2})\.(\d{1,2})", value.strip())
    if not match:
        raise ValueError(f"Invalid ASS time: {value}")
    hours, minutes, seconds, centiseconds = match.groups()
    milliseconds = int(centiseconds.ljust(2, "0")) * 10
    return f"{int(hours):02d}:{int(minutes):02d}:{int(seconds):02d},{milliseconds:03d}"


def clean_text(value: str) -> str:
    value = TAG_RE.sub("", value)
    value = value.replace(r"\N", "\n").replace(r"\n", "\n")
    value = value.replace(r"\h", " ")
    value = value.replace("\\{", "{").replace("\\}", "}")
    lines = [" ".join(line.split()) for line in value.splitlines()]
    return "\n".join(line for line in lines if line).strip()


def export_srt(ass_path: Path, style: str, out_path: Path, include_comments: bool = False) -> int:
    entries = []
    for line in ass_path.read_text(encoding="utf-8-sig").splitlines():
        match = EVENT_RE.match(line)
        if not match:
            continue
        kind, payload = match.groups()
        if kind == "Comment" and not include_comments:
            continue
        fields = split_ass_event(payload)
        if len(fields) != 10:
            continue
        _layer, start, end, event_style, _name, _ml, _mr, _mv, _effect, text = fields
        if event_style != style:
            continue
        cleaned = clean_text(html.unescape(text))
        if not cleaned:
            continue
        entries.append((start, end, cleaned))

    entries.sort(key=lambda item: item[0])
    out_lines = []
    for index, (start, end, text) in enumerate(entries, 1):
        out_lines.extend(
            [
                str(index),
                f"{ass_time_to_srt(start)} --> {ass_time_to_srt(end)}",
                text,
                "",
            ]
        )
    out_path.write_text("\n".join(out_lines), encoding="utf-8")
    print(f"Exported {len(entries)} entries from style '{style}' to {out_path}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Export ASS dialogue events from one style to SRT.")
    parser.add_argument("ass", type=Path)
    parser.add_argument("--style", required=True, help="ASS style name to export")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--include-comments", action="store_true")
    args = parser.parse_args()
    return export_srt(args.ass, args.style, args.out, args.include_comments)


if __name__ == "__main__":
    raise SystemExit(main())
