---
name: meta-display-webapps-tap-targets
summary: 88 px minimum height for `.focusable` elements — the glasses-display equivalent of touch-target rules.
metadata:
  internal: true
---

# Tap targets

## Concept

Even though there is no literal "tapping" on MRBD (the user is operating a D-pad), Meta's design guidance pins a minimum **height** for `.focusable` elements at 88 px. The number isn't about finger size — it's about visual mass. A `.focusable` element that's too small makes its focus indicator hard to spot, which collapses the entire focus-driven interaction model.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/build/>:

```css
.focusable {
  transition: all 150ms ease;
  border: 2px solid transparent;
  min-height: 88px; /* glasses minimum tap target */
}
```

The 88 px applies to height; width is constrained by your layout — typically 200-560 px on a 600-wide canvas. The 88 px includes the 2 px focus border on each side, so the inner content area is ~84 px.

A practical rule of thumb: 88 px of height comfortably holds one line of 20-24 px primary text with vertical padding for the focus halo. Two-line items want ~120 px.

## The transferable pattern

For display-glasses interfaces, the rule that replaces touch-target sizing is **focus-visibility sizing**: an element must be large enough that its focus indicator is unambiguous from the user's reading distance. The floor varies by display:

- MRBD's additive monocular: 88 px (Meta's number).
- Frame's monocular OLED: similar order of magnitude, but the display is much smaller in absolute pixels.
- DP-tethered glasses (Xreal, Beam Pro): closer to phone/tablet floors because the apparent display is larger.

When porting a design across glasses platforms, recompute focus-visibility sizing for each display.

## Apply to your app

- Audit every `.focusable` for height. Anything under 88 px gets bumped.
- For grids or dense lists, prefer fewer-but-taller rows over many-but-thinner ones.
- If a focus state looks "fine" to you but the element is < 88 px, you're probably testing too close. Step back from the viewport.

## See also

[[focusable-d-pad]] · [[typography]] · [[viewport-600]]
