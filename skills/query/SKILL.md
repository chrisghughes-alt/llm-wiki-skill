---
name: query
description: Ask a question against the wiki and get an answer with citations. Use when the user wants to search, explore, or synthesize information from the wiki. Invoke with /query <question>.
---

# Query

Ask a question against the wiki. Reads relevant pages, synthesizes an answer with citations, and optionally files the result as a new wiki page.

## Authority

This skill follows the editorial schema defined in `../../reference/schema.md` (relative to this SKILL.md's directory). Read it before performing the workflow if you are not already aware of its current contents.

## Input

- `/query <question>` — required: the question to answer

If no question is provided, ask the user what they'd like to know.

## Workflow

Follow every step. Do not skip steps.

### Step 1: Find Relevant Pages

Read `wiki/index.md`. Identify pages relevant to the question — scan all sections (Sources, Topics, Discussions, Syntheses, Questions). Note which pages to read.

### Step 2: Read Relevant Pages

Read the identified pages. Follow wikilinks to gather additional context when needed. Read source pages for attribution depth when a claim needs tracing back.

### Step 3: Synthesize Answer

Write an answer with inline citations. Every claim must cite a source page: `According to [[Source - Name]], ...` or `[[Source - Name]] argues that...`.

Follow editorial principles from the schema:
- **No synthesis without attribution.** Every claim links to a source.
- **No smoothing.** If sources disagree, present both positions. Reference the Discussion page if one exists: `See [[Discussion - Topic]] for the full debate.`

### Step 4: Present Answer

Present the answer in a clear, structured format with citations inline.

### Step 5: Assess Filing Potential

Evaluate whether the answer is worth keeping as a wiki page:
- **File-worthy:** Multi-paragraph, covers a broad topic, synthesizes multiple sources, represents a useful reference.
- **Not file-worthy:** Short factual answer, narrowly scoped, single-source.

If file-worthy, offer:
> "This answer seems worth keeping. File as `[[Synthesis - Suggested Title]]`?"

If not file-worthy, skip to Step 7.

### Step 6: File (If User Agrees)

- Create the wiki page with appropriate type (usually `synthesis`, sometimes `question`)
- Follow frontmatter template from the schema
- Include `sources` field listing all cited source pages
- Update `wiki/index.md` — add entry under the appropriate section
- Append to `wiki/log.md`:
  ```
  ## [YYYY-MM-DD] query | "The question asked"
  - Result: [[Synthesis - Title]] (new page, filed to wiki)
  - Pages referenced: [[Page A]], [[Page B]]
  ```

### Step 7: Log Only (If Not Filed)

Append to `wiki/log.md`:
```
## [YYYY-MM-DD] query | "The question asked"
- Result: answered in conversation (not filed)
- Pages referenced: [[Page A]], [[Page B]]
```
