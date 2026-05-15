---
name: meta-wearables-neural-band
summary: The Meta Neural Band EMG wristband — what gestures it produces, which devices support it, how your app sees the input.
metadata:
  internal: true
---

# Meta Neural Band

## Concept

The Meta Neural Band is a wrist-worn EMG sensor that turns subtle finger and hand movements into discrete input events. It ships bundled with Meta Ray-Ban Display and is the load-bearing input device for that family. For developer purposes, it's a *gesture-to-keystroke* device — you don't write gesture-recognition code, you write keyboard-event handlers.

## How Meta provides it

Hardware (per the launch announcement, <https://www.meta.com/blog/meta-ray-ban-display-ai-glasses-connect-2025/>):

- IPX7 water rating; electrodes use diamond-like carbon coating reinforced with Vectran.
- Up to 18 hours of battery life. Three sizes.
- Bundled with MRBD at $799 USD.

Documented gestures (from the same source):

| Gesture | Action it produces |
|---|---|
| Pinch (index to thumb) | Selects / activates — equivalent to `Enter` |
| Thumb swipe across index | Side-to-side navigation — `ArrowLeft` / `ArrowRight` |
| Thumb swipe down/up across index | Forward/backward through steps — `ArrowUp` / `ArrowDown` |
| Pinch + wrist rotation | Continuous scalar (used for volume, scrubbing) |

Where the input reaches your app:

- **Web Apps**: gestures are translated to standard browser `KeyboardEvent`s on `ArrowUp`, `ArrowDown`, `ArrowLeft`, `ArrowRight`, `Enter`, and `Escape`. Per <https://wearables.developer.meta.com/docs/develop/webapps/build/>, every interactive element must carry the `.focusable` class and be reachable via these keys. Pinch+rotate is **not** currently exposed to Web Apps as a continuous event.
- **DAT**: Neural Band is bound to MRBD; the DAT for non-display devices does not receive Neural Band events. (As of 2026-05, MRBD's DAT surface is camera-receive only.)

What's **not** supported (Web Apps):

- No raw EMG signal — you cannot build a custom gesture recogniser.
- No continuous cursor (per Meta's docs: "no continuous cursor support for Web Apps").
- No multi-touch — pinch is binary.

## The transferable pattern

EMG / neural input on smart glasses is usually surfaced as a **discrete-event abstraction** to apps, not as raw signal. The system handles gesture recognition; the app handles key-equivalent events. Treat the input as a navigation device first (focus moves through DOM/scene-graph), an activation device second, and a continuous-value device only where the platform explicitly exposes it.

When designing for this class of input:

- Make every interactive element focusable.
- Make focus order match the user's visual scan order.
- Provide visible focus state — without it, the user is flying blind.

## Apply to your app

- Which of your UI elements need to be reachable via Neural Band? Mark them `.focusable`.
- What's the visual focus indicator? Is it visible against a dark background (the only background MRBD allows)?
- Where would you *want* a continuous value (volume, brightness, scrub bar) — and what's your fallback if pinch+rotate isn't yet exposed in Web Apps?

## See also

[[cap-touch]] · [[voice-input]] · [[../meta-display-webapps/SKILL]] · [[../meta-display-webapps/references/focusable-d-pad]]
