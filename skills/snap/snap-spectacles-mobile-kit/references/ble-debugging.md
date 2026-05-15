---
name: snap-spectacles-mobile-kit-ble-debugging
summary: When pairing or data flow fails — the diagnostic order that solves most BLE problems.
metadata:
  internal: true
---

# BLE debugging

## Concept

BLE failures are silent and confusing. The pairing UI shows success; data doesn't flow. The lens hangs at "looking for device." Most failures trace to a small set of root causes; knowing the diagnostic order saves hours.

## How Snap provides it

The diagnostic checklist when a BLE integration fails:

### Step 1: Check permissions on all three layers

1. OS-level Bluetooth on the phone / device.
2. Companion app's BLE permission (if applicable).
3. Spectacles lens BLE permission.

Any one missing causes silent failure. See [[ble-permissions]].

### Step 2: UUID match

Lens-side service / characteristic UUIDs must exactly match the peripheral's. Off-by-one fails silently. Copy-paste UUIDs; don't transcribe.

### Step 3: Advertising vs connected

Is the peripheral *advertising* (broadcasting its presence) or expecting *connection* (already paired)? Some flows fail because:

- Peripheral advertises only intermittently to save power; lens scans miss it.
- Peripheral connected once; lens trying to scan again instead of reconnect.

### Step 4: Range and interference

- Move closer (within 2 m).
- Remove obstructions (body, walls, large RF emitters like microwaves).
- Try in a different room.

### Step 5: Power on the peripheral

- Arduino is asleep? Many BLE libraries sleep aggressively.
- Battery low?
- Phone companion app in background (and killed by OS)?

### Step 6: Connection interval / MTU

- Default connection intervals can be slow (100+ ms). Negotiate faster if needed.
- MTU defaults to small (20 byte payloads). Negotiate larger.

### Step 7: Check both sides for errors

- Lens-side: Lens Studio Logger (Print statements; SDK error events).
- Phone-side: device console (Xcode for iOS, logcat for Android).
- Arduino-side: serial monitor.

### Step 8: Reset

- Toggle Bluetooth off / on on each device.
- Unpair if previously paired with wrong service.
- Reboot in worst case.

### Common bug patterns

- **"It worked once and now never."** The peripheral cached a stale connection; reset.
- **"Worked at desk, not in the wild."** Range or interference.
- **"Worked on one phone, not another."** OEM-specific BLE quirks; especially Android.
- **"Worked, but slow."** Connection interval; negotiate faster.

### Tools

- **nRF Connect** (mobile app): scan for BLE devices and inspect their GATT profile. Invaluable for "is the peripheral advertising the right service?"
- **Wireshark with BLE sniffer**: hard to set up but reveals the actual packets.
- **Lens Studio Logger**: print state changes liberally during debug.

## The transferable pattern

BLE debugging on wearables follows the same diagnostic order across platforms — permissions, UUIDs, range, power, OEM quirks. Three rules:

1. **Permissions first.** Always check all layers.
2. **UUID is the contract.** Even one byte off fails silently.
3. **Test on real devices.** Simulators don't always exercise BLE.

## Apply to your app

- When BLE fails in your lens, what's your diagnostic checklist?
- Do you have nRF Connect installed for peripheral inspection?
- Have you tested on multiple phone OEMs / OS versions?

## See also

[[ble-overview]] · [[ble-permissions]] · [[ble-latency]] · [[mobile-kit-setup]]
