---
name: meta-display-webapps-typography
summary: Minimum font sizes for the additive display — 16 px body, 20-24 px primary content — and why the floor isn't negotiable.
metadata:
  internal: true
---

# Typography on MRBD

## Concept

Reading text on an additive in-lens display is harder than reading text on a phone. The user's eye is focused at near-infinity (the world), the text is overlaid additively (so contrast against background varies wildly), and the user is moving (so motion blur is real). Meta publishes minimums; treat them as floors, not ceilings.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/build/>:

- **Body text:** minimum 16 px.
- **Primary content:** 20-24 px.
- **Contrast:** light, high-contrast colours for UI elements — see [[additive-display-contrast]] for the rationale.
- **Avoid scrolling.** If your text is longer than the viewport, paginate.

These are minimums on a 600×600 viewport. The display is monocular, so the effective reading area is smaller than a phone-equivalent canvas — what looks "fine" in DevTools at desktop scale may be uncomfortable on-glasses.

## The transferable pattern

Typography on display glasses generally obeys three rules across vendors:

1. **Bigger than you think.** Comfortable reading sizes on glasses run 2-3× what you'd use on a phone for the same content. The 16 px / 24 px floor is conservative for MRBD; some other glasses-class displays (Frame's monocular OLED, Vuzix's older M400) demand even larger.
2. **Short lines.** Long lines fail on monocular displays — the eye has to scan back across the focal area. Keep lines short or break them naturally.
3. **High weight, not just high size.** Light/regular weights wash out against the additive overlay. Medium and bold weights survive better.

## Apply to your app

- What's the smallest font size in your app? Audit and raise anything under 16 px.
- What's the line length of your longest text block at 600 px wide? Can you shorten it or break it without losing meaning?
- Are you using a regular-weight typeface for primary content? Try a medium and compare.

## See also

[[additive-display-contrast]] · [[viewport-600]] · [[../meta-display-design/SKILL]]
