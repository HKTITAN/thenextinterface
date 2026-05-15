---
name: snap-spectacles-mobile-kit-sensor-passthrough
summary: Pulling phone sensors (GPS, mic, IMU) into a Spectacles lens — what works, what doesn't, what to send.
metadata:
  internal: true
---

# Sensor passthrough

## Concept

The phone has sensors Spectacles doesn't — GPS, magnetometer, sometimes barometer, sometimes UWB. Passing them through to a lens unlocks features the glasses can't do alone. The pattern is simple in principle, fragile in detail: each sensor has its own permission model, sampling rate, and accuracy profile on each platform.

## How Snap provides it

The lens reads the bridged data via Spectacles Mobile Kit; the companion app captures sensor data from the phone OS and pushes it to the lens.

### Common pass-through sensors

- **GPS / location** — most common; Spectacles has GPS but phone's is sometimes better, especially indoor (via WiFi positioning).
- **Magnetometer / compass** — phone's magnetic heading.
- **Barometer** — altitude.
- **Microphone** — for higher-quality audio than Spectacles direct (less common).
- **Camera** — pass-through video (rare, bandwidth-heavy).
- **UWB** (newer phones) — precise nearby-device positioning.
- **Step count / activity** — from phone's motion classifier.

### Rate and resolution

- GPS: 1-5 Hz typical; higher needs more battery.
- Compass: 10-50 Hz typical.
- Step count: per-event or polled.
- Bandwidth budget: most sensors fit easily in BLE's envelope; camera does not.

### Permission cascade

For each sensor, both sides have permissions:

- **Phone-side:** OS permission to read the sensor (Location, Microphone, etc.).
- **Lens-side:** Spectacles permission for BLE (so the data can arrive).

User has to grant both. Plan the UX to surface both.

### Encoding

Typical:

```json
{ "type": "gps", "lat": 37.7749, "lng": -122.4194, "accuracy": 5.0, "timestamp": 1716847200 }
```

Small enough for BLE; debuggable; flexible.

### Pacing

Don't blast at maximum rate:

- GPS at 1 Hz is plenty for most navigation.
- Compass at 10 Hz is plenty for direction-aware UI.
- Throttle on the phone side before sending.

### Drop handling

When the bridge drops:

- Lens-side: mark sensors stale. Don't use stale GPS for "you are here."
- Show "phone disconnected" in lens UI.
- Resume when reconnected, with possibly significant time-gap.

### Privacy

Sensors are sensitive. The user's GPS, mic, camera leaving the device to a lens has implications:

- Be explicit about what's being read.
- Don't store more than needed.
- Allow disconnect at any time.

## The transferable pattern

Sensor passthrough on wearables is universal:

- Apple Watch passes phone sensors back and forth (Continuity).
- Brilliant Frame relies heavily on phone sensors.
- AugmentOS-managed glasses use phone sensors.
- Spectacles same model.

Three rules:

1. **Pace the phone-side sender.** Don't flood BLE.
2. **Two-level permissions.** Both sides have to grant.
3. **Stale data is wrong data.** Handle disconnects explicitly.

## Apply to your app

- Which phone sensors does your lens need? List by name.
- What's the rate budget for each?
- How does your lens behave when a sensor is stale or missing?

## See also

[[companion-app-pattern]] · [[mobile-to-lens-bridge]] · [[ble-latency]] · [[../snap-spectacles-navigation/references/gps-fusion]]
