---
name: snap-spectacles-build-preview-panel
summary: Lens Studio Preview Panel for Spectacles — stereo simulation, No-Simulation mode, what it does and doesn't capture about real hardware.
metadata:
  internal: true
---

# Preview Panel

## Concept

The Preview Panel is Lens Studio's in-editor lens preview, with Spectacles-specific modes that simulate the device's stereo additive display. It's the dev loop for development without hardware — and you can build a surprising amount with it. But it doesn't fully model the device, so on-glasses testing is still required before claiming a lens is ready.

## How Snap provides it

Per <https://developers.snap.com/spectacles/get-started/start-building/preview-panel>:

### Spectacles simulation modes

The Preview Panel can render in stereo modes that approximate what each eye sees on Spectacles:

- **Left** — left-eye render only.
- **Right** — right-eye render only.
- **Center** — "an estimation of what the content will look like from the user's perspective" (a synthetic midpoint useful for design review).

The simulation models the **additive display** look — bright pixels show, dark pixels are roughly transparent.

### No Simulation mode

For testing Spectacles-specific APIs without the simulated render:

1. Switch the Preview Panel to **No Simulation**.
2. Open Settings → Device Type Override → **Spectacles**.

This activates Spectacles API surfaces (DeviceInfoSystem reports as Spectacles, capability flags reflect Spectacles) without the visual-style overlay. Useful when you're iterating on logic and the simulated render distracts.

### What the Preview Panel captures well

- Visual layout against an additive display.
- Most script logic.
- Input event flow once you provide mouse-equivalent input.
- Basic SIK interaction shapes.

### What the Preview Panel does NOT fully capture

- Real hand-tracking latency and accuracy.
- Spatial anchor stability in a real room.
- Snap OS-specific performance characteristics.
- Battery / thermal throttling.
- Real Bluetooth / network latency for Sync Kit and Mobile Kit.
- Real camera-feed quality on SnapML pipelines.

### Workflow recommendation

1. Iterate on script logic, scene structure, and visual style in the Preview Panel.
2. Smoke-test on hardware after every meaningful change. Don't accumulate hours of preview-only work without a device pass.
3. For perf and tracking, the device is the source of truth.

## The transferable pattern

Wearable editor previews are universally **partial simulators**:

- Unity's XR Simulator for Quest / Vision Pro.
- Reality Composer Pro for visionOS.
- Lens Studio's Preview Panel for Spectacles.

Three rules across vendors:

1. **Build the design, test the runtime.** Previews capture the first; devices capture the second.
2. **Trust the device for perf.** Editors are too generous; devices are honest.
3. **Don't skip the smoke-test pass.** Every preview-only change is a hypothesis until a real device proves it.

## Apply to your app

- How often do you smoke-test on device — every change, every hour, every day?
- Have you compared Preview Panel timings to device timings for your heaviest scene? They likely differ a lot.
- Are you treating "looks fine in preview" as "ready"? It's "ready for the device pass."

## See also

[[deploy-to-device]] · [[snap-os]] · [[../snap-spectacles-design/SKILL]]
