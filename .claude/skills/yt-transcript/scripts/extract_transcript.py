# /// script
# requires-python = ">=3.11"
# dependencies = ["youtube-transcript-api"]
# ///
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


def main():
    parser = argparse.ArgumentParser(description="Extract transcript from a YouTube video")
    parser.add_argument("--video", required=True, help="YouTube URL or video ID")
    parser.add_argument("--languages", nargs="+", default=["en"], help="Language codes in preference order")
    parser.add_argument("--timestamps", action="store_true", help="Include timestamps")
    parser.add_argument("--output", help="Output file path (default: stdout)")
    args = parser.parse_args()

    try:
        video_id = extract_video_id(args.video)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    try:
        transcript = YouTubeTranscriptApi().fetch(video_id, languages=args.languages)
    except TranscriptsDisabled:
        print(f"Error: Transcripts are disabled for {video_id}", file=sys.stderr)
        sys.exit(1)
    except NoTranscriptFound:
        print(f"Error: No transcript found in languages: {args.languages}", file=sys.stderr)
        sys.exit(1)
    except VideoUnavailable:
        print(f"Error: Video {video_id} is unavailable", file=sys.stderr)
        sys.exit(1)

    if args.timestamps:
        lines = [f"[{s.start:.1f}s] {s.text}" for s in transcript]
    else:
        lines = [s.text for s in transcript]
    text = "\n".join(lines)

    if args.output:
        with open(args.output, "w") as f:
            f.write(text)
        print(f"Saved to {args.output} ({len(lines)} lines)")
    else:
        print(text)


main()
