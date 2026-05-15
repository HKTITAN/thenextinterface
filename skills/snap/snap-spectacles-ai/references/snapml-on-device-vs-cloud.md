---
name: snap-spectacles-ai-snapml-on-device-vs-cloud
summary: When to run a vision model on-device with SnapML vs send frames to a cloud model — the trade-off matrix.
metadata:
  internal: true
---

# On-device vs cloud vision

## Concept

The most common AI decision on Spectacles is "where does this model run?" SnapML on-device is fast and private but constrained; cloud (via RSG or your own backend) is capable but slow and not private. Picking the wrong side adds latency, blows the perf budget, or leaks data the user expected to stay local.

## How Snap provides it

The two layers:

- **SnapML on-device:** runs in the lens, on the glasses' compute. Tens of ms per inference. Bounded by model size / inference budget.
- **RSG cloud vision:** send a frame (or its features) to Snap's gateway, which routes to a vision model (CLIP, GPT-vision, etc.). Hundreds of ms to seconds round-trip.
- **Your own backend:** send a frame to your server, do whatever, return a result.

### Decision matrix

| Property | On-device (SnapML) | Cloud (RSG / your backend) |
|---|---|---|
| Latency | ~10-50 ms | 200 ms - 2 s |
| Model size | < ~10 MB | Unlimited |
| Privacy | Data stays on-glass | Data leaves the device |
| Cost | Free per inference | Per-call API cost |
| Updates | Re-ship the lens | Server-side update |
| Reliability | Always works (no network) | Requires network |

### When on-device wins

- Real-time interaction (object highlighting, AR overlays following objects).
- Privacy-sensitive applications (the user expects "nothing leaves my glasses").
- Offline tolerance required.
- Simple models (classification, small detection).

### When cloud wins

- Large foundation models (LLMs, vision-language).
- Models you didn't train (third-party APIs).
- Need for frequent model updates without re-shipping.
- Models too big to fit on-device.

### Hybrid

Many real lenses combine:

- On-device for "is there an object?" — fast, low-cost.
- Cloud for "what kind of object, and what should I say about it?" — slow, expensive, but only triggered when on-device says yes.

This is the right pattern for most "look at thing, get useful info" lenses. The on-device filter keeps cloud costs and latency under control.

### What to send to cloud

If you go cloud:

- **Raw frames** are big (300 KB - 1 MB per frame at typical resolutions). Bandwidth and cost matter.
- **Features / embeddings** are smaller. If you can run a feature extractor on-device and send features instead of pixels, do.
- **Depth-aware frames** via [[depth-cache-vision]] give the cloud model 3D context for grounding.

### Don't send everything

- Stream-every-frame to cloud is rarely the right call. Cost and latency explode.
- Trigger on user action (pinch, voice command) or on-device detection.

## The transferable pattern

The on-device / cloud trade-off is universal in AI-enabled wearables:

- Brilliant Noa uses on-device wake + cloud LLM.
- Apple Vision Pro mixes Core ML on-device with cloud APIs.
- Most "AI glasses" products of 2026 are this same hybrid.

Three rules:

1. **Don't run heavy models in the cloud just because it's easier.** Latency tax is real.
2. **Don't insist on on-device when the model is too big.** Distillation isn't free.
3. **Hybrid is the answer for most production lenses.**

## Apply to your app

- For each AI feature, which layer (on-device, cloud, hybrid)? Justify per feature, not per app.
- What does your latency budget allow? Time the actual flow.
- What's the user-visible data leakage in cloud mode? Surface it clearly.

## See also

[[snapml-pipeline]] · [[vision-models]] · [[remote-service-gateway]] · [[depth-cache-vision]]
