# Cursor notes

Cursor-specific tips for working with this repository.

## Loading the library

`npx skills add HKTITAN/thenextinterface` installs into Cursor's skill directory. The CLI auto-detects Cursor when run inside a Cursor-managed workspace.

## `.cursorrules` vs `AGENTS.md`

Cursor reads `.cursorrules` first, then falls back to `AGENTS.md`. **This repo intentionally does not ship a `.cursorrules` file** — the project-root `AGENTS.md` is the canonical instruction file. If your fork needs Cursor-specific rules, add them to `.agents/cursor.md` (this file) or your own `.cursorrules`.

## Working with the graph in Cursor's editor

Cursor's command palette can open a wikilink target if the target file exists. The validator guarantees every `[[wikilink]]` resolves — once it passes, every link in the graph is navigable in the editor.

A useful workflow:

1. Open the parent `SKILL.md` for the area you're authoring.
2. Cmd-click any `[[wikilink]]` to jump to the target node.
3. Edit the node body, save, run `python scripts/validate.py` from the integrated terminal.

## Routing

Cursor's chat surfaces skill descriptions in its skill picker. Tight descriptions help — see [`frontmatter.md`](shared/frontmatter.md) for the 350-char target.

## Contributing from Cursor

The Composer agent works well for adding new reference nodes. A useful prompt pattern:

```
I'm adding a new reference node to skills/snap/snap-spectacles-sik/.
The topic is <topic>. Follow the body contract in AGENTS.md
(Concept / How Snap provides it / The transferable pattern /
Apply to your app). Cite developers.snap.com URLs inline.
Aim for <80 lines.
```

Composer will follow that. Verify the citations afterward.
