---
name: lint
description: Health-check the wiki. Scans for orphan pages, unreferenced sources, stale claims, missing pages, coverage gaps, and plugin-version drift. Use periodically to keep the wiki healthy. Invoke with /lint.
---

# Lint

Health-check the wiki. Runs 6 checks, presents a structured report, and offers to fix issues.

## Authority

This skill follows the editorial schema defined in `../../reference/schema.md` (relative to this SKILL.md's directory). Read it before performing the workflow if you are not already aware of its current contents.

## Input

- `/lint` — no args needed

## Workflow

Follow every step. Do not skip steps.

### Step 1: Build Page Map

Read `wiki/index.md` and then read all wiki pages. For each page, record:
- Filename and page type (from frontmatter)
- All outbound wikilinks (`[[Page Name]]` references)
- All inbound wikilinks (which other pages link to this one)
- Source dates (from frontmatter `created` field)
- Tags

### Step 2: Run All 6 Checks

**Check 1: Orphan Pages**
Find wiki pages with zero inbound wikilinks from other wiki pages. These are disconnected from the knowledge graph. Exclude `index.md` and `log.md` from this check (they are structural, not content pages).

**Check 2: Unreferenced Sources**
Find Source pages (`type: source`) that are not cited by any Topic, Discussion, or Synthesis page. The source was ingested but its knowledge hasn't been integrated into the wiki.

**Check 3: Stale Claims**
Find Topic or Synthesis pages where all cited sources are older than a more recent source that covers a related area. This suggests the page may contain outdated information. Compare `created` dates in source frontmatter.

**Check 4: Missing Pages**
Find `[[wikilinks]]` in existing pages that point to pages that don't exist. These are "red links" — concepts referenced but not yet given their own page.

**Check 5: Suggested Questions**
Identify coverage gaps:
- Topics with only one source (thin coverage)
- Discussion pages with unresolved contradictions that could be investigated
- Concepts mentioned in multiple pages but not yet explored in depth
- Tags that appear on many pages but have no Synthesis page

**Check 6: Plugin-version Drift**
Read the vault's `CLAUDE.md`. Find the `Plugin version at scaffold time` line. Compare the recorded version against the currently-installed plugin's version (read from `../../.claude-plugin/plugin.json`). If the installed major version is greater than the scaffold major version, report drift and recommend the user review `RELEASE-NOTES.md` for sections marked BREAKING. If the recorded version is missing entirely, report it as drift (vault may predate plugin adoption).

### Step 3: Present Report

```
## Wiki Lint Report — [YYYY-MM-DD]

### Orphan Pages (N found)
- [[Page Name]] — no inbound links

### Unreferenced Sources (N found)
- [[Source - Name]] — not cited by any topic or synthesis

### Potentially Stale (N found)
- [[Topic - Name]] — last source from [date], newer related source [[Source - Name]] exists

### Missing Pages (N found)
- [[Concept Name]] — referenced in [[Page A]], [[Page B]] but has no page

### Suggested Questions (N found)
- "How does X relate to Y?" — only 1 source covers this
- "Has Z changed since [date]?" — unresolved contradiction in [[Discussion - Z]]

### Plugin Version
- Vault scaffolded against: vX.Y.Z
- Currently installed: vX.Y.Z
- Drift status: in sync | minor drift (review RELEASE-NOTES) | major drift (review RELEASE-NOTES BREAKING sections)

### Summary
X pages checked. Y issues found. Z fixable automatically.
```

If no issues found in a category, show "None found" instead of an empty section.

### Step 4: Offer Fixes

For each fixable issue, offer a specific fix:
- **Orphans:** "Add a link to [[Orphan Page]] from [[Related Topic]]?"
- **Unreferenced sources:** "Cite [[Source - Name]] from [[Topic - Related]]?"
- **Missing pages:** "Create a stub page for [[Concept Name]]?"

Do NOT offer automatic fixes for plugin-version drift. Direct the user to read `RELEASE-NOTES.md` and apply changes manually.

Present fixes as a list. The user can:
- Approve individual fixes: "Fix 1 and 3"
- Batch-approve all: "Fix all"
- Decline: "Skip fixes"

Apply approved fixes, updating index and log as needed.

### Step 5: Log the Lint Pass

Append to `wiki/log.md`:
```
## [YYYY-MM-DD] lint | Health check
- Pages checked: N
- Orphans found: N (list)
- Unreferenced sources: N (list)
- Stale claims: N (list)
- Missing pages: N (list)
- Suggested questions: N
- Plugin-version drift: in sync | minor | major
- Fixes applied: (list of fixes applied, or "none")
```
