# OpenAI Codex CLI notes

Codex-specific tips for working with this repository.

## Loading the library

`npx skills add HKTITAN/thenextinterface` works with Codex CLI's skill loader. The skills land in `~/.codex/skills/` by default.

## AGENTS.md compatibility

Codex reads `AGENTS.md` from the project root by default. The repo-root `AGENTS.md` is the canonical instruction file; no Codex-specific `AGENTS.md` is needed.

If your project has its own `AGENTS.md`, the nearest-file rule applies — Codex uses the closest `AGENTS.md` to the file you're editing. Skill instructions in `skills/<provider>/<skill>/SKILL.md` are loaded by the skills mechanism, not by Codex's AGENTS.md walker.

## Behaviour difference from Claude

Per [Perplexity's skill-engineering research](https://research.perplexity.ai/articles/designing-refining-and-maintaining-agent-skills-at-perplexity): "Sonnet and GPT behave quite differently when it comes to Skills." When authoring, smoke-test on at least one GPT model in addition to your default. Codex is the easiest way to do that without leaving the terminal.

A specific GPT failure mode this library is tuned against: GPT models tend to **summarise** the skill body before acting. The "Decide first" forcing-question pattern (gstack) is a counter-measure — it pushes GPT to ask the user instead of inventing answers.

## Routing

Codex does not currently support wikilink-style routing hints in user prompts. If you want a specific skill, name it explicitly:

```
Use snap-spectacles-sik. Why isn't my Interactable firing?
```

## Contributing from Codex

The validator workflow is identical to Claude Code: run `python scripts/validate.py` after every meaningful change. Codex tends to write longer-than-budget node bodies — keep an eye on the 80-line target per reference node.
