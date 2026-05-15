---
name: snap-spectacles-ai-remote-service-gateway
summary: Remote Service Gateway (RSG) — Snap's hosted bridge to LLMs, TTS, STT, and vision models without you running a backend.
metadata:
  internal: true
---

# Remote Service Gateway (RSG)

## Concept

RSG is Snap's hosted gateway that lets a lens reach LLMs, TTS, STT, vision models, and similar cloud AI services without managing your own backend or API keys. The lens calls an RSG endpoint; the gateway proxies to the upstream service; the result returns to the lens. The point is reducing your lens's operational surface to zero servers.

## How Snap provides it

RSG appears in the canonical AI samples — `AI Playground` and `Agentic Playground` in <https://github.com/specs-devs/samples> are the reference implementations.

### What RSG offers (verify the current matrix in docs)

- **LLM:** prompt-completion with chat-style models.
- **TTS:** text-to-speech with voice options.
- **STT:** speech-to-text (e.g., Whisper-class).
- **Vision:** image + prompt to a vision-language model.
- **Music generation:** the AI Music Gen sample uses Google's Lyria via RSG.

### What you don't manage

- API keys for upstream services.
- Auth tokens for upstream.
- Rate-limit handling at the upstream level.
- Billing per upstream service (RSG-level billing applies).

### What you do manage

- Your lens's auth with Snap (to use RSG).
- Per-user / per-session quotas in your lens (so a single user can't blow up your cost).
- The UX of failed calls (network failure, RSG-level rate-limit).

### Calling RSG

The lens uses Lens Studio's Fetch / Remote APIs to hit RSG endpoints (see [[fetch-api]] for the underlying transport). The auth and routing are handled per the framework's pattern. (Exact API surface varies; consult current RSG docs.)

### Cost ceiling

RSG calls cost money. For a free-to-use lens with many users:

- Implement per-session quotas.
- Cache expensive results when possible.
- Move repeat queries to on-device or to your own backend if feasible.
- Trigger calls on user action, not on continuous streams.

### Latency

RSG calls go: lens → Spectacles network → gateway → upstream → back. Typical 500 ms - 2 s, sometimes longer. Design UX accordingly:

- Show "thinking…" state.
- Allow cancel.
- Don't block the user from other actions during the call.

### Privacy

RSG sees your prompts / audio / images. Snap's terms apply to RSG traffic. For privacy-sensitive lenses, evaluate carefully or run on-device alternatives.

## The transferable pattern

Vendor-hosted AI gateways are an emerging pattern:

- Snap RSG.
- OpenAI's Assistants API (for app developers who don't want to manage prompts).
- Google's gateway services.

The pattern: trade some control / cost for zero backend operations. Right for small teams, lenses that don't need bespoke infra.

## Apply to your app

- For each AI call, is RSG the right path, or should you run your own backend?
- What's your cost ceiling — per user, per session, per day?
- What does your lens look like when an RSG call times out?

## See also

[[llm-integration]] · [[tts-stt]] · [[vision-models]] · [[fetch-api]]
