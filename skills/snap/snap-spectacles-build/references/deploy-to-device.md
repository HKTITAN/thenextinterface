---
name: snap-spectacles-build-deploy-to-device
summary: Deploying a lens to Spectacles — USB vs Lens Studio Mobile App, install flow, common failures.
metadata:
  internal: true
---

# Deploy to device

## Concept

Once your lens runs in the Preview Panel, you push it to Spectacles to see how it actually behaves. Two paths: USB cable from your dev machine, or the Lens Studio Mobile App on your phone. Both go through Lens Studio; both have their own failure modes.

## How Snap provides it

### Via USB

1. Connect Spectacles to your dev machine with a USB-C cable.
2. In Lens Studio, set device target to your connected Spectacles (the editor surfaces it once Snap OS reports in).
3. Press **Send to Spectacles** (or equivalent button — exact label varies by Lens Studio version).
4. The lens is built, packaged, and pushed over USB.
5. The Spectacles either auto-launches the lens or queues it in the menu, depending on settings.

### Via Lens Studio Mobile App

1. Install Lens Studio Mobile App on your phone (iOS / Android).
2. Pair the app with your dev machine (the editor surfaces a pairing flow).
3. Pair the same phone with your Spectacles (the phone is the bridge).
4. Push from the editor — the build goes via your phone over BLE / network.

### Choosing between them

- **USB:** fastest for fast iteration (one-button send). Requires your dev machine to be near the glasses.
- **Mobile App:** decoupled from the dev machine — useful for remote teammates and for hardware-only testing days. Slower per push.

### Install on device

The lens lands on Spectacles either as an active lens (auto-runs) or in the lens picker. The lens-list UI on Spectacles is where the user navigates between installed lenses.

### Common failure modes

- **Snap OS too old** — the editor warns at send time. Update the device.
- **TypeScript compile errors** — the lens builds with stale script references. Fix in editor first.
- **Permission requests** — first-run requires the user to approve any permission your lens asked for (camera, mic, etc.). See [[permissions-flow]].
- **USB not detected** — try a different cable; not all USB-C cables carry data.
- **Mobile App pairing dropped** — re-pair phone-to-editor and phone-to-Spectacles.

### Iteration cadence

Realistic dev-loop times:

- USB push: 15-45 seconds depending on lens size.
- Mobile App push: 30-90 seconds.

For tight iteration, keep one Lens Studio open with the project, push, see, fix, push again. Don't restart Lens Studio between pushes.

## The transferable pattern

Wearable deploy flows fall into two camps:

1. **Wired** — fastest, requires proximity (USB on Spectacles, Lightning / USB on visionOS dev kit, ADB on Quest).
2. **Wireless / phone-mediated** — flexible, slower (Mobile App on Spectacles, AirDrop / paired phone on visionOS).

Use wired for tight loops, wireless when wired isn't available. Plan dev-machine ergonomics for the wired loop.

## Apply to your app

- Which deploy path is your daily driver? Is your dev setup optimised for it?
- How long is your push-test-fix cycle? If > 2 minutes, look at what's slow and trim.
- When the deploy fails, do you have a checklist (compile clean / OS version / cable / permissions)?

## See also

[[snap-os]] · [[preview-panel]] · [[permissions-flow]] · [[my-lenses-portal]]
