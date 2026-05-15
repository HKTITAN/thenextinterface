---
name: snap-spectacles-ai-tts-stt
summary: Text-to-speech and speech-to-text through RSG — voice options, latency, and the cost / quality dial.
metadata:
  internal: true
---

# TTS and STT through RSG

## Concept

Text-to-speech (lens speaks to user) and speech-to-text (user speaks to lens) are the bookends of conversational AI on Spectacles. RSG provides both as managed services. The technical surface is small; the design surface — voice persona, latency, cost — is where you'll spend the time.

## How Snap provides it

Per the AI Playground sample patterns:

### TTS

- RSG exposes TTS endpoints with multiple voice options (voice IDs configurable per upstream provider).
- Latency: typically 300-800 ms to first audio token.
- Streaming TTS produces audio in chunks; pipe to the audio output as it arrives.

### STT

- RSG exposes STT (often Whisper-class).
- Latency: depends on audio length. Short utterances: 300-800 ms. Long: linear.
- Accuracy: very high on clean audio, drops with noise.

### Choosing a TTS voice

- **Persona match:** the voice should match the lens's tone. A serious navigation lens uses a different voice than a playful game.
- **Speed:** some voices read faster; for long messages, faster voices reduce listening cost.
- **Language / accent:** match the user's expected language.

### Mixing on-device and cloud

- On-device ASR (the Spectacles ASR Module) for low-latency short commands.
- RSG STT for free-form input.
- TTS is almost always cloud — on-device TTS is heavy and rarely needed.

### Cost vs quality

- Higher-quality TTS voices cost more per call.
- Whisper-class STT costs more than older STT models.
- For high-traffic lenses, tune the cost / quality dial deliberately.

### Latency hiding

When TTS takes 500 ms to first audio:

- Show "thinking…" briefly.
- Or: play a short non-verbal audio cue ("got it") immediately while TTS spins up.

### Common failure modes

- **TTS audio overlaps user voice** — if the user starts speaking before TTS finishes, the mic captures the lens's own output. Use mute-while-speaking patterns.
- **STT cuts off too early** — the lens ends listening before the user finishes. Add an end-of-speech detector or a longer max-listen window.
- **Network drop mid-stream** — TTS audio truncates. Display a fallback message.

## The transferable pattern

TTS / STT on wearables are commodity services accessed through gateways. Three rules:

1. **Cloud is the default for both.** On-device TTS is rarely worth the size.
2. **Latency hiding matters.** Even fast cloud calls feel slow without visual / audio bridges.
3. **Tune voice persona.** It's a major UX lever, often under-invested.

## Apply to your app

- What's your TTS voice persona? Does it match the lens's mood?
- How long is the average TTS message in your lens? Can you shorten it?
- What does your lens do when STT misses the end of a long utterance?

## See also

[[asr-module]] · [[remote-service-gateway]] · [[llm-integration]] · [[voice-prompt-design]]
