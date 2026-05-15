---
name: snap-spectacles-mobile-kit-ble-overview
summary: Bluetooth Low Energy on Spectacles — what it is, what it isn't, and the practical envelope.
metadata:
  internal: true
---

# BLE on Spectacles

## Concept

Spectacles speaks Bluetooth Low Energy — the same BLE you'd use to pair fitness trackers, custom Arduino devices, or game controllers with a phone. From the lens's perspective, BLE is a packet-oriented connection to an external device. The lens code reads / writes characteristics on the device's GATT profile, the device responds. It's flexible; it's slow; it has plenty of failure modes.

## How Snap provides it

The BLE-related samples — `BLE Playground`, `BLE Arduino`, `BLE Game Controller` in <https://github.com/specs-devs/samples> — are the reference.

### What BLE is good for

- Sensor data from external devices (IMU, GPS, biometric).
- Game-controller input.
- Low-bandwidth telemetry (control signals).
- Pairing with companion phone apps for richer data flow.

### What BLE is not good for

- High-bandwidth streams (video, large audio). Use WiFi-class or a different transport.
- Hard real-time control (sub-10ms response). BLE has too much variance.
- Many peripherals at once. Each adds overhead.

### Profile basics

BLE devices expose **services** (logical groupings) containing **characteristics** (individual readable / writable / notifiable data points). Your lens code:

1. Scans for nearby devices.
2. Connects to one.
3. Discovers its services + characteristics.
4. Subscribes to notifications or reads / writes characteristics directly.

The Spectacles Mobile Kit abstracts some of this; for custom peripherals you may work closer to the raw GATT layer.

### Practical bandwidth

- Notification rate: ~10-50 Hz typical.
- Packet size: 20-512 bytes per packet (varies by MTU).
- Effective throughput: typically < 100 KB/s.

### Connection stability

- Range: ~10 m line-of-sight; degrades through bodies.
- Drops happen — design for reconnect.
- Re-establishing a connection can take seconds.

### Power

BLE is "low energy" — your peripheral can run for hours / days on a coin cell. Spectacles' battery cost for BLE is low compared to camera streaming.

## The transferable pattern

BLE on wearables is universal — every smartwatch, every fitness tracker, every smart-glasses platform supports it:

- Apple Watch HealthKit + BLE peripherals.
- Quest controllers (proprietary BLE).
- Brilliant Frame uses BLE-only for everything.
- Spectacles Mobile Kit and direct BLE.

Three rules:

1. **Match BLE to the use case.** Low-bandwidth, intermittent updates.
2. **Design for disconnect.** Reconnect logic is non-negotiable.
3. **Don't push BLE past its envelope.** Video, low-latency control, many peripherals — wrong tool.

## Apply to your app

- What's your peripheral's data shape — telemetry, commands, both?
- What's the bandwidth and rate?
- What does your lens do during a disconnect?

## See also

[[mobile-kit-setup]] · [[ble-latency]] · [[ble-permissions]] · [[ble-debugging]]
