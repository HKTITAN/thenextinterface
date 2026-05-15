---
name: snap-spectacles-mobile-kit-ble-permissions
summary: BLE permission on Spectacles — the dedicated grant flow, distinct from OS-level Bluetooth.
metadata:
  internal: true
---

# BLE permissions

## Concept

Spectacles treats BLE access as its own permission, separately from OS-level Bluetooth. A user can have Bluetooth on at the OS level, see their device pair successfully, and *still* have your lens fail because the lens's BLE permission wasn't granted. The flow has to be navigated explicitly during onboarding.

## How Snap provides it

Per the Spectacles permissions flow (see [[../snap-spectacles-build/references/permissions-flow]]):

### What's involved

Three levels stack:

1. **OS-level Bluetooth** — the device's Bluetooth radio is on.
2. **Companion (phone) Bluetooth permission** — if you have a phone companion, the phone has granted BLE access.
3. **Lens-level Bluetooth permission** — your lens has its own grant on Spectacles.

All three must be active. Missing any one causes silent failure (no pairing, no data flow).

### Surfacing the requests

Your lens onboarding should:

1. Check BLE permission state.
2. If denied / not yet granted, prompt with explanation: "This lens uses Bluetooth to connect to your [phone / device]. Allow?"
3. After the system grant flow, verify state again.

### What the user sees

Snap OS shows a permission prompt for BLE. The user grants or denies. Persistent until revoked.

### Denied state

If the user denies:

- BLE-dependent features are unavailable.
- Your lens should gracefully degrade — clear messaging, fallback features, link to settings if the user changes their mind.
- Don't keep prompting; OS won't let you. They have to grant via Settings if they change their mind.

### Companion-app permission

If you have a phone companion:

- iOS: the user grants Bluetooth permission to your iOS app (CoreBluetooth permission).
- Android: granular BLE permissions on Android 12+ (BLUETOOTH_CONNECT, BLUETOOTH_SCAN, etc.).
- Both have to be granted.

The onboarding flow:

- Lens detects no companion connected.
- Lens prompts user to launch / install companion.
- Companion launches; requests phone BLE perms.
- Companion connects to lens.

Each step is friction. Test the cold-install flow.

### Tracking permission state

Check at multiple points:

- Lens onAwake — first chance.
- Before any BLE-dependent feature — second check; race-tolerant.
- After session resume from background — permissions could have changed.

## The transferable pattern

BLE-with-permission-layers is universal:

- iOS apps require BluetoothAlwaysUsageDescription + CBManager permission.
- Android 12+ requires runtime BLE permissions.
- Spectacles requires its own permission on top.

Three rules:

1. **Check at every entry point** — don't assume state.
2. **Pre-explain before prompting.** Users grant more when they understand why.
3. **Graceful fallback** — don't crash on denied.

## Apply to your app

- Where in your onboarding does BLE permission get requested?
- Is the "why" explained before the system prompt?
- What does your lens look like when BLE is denied?

## See also

[[ble-overview]] · [[mobile-kit-setup]] · [[ble-debugging]] · [[../snap-spectacles-build/references/permissions-flow]]
