---
name: meta-display-design-additive-color-language
summary: Beyond "dark BG, bright UI" — picking a working palette for an additive display where black is transparent.
metadata:
  internal: true
---

# Additive color language

## Concept

The technical rule for MRBD is "dark backgrounds, high-contrast UI." That's the floor. The design question is *which* dark, *which* bright, and how to use colour to encode state without confusing the user — because the user's "background" is whatever they're actually looking at. This is colour design for a context you can't control.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/build/>:

- Dark backgrounds (black or near-black).
- Light, high-contrast UI.
- 2% light leakage (from the launch blog) — privacy from passers-by is high.

Meta hasn't published a recommended palette; what works in practice (across reference apps and reasonable defaults):

### Working palette skeleton

- **Background:** `#000000`.
- **Primary text:** `#FFFFFF`.
- **Primary accent:** a saturated, high-luminance hue. Cyan (`#00D4FF` from Meta's `.focusable` example), bright green, or warm yellow.
- **Success / positive:** bright green (`#00FF88`).
- **Warning:** saturated yellow (`#FFCC00`).
- **Error:** saturated red-orange (`#FF5544`) — pure red can wash out on additive displays.
- **Disabled / secondary:** mid-luminance white (`#888888`) — survives but visibly less bright.

### Why these aren't your brand colours

Brand palettes designed for phones often don't survive on additive:

- Pastels disappear (low luminance).
- Mid-tone brand greys read as halos.
- Brand red on phone may turn pink-brown against the user's actual environment.

You can — and should — retune brand colours specifically for glasses. Treat it as a separate palette in your design system.

### State encoding

Use **luminance + hue** for state, not hue alone:

- Active: highest luminance + accent hue.
- Hover/focus: accent hue + halo (the 20 px glow in the `.focusable` example).
- Pressed: brief flash to white, then back.
- Disabled: low luminance + neutral.

Hue-only state encoding (e.g., red vs green) fails for colour-vision-impaired users and washes against bright outdoor backgrounds.

## The transferable pattern

Additive display palettes are about **luminance hierarchy first, hue second**. Three rules across vendors:

1. **Black is transparent.** Use it as the canvas, not as ink.
2. **Saturation matters more than hue.** A desaturated bright colour reads as "near-white" outdoors.
3. **Pure red is risky.** Most additive displays don't reproduce pure red strongly; warm tones (orange-red, pink-red) read better.

Frame's monochrome green display drops most of this — there's only luminance to work with. Apple Vision Pro flips the rules because the display is opaque. MRBD sits in the middle.

## Apply to your app

- What's your working palette for glasses? Five colours max for v1; expand only when state demands it.
- Have you tested your colours against both indoor and outdoor backgrounds? On-glasses, ideally.
- Are you encoding any state by hue alone? Add luminance or shape to make it accessible.

## See also

[[iconography]] · [[../meta-display-webapps/references/additive-display-contrast]] · [[../meta-display-webapps/references/typography]]
