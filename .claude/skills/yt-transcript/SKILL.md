---
name: yt-transcript
description: Extract, save, or summarize transcripts from YouTube videos. Use this skill whenever the user provides a YouTube URL or video ID and wants the transcript content, wants to know what a video says, wants a summary or key points from a video, or wants to save a transcript to a file. Trigger even when the user doesn't say "transcript" explicitly — if they share a YouTube link and ask about its content, use this skill.
---

# YouTube Transcript Extractor

## Intent detection

Before running, determine what the user wants:

- **save** — user says "save", "store", "write to file", "download", gives a filename, or otherwise wants a file on disk.
- **summarize** — user says "summarize", "tldr", "what is this about", "key points", "what does this video say".
- **both** — user wants a file and a summary.
- **print** — default when none of the above apply; print the transcript to the conversation.

## How to run

The extraction script is at `scripts/extract_transcript.py` within this skill's directory. Run it with `uv` — it handles the `youtube-transcript-api` dependency automatically via PEP 723 inline metadata.

```bash
uv run <skill-base-dir>/scripts/extract_transcript.py --video "<URL_OR_ID>" [--timestamps] [--languages en es ...]
```

- **save**: add `--output <filename>`. Infer a sensible name (e.g. `transcript.txt`) if the user didn't give one.
- **summarize**: omit `--output`; use stdout as input for your summary.
- **both**: add `--output <filename>` and summarize the captured output.
- **print**: omit `--output`; print stdout to the conversation.

## After running

- **print**: show full transcript if ≤500 lines; otherwise show first 50 lines and offer to print more or summarize.
- **save**: confirm the file path and line count. Do not dump the transcript.
- **summarize**: write an overview paragraph followed by bullet points for key topics/takeaways. No raw transcript unless asked.
- **both**: confirm the file path, then present the summary.
