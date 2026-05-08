# llm-wiki-skill

> An LLM-maintained personal wiki framework. Persistent, attributed, contradiction-preserving knowledge bases for any topic.

## What it is

Most LLM-and-document workflows look like RAG: upload some files, the LLM retrieves relevant chunks at query time, and generates an answer from scratch every time. Nothing is built up.

This plugin implements a different pattern: the LLM **incrementally builds and maintains a persistent wiki** — a structured, interlinked collection of markdown files that sits between you and the raw sources. When you add a new source, the LLM doesn't just index it. It reads it, integrates it into the wiki, updates topic pages with attribution, and flags contradictions as first-class Discussion pages. The wiki keeps getting richer with every source you add and every question you ask.

You curate the sources and ask the questions. The LLM does the bookkeeping.

## Quickstart

```
/plugin marketplace add github.com/chrisghughes-alt/llm-wiki-skill
/plugin install llm-wiki-skill
/new-wiki C:\path\to\my-cooking-wiki
```

The `/new-wiki` skill will ask what your wiki is about, scaffold the folder structure, and tell you how to add your first source.

After scaffolding, you have these skills available inside the new vault:

| Skill | What it does |
|---|---|
| `/ingest` | Process a source — article, video, link, idea — into the wiki |
| `/query` | Ask a question against the wiki with citations |
| `/lint` | Health-check: orphans, stale claims, version drift |
| `/transcribe` | Transcribe a YouTube video to `raw/` |
| `/status` | Dashboard: page counts, recent activity, inbox queue |

## Documentation

- [docs/getting-started.md](docs/getting-started.md) — five-minute walkthrough
- [docs/llmwiki-idea.md](docs/llmwiki-idea.md) — the foundational concept (inspired by Andrej Karpathy)
- [reference/schema.md](reference/schema.md) — editorial principles, page types, workflows

## Credits

Inspired by Andrej Karpathy's idea of an LLM-maintained personal wiki. The seed document is preserved in [docs/llmwiki-idea.md](docs/llmwiki-idea.md).

## License

MIT — see [LICENSE](LICENSE).
