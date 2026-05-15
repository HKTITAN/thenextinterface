---
name: snap-spectacles-design-performance-budget
summary: The frame-rate, draw-call, polycount, and texture budgets for shipping a Spectacles lens.
metadata:
  internal: true
---

# Performance budget

## Concept

A Spectacles lens has finite compute. Going over budget means dropped frames, motion discomfort, and rejected lens reviews. Coming in well under budget means you can add features. The budgets are spec'd by Snap; design for them upfront.

## How Snap provides it

Snap's performance docs (<https://developers.snap.com/spectacles/best-practices/performance-optimization/overview>) specify targets; verify current numbers per Lens Studio version and hardware. The following are reasonable working floors:

### Frame rate

- **Target:** 60 fps sustained.
- **Floor:** 45 fps; below this, motion comfort degrades.
- **Hard limit:** anything under 30 fps is unshippable.

### Draw calls

- **Recommended:** under ~100 per frame.
- **Limit:** several hundred (Snap-documented specifics vary).
- Each draw call has setup overhead; merging materials and using instancing reduces count.

### Polycount

- **Total scene:** budget on the order of 100K triangles for complex scenes; simpler is better.
- **Per object:** few thousand polys for the average asset.

### Textures

- **Resolution:** prefer 512×512 or 1024×1024 over 2048×2048.
- **Compression:** use compressed formats (ASTC if supported).
- **Memory:** total texture memory matters; aim for tens of MB, not hundreds.

### CPU / scripting

- Avoid heavy work in onUpdate.
- Per-frame allocations cause GC pauses; reuse objects.
- ML inference (SnapML) competes with rendering — see [[../snap-spectacles-ai/references/snapml-pipeline]].

### Shader complexity

- Avoid expensive fragment shaders (large texture lookups, complex math).
- Watch overdraw — transparent overlays can render the same pixel multiple times.

### Profile, don't guess

Verify against actual device-side metrics. The Lens Studio Preview Panel is more generous than the device; on-device profiling is the source of truth. See [[profiling]].

## The transferable pattern

Performance budgets on AR / VR platforms share these envelopes:

- Quest: similar polycount and draw-call ranges.
- Vision Pro: more headroom but similar disciplines.
- Spectacles: tighter envelope; design conservatively.

Three rules:

1. **Frame rate first.** Everything else is downstream.
2. **Draw calls > polycount.** Reduce the number of draw operations before reducing detail.
3. **Profile on device early.** Editor previews lie.

## Apply to your app

- Have you measured frame rate on device for your current scene?
- What's the draw-call count? Polycount?
- What's the heaviest single asset / shader, and can you simplify it?

## See also

[[profiling]] · [[draw-call-budget]] · [[thermal-budget]] · [[motion-comfort]]
