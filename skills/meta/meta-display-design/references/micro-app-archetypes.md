---
name: meta-display-design-micro-app-archetypes
summary: The small set of app shapes that actually work on display glasses today — transit, cooking, list, status, capture.
metadata:
  internal: true
---

# Micro-app archetypes

## Concept

Not every app shape works on display glasses. The early-platform reality is that a small set of archetypes maps cleanly to the 2-second glance, D-pad input, no-keyboard, no-mic constraints. Knowing the archetypes saves you from designing a shape that the platform can't carry.

## How Meta provides it

Meta's own use-case examples (announcement post, <https://developers.meta.com/blog/build-for-display-glasses/>):

> "Games, transit tools, cooking guides, grocery lists, instrument practice"

Plus the launch-feature set on MRBD:

- Live captions
- Translation
- Navigation
- Messaging previews
- Music control
- Camera capture

Common shapes that work:

| Archetype | Example | Why it works |
|---|---|---|
| **Status** | Music playing, captions, translation | Reads at a glance; user doesn't act, just sees |
| **Next step** | Transit, cooking, instrument practice | One actionable instruction at a time |
| **List with focus** | Grocery list, messages, songs | D-pad-friendly; paginated easily |
| **Capture** | Photo / video framing | Single action, fast |
| **Toggle** | Music play/pause, mic on/off | One decision, zero state to configure |

Common shapes that don't (yet):

| Shape | Why it fails |
|---|---|
| Form / configuration | No text input on Web Apps; D-pad config is glacial |
| Long-form reading | Avoid scrolling; type sizes make pages tiny |
| Browsing / discovery | Decision cost too high per item; no efficient deep-link |
| Multi-window comparison | One viewport; no side-by-side |
| Real-time multiplayer | Compute / latency budgets too tight |

## The transferable pattern

Across all display-glasses platforms, the working archetypes cluster around **see + one action + dismiss**. The pattern is older than smart glasses:

- Apple Watch glances and Live Activities.
- Heads-up displays in cars (HUD navigation, current speed).
- Aviation instrument displays.

When designing for any new display-glasses platform, **start by identifying which archetype your idea fits**. If your idea is a new archetype entirely, prototype on a phone first to validate the underlying value, then translate.

## Apply to your app

- Which archetype is your app? (Be honest. "All of them" is not an answer.)
- Are you trying to fit a phone-app shape into glasses? Identify the closest archetype and reshape.
- If your idea fits no archetype well, is it actually a glasses app, or a phone app with notifications you'd like on glasses?

## See also

[[glanceable-principle]] · [[transit-pattern]] · [[cooking-pattern]] · [[list-pattern]]
