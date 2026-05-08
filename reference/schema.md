# LLM Wiki — Schema

This file defines how an LLM operates as a wiki maintainer. It encodes editorial principles, page conventions, and workflows. It is the canonical authority for the `/ingest`, `/query`, `/lint`, `/transcribe`, `/status`, and `/new-wiki` skills.

## Project Structure

- `raw/` — Immutable source documents. Read from, never modify. `raw/assets/` holds images/diagrams.
- `inbox/` — Quick-capture drop zone. Anything here is unprocessed.
- `wiki/` — Flat directory of LLM-maintained wiki pages. All pages are peers — no subdirectories.
- `wiki/index.md` — Content catalog. Read this first when answering queries or deciding where new info belongs.
- `wiki/log.md` — Chronological, append-only record of all operations.

## Editorial Principles

These are non-negotiable:

1. **No synthesis without attribution.** Every claim in the wiki links back to a source page. No orphaned assertions.
2. **No smoothing.** Contradictions are preserved in dedicated Discussion pages, not resolved for neatness. When sources disagree, the wiki shows the disagreement as a first-class page.
3. **Sources are always kept.** A source is never silently merged away. Every ingested item gets its own Source page in the wiki and its original preserved in `raw/`.

## Page Types

Every wiki page has YAML frontmatter:

```yaml
---
type: source | topic | discussion | synthesis | question
title: "Page Title"
sources: ["[[Source - Name]]"]  # required except on source pages
tags: []                         # organic, emerged
created: YYYY-MM-DD
updated: YYYY-MM-DD
---
```

- **source** — One per ingested item. Attribution anchor. Summary, key takeaways, metadata. For videos, includes timestamped references like `At [02:15], presenter argues...`
- **topic** — Emerged concept, entity, tool, model, or pattern. Built incrementally. Every assertion links to its source page.
- **discussion** — Where sources disagree. "Source A says X, Source B says Y." First-class pages, not footnotes. Topic pages link here: `See [[Discussion - X vs Y]] for competing views.`
- **synthesis** — Evolving "state of the art" pages. Heavily attributed, with explicit open questions and links to discussion pages.
- **question** — Open investigations. What's known, what's missing, where to look next.

## File Naming

Wiki pages use their display title directly as the filename:

- `Source - Article Name.md`
- `Topic - MCP.md`
- `Discussion - RAG vs Fine-tuning.md`
- `Synthesis - Agentic Patterns.md`
- `Question - Does Scaling Still Work.md`

This matches Obsidian's wikilink resolution — `[[Source - Article Name]]` resolves to `Source - Article Name.md`.

## Wikilinks

Use `[[Page Name]]` for all cross-references. This is the Obsidian standard.

When a new source updates a topic page, attribute inline:

```
As of [[Source - New Article]], this has shifted to...
(previously [[Source - Older Article]] suggested...)
```

When sources contradict, link to the discussion:

```
See [[Discussion - RAG vs Fine-tuning]] for competing views on this.
```

## Workflows

### Ingest (from inbox)

1. Read the item in `inbox/`
2. If video URL — run the transcription script to save transcript to `raw/`
3. Otherwise — move source file to `raw/`
4. Create a Source page in `wiki/`
5. Discuss key takeaways with the user
6. Update or create Topic pages (with attribution to the new source)
7. If contradictions found with existing content — create or update Discussion pages
8. Update `wiki/index.md` (add entries for all new/modified pages)
9. Append entry to `wiki/log.md`

### Ingest (conversational)

1. User shares a link, article, or idea in chat
2. Follow the same steps as inbox ingest, but interactively — user guides emphasis

### Query

1. Read `wiki/index.md` to find relevant pages
2. Read those pages
3. Synthesize answer with citations back to source pages
4. If the answer is worth keeping — file as a new wiki page (synthesis or question type)
5. Log the query in `wiki/log.md`

### Lint

1. Scan for orphan pages (no inbound wikilinks from other pages)
2. Scan for Source pages not referenced by any Topic
3. Flag stale claims superseded by newer sources
4. Identify topics mentioned in pages but lacking their own page
5. Suggest new questions to investigate
6. Log the lint pass in `wiki/log.md`

## Index Format

`wiki/index.md` is organized by page type:

```
## Sources
- [[Source - Name]] — one-line summary (YYYY-MM-DD)

## Topics
- [[Topic - Name]] — one-line summary (N sources)

## Discussions
- [[Discussion - Name]] — what's in tension (N sources)

## Syntheses
- [[Synthesis - Name]] — one-line summary (updated YYYY-MM-DD)

## Questions
- [[Question - Name]] — what we're looking for
```

## Log Format

`wiki/log.md` entries use this format for parseability:

```
## [YYYY-MM-DD] operation | title
- Source: [[Source - Name]]
- Pages created: [[Page A]], [[Page B]]
- Pages updated: [[Page C]] (what changed)
- Notes: any relevant context
```

Operation types: `ingest`, `query`, `lint`.

## Taxonomy

Fully organic. No predefined categories or tag hierarchies. Tags emerge from what is ingested. Propose tags during ingest — the user accepts, modifies, or ignores them.

## Obsidian Compatibility

Wiki vaults are Obsidian-compatible by default. Recommended settings:

- Wikilinks enabled
- Attachment folder: `raw/assets/`
- Default new note location: `wiki/`
- Recommended plugins: Dataview (frontmatter queries), Web Clipper (browser capture to inbox)
