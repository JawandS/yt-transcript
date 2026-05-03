#!/usr/bin/env python3
"""Extract transcripts from YouTube videos."""

import argparse
import re
import sys

from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import NoTranscriptFound, TranscriptsDisabled, VideoUnavailable


def extract_video_id(url_or_id: str) -> str:
    patterns = [
        r"(?:v=|youtu\.be/|embed/|shorts/)([a-zA-Z0-9_-]{11})",
        r"^([a-zA-Z0-9_-]{11})$",
    ]
    for pattern in patterns:
        match = re.search(pattern, url_or_id)
        if match:
            return match.group(1)
    raise ValueError(f"Could not extract video ID from: {url_or_id}")


def get_transcript(video_id: str, languages: list[str] | None = None, timestamps: bool = False) -> str:
    ytt = YouTubeTranscriptApi()
    transcript = ytt.fetch(video_id, languages=languages or ["en"])

    if timestamps:
        lines = [f"[{snippet.start:.1f}s] {snippet.text}" for snippet in transcript]
    else:
        lines = [snippet.text for snippet in transcript]

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Extract transcript from a YouTube video")
    parser.add_argument("video", help="YouTube URL or video ID")
    parser.add_argument("-l", "--languages", nargs="+", default=["en"],
                        help="Language codes in preference order (default: en)")
    parser.add_argument("-t", "--timestamps", action="store_true",
                        help="Include timestamps")
    parser.add_argument("-o", "--output", help="Output file (default: stdout)")
    args = parser.parse_args()

    try:
        video_id = extract_video_id(args.video)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    try:
        text = get_transcript(video_id, args.languages, args.timestamps)
    except TranscriptsDisabled:
        print(f"Error: Transcripts are disabled for video {video_id}", file=sys.stderr)
        sys.exit(1)
    except NoTranscriptFound:
        print(f"Error: No transcript found for video {video_id} in languages: {args.languages}", file=sys.stderr)
        sys.exit(1)
    except VideoUnavailable:
        print(f"Error: Video {video_id} is unavailable", file=sys.stderr)
        sys.exit(1)

    if args.output:
        with open(args.output, "w") as f:
            f.write(text)
        print(f"Transcript saved to {args.output}")
    else:
        print(text)


if __name__ == "__main__":
    main()
