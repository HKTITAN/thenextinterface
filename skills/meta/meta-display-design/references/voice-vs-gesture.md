---
name: meta-display-design-voice-vs-gesture
summary: Voice is system-level (Meta AI), not delivered to your Web App today — design around gesture as primary input.
metadata:
  internal: true
---

# Voice vs. gesture

## Concept

Designers coming from voice-first platforms (Alexa, Siri shortcuts, modern assistant flows) often assume voice is available as app input on MRBD. It is — but only at the *system* layer. Meta AI handles "Hey Meta" and you don't get the speech as text, the intent as a callback, or any way to subscribe. Gesture (Neural Band + Cap Touch via D-pad) is your primary input today.

## How Meta provides it

### What's available

- **Web Apps:** D-pad-equivalent input via Neural Band gestures and Cap Touch — see [[../meta-display-webapps/references/neural-band-gesture-mapping]] and [[../meta-display-webapps/references/cap-touch-input]]. **No voice surface.** Per the build doc (<https://wearables.developer.meta.com/docs/develop/webapps/build/>): "text input" is explicitly listed under "do not yet support" — voice-to-text isn't routed in.
- **DAT:** raw mic stream on the audio path — see [[../meta-wearables-dat/references/mic-and-speakers]]. You can run your own ASR on the audio buffers, but it's HFP narrowband (8 kHz mono).
- **Meta AI:** system-level "Hey Meta" — out of your reach.

### When voice would be the right answer

- Long input (text composition, search query). Gesture is bad at this.
- Hands-busy contexts (cooking, driving). The user can't gesture.
- Quick capture ("remind me to pick up milk").

### Today's design implication

For each "I want voice here" desire, choose:

1. **Drop voice for now.** Most cases are tolerable without it on early Web Apps.
2. **Move the flow to phone.** Voice on the phone via your own ASR; pair-back to glasses.
3. **Switch to DAT.** If voice is load-bearing, DAT gives you the audio stream — but that means giving up the on-glasses display.

Don't design around a voice surface that doesn't exist.

### What audio you can still control

Even without voice input, you have audio *output* on Web Apps (via `<audio>` and `Web Audio API` standard HTML5 — verify per Meta's runtime). Audio cues are a major UX lever; see [[audio-cues]].

## The transferable pattern

Vendor-mediated voice is the norm on wearables. The pattern across vendors:

1. **The system owns the wake word.** "Hey Meta," "Hey Snap," "Hey Frame" — none of these are subscribable.
2. **Apps see one of: nothing, raw audio, or delegated intents.** Meta is currently in the "nothing on Web Apps, raw audio on DAT" mode.
3. **Plan for the surface you have.** Don't design for the surface you wish you had.

## Apply to your app

- Where in your app did you assume voice input? List those points and decide: drop, defer, or move to phone.
- Are you using audio output for state changes? Should be — audio is the channel you do have.
- If voice is load-bearing for your value proposition, are you on the right build path (DAT, not Web Apps)?

## See also

[[audio-cues]] · [[../meta-wearables/references/voice-input]] · [[../meta-wearables-dat/references/mic-and-speakers]]
