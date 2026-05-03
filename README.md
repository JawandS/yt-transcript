# yt-transcript

Extracts transcripts from YouTube videos. Usable as a standalone CLI script or automatically via the bundled Claude Code skill.

## Script usage

```bash
uv run main.py <URL or video ID> [options]
```

### Options

| Flag | Description |
|------|-------------|
| `-l / --languages` | Language codes in preference order (default: `en`) |
| `-t / --timestamps` | Prefix each line with `[Xs]` timestamp |
| `-o / --output FILE` | Write transcript to file instead of stdout |

### Examples

```bash
# Basic — print transcript to terminal
uv run main.py https://www.youtube.com/watch?v=dQw4w9WgXcQ

# Raw video ID, with timestamps
uv run main.py dQw4w9WgXcQ --timestamps

# Spanish preferred, fall back to English, save to file
uv run main.py dQw4w9WgXcQ --languages es en --output transcript.txt
```

## Claude Code skill

The skill lives in `.claude/skills/yt-transcript.md` (project-level) and `~/.claude/skills/yt-transcript.md` (global). Claude picks it up automatically — just ask:

> "Get the transcript for youtube.com/watch?v=..."
> "What does this video say? [URL]"

The skill is self-contained: the full Python script is embedded inline using [PEP 723](https://peps.python.org/pep-0723/) metadata, so `uv` installs `youtube-transcript-api` on the fly with no setup needed beyond having `uv` available.

## Dependencies

- [`youtube-transcript-api`](https://pypi.org/project/youtube-transcript-api/) — fetches transcripts without an API key
- [`uv`](https://docs.astral.sh/uv/) — runs the script (handles the venv)
