---
name: snap-spectacles-ai-asr-module
summary: ASR (speech-to-text) on Spectacles — on-device options, RSG cloud STT, latency and accuracy trade-offs.
metadata:
  internal: true
---

# ASR (speech recognition)

## Concept

Voice input is one of the highest-leverage features on smart glasses — hands-free, fast, contextual. Spectacles offers ASR through an on-device module and through RSG cloud STT (Whisper-class). The decision between them is latency × accuracy × cost. Most voice-driven lenses default to RSG STT for accuracy.

## How Snap provides it

### On-device ASR module

Spectacles ships an ASR Module that runs on-device:

- Low latency (no network roundtrip).
- Limited vocabulary / accuracy vs cloud Whisper-class.
- Works offline.
- Privacy-friendly — speech doesn't leave the glasses.

Best for: simple command grammars ("yes," "no," "next," "open"), wake words, scripted dialogues.

### RSG cloud STT

Via Remote Service Gateway, you can call cloud STT (Whisper-class or similar):

- High accuracy across accents and noise.
- Open vocabulary.
- Latency: typically 500 ms - 2 s end-to-end.
- Network required.
- Speech audio leaves the device (privacy implication).

Best for: free-form input, dictation, conversational AI.

### Choosing

| Use case | Recommended |
|---|---|
| "Yes/no" confirmation | On-device ASR |
| "Next / back / pause" controls | On-device ASR |
| Free-form question to an LLM | RSG cloud STT |
| Voice-to-text transcription | RSG cloud STT |
| Multi-language support | RSG cloud STT |

### Push-to-talk vs always-listening

- **Push-to-talk** (pinch to start, release to stop): clearer user intent, lower battery, fewer false triggers.
- **Always-listening** (wake word + continuous): more natural but costlier (compute, battery) and prone to false triggers.

For early lenses, push-to-talk is the safer default.

### Audio capture

- Spectacles mic feeds the ASR pipeline.
- For RSG STT, you capture audio (typically PCM) and send to the gateway.
- For on-device ASR, the module manages capture internally.

### Common failure modes

- **Background noise** — outdoor / crowded contexts degrade ASR accuracy. Plan for partial recognitions.
- **Accent / language drift** — the model may be trained on a different demographic than your users.
- **Cutoff** — user speaks before you start listening, or stops before they're done. Show a visible "listening…" indicator.

## The transferable pattern

ASR on smart wearables generally splits into:

- **On-device fast** for commands.
- **Cloud accurate** for free-form.
- **Hybrid** (on-device wake → cloud transcript) for the best of both.

Same calculus on Brilliant Noa, AugmentOS lenses, Apple Watch dictation.

## Apply to your app

- What's the language model your ASR feeds — fixed grammar, or open vocabulary?
- Do you have a "listening…" indicator so the user knows they're being captured?
- Have you tested in noisy contexts? Quiet-office ASR results don't predict real-world.

## See also

[[voice-prompt-design]] · [[remote-service-gateway]] · [[tts-stt]]
