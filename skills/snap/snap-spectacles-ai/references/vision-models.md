---
name: snap-spectacles-ai-vision-models
summary: Cloud vision models on camera frames — CLIP, GPT-vision, and the "send a frame, get a label" pattern via RSG.
metadata:
  internal: true
---

# Cloud vision models

## Concept

When the on-device SnapML budget isn't enough, you send camera frames to a cloud vision model — typically CLIP-class (feature extraction, classification), GPT-vision-class (image + question → text answer), or a specialised model (OCR, scene understanding). RSG provides the bridge. The pattern is well-trodden; the design questions are what to send, how often, and what to do with the answer.

## How Snap provides it

Per the AI Playground sample patterns:

### Frame capture

Camera frames are accessed through the Camera Module (a Lens Studio API). Typical resolutions on Spectacles vary; check the current Camera Module reference for the frame size you actually get.

### Sending a frame

```
captured frame → encode (JPEG / WebP) → send via RSG → vision model → response → lens reacts
```

The encode step matters — raw frames are big; JPEG/WebP cuts them to tens of KB.

### Frequency

Sending every frame to cloud is rarely the right call:

- **On user action.** Pinch → capture → send. Most reliable, lowest cost.
- **On detected event.** SnapML detects "interesting" → capture → send for cloud reasoning.
- **Periodic.** Every N seconds during a session, send a frame. Use when you want passive awareness.

### What to ask

Common vision-model prompts:

- "What's in this image?" — open-ended description.
- "Identify the [object class] in this image and return its bounding box."
- "Is this safe to eat?" — domain-specific judgment (handle hallucinations carefully).
- "Read the text in this image" — OCR.

### Latency

500 ms - 3 s typical end-to-end. For interactive lenses, you want < 1 s — pre-process frames (compress, crop) to minimise transit.

### Cost

Vision models are expensive per call. Cost controls:

- Triggers (don't send unprompted).
- Lower resolution if accuracy allows.
- Cache for repeat queries (same scene → same answer).
- Move to on-device when possible (see [[snapml-on-device-vs-cloud]]).

### Privacy

Camera frames are private data. Sending them to cloud has implications:

- The user's environment goes to Snap's gateway.
- Faces of bystanders may be in the frame.
- Privacy-sensitive content (documents, screens) too.

Make the data flow visible to the user — they should know what's being sent.

### Combining with on-device

A typical hybrid:

```
Camera → SnapML on-device ("interesting?") → if yes, send to cloud vision ("what?")
```

The on-device filter cuts cost and latency by 10-100×.

## The transferable pattern

Cloud-vision-on-wearables is a common pattern:

- Brilliant Frame + Noa: camera capture → vision LLM.
- Apple Vision Pro: ARKit + Vision framework + cloud APIs.
- AugmentOS lenses: vendor-mediated vision calls.

Three rules:

1. **Trigger sends; don't stream.**
2. **Compress before sending.**
3. **Filter on-device first when possible.**

## Apply to your app

- For each vision-model call, what triggers it?
- What resolution / encoding do you send? Can you cut bandwidth without losing accuracy?
- What does the user know about what data leaves the device?

## See also

[[snapml-on-device-vs-cloud]] · [[remote-service-gateway]] · [[depth-cache-vision]] · [[fetch-api]]
