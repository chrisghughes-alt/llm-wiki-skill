---
name: ingest
description: Process a source into the wiki. Use when the user wants to add an article, video, link, idea, or inbox item to the wiki. Invoke with /ingest (process next inbox item) or /ingest <url-or-text> (conversational ingest).
---

# Ingest

Process a source into the wiki. Creates a Source page, updates Topic pages, flags contradictions, and maintains the index and log.

## Authority

This skill follows the editorial schema defined in `../../reference/schema.md` (relative to this SKILL.md's directory). Read it before performing the workflow if you are not already aware of its current contents.

## Input

- `/ingest` with no args: process the next item from `inbox/`
- `/ingest <url>`: conversational ingest of a URL
- `/ingest <text>`: conversational ingest of pasted text or an idea

## Workflow

Follow every step. Do not skip steps.

### Step 1: Determine Source

- If args contain a URL or text: this is a conversational ingest. The arg content is the source.
- If no args: scan `inbox/` for files. Pick the oldest file (by name or date). If `inbox/` is empty, tell the user "Inbox is empty. Share a URL or text to ingest, or drop a file in `inbox/`." and stop.

### Step 2: Classify Source

- If the source is a YouTube URL (contains `youtube.com/watch` or `youtu.be/`): invoke the `/transcribe` skill on the URL. The transcript will be saved to `raw/`. Use the transcript file as the source for the remaining steps.
- Otherwise: proceed to Step 3.

### Step 3: Read Source Material

Read the entire source. Understand the content, key claims, entities mentioned, and any positions taken before creating wiki artifacts.

### Step 4: Save Original to `raw/`

- **Inbox items:** Move the file from `inbox/` to `raw/`. Use `mv` or equivalent.
- **Conversational ingest (URL):** If you fetched web content, save it as a markdown file in `raw/`.
- **Conversational ingest (text/idea):** Save the raw text as a file in `raw/` (e.g., `raw/idea-short-description.md`).
- **Video transcripts:** Already saved by Step 2. No action needed.

The file in `raw/` is immutable from this point.

### Step 5: Read Existing Wiki

Read `wiki/index.md` to understand what already exists — existing topics, discussions, syntheses. This informs whether to create new pages or update existing ones.

### Step 6: Create Wiki Artifacts (One Pass)

Create all of the following in a single pass:

**Source page** in `wiki/`:
- Filename: `Source - <Title>.md`
- Frontmatter: type `source`, title, tags (proposed), created date, updated date
- Body: summary (2-3 paragraphs), key takeaways (bulleted), metadata about the original source

**Topic pages** — new or updated:
- For each significant concept, entity, tool, model, or pattern in the source:
  - If a Topic page exists: update it with new claims, attributed to this source. Follow the attribution convention from the schema: `As of [[Source - Name]], ...`
  - If no Topic page exists: create one. Filename: `Topic - <Name>.md`
- Every assertion must link back to the source page.

**Discussion pages** — if contradictions found:
- If the new source contradicts existing wiki content, create or update a Discussion page.
- Filename: `Discussion - <Topic>.md`
- Body preserves both positions with attribution. Does NOT resolve the contradiction.
- Update the relevant Topic page to link to the discussion: `See [[Discussion - Topic]] for competing views.`

**Update `wiki/index.md`:**
- Add entries for all new pages under the correct section (Sources, Topics, Discussions, etc.)
- Update metadata for modified pages (source count, updated date)
- Follow the index format from the schema.

**Append to `wiki/log.md`:**
- One entry with format: `## [YYYY-MM-DD] ingest | <Source Title>`
- Include: source page link, pages created, pages updated (with what changed), notes
- Follow the log format from the schema.

### Step 7: Present Summary

Present this structured summary to the user:

```
## Ingest Summary: [Source Title]

**Source:** [[Source - Title]] — one-line summary

**Key Takeaways:**
- Takeaway 1
- Takeaway 2
- Takeaway 3

**Pages Created:**
- [[Source - Title]] (source)
- [[Topic - Name]] (new topic)

**Pages Updated:**
- [[Topic - Name]] — added claim about X from this source
- [[Synthesis - Name]] — revised to reflect new data

**Contradictions Found:**
- [[Discussion - X vs Y]] — this source says A, but [[Source - Earlier]] said B
(or "None found" if no contradictions)

**Tags Proposed:** #tag1, #tag2, #tag3

Review the changes above. Let me know if you'd like any adjustments.
```

### Step 8: Wait for Feedback

- **Accept:** User is satisfied. Done.
- **Adjust:** User wants changes. Make the requested modifications to the wiki pages, re-update index/log if needed, and present the updated summary.
- **Reject:** User wants to undo everything. Revert all changes via `git checkout` to undo created/modified files.
