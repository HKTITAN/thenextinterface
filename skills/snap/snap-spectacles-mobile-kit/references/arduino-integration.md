---
name: snap-spectacles-mobile-kit-arduino-integration
summary: Pairing Arduino / ESP32 / IoT devices with Spectacles over BLE — the hardware-hacker path.
metadata:
  internal: true
---

# Arduino integration

## Concept

Spectacles can read data from custom Arduino-class peripherals over BLE. Add an IMU sensor, a button, a load cell, an LED — anything you can wire to an Arduino — and your lens can react to it. The `BLE Arduino` sample in the Spectacles samples repo is the canonical reference.

## How Snap provides it

The `BLE Arduino` sample (<https://github.com/specs-devs/samples>) wires an Arduino with an IMU through BLE to a lens that visualises the data.

### Hardware

- An Arduino board with BLE (Nano 33 BLE, ESP32, RP2040 with BLE module).
- Any sensors / actuators wired to its GPIO / I2C / SPI.
- Power source — battery, USB.

### Arduino-side code

The Arduino exposes a BLE service with characteristics that match what the lens expects. Pseudo-code:

```cpp
#include <ArduinoBLE.h>

BLEService myService("12345678-1234-...");
BLEFloatCharacteristic accelX("aaaaaaaa-...", BLERead | BLENotify);

void setup() {
  BLE.begin();
  BLE.setLocalName("MySensor");
  BLE.setAdvertisedService(myService);
  myService.addCharacteristic(accelX);
  BLE.addService(myService);
  BLE.advertise();
}

void loop() {
  float ax = readAccelX();
  accelX.writeValue(ax);
  delay(20); // 50 Hz
}
```

### Lens-side wiring

The lens uses Spectacles Mobile Kit (or direct BLE APIs if available) to:

1. Scan for the Arduino's advertised service UUID.
2. Connect.
3. Subscribe to characteristic notifications.
4. React to incoming values.

### Use cases

- **Custom controllers** — buttons, joysticks, dials.
- **Specialised sensors** — load cells, biometric sensors, environmental sensors.
- **Physical interactives** — a knob the user turns affects the AR overlay.
- **Education / prototyping** — research and demos.

### Power and form factor

The Arduino has to be on the user (or near them) and powered. Pocketable battery packs work; ergonomics matter.

### Pairing UX

- First-pair: lens scans, user picks "MySensor" from a list.
- Subsequent connects: auto-reconnect to last-known device.
- Multiple devices: lens has to disambiguate.

### Common failure modes

- **Wrong UUID.** Off-by-one in the service / characteristic UUIDs. Use copy-paste, not transcription.
- **Arduino sleeps.** Many Arduino BLE libraries sleep aggressively to save power; the lens can't see them while asleep.
- **Range.** ~10 m line-of-sight; less through bodies.
- **Update rate too high.** 100 Hz from Arduino floods BLE. Throttle to 50 Hz or less.

## The transferable pattern

Custom-peripheral pairing on wearables works the same way across platforms — it's just BLE. Three rules:

1. **Match UUIDs exactly.** UUID is the contract.
2. **Throttle sender side.** Don't flood the link.
3. **Reconnect logic on both sides.** Drops happen.

## Apply to your app

- What's the sensor / peripheral you're integrating?
- What's its rate and bandwidth?
- What's your pairing UX — pick-from-list, last-known-device, QR code?

## See also

[[ble-overview]] · [[mobile-kit-setup]] · [[game-controller-bridge]] · [[ble-debugging]]
