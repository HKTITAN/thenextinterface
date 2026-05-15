---
name: snap-spectacles-mobile-kit-game-controller-bridge
summary: Connecting a Bluetooth game controller to a Spectacles lens — when D-pad and hand input aren't enough.
metadata:
  internal: true
---

# Game-controller bridge

## Concept

When the lens needs faster, more precise input than hand-tracking provides — a game, a complex tool, anything with twitch reflexes — a Bluetooth game controller is often the right answer. The `BLE Game Controller` sample shows the pattern: the controller pairs as a BLE peripheral; the lens reads buttons / sticks / triggers as input events.

## How Snap provides it

The `BLE Game Controller` sample (<https://github.com/specs-devs/samples>) wires a generic BLE game controller to a lens that uses its inputs for 3D character control.

### Supported controllers

Most modern BLE game controllers expose a standard HID GATT profile. Lens-side code reads the standard characteristics for:

- Buttons (face, shoulders, sticks-pressed).
- Analogue sticks (left X/Y, right X/Y).
- Triggers (left, right).

### Lens-side input model

Once paired, the controller is just another input — your script reads its state per frame:

```typescript
if (controller.button("A").wasPressed) {
  this.doAction();
}
const stick = controller.stick("leftStick");  // {x, y} from -1 to 1
this.player.move(stick.x, stick.y);
```

### When a controller is the right answer

- **Twitch games.** Hand-tracking is too slow / imprecise.
- **Complex input.** Multi-button combos.
- **Hands-free for content.** The user's hands hold the controller; the AR content uses both hands free.
- **Accessibility.** Some users prefer controllers over gestures.

### When it isn't

- The friction of pairing + holding a controller breaks the glasses-only value.
- For most casual lenses, hand input is fine.

### Controller persistence

A controller paired once should auto-reconnect on next session. The lens-side logic remembers the device.

### Latency

Game controllers have ~10-30 ms BLE latency for button presses. Better than hand-tracking for twitch but not zero. Test in your specific game / app context.

### Multi-controller

Some lenses support multiple controllers (multiplayer on one device, or two controllers held in two hands). Spectacles BLE can handle multiple peripherals, but check the kit's limits.

## The transferable pattern

Game-controller-on-wearable is supported across platforms:

- Apple Vision Pro pairs gamepads via BLE.
- Quest supports many controllers via BLE.
- Spectacles BLE Game Controller sample.

Three rules:

1. **HID-standard controllers work without custom drivers.**
2. **Pairing UX still matters** — even a paired controller needs an in-lens hint.
3. **Latency is much better than hand-tracking** — design for the budget you actually have.

## Apply to your app

- Does your lens benefit from a controller, or is hand input enough?
- What's the pairing flow for first-time users?
- Are you using HID standard or a custom profile?

## See also

[[arduino-integration]] · [[ble-overview]] · [[../snap-spectacles-sik/references/mobile-interactor]]
