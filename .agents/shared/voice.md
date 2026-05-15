# Voice

How the skills in this repo sound. Companion file: [`../../GUIDELINES.md`](../../GUIDELINES.md) for the broader design voice and copy guidelines that apply to the content of the skills, not just their writing style.

## Action-oriented, cite-everything

The reader is shipping an app this week. Tell them what to do, not what the platform is. Where you make a vendor-specific claim, **link the canonical doc URL inline** so the reader (and the validator) can verify it.

```markdown
The viewport is 600×600 px and the EMG band translates gestures to arrow keys —
see [wearables.developer.meta.com/docs/develop/webapps/build](https://wearables.developer.meta.com/docs/develop/webapps/build).
```

## High-signal only

Per [Perplexity](https://research.perplexity.ai/articles/designing-refining-and-maintaining-agent-skills-at-perplexity): "if the implementation is easy to explain, the model already knows it. Delete it."

Don't write:

> To make a button on the Spectacles, first import the SIK package, then drag a PinchButton prefab into your scene...

The model knows that from the docs. Write:

> The pinch event only fires inside the Interactable's collider — direct-pinch is a near-field gesture. If your button isn't firing and the user's pinch is "over" it visually, the collider is probably too small or offset. Make the collider 2× the visual footprint and re-check from gaze angle.

That's something the model doesn't trivially know and the dev needs to ship.

## Prescribe outcomes, not commands

Don't railroad with command-by-command instructions. Prescribe the *outcome* and the model will figure out the steps. From gstack: "the model already knows how to run git commands; tell it what the commit should contain."

Bad:

> Run `cd ~/projects && lens-studio --new && lens-studio --add-prefab PinchButton ...`

Good:

> Create a new Lens Studio project with a `PinchButton` from the SIK package added to a `Container`, then bind its `onTriggerEnd` to your handler.

## No emojis

Skill content has no emojis. Headings are plain text. The exception is the user's own message — if they include an emoji, do not strip it on quote.

## Em-dash, not `--`

Use `—` (U+2014). The markdown linter doesn't enforce this, but reviewers will.

## Imperative or noun-phrase node titles

| Good | Bad |
|---|---|
| `# Hand interactor` | `# What is the hand interactor?` |
| `# Pin a draggable to a hand` | `# How to pin a draggable` |
| `# FOV safe zone` | `# Understanding the FOV safe zone` |

The node body explains; the title labels.

## Cite "as of"

Vendor specs drift. When a fact is likely to expire — version numbers, dev-preview status, the date a beta opens — note it inline: `(as of 2026-05)`. The validator doesn't enforce this; it's a courtesy to future readers.

## Don't reproduce brand assets

Describe the pattern, don't copy the asset. "Use Snap's Container prefab as a frame" is fine. Pasting the prefab's GUID or copying the Lens Studio source is not.
