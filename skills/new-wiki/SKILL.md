---
name: new-wiki
description: Scaffold a new LLM-maintained wiki vault for a given topic. Use when the user says they want to start a new wiki, knowledge base, or second-brain on a fresh subject. Invoke with /new-wiki [optional folder path].
---

# New Wiki

Scaffold a new wiki vault by creating the directory structure, must-have files, and a topic-tailored `CLAUDE.md`. The result is a vault that all the wiki skills (`/ingest`, `/query`, `/lint`, `/transcribe`, `/status`) can immediately operate on.

## Authority

This skill follows the editorial schema defined in `../../reference/schema.md` (relative to this SKILL.md's directory). Read it before performing the workflow if you are not already aware of its current contents — the must-have file structure below is the operational version of that schema.

## Input

- `/new-wiki` with no args: ask the user where the vault should live and what it covers.
- `/new-wiki <folder-path>`: scaffold at the given absolute path.

## Workflow

Follow every step. Do not skip steps.

### Step 1: Gather Inputs

Ask the user, one question at a time:

1. **Target folder** — absolute path. Must not exist, OR must exist and be empty. If the path exists and contains files, stop and ask the user to choose a different path.
2. **Topic** — one paragraph: what is this wiki about? Examples to suggest: "A wiki for my woodworking projects, techniques, and tool maintenance"; "Cybersecurity research focused on cloud and identity"; "Notes from reading Tolkien".
3. **Topic-specific conventions** — optional. Ask: "Are there custom page types you'd want for this topic? Any tag conventions worth recording? Any emphasis areas?" Examples: a cooking wiki might want a `Recipe -` page type; a cybersecurity wiki might want a `CVE -` page type.
4. **Optional features** — ask which to include:
   - Initialize git repo with first commit (recommended)
   - Pre-configure as Obsidian vault (recommended)
   - Include `requirements.txt` for the transcribe Python deps (only if the user expects to use `/transcribe`)

### Step 2: Stamp Out the Must-Haves

Create exactly these files. The structure is non-negotiable — every wiki vault must contain it.

**`<vault>/CLAUDE.md`** — use the template in Step 3, filling placeholders from Step 1.

**`<vault>/.gitignore`:**

```
.DS_Store
__pycache__/
*.pyc
.venv/
venv/
```

**`<vault>/inbox/.gitkeep`** — empty file.

**`<vault>/raw/.gitkeep`** — empty file.

**`<vault>/raw/assets/.gitkeep`** — empty file.

**`<vault>/wiki/index.md`:**

```markdown
# Wiki Index

## Sources

(none yet)

## Topics

(none yet)

## Discussions

(none yet)

## Syntheses

(none yet)

## Questions

(none yet)
```

**`<vault>/wiki/log.md`:**

```markdown
# Wiki Log

## [YYYY-MM-DD] init | Wiki created via /new-wiki
- Topic: <topic-name>
- Plugin version at scaffold: <version-from-plugin.json>
```

(Substitute today's date and the plugin version from `../../.claude-plugin/plugin.json`.)

### Step 3: CLAUDE.md Template

Path: `<vault>/CLAUDE.md`

```markdown
# {{Topic Name}} Wiki

This vault is an LLM-maintained personal wiki built with the
[llm-wiki-skill](https://github.com/chrisghughes-alt/llm-wiki-skill) plugin.

The editorial principles, page types, and workflows are defined by the plugin
schema (see `reference/schema.md` in the plugin source). The skills (`/ingest`,
`/query`, `/lint`, `/transcribe`, `/status`) know how to operate on this vault.

## Topic

{{One-paragraph description from Step 1.}}

## Topic-specific conventions

{{Anything the user surfaced in Step 1 about custom page types, tag conventions,
or emphasis areas. Omit this section entirely if nothing was specified.}}

## Vault metadata

- Created: {{YYYY-MM-DD}}
- Plugin version at scaffold time: {{x.y.z}}
```

Substitute `{{Topic Name}}`, the topic paragraph, the conventions paragraph (or omit), today's date, and the plugin version from the plugin's manifest.

### Step 4: Optional Features

If the user opted in:

- **Git init:** Run `git init -b main` in the vault, then `git add -A && git commit -m "chore: initial wiki scaffold"`.
- **Obsidian vault:** Create `<vault>/.obsidian/app.json` with `{"attachmentFolderPath": "raw/assets", "useMarkdownLinks": false}`. (`useMarkdownLinks: false` keeps wikilink syntax.)
- **Transcribe deps:** Create `<vault>/requirements.txt`:

  ```
  youtube-transcript-api>=0.6.0
  yt-dlp>=2024.0.0
  ```

  Tell the user how to install: `pip install -r requirements.txt`.

### Step 5: Confirm

Show the user a tree of what was created:

```
<vault>/
├── CLAUDE.md
├── .gitignore
├── inbox/.gitkeep
├── raw/.gitkeep
├── raw/assets/.gitkeep
└── wiki/
    ├── index.md
    └── log.md
```

Plus any optional features that were applied.

Suggest first steps:

- "Drop a URL or article in `inbox/` and run `/ingest` to add your first source."
- "Run `/status` any time to see the wiki dashboard."
- "Run `/lint` periodically to keep the vault healthy."
