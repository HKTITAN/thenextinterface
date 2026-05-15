---
name: meta-display-webapps-additive-display-contrast
summary: Why MRBD requires dark backgrounds and high-contrast UI — the additive waveguide makes black pixels transparent.
metadata:
  internal: true
---

# Additive display and contrast

## Concept

The Meta Ray-Ban Display uses an **additive waveguide** — the optical mechanism adds light to what the user already sees through the lens. Anything black in your CSS becomes transparent (the user sees through it to the real world); anything bright shows as visible UI overlaid on reality. This is the inverse of a phone display, and it dictates every colour choice in the app.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/build/>:

- "Use dark backgrounds" — black/very-dark colours don't render, so they cleanly overlay the world.
- "Light, high-contrast colors for UI elements" — bright primaries, near-white text, saturated accents stand out against any real-world background.
- Light leakage is documented as 2% — per the MRBD launch (<https://www.meta.com/blog/meta-ray-ban-display-ai-glasses-connect-2025/>) — so privacy from passers-by is high but contrast from the *user's* point of view must do the work.

Practical rules:

- Background colour: `#000` or near-black.
- Foreground UI: high luminance — `#fff`, saturated cyans/yellows/greens.
- Avoid mid-tones (greys) as primary UI surfaces. They turn into hard-to-see halos against real-world variability.
- Avoid imagery with large dark regions you intend as "background" — they'll just be the world.

## The transferable pattern

Additive optical displays are the dominant approach across the lightweight display-glasses class — MRBD, Brilliant Frame's monocular display, and most prism-projector designs. The rules are the same:

- Black = transparent.
- Bright = visible.
- Contrast budget is *between your UI and reality*, not between your UI and your background.

When porting a design from a phone or laptop to additive-display glasses, **invert your contrast assumptions**. Dark mode on a phone is a preference; dark mode on additive glasses is the only mode.

Exceptions: opaque-screen glasses (Vision Pro, Quest) and DP-tethered display modes (Xreal's virtual-screen mode) behave like regular displays — additive rules don't apply.

## Apply to your app

- What's the background colour of every screen in your app? Is it dark enough to be effectively transparent?
- Are your primary UI elements bright enough to read against a bright outdoor sky *and* a dim indoor room?
- If you have brand colours, which ones survive on additive — and which need to be re-toned for glasses?

## See also

[[viewport-600]] · [[typography]] · [[../meta-display-design/SKILL]]
