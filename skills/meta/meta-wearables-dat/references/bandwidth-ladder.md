---
name: meta-wearables-dat-bandwidth-ladder
summary: Automatic quality adaptation — the system drops resolution first, then frame rate — and how your code should react.
metadata:
  internal: true
---

# Bandwidth ladder

## Concept

The DAT runtime watches your stream's available bandwidth and automatically degrades quality when the network can't keep up. It downshifts in a fixed order — resolution first, then frame rate — without telling your app to do anything. Your app code should *render gracefully* through these shifts rather than trying to compensate.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/dat/build-integration-android/>:

> "An automatic ladder reduces quality as needed. It first lowers the resolution by one step (for example, from `HIGH` to `MEDIUM`). If bandwidth remains constrained, it then reduces the frame rate."

### Downshift order

1. **Resolution drops one step:** HIGH → MEDIUM → LOW.
2. **Frame rate drops one step:** 30 → 24 → 15 → 7 → 2.
3. Steps continue if bandwidth doesn't recover.

### How to know it happened

Each delivered frame carries metadata indicating its current resolution and frame rate. Subscribe to the frame stream and observe the deltas:

```kotlin
stream.videoStream.collect { frame ->
  // frame.resolution, frame.frameRate
  if (frame.resolution != currentResolution) {
    // ladder shifted
    currentResolution = frame.resolution
  }
}
```

The state publisher (`STARTING`/`STREAMING`/etc.) doesn't fire on a ladder shift — the stream is still `STREAMING`, just at lower quality. Track quality independently.

### What not to do

- **Don't restart the stream** when the ladder downshifts. The system handles it; restarting causes a recovery loop.
- **Don't request the original quality every frame.** Configuration is set at stream creation, not per-frame.
- **Don't assume the ladder reverses.** Once it's downshifted, the system may or may not come back to the original quality during a session.

## The transferable pattern

Adaptive-bitrate streaming on wearables is **the rule, not the exception**. Bluetooth bandwidth varies sharply with phone proximity, body interference, and radio congestion. The pattern across vendors:

1. **The platform owns the adaptation.** Your code observes; the platform decides.
2. **Quality is a runtime variable.** Don't burn the initial configuration into UI assumptions.
3. **Degradation is graceful when designed.** Loading-spinner-on-low-frame-rate is bad UX; designing for the full quality envelope is good UX.

## Apply to your app

- What's your UX at the lowest rung (`LOW` + 2 fps)? Is the app still useful, or does it visibly break?
- Are you holding any UI state that assumes a fixed resolution (e.g., bounding-box overlay coordinates)? Recompute on each frame.
- Are you logging ladder shifts in production telemetry? You'll want them when users report "the video looked terrible."

## See also

[[camera-streaming]] · [[session-lifecycle]] · [[../meta-wearables/references/gen-1-constraints]]
