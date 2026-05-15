# Claude Code notes

Claude Code-specific tips for working with this repository.

## Loading the library

After `npx skills add HKTITAN/thenextinterface`, the CLI installs into either:

- `~/.claude/skills/` (global), or
- `.claude/skills/` (project).

Project scope is recommended when you're actively iterating on a wearables build — the skills travel with the project's `.claude/` dir.

## Description budget

Claude reads every skill's `description` at session start, every turn. The 11 v1 skills total roughly 1,100-1,500 tokens in the index. That's a fixed tax on every session; keep descriptions tight if you fork.

## Routing

If two skills race for the same trigger phrase, Claude prefers the more specific one. To force a particular skill, drop a wikilink into your prompt: `Use [[snap-spectacles-sik]] and tell me why my pinch isn't firing.`

## Reading the graph efficiently

When Claude knows the area, it can — and should — open a single reference node directly rather than the parent SKILL.md:

```
Read skills/snap/snap-spectacles-sik/references/hand-interactor.md
```

This is cheaper than `## load skill snap-spectacles-sik` for narrow questions.

## Contributing from Claude Code

When authoring a new skill or node inside Claude Code:

1. Use the Edit/Write tools — don't paste into terminal.
2. Run `python scripts/validate.py` after every meaningful change, not at the end. The error messages are localised — fix at the source.
3. The `## Smoke test` section is what you'll ask Claude to answer once the skill loads. Pick questions that distinguish a correctly-loaded skill from one that loaded the wrong neighbour.
