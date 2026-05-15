---
name: meta-wearables-dat-camera-streaming
summary: StreamConfiguration shape — HIGH/MEDIUM/LOW resolutions, 2/7/15/24/30 fps, photo capture during streaming.
metadata:
  internal: true
---

# Camera streaming

## Concept

Camera streaming is the highest-value capability DAT exposes. The configuration surface is narrow — three resolutions, five frame rates, photo capture inline. Most "the camera is unreliable" reports trace to picking the wrong combination for the network, not to SDK bugs.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/dat/build-integration-android/> and the iOS equivalent.

### Stream configuration

```
quality   : HIGH (720×1280) | MEDIUM (504×896) | LOW (360×640)
frameRate : 2 | 7 | 15 | 24 | 30
```

That's it for the dial. Higher resolution + higher frame rate is more bandwidth; the system will downshift automatically (see [[bandwidth-ladder]]).

### Android pattern

```kotlin
val config = StreamConfiguration(
  videoQuality = VideoQuality.MEDIUM,
  frameRate = 24
)

session.addStream(config).fold(
  onSuccess = { stream ->
    scope.launch {
      stream.videoStream.collect { frame ->
        displayFrame(frame)
      }
    }
    stream.start()
  },
  onFailure = { error, _ -> showError(error.description) }
)
```

### iOS pattern

```swift
let config = StreamConfiguration(quality: .medium, frameRate: 24)
let stream = try await session.addStream(configuration: config)

let cancellable = stream.statePublisher.sink { state in
  // STARTING / STARTED / STREAMING / STOPPING / STOPPED / CLOSED
}

let framesCancellable = stream.videoFramePublisher.sink { frame in
  // VideoFrame
}

stream.start()
```

### Stream states

`STARTING` → `STARTED` → `STREAMING` (frames flowing) → `STOPPING` → `STOPPED` → `CLOSED`

Latency: a few hundred milliseconds from `start()` to first frame is normal.

### Photo capture

Photos can be captured *while a stream is active*:

```kotlin
stream.capturePhoto()
  .onSuccess { photoData -> /* PhotoData */ }
  .onFailure { error -> /* */ }
```

```swift
stream.capturePhoto(format: .jpeg)
// subscribe to stream.photoDataPublisher for the result
```

### Choosing a starting config

For most apps: `MEDIUM` + 24 fps. Adjust based on:

- Live video preview: `MEDIUM` + 30 fps is the smoothness ceiling.
- Object detection on every frame: `LOW` + 7-15 fps reduces compute and network.
- Photo-only workflows: `LOW` + 2 fps is sufficient because you're not displaying the stream.

### Gen 1 caveat

Older Ray-Ban Meta Gen 1 glasses cap lower than Gen 2 — see [[../meta-wearables/references/gen-1-constraints]]. The ladder may downshift more aggressively on Gen 1.

## The transferable pattern

Streaming APIs that target wearables typically offer **quality × rate** as the single tuning surface, abstracting away codec details. The dev's job is to:

1. Pick the floor your app actually needs.
2. Let the system downshift from there.
3. Render gracefully when the system has shifted below your floor.

Don't try to micro-manage codec parameters; the platform won't let you.

## Apply to your app

- What's the floor your app needs? Are you starting too high and forcing constant downshifts?
- Are you handling all six stream states, or just `STREAMING`? The transitions are the interesting bits.
- When a photo capture fails, what's the user-visible UX? Silent retry, error, fallback?

## See also

[[bandwidth-ladder]] · [[session-lifecycle]] · [[mic-and-speakers]]
