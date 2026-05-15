---
name: snap-spectacles-mobile-kit-mobile-kit-setup
summary: Installing Spectacles Mobile Kit, integrating with a companion app, getting first-data flowing.
metadata:
  internal: true
---

# Mobile Kit setup

## Concept

Spectacles Mobile Kit is the package that handles the lens-side BLE plumbing for phone companion apps. It pairs with a companion-app library on the phone side, giving you a typed channel for data without writing raw GATT code. Setup is mostly Asset Library install + prefab placement.

## How Snap provides it

Per <https://developers.snap.com/spectacles/spectacles-frameworks/spectacles-mobile-kit/getting-started>:

### Steps

1. **Install Spectacles Mobile Kit** from the Asset Library (search "Spectacles Mobile Kit").
2. **Drag the Mobile Kit prefab** into your scene.
3. **Configure the kit's settings** — service / characteristic UUIDs that match what your companion app uses.
4. **Implement the companion-app side** with the matching protocol (Snap may ship a companion SDK; verify).
5. **Test the pairing flow** — Spectacles scans, phone advertises, both connect.

### Companion-app surface

The companion app side is a regular iOS / Android app with BLE-peripheral capabilities. Two approaches:

- **Use Snap's companion app template** (if shipped). Lowest setup cost; constrained features.
- **Build your own** with native BLE peripheral APIs (CoreBluetooth on iOS, Android BluetoothLeAdvertiser).

### Typical data shape

What the kit standardises:

- A service UUID identifying your app.
- A set of characteristic UUIDs for different data types (sensor readings, commands, etc.).
- A simple typed read / notify / write API on the lens side.

### Lens-side code shape

```typescript
@component
export class MyMobileBridge extends BaseScriptComponent {
  @input mobileKit: MobileKit;

  onAwake(): void {
    this.mobileKit.onConnected.add(() => {
      // phone connected
    });
    this.mobileKit.onData.add((characteristic, data) => {
      // received from phone
    });
  }

  sendToPhone(data: any): void {
    this.mobileKit.write("command", data);
  }
}
```

(Exact API surface varies by Mobile Kit version; verify against current docs.)

### Common failure modes

- **UUID mismatch** — lens and phone use different service / characteristic IDs. Verify identical.
- **No companion app running** — Spectacles can't find a peripheral. Show "open companion app on phone" prompt.
- **BLE permission denied on phone** — phone-side BLE peripheral permission, distinct from any Spectacles permission.
- **Two phones nearby** — your lens may pair with the wrong one. Implement explicit selection if needed.

## The transferable pattern

Vendor-specific phone-to-glasses kits exist across platforms:

- Apple's PeerConnection between iOS and visionOS.
- Brilliant's Frame SDK for the host phone.
- Spectacles Mobile Kit.

Three rules:

1. **Match service UUIDs exactly.** Off-by-one fails silently.
2. **Companion app must run** for the bridge to work.
3. **Test on multiple phones** — BLE behaviour varies by Android OEM and iOS version.

## Apply to your app

- Do you have a companion app, or are you bridging directly to a non-app BLE peripheral?
- What's the data protocol on top of the kit's transport?
- How does your lens onboard a user who doesn't have the companion app yet?

## See also

[[ble-overview]] · [[mobile-to-lens-bridge]] · [[companion-app-pattern]]
