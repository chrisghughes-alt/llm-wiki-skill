# Contributing

Thanks for your interest in `llm-wiki-skill`. This document covers the conventions
for proposing changes and cutting releases.

## Repository layout

```
.claude-plugin/        Plugin and marketplace manifests
skills/                One subfolder per skill, each with a SKILL.md
reference/schema.md    Canonical editorial schema (the framework's contract)
docs/                  User-facing docs and the foundational idea doc
scripts/               Bundled scripts (currently transcribe.py)
```

## Development

The plugin is content (markdown + manifests + one Python script). There is no
build step. Editing a SKILL.md or `reference/schema.md` is the change.

## Versioning

Standard semver:

| Bump | Triggers |
|---|---|
| MAJOR | Vault contract, page-type, or skill-behavior breakage |
| MINOR | Additive: new skill, new optional page type, new recommended rule |
| PATCH | Prose, typos, no behavior change |

Plugin version and schema version are kept in lockstep.

## Release checklist

For every release:

1. Update `RELEASE-NOTES.md` with a new version block dated today.
2. Bump the version in **both** `.claude-plugin/plugin.json` **and** `.claude-plugin/marketplace.json`.
3. Commit with `release: vX.Y.Z`.
4. Tag: `git tag vX.Y.Z`.
5. Push: `git push && git push --tags`.
