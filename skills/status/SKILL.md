---
name: status
description: Show the current state of the wiki. Displays page counts, recent activity, and inbox queue. Use at the start of a session or when you want orientation. Invoke with /status.
---

# Status

Show the current state of the wiki. Read-only — never creates, updates, or deletes wiki pages.

## Input

- `/status` — no args needed

## Workflow

Follow every step. Do not skip steps.

### Step 1: Count Pages by Type

Read `wiki/index.md`. Count entries under each section:
- Sources (entries under `## Sources`)
- Topics (entries under `## Topics`)
- Discussions (entries under `## Discussions`)
- Syntheses (entries under `## Syntheses`)
- Questions (entries under `## Questions`)

### Step 2: Get Recent Activity

Read `wiki/log.md`. Extract the last 5 entries. Each entry starts with `## [YYYY-MM-DD] operation | title`. Capture the date, operation type, and title.

### Step 3: Check Inbox

List files in `inbox/`. Count them. If any exist, list their filenames. Ignore `.gitkeep`.

### Step 4: Present Dashboard

```
## Wiki Status

### Pages
| Type        | Count |
|-------------|-------|
| Sources     | N     |
| Topics      | N     |
| Discussions | N     |
| Syntheses   | N     |
| Questions   | N     |
| **Total**   | **N** |

### Recent Activity
- [YYYY-MM-DD] operation | title
- [YYYY-MM-DD] operation | title
- ...
(or "No activity yet." if log has no entries beyond the init entry)

### Inbox
N items pending:
- filename1.md
- filename2.md
(or "Inbox is empty." if no files)

### Suggested Actions
(Include whichever apply:)
- "You have N items in inbox. Run `/ingest` to process the next one."
- "It's been N days since the last lint. Run `/lint` for a health check."
- "The wiki is empty. Drop a source in `inbox/` or run `/ingest <url>` to get started."
```

### Step 5: Done

This skill is read-only. Do not create, modify, or delete any files.
