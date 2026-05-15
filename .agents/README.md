# `.agents/`

Contributor-facing instructions for AI coding agents working **on this repository**. Distinct from `AGENTS.md` at the repo root, which is the canonical [agents.md](https://agents.md) file and is automatically loaded.

This folder is here so the rules don't have to live inside one mega-`AGENTS.md`. Some tools (Cursor, certain Codex configurations, opencode) read agent-specific files from this directory.

## What goes here

```
.agents/
├── README.md            # this file
├── shared/              # rules every agent follows when authoring a skill
│   ├── skill-graph.md
│   ├── frontmatter.md
│   ├── voice.md
│   ├── verification.md
│   ├── onboarding-pattern.md
│   └── adding-a-provider.md
├── claude-code.md       # Claude Code-specific notes
├── codex.md             # OpenAI Codex CLI notes
└── cursor.md            # Cursor notes
```

## How it relates to `AGENTS.md`

| File | Audience | When loaded |
|---|---|---|
| `AGENTS.md` (root) | Any agent touching the repo | Always — most agents auto-load |
| `.agents/shared/*` | Any contributor authoring a skill | Reference material, pulled when relevant |
| `.agents/<agent>.md` | One specific agent | When that agent recognises its own slug |

If you only read one file, read `AGENTS.md`. The files here are deeper-cut references for specific authoring questions.

## How `.agents/` relates to end-user install paths

`.agents/skills/` is one of the directories [skills.sh](https://skills.sh) recursively searches when installing skills. **This repo intentionally keeps that subdirectory empty** — the actual skills live in `skills/<provider>/<skill>/` at the repo root, where the validator and CI expect them.

If you fork the repo for personal use and want to override a skill, drop the override in `.agents/skills/<skill-name>/SKILL.md`. The CLI will prefer the override.
