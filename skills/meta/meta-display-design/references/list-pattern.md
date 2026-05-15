---
name: meta-display-design-list-pattern
summary: Focus-driven scrolling lists — grocery, messages, songs — paginated to glance-size, no continuous scroll.
metadata:
  internal: true
---

# List pattern

## Concept

Lists on MRBD are the foundation pattern for shopping lists, messages, songs, contacts, recent items. The constraint: no continuous scroll (the viewport doesn't scroll), no continuous cursor. The pattern: paginated lists with focus-driven navigation, 4-6 items per page, D-pad to move and Enter to act.

## How Meta provides it

Per the Web Apps build doc, the constraints are explicit:

- "Avoid scrolling."
- 600×600 viewport, fixed.
- 88 px minimum focusable height.
- 16-24 px type minimums.

Math: at 88 px per item, you fit ~6 items per 600 px page. With type at 24 px and spacing, more like 4-5 comfortable items per page.

### Pattern shape

- Page shows N items (4-6).
- Down arrow advances focus to the next item; on the last item, advances to the next page.
- Up arrow reverses; on the first item, reverses to the previous page.
- Enter activates the focused item.
- Escape returns to a parent screen.

### Page indicator

Subtle: "Page 2/4" in the corner, or a dot row at the bottom. Not load-bearing — the user knows they can keep advancing.

### Item shape

Each item is one focusable element:

- Primary text (the item name) — 20-24 px.
- Optional secondary (price, count, time) — 16 px.
- Optional state indicator (checkmark, dot) — high-luminance shape.

Don't pack two interactive elements per item. The focus model is linear.

### What violates the rule

- Continuous scroll. Users hate doom-scrolling on glasses anyway.
- 2D grid layouts with arrow navigation in both axes. Cognitively heavy on a fast glance.
- Items with multiple actions ("edit / delete / share" per item). Move actions to a per-item detail screen.

### Cross-page navigation

Don't make users D-pad through 100 items. Provide a way to jump:

- Voice (when available).
- Search via phone-side pairing.
- Section headers that are also focusable for fast skip.
- Or: just don't have 100-item lists on glasses. Filter on phone first.

## The transferable pattern

Paginated focus-driven lists are the canonical D-pad pattern across all display wearables, TVs, and minimal-input devices. Three rules:

1. **Page over scroll.** Discrete pages are easier to navigate than continuous scrolls on D-pad.
2. **Linear focus order.** 2D grids on D-pads are confusing; stick to linear.
3. **One action per item.** Detail screens for multi-action items.

## Apply to your app

- How many items do you expect users to navigate? If > 20, you need a filter / search step elsewhere (phone).
- Are your items single-action? If not, what's the detail-screen flow?
- Have you tested the focus order — does D-pad-Down advance the way the user expects?

## See also

[[single-glance-decisions]] · [[micro-app-archetypes]] · [[../meta-display-webapps/references/focusable-d-pad]] · [[../meta-display-webapps/references/tap-targets]]
