---
name: meta-display-design-iconography
summary: Silhouette-first icons — single recognisable shape, no thin strokes, no gradients, no detail that disappears at 32 px.
metadata:
  internal: true
---

# Iconography

## Concept

Icons on display glasses live at 24-48 px, additive, and on whatever background the user happens to be looking at. They need to read as a single silhouette in a tenth of a second. Icons designed for phones — with multiple weights, gradients, micro-detail — often disappear on glasses.

## How Meta provides it

Meta's published guidance is minimal (icons must be PNG ≥ 52×52 px or Unicode glyphs; see [[../meta-display-webapps/references/app-icons]]). Beyond that, the practical rules emerge from the display constraints:

### Stroke weight

- Minimum effective stroke at 24 px: ~2.5-3 px.
- Hairline (≤1 px) icons disappear.
- Use weight = ~10% of icon dimension as a starting point.

### Fill vs outline

Solid-fill icons read better than outline-only on additive displays. The fill creates the luminance mass that the eye recognises. Outline icons read as "ghostly" against bright backgrounds.

### Detail budget

- One identifiable shape per icon.
- No more than 2-3 distinct sub-elements.
- No fine internal detail (cross-hatching, dots, tiny letterforms).

### Colour

- Single colour per icon (typically white or the primary accent — see [[additive-color-language]]).
- Avoid multi-colour icons; they read as decorative noise.
- If you need to encode state, change the *whole* icon's luminance, not parts of it.

### Use Unicode where you can

Per the Web Apps doc, Unicode symbols (✓, ✕, ▶, ⏸, ⏯, ▲, ▼, ◀, ▶) work as icons in many places. They're free, infinitely scalable, and consistent across systems. The icon picker on iOS — SF Symbols — and Material Symbols on Android are essentially "high-quality Unicode" for design purposes.

### What doesn't work

- Photo-realistic / shaded icons.
- App-store-style "tile" icons with gradients.
- Wordmarks at small sizes.
- Multi-state animated icons that require quick re-recognition.

## The transferable pattern

Glasses iconography is closer to **signage** than to phone iconography. Three rules:

1. **One shape.** If you can't describe the icon in one phrase, simplify.
2. **Solid mass over outline.** Luminance wins on additive.
3. **Test at the size and on the background.** Phone-mockup approval doesn't translate.

This applies across all additive-display glasses (MRBD, Brilliant Frame). DP-tethered glasses with full-colour opaque-equivalent displays (Xreal in virtual-screen mode) allow more detail; check per device.

## Apply to your app

- Audit each icon at 24 px on a bright background — does it still read?
- Are you using outline icons because they feel "lighter"? Convert to solid fill.
- Could any of your custom icons be replaced by Unicode? Free wins.

## See also

[[additive-color-language]] · [[../meta-display-webapps/references/app-icons]] · [[../meta-display-webapps/references/typography]]
