---
name: meta-wearables-dat-mock-device-kit
summary: The Mock Device Kit — use your phone's camera as fake glasses so you can build DAT integrations without hardware.
metadata:
  internal: true
---

# Mock Device Kit

## Concept

Mock Device Kit simulates real glasses so your DAT integration runs against the same SDK surface without physical hardware. The phone's camera becomes the "glasses camera"; gestures, photos, and permission requests all roundtrip through the SDK as if a real device were paired. It's debug-build-only — production builds can't enable it.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/dat/mock-device-kit/>:

### What it simulates

- Camera streaming (live phone camera or video files).
- Photo capture (live or from a custom still).
- Permission requests (Allow once / Allow always).
- Device state changes (donned / doffed / hinges).
- Capacitive temple touch gestures (tap, tap-and-hold).

### How to enable

In the CameraAccess sample app, tap the ladybug icon to open the debug menu and select **Enable MockDeviceKit**. The kit is only available in debug builds; release builds skip it.

For your own apps, integrate the `mwdat-mockdevice` artifact (Android) or the equivalent module (iOS) and gate it behind a debug flag in your app entry.

### Pairing model

- Up to three mock devices simultaneously.
- For each: power state, donned status, fold state.
- Both `power = on` and `donned = true` are required before streams start.

### Camera sources

- Phone front camera (live).
- Phone back camera (live).
- Video files in H.265 (test fixtures).
- Static images for capture results.

### Gestures you can simulate

- Single tap → toggles pause/resume on an active stream.
- Tap-and-hold → stops the session.

### What it doesn't simulate

- The Meta Neural Band — for MRBD-bound DAT capabilities, mocking the Neural Band is not in scope.
- Realistic Bluetooth latency variation. Mock streams behave more predictably than real ones; the [[bandwidth-ladder]] won't trigger naturally.
- Real-world lighting variance (your phone's camera is your subject).

### CI / automated tests

The base Mock Device Kit UI is interactive. For automated tests, both iOS and Android have separate flows — refer to the platform-specific test docs. The pattern: spin up a mock device programmatically, push canned frames, assert SDK behaviour.

## The transferable pattern

Wearable SDKs that ship a simulator have **one of two designs**:

1. **Process-level fake** — a stand-in implementation of the SDK that returns fake data. (Brilliant Frame's "Frame Studio" preview is closer to this.)
2. **Host-stack simulator** — a real implementation of the SDK with a fake transport that streams from the phone's hardware. (DAT's Mock Device Kit is this.)

Pattern 2 is more faithful (your code exercises the real SDK), pattern 1 is more flexible (you control every byte). DAT's choice means your code paths are largely identical between mock and real, which is good for shipping confidence — but you don't get to fault-inject easily.

## Apply to your app

- Have you gated your Mock Device Kit activation behind a debug flag so production builds don't accidentally enable it?
- Do you have at least one test fixture video (H.265) for deterministic dev — same input every run?
- Are you testing realistic disconnect scenarios? Mock's idealised latency hides bugs the real device exposes; mix some real-device runs in.

## See also

[[ios-swift-setup]] · [[android-kotlin-setup]] · [[session-lifecycle]] · [[../meta-wearables/SKILL]]
