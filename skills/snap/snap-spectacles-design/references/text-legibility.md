---
name: snap-spectacles-design-text-legibility
summary: Readable type on the Spectacles binocular display — size, weight, contrast, line length.
metadata:
  internal: true
---

# Text legibility

## Concept

Text on Spectacles is binocular — both eyes see it — but it's still on a small additive display, viewed at a small visual angle, with the world behind. Designers from print and phone get the sizes wrong by 2-3× when they start. The right type is bigger, bolder, and shorter-lined than instinct suggests.

## How Snap provides it

The Spectacles best-practices design docs (<https://developers.snap.com/spectacles/best-practices>) outline display constraints. Combined with what works in practice:

### Size floors

- **Body text:** minimum ~20-24 px on the rendered surface at typical viewing distance.
- **Primary content:** 28-36 px.
- **Headlines / status:** 40+ px.

Lens Studio's text-component pixel sizes translate to visual angles based on the panel's distance. Smaller virtual-text-at-far-distance ends up small on the eye; bigger-virtual-at-close ends up huge. Tune for what the eye sees.

### Weight

- **Light / regular weights** wash out on additive displays.
- **Medium** is the floor for sustained reading.
- **Bold** is fine and often preferred for headings.

### Contrast

- Dark background (additive display = black is transparent).
- Bright text (high luminance white or saturated accent).
- Avoid mid-tones — they read as halos against variable real-world backgrounds.

(Same as Meta MRBD's additive-display rules; see [[../../meta/meta-display-webapps/references/additive-display-contrast]] for the deeper note.)

### Line length

Short lines work better:

- Phone optimal: ~70 characters / line.
- Spectacles optimal: ~30-40 characters / line.

Long lines force eye sweep across the FOV, which is tiring on a small display. Break content into shorter paragraphs.

### Vertical rhythm

- Generous line height (line-spacing): 1.3-1.5× the font size.
- Generous paragraph spacing: 1-2× line height.

Tight type is harder to read on glasses than on phones.

### Font choice

- **Sans-serif** generally beats serif at small sizes.
- **Wide / open** faces (Inter, SF Pro, Roboto) outperform tight / condensed.
- **Avoid italic** for sustained reading; use sparingly for emphasis.

### Movement

- **Don't animate text in.** Fade-in / typewriter effects steal attention; the user wants to read.
- **Static or slow-replace** is fine; rapid changes aren't.

### Internationalisation

- Test with the longest language strings (German often + 30% over English).
- Avoid baking layout assumptions into fixed-width containers.

## The transferable pattern

Text on display glasses across vendors:

- Vision Pro: HIG specifies floor sizes that are larger than phone equivalents.
- Brilliant Frame: even more constrained, smaller display.
- Spectacles: similar floors to Vision Pro but binocular.
- Meta MRBD: documented 16-24 px floors.

Three rules:

1. **Bigger than you think.** Trust the floors.
2. **Heavier than you think.** Medium / bold weights survive.
3. **Shorter lines than you think.** Phone line-length doesn't transfer.

## Apply to your app

- Audit each text element: is it at or above the floor?
- Is your line length < 40 characters?
- Have you tested with the longest target language?

## See also

[[fov-safe-zone]] · [[comfort-rules]] · [[../../meta/meta-display-webapps/references/typography]]
