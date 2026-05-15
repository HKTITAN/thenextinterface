---
name: meta-display-design-audio-cues
summary: Sound design as part of the UX — the user isn't always looking at the display, but they're always wearing the speakers.
metadata:
  internal: true
---

# Audio cues

## Concept

A user wearing MRBD has the display occasionally in view and the open-ear speakers always on. Audio cues are the channel you don't have to fight for. Designers who treat audio as "decoration" miss the highest-value channel on the device.

## How Meta provides it

MRBD has open-ear speakers (per the launch blog, <https://www.meta.com/blog/meta-ray-ban-display-ai-glasses-connect-2025/>). Web Apps can use standard HTML5 audio (`<audio>` and `Web Audio API`) — verify behaviour on the glasses runtime; the docs don't explicitly enumerate web-audio support, but standard browser primitives work in practice.

### What audio cues do well

- **State changes** the user might miss visually. Pinch confirmed → soft click. Sync complete → rising tone.
- **Reminders / prompts** in hands-busy flows. "Next step ready" tone in cooking patterns.
- **Affirmation** that an interaction registered. "Done" before the user looks back.

### Volume and timbre

- Open-ear speakers carry surprisingly well outdoors, especially when the user's environment is quiet.
- Avoid loud/jarring cues. The user is in public; you're audible to bystanders to some extent.
- Use distinct cues for distinct events. "Tap-confirm tick" and "task-complete chord" must not be confusable.

### Cue duration

- Confirmation: 50-150 ms.
- Notification: 200-400 ms.
- Sustained alert: 800-1500 ms, then stop.

### What audio cues don't replace

- Critical state still needs visual confirmation. Audio is the redundancy, not the only signal for important state.
- Long messages should not be voice-synthesised on Web Apps without explicit user opt-in. (Voice synthesis is technically possible via `SpeechSynthesisUtterance` — verify support on the glasses runtime — but using it without thought becomes annoying fast.)

### What does not work

- Music backing tracks. The user has their own music; don't compete.
- Looping ambient sound. Open-ear speakers + ambient loop = fatigue.
- Earcons that need training. Stick to natural-feeling sounds.

## The transferable pattern

Audio cues on wearables are the universal redundancy:

1. **Visual + audio for state changes** — works on Apple Watch, Frame, AirGo Vision.
2. **Audio-only for ambient / background updates** — for AirGo Vision, audio is the *primary* channel.
3. **Match cue character to event semantics** — soft for confirmation, harsher for alert, melodic for completion.

## Apply to your app

- For every visible state change in your app, is there an audio cue? If not, why not?
- Are your cues distinguishable in a single hearing, or do they need training?
- Have you tested with the speakers at typical outdoor volume? They behave differently than headphones.

## See also

[[voice-vs-gesture]] · [[micro-app-archetypes]] · [[motion-safety]]
