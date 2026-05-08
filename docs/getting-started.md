# Getting Started

A five-minute walkthrough from "plugin installed" to "first source ingested."

## 1. Install the plugin

In Claude Code:

```
/plugin marketplace add github.com/chrisghughes-alt/llm-wiki-skill
/plugin install llm-wiki-skill
```

Confirm with `/plugin list` — you should see `llm-wiki-skill` in the output.

## 2. Scaffold a new wiki

Pick a topic and a folder. For this walkthrough we'll use cooking:

```
/new-wiki C:\Wikis\Cooking
```

The skill will ask:
- What this wiki is about
- Whether you want custom page types (e.g., `Recipe -` and `Technique -`)
- Whether to initialize git and set up Obsidian config

Answer those, and you'll get a vault with this structure:

```
C:\Wikis\Cooking\
├── CLAUDE.md           (~30 lines, topic-specific config)
├── inbox/              (drop new sources here)
├── raw/                (immutable archive of sources)
└── wiki/
    ├── index.md        (the catalog)
    └── log.md          (the history)
```

## 3. Add your first source

Open `cd` into the vault and put a markdown file in `inbox/` — could be a recipe you saved, an article you copied, or a piece of text you typed.

```powershell
cd C:\Wikis\Cooking
# drop a file in inbox/ — by hand or via a clipper extension
```

Then in Claude Code, with the vault as your working directory:

```
/ingest
```

The `/ingest` skill will:
1. Read the source
2. Discuss key takeaways with you
3. Create a `Source - <Title>.md` page
4. Create or update `Topic - ...` pages with attribution
5. Update `wiki/index.md` and `wiki/log.md`

## 4. Ask questions

After a few sources, you can query the wiki:

```
/query What do I know about emulsifications?
```

The skill reads your wiki, synthesizes an answer with citations, and offers to file the answer as a Synthesis page if it's substantial.

## 5. Keep it healthy

Run `/lint` periodically to find orphan pages, unreferenced sources, stale claims, and version drift.

```
/lint
```

## What's next

- Read [`reference/schema.md`](../reference/schema.md) for the full editorial schema
- Read [`docs/llmwiki-idea.md`](llmwiki-idea.md) for the conceptual background
- Open the vault in Obsidian to browse with the graph view
