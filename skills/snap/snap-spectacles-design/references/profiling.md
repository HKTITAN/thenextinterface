---
name: snap-spectacles-design-profiling
summary: How to measure what your lens actually costs — Lens Studio profiler, on-device stats, what to look at.
metadata:
  internal: true
---

# Profiling

## Concept

Editor previews are generous; device reality is honest. Until you've profiled on Spectacles, you don't know what your lens costs. Profile early, profile often, and use the data to make tradeoffs — not the other way around.

## How Snap provides it

Snap publishes "Profiling & Debugging" guidance in the Spectacles best-practices section. The tools fall into two categories.

### Lens Studio profiler

In Lens Studio, the profiler shows:

- Per-frame CPU / GPU time.
- Draw calls.
- Memory usage.
- Per-component costs (if instrumented).

Useful for relative comparisons (is this scene cheaper than that scene?) but not absolute — the editor runs on your dev machine, not the glasses.

### On-device profiling

The truth lives here. Methods (verify current tools per Lens Studio version):

- **Lens Studio device-connected profiler** — if Lens Studio can read profiler data from the connected Spectacles, this is the canonical path.
- **In-lens stats overlay** — render frame rate / draw calls as text on a debug UI in your own lens. Crude but works.
- **`getDeltaTime()`-based timing** — instrument your own script to measure how long sections take.

### What to look for

In order of typical impact:

1. **Frame rate.** Sustained 60 fps? Drops? Where?
2. **Draw calls.** Higher than necessary? Can you merge materials?
3. **GPU time.** Fragment-shader-bound vs vertex-shader-bound?
4. **CPU script time.** Heavy scripts? Per-frame allocations?
5. **Memory.** Approaching limits? Risk of OOM.

### When to profile

- **Early.** When you have a scene that boots; before piling features on.
- **Before / after major changes.** A new prefab, a shader, an asset.
- **Before submitting for review.** Reviewer will profile too.

### Common findings

- **One heavy shader.** Many overdraw layers, complex math. Simplify or restrict to small portions of the screen.
- **One heavy script.** Per-frame allocation, expensive computation. Cache, throttle, or move off-thread (where possible).
- **Excess draw calls.** Each instance of a material is a separate call. Use instancing or merge materials.
- **Texture memory.** Loading too-large textures. Downsample.

### Iteration cadence

1. Profile.
2. Identify the worst single thing.
3. Fix or remove it.
4. Re-profile. The worst thing should have moved.
5. Repeat until budget achieved.

Don't optimize 10 things at once; you won't know what worked.

## The transferable pattern

Profiling discipline on AR / VR:

- Quest's profiling tools.
- Apple Vision Pro's Instruments + RealityKit profiling.
- Spectacles' tools.

Three rules:

1. **Measure first, optimize second.**
2. **Device > editor for truth.**
3. **One change at a time.**

## Apply to your app

- Have you profiled your current scene on device?
- What's the worst single performance offender?
- What's your iteration loop — profile / fix / re-profile?

## See also

[[performance-budget]] · [[draw-call-budget]] · [[thermal-budget]]
