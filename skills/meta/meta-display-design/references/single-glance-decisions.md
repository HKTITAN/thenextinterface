---
name: meta-display-design-single-glance-decisions
summary: One decision per screen — peer-level options break D-pad navigation and burn glance budget.
metadata:
  internal: true
---

# One decision per screen

## Concept

A screen with three peer-level actions costs the user time deciding which to take. On a D-pad device with a 2-second glance budget, that decision time is the entire interaction. The rule that absorbs this constraint: every screen has exactly **one** primary action. Everything else is either the next screen or a low-priority secondary slot.

## How Meta provides it

Meta's design guidance is implicit rather than codified — but the patterns in their published use cases (transit, cooking, captions, messaging) all share the single-decision shape. There's no "many-choice menu" example.

The technical surface reinforces this:

- D-pad navigation makes per-element selection costly (each arrow press is ~150-300 ms of user time including cognition).
- 88 px tap-target minimums and the 600×600 viewport mean you can fit roughly 4-6 list items max — fewer if each carries detail.
- The default focus pattern is linear (focus index advances by one), not 2D-grid.

### What "one decision per screen" looks like

- A confirm-or-cancel pair (one decision: yes/no).
- A list of items where the decision is "which one" but every item has the same action shape (one decision: which).
- A toggle or slider, with no other interactive content (one decision: value).

### What violates the rule

- A screen with both a "save" button and a "share" button as peer actions. Choose one or sequence them.
- A list of items where some items behave differently. Group them or split into screens.
- A multi-toggle settings screen. Move to phone-side configuration or paginate one toggle per screen.

### The "primary + escape hatch" exception

The Escape gesture (Cap Touch / Neural Band back) is the universal escape. Don't count Escape as a "second decision" — it's a system gesture, not a UI option.

## The transferable pattern

D-pad-driven interfaces (TV, Apple Watch, all display wearables) share the same constraint: decision-making cost is high. The pattern generalises:

1. **Funnel, don't fan out.** Each screen has one primary; if there are multiple paths, sequence them.
2. **Defer configuration.** "Set this up later on your phone" is a legitimate answer.
3. **Make the secondary route obvious or absent.** A subtle secondary action is worse than none — the user doesn't see it but the focus model traverses it.

## Apply to your app

- For each screen in your app, name the single primary action. If you can't pick one, the screen does too much.
- For each secondary action, ask: would moving this to the next screen or the phone hurt the experience? Often the answer is no.
- Are you using a focus index that traverses non-action elements? Skip those in your tabindex order.

## See also

[[glanceable-principle]] · [[micro-app-archetypes]] · [[../meta-display-webapps/references/focusable-d-pad]]
