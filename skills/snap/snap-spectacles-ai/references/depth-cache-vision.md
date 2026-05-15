---
name: snap-spectacles-ai-depth-cache-vision
summary: Depth-cached camera frames — using Spectacles's depth data to project 2D vision results into 3D space.
metadata:
  internal: true
---

# Depth-cached vision

## Concept

A cloud vision model returns 2D pixel coordinates. AR overlays need 3D world positions. The bridge: cache the depth frame at the moment you captured the colour frame, then project the model's pixel-space output back into 3D using the depth values. This is the trick that turns "cloud vision says there's a dog at pixel (430, 217)" into "place an AR label at world position (1.2 m forward, 0.3 m left, 0.5 m down)."

## How Snap provides it

The `Depth Cache` sample in <https://github.com/specs-devs/samples> demonstrates this exact pipeline.

### The pipeline

1. Capture a colour frame.
2. At the same instant, capture the depth frame (or near-simultaneously).
3. Cache both, keyed by frame ID / timestamp.
4. Send the colour frame to cloud vision.
5. Cloud returns: object class + bounding box in pixel coordinates.
6. For each pixel in the bounding box (or just the centre), look up the depth value.
7. Use the depth + camera intrinsics to compute the world position.

### Why caching matters

The colour frame goes to cloud (latency 500 ms - 2 s). By the time the result returns, the user's head has moved. The depth frame **at the moment of capture** is what corresponds to the cloud result — not the current frame.

Caching the depth lets you ground the cloud's pixel coordinates in the *historical* spatial reality, then transform that into the current world frame using head-pose tracking.

### Implementation outline

```typescript
captureFrame(): void {
  const colourFrame = this.cameraModule.captureColour();
  const depthFrame = this.cameraModule.captureDepth();
  const headPose = this.getCurrentHeadPose();
  const frameId = Date.now();

  this.depthCache.set(frameId, { depthFrame, headPose });

  sendToCloud(colourFrame, frameId);
}

onCloudResult(frameId: string, pixelCoords: vec2[]): void {
  const cached = this.depthCache.get(frameId);
  if (!cached) return;  // too old, evicted

  for (const pixel of pixelCoords) {
    const depth = sampleDepth(cached.depthFrame, pixel);
    const worldPos = pixelToWorld(pixel, depth, cached.headPose);
    this.placeAROverlay(worldPos);
  }
}
```

### Cache management

- Cache size — N most recent frames.
- Eviction — drop frames older than ~5 seconds (cloud results that take longer are usually stale anyway).
- Memory cost — depth frames are smaller than colour, but still tens of KB.

### Alternative: send depth with colour

For shorter pipelines, send both colour + depth to cloud and let the cloud return 3D coordinates directly. Trades bandwidth for less client-side complexity.

### Common failure modes

- **Cache miss** — cloud result for a frame that's been evicted. Handle gracefully.
- **Depth at the pixel is invalid** (e.g., transparent surface, glare). Use nearest-valid-depth or skip.
- **Head pose between capture and now is wildly different** — overlays land in wrong world location. Tighter sync needed.

## The transferable pattern

Depth-cached vision is a general AR pattern:

- ARKit on iOS: depth + colour APIs.
- Quest's Spatial Anchors with depth.
- Spectacles Depth Cache sample.

Three rules:

1. **Cache the world at capture time.** Don't infer from current world.
2. **Project carefully.** Camera intrinsics matter.
3. **Handle stale results.** Some cloud calls take too long for AR overlay relevance.

## Apply to your app

- Does your lens have AR overlays that follow cloud-detected objects?
- If yes, are you caching depth + pose at capture time?
- What's the maximum cloud latency your overlay tolerates before it feels wrong?

## See also

[[vision-models]] · [[snapml-on-device-vs-cloud]] · [[../snap-spectacles-build/references/scene-objects]]
