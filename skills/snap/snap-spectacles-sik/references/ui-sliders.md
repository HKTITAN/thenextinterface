---
name: snap-spectacles-sik-ui-sliders
summary: Slider + ScrollBar — the continuous-value UI patterns; why scroll is the hardest UI pattern in AR.
metadata:
  internal: true
---

# UI sliders and scroll

## Concept

A slider produces a continuous value; a scroll bar produces a continuous position offset. Both are technically Interactables with manipulation, but their UX is harder than buttons or toggles — the user has to hold a pinch, drag, and release at the right value, all without a tactile reference. Get them wrong and they feel infuriating.

## How Snap provides it

### Slider prefab

SIK / UI Kit ships a slider that:

- Renders a track + thumb.
- Updates value on hand-drag (pinch the thumb, slide along the track, release).
- Exposes `onValueChanged` for continuous updates.

### ScrollBar

Similar shape — a track + thumb — wired to a ScrollView component that translates the parent content based on scroll position. See the SIK / UI Kit components for the canonical pair.

### Why continuous input is hard

- Hand tracking has noise. A "steady" hand drifts ±5 px.
- Pinch release happens at a hand position that the user doesn't fully control. The "final value" can overshoot.
- Without tactile feedback, the user can't tell they're at "the right" value.

### Design patterns that help

- **Coarse steps over continuous.** A 10-step slider is easier than a continuous one.
- **Snap to grid.** When the user releases, snap to the nearest meaningful value.
- **Big thumb, big track.** Larger targets mean less precision is required.
- **Audio tick at each step.** Audible "click" per step helps the user feel discrete progress.

### When to avoid sliders entirely

- Settings configuration (volume, brightness) — usually fine.
- Precise numeric input — almost never works well on glasses; use phone-side input.
- Color picking, time scrubbing — too precise; design a different UX.

### ScrollView limits

- Avoid long scrollable content on glasses. The [[../../meta/meta-display-design/references/glanceable-principle]] applies on Spectacles too — long lists fight the platform.
- Use pagination patterns where you can ([[../../meta/meta-display-design/references/list-pattern]]).

## The transferable pattern

Continuous-value inputs on AR platforms uniformly suffer from the same constraints:

1. **Hand-tracking precision is low.** Snap to discrete steps.
2. **No tactile feedback.** Use audio + visual to compensate.
3. **Avoid them when possible.** Often a different UX is better.

The same applies on Quest, Vision Pro, and other hand-tracked platforms.

## Apply to your app

- Do you have a slider or scroll bar in your app? Is the value coarse-stepped or truly continuous?
- Is there an audio tick at each step?
- Have you considered moving precise input to the phone side?

## See also

[[ui-buttons]] · [[manipulation]] · [[ui-containers]]
