---
name: meta-display-design-accessibility
summary: Accessibility on additive HUDs — contrast, scalable type, vision-impaired use, the constraints today.
metadata:
  internal: true
---

# Accessibility

## Concept

Display glasses raise accessibility questions phones don't. The additive display is hard for some vision-impaired users; the D-pad is friendlier to some motor-impaired users than touch; voice (when it lands) will be the major lever for many disabilities. As of 2026-05, Meta's accessibility surface on MRBD Web Apps is minimal — much of the work falls to the app designer.

## How Meta provides it

Meta publishes general MRBD accessibility commitments (live captions for hearing-impaired users, translation for non-native speakers — both at the system level) but Web Apps inherit the runtime's limitations:

- No dynamic text scaling (the user can't bump up text size).
- No screen reader.
- No voice input to apps.

What apps *can* do:

- Provide their own settings for type-size variants (offer a "large text" mode in your app).
- Use audio cues generously — non-visual users benefit from every audio confirmation.
- Honour high-contrast by default — the additive display already enforces it.

### Specific considerations

**Vision-impaired users:**

- Additive displays are harder to read for users with low contrast sensitivity; the world-as-background varies wildly.
- Use the largest type you can; primary content 24+ px floor.
- Avoid encoding state by hue alone — combine with luminance, shape, or position.

**Motor-impaired users:**

- D-pad is *easier* than touch for some motor disabilities (fine pointing isn't required).
- Voice — when it becomes available — will be a major win.
- Cap Touch swipe requires fine motor; allow Cap Touch tap as an alternative to swipe where possible.

**Hearing-impaired users:**

- Audio cues need visual fallbacks. Don't rely on audio alone for critical state.
- Live captions exist at the system level; your app doesn't need to recreate them.

**Cognitive-load:**

- Single-decision-per-screen is doubly important for cognitive accessibility.
- Avoid timed UI — let users dismiss / advance, not wait for auto-advance.
- Avoid jargon.

### The accessibility floor

If you can't honour these basics, your app excludes real users:

- High-contrast colours.
- Type at minimums or larger.
- Visual + audio redundancy.
- No hue-only state.
- Single-action screens.

## The transferable pattern

Accessibility on wearables is **less mature than on phones** and **more important** because the use cases (navigation, captions, real-time translation) include disability-related primary value. The pattern across vendors:

1. **System provides some** (captions, translation, voice).
2. **Apps must provide most** (their own type scale, audio redundancy, single-decision design).
3. **Voice is the long-term lever.** When it becomes available cleanly, accessibility leaps forward.

## Apply to your app

- Have you tried your app with the smallest legal type — is it usable?
- Have you tested with someone with low vision or motor impairment?
- Are you encoding any critical state by hue alone? Add a shape or luminance change.
- Are you using audio for every state change? Provide a visual when the cue happens.

## See also

[[motion-safety]] · [[audio-cues]] · [[additive-color-language]] · [[../meta-display-webapps/references/typography]]
