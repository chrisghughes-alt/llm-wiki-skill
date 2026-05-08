---
name: transcribe
description: Transcribe a YouTube video and prepare it for wiki ingest. Fetches the transcript with timestamps and saves to raw/. Use when the user shares a YouTube URL. Invoke with /transcribe <youtube-url>.
---

# Transcribe

Transcribe a YouTube video and save the timestamped transcript to the active vault's `raw/`. Optionally chains into `/ingest` to process the transcript into the wiki.

## Input

- `/transcribe <youtube-url>` — required: the YouTube URL

If no URL is provided, ask the user for one.

## Workflow

Follow every step. Do not skip steps.

### Step 1: Validate URL

Check that the URL is a valid YouTube link. It should contain `youtube.com/watch`, `youtu.be/`, or `youtube.com/embed/`.

If the URL is not a YouTube link, tell the user: "This doesn't look like a YouTube URL. Please provide a URL like `https://www.youtube.com/watch?v=...`" and stop.

### Step 2: Locate the script

The transcription script lives in the plugin at `../../scripts/transcribe.py` relative to this SKILL.md's directory. Resolve this to an absolute path using the skill's runtime base directory.

### Step 3: Run Transcription Script

Run the script from the active vault root, passing the URL as the only argument:

```bash
python <absolute-path-to-transcribe.py> <url>
```

The script writes its output to `<cwd>/raw/<safe-title>.md`. The current working directory must be the vault root, which contains a `raw/` folder.

This script:
- Fetches the transcript via the YouTube Transcript API
- Optionally enriches metadata via yt-dlp (if installed)
- Saves a markdown file to `raw/` with YAML frontmatter and timestamped transcript

If the script fails (e.g., no transcript available, network error, missing `raw/` directory), report the error to the user and stop.

### Step 4: Confirm Success

Read the output file from `raw/` (the script prints the path). Extract metadata from the frontmatter and report:

```
## Transcription Complete

**Title:** Video Title
**Channel:** Channel Name
**Duration:** MM:SS
**Transcript:** N lines saved to raw/<filename>.md
```

### Step 5: Offer Ingest (Standalone Only)

**If invoked standalone** (user typed `/transcribe` directly):

> "Ready to ingest this into the wiki? I'll run `/ingest` to process the transcript."

- If user agrees: invoke the `/ingest` skill with the transcript file path as the source.
- If user declines: stop. The transcript remains in `raw/` for later processing.

**If invoked from `/ingest`** (called as part of the ingest workflow):

Skip this step entirely. Return the transcript file path so the calling `/ingest` workflow can continue with Step 3 (Read Source Material).
