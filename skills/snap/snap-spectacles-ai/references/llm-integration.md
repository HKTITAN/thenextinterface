---
name: snap-spectacles-ai-llm-integration
summary: Wiring an LLM into a Spectacles lens — prompt design, streaming output, cost control.
metadata:
  internal: true
---

# LLM integration

## Concept

A Spectacles lens with an LLM is the modal "talk to my glasses" experience: voice in (ASR), text out (TTS), with an LLM in the middle. The technical wiring through RSG is straightforward; the *design* — prompt, context window, cost, latency — is where most lenses succeed or fail.

## How Snap provides it

The path through RSG:

```
User speaks → ASR (on-device or RSG STT) → text
            → LLM prompt (RSG)
            → LLM response
            → TTS (RSG) → audio out
            → (optional) visual display of the response
```

### Prompt design

The lens's system prompt sets the LLM's behaviour. Patterns that work on glasses:

- **Short responses.** A 5-sentence answer is a long response on glasses; aim for 1-2 sentences.
- **Plain language.** No markdown, no code blocks, no formatting that the user can't read on a tiny display.
- **Speak-able.** The response should sound natural when TTS'd, not just read.

### Context window

The LLM's context window is finite. For a continuous conversation lens:

- Maintain a short history (last 3-5 turns).
- Summarise older history periodically to compress.
- Or: each turn is stateless (no history) for simpler reasoning.

### Streaming

If RSG supports streaming responses, use them:

- Pipe the streamed tokens to TTS as they arrive.
- The user hears words start within hundreds of ms, not seconds.

If streaming isn't available, the user waits for the full response — degrade gracefully with a "thinking…" indicator.

### Cost control

LLM calls are the most expensive RSG calls per unit. Controls:

- Rate-limit per user (e.g., 50 queries per session).
- Short system prompts (each token is paid for).
- Short context windows.
- Free-tier upstream models for non-critical features.

### UX patterns

| Pattern | Use when |
|---|---|
| Voice in → voice out | Conversational lens; eyes are on the world |
| Voice in → text + voice out | User wants to see the answer too |
| Gesture in (preset prompt) → voice out | Quick "what is this?" lens |
| Text via phone in → voice out | Long-form input not feasible on glasses |

### Common failure modes

- **Long responses** that drone on; user wants out but can't easily skip.
- **Hallucinated facts** about objects the LLM doesn't actually see — pair LLM with vision model.
- **No way to interrupt** an in-progress TTS — add a cancel gesture.
- **Repeat queries** that re-burn cost — cache common responses.

## The transferable pattern

LLM-on-wearable patterns share the same constraints:

- Brilliant Noa: voice in, voice out, LLM in the middle.
- Apple Vision Pro: visionOS apps with cloud LLMs.
- Mentra / AugmentOS: cross-vendor voice-LLM patterns.

Three rules:

1. **Short responses.** Glasses aren't for long reading or listening.
2. **Stream output** if at all possible.
3. **Cost budget per session.** LLMs add up fast.

## Apply to your app

- What's the system prompt for your lens's LLM? Have you tuned it for short, speak-able output?
- Is there a cap on queries per session?
- What does the user do when they want to interrupt or skip the LLM's response?

## See also

[[remote-service-gateway]] · [[asr-module]] · [[tts-stt]] · [[voice-prompt-design]]
