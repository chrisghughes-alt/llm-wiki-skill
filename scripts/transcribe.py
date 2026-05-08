#!/usr/bin/env python3
"""Fetch YouTube transcript and save as timestamped markdown to raw/.

Usage:
    python scripts/transcribe.py <youtube-url>

Outputs a markdown file to raw/ with YAML frontmatter and timestamped transcript.
Optionally enriches metadata via yt-dlp if installed.
"""

import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(url: str) -> str:
    """Extract the 11-character video ID from a YouTube URL.

    Supports standard, short, and embed URL formats.
    Raises ValueError if no video ID can be found.
    """
    match = re.search(
        r"(?:v=|/v/|youtu\.be/|/embed/)([a-zA-Z0-9_-]{11})", url
    )
    if not match:
        raise ValueError(f"Could not extract video ID from: {url}")
    return match.group(1)


def format_timestamp(seconds: float) -> str:
    """Convert seconds to [MM:SS] format."""
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    return f"[{minutes:02d}:{secs:02d}]"


def format_transcript(entries: list[dict]) -> str:
    """Format transcript entries as timestamped lines.

    Each entry is a dict with 'start' (float seconds) and 'text' (str).
    Returns one line per entry: [MM:SS] text
    """
    lines = []
    for entry in entries:
        ts = format_timestamp(entry["start"])
        text = entry["text"].strip()
        lines.append(f"{ts} {text}")
    return "\n".join(lines)


def fetch_metadata(url: str) -> dict:
    """Fetch video metadata via yt-dlp if available.

    Returns a dict with title, channel, published, duration.
    All values are strings. Returns empty strings if yt-dlp is not
    installed or fails.
    """
    try:
        result = subprocess.run(
            ["yt-dlp", "--dump-json", "--no-download", url],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if result.returncode == 0:
            data = json.loads(result.stdout)
            duration_s = data.get("duration", 0) or 0
            minutes = int(duration_s // 60)
            secs = int(duration_s % 60)
            published = data.get("upload_date", "") or ""
            if len(published) == 8:
                published = f"{published[:4]}-{published[4:6]}-{published[6:8]}"
            return {
                "title": data.get("title", ""),
                "channel": data.get("channel", data.get("uploader", "")),
                "published": published,
                "duration": f"{minutes:02d}:{secs:02d}",
            }
    except (FileNotFoundError, subprocess.TimeoutExpired, json.JSONDecodeError):
        pass
    return {"title": "", "channel": "", "published": "", "duration": ""}


def build_markdown(
    url: str, meta: dict, transcript_text: str, video_id: str
) -> str:
    """Build the full markdown document with frontmatter and transcript."""
    today = date.today().isoformat()
    title = meta["title"] or video_id
    return (
        f'---\n'
        f'type: video\n'
        f'title: "{title}"\n'
        f'url: {url}\n'
        f'channel: "{meta["channel"]}"\n'
        f'published: {meta["published"]}\n'
        f'transcribed: {today}\n'
        f'duration: "{meta["duration"]}"\n'
        f'---\n'
        f'\n'
        f'# {title}\n'
        f'\n'
        f'## Transcript\n'
        f'\n'
        f'{transcript_text}\n'
    )


def sanitize_filename(name: str) -> str:
    """Remove characters not safe for filenames."""
    return re.sub(r'[<>:"/\\|?*]', "", name)[:100]


def main():
    if len(sys.argv) != 2:
        print(f"Usage: python {sys.argv[0]} <youtube-url>", file=sys.stderr)
        sys.exit(1)

    url = sys.argv[1]
    video_id = extract_video_id(url)

    print(f"Fetching metadata for {video_id}...")
    meta = fetch_metadata(url)

    print(f"Fetching transcript for {video_id}...")
    ytt_api = YouTubeTranscriptApi()
    transcript = ytt_api.fetch(video_id)
    entries = [{"start": s.start, "text": s.text} for s in transcript]

    transcript_text = format_transcript(entries)
    markdown = build_markdown(url, meta, transcript_text, video_id)

    title = meta["title"] or video_id
    safe_title = sanitize_filename(title)
    vault_root = Path.cwd()
    output_path = vault_root / "raw" / f"{safe_title}.md"
    if not output_path.parent.exists():
        print(f"Error: no raw/ directory in current folder ({vault_root}). Run this from a wiki vault root.", file=sys.stderr)
        sys.exit(2)
    output_path.write_text(markdown, encoding="utf-8")
    print(f"Saved: {output_path}")


if __name__ == "__main__":
    main()
