---
name: meta-wearables-voice-input
summary: Voice input on Meta wearables — what's "Hey Meta" handled by Meta AI vs what your app can actually receive.
metadata:
  internal: true
---

# Voice input

## Concept

Voice on Meta wearables is mediated by Meta AI. The "Hey Meta" wake word and the assistant conversation are owned by Meta — they happen at the system layer, not in your app. What reaches your app, if anything, depends on the build path. Many developers assume "voice is a free input" and discover late that they can't intercept it.

## How Meta provides it

- **System voice** ("Hey Meta") runs Meta AI. It can navigate menus, send messages, query, translate. It is *not* exposed as a stream to third-party apps.
- **Web Apps**: voice and text input are explicitly listed under "Web Apps do not yet support" — per <https://wearables.developer.meta.com/docs/develop/webapps/build/>. There is currently no `SpeechRecognition` web API exposed on the glasses runtime.
- **DAT (Ray-Ban Meta, Oakley, MRBD camera-receive)**: the SDK exposes a microphone stream. You receive audio buffers in your iOS/Android app and run your own ASR on them. The microphone surface is part of the glasses' audio stack, not "voice commands."

The MRBD launch announcement (<https://www.meta.com/blog/meta-ray-ban-display-ai-glasses-connect-2025/>) mentions live captions and real-time translation as system features. These are Meta-built, not extensible by your app today.

## The transferable pattern

When a platform vendor owns the wake-word + assistant pipeline, third-party apps generally get one of three surfaces:

1. **Nothing** — the assistant handles all voice; apps can't subscribe (Web Apps today).
2. **Raw mic** — apps get the audio stream and run their own ASR (DAT today).
3. **A delegated intent** — the assistant routes a recognised intent to your app (not currently offered by Meta wearables; common on Apple/Google ecosystems).

Plan for the surface you actually have. If you assume an intent system exists when it doesn't, your design collapses.

## Apply to your app

- Does your app *need* voice, or is voice a "nice to have" that you can drop on-glasses?
- If you need ASR and you're on DAT, which ASR are you running (your own, a vendor like Whisper, a cloud API)?
- If you're on Web Apps, what's your input model without voice? Likely Neural Band + Cap Touch.

## See also

[[neural-band]] · [[cap-touch]] · [[../meta-wearables-dat/SKILL]]
