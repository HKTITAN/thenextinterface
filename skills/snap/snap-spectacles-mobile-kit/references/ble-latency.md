---
name: snap-spectacles-mobile-kit-ble-latency
summary: BLE latency on Spectacles — typical 50-200 ms per packet; design accordingly.
metadata:
  internal: true
---

# BLE latency

## Concept

Bluetooth Low Energy is "low energy" — not "low latency." Typical packet round-trip on Spectacles is 50-200 ms, with substantial variance under load or interference. Real-time game control, gesture-tight interactions, and any expectation of LAN-class latency will be disappointed unless designed around the actual envelope.

## How Snap provides it

The latency comes from the BLE protocol itself, not Snap's implementation:

- Connection interval: typically 15-100 ms (negotiated per connection).
- Packet send + ack: at least one connection interval.
- Re-tries on interference: more intervals.

### Practical numbers

- Best case (close range, no interference, optimal connection interval): ~30 ms.
- Typical: 50-150 ms.
- Under interference (crowded RF, body shadow): 200-500 ms or worse.
- Lost packet → retransmit: adds 50-150 ms.

### What this means for design

| Interaction | Latency budget | BLE feasibility |
|---|---|---|
| Static sensor passthrough | 500 ms | Fine |
| Slow-changing telemetry | 250 ms | Fine |
| User pinches a button | 200 ms | Borderline (acceptable visual feedback) |
| Twitch game input | < 50 ms | Hard — at best |
| Audio sync (lip-sync) | < 20 ms | Impossible |

For twitch input, prefer game controllers (BLE HID has lower latency profiles) or rethink the use case.

### Reducing latency

If the use case demands lower latency:

- Negotiate a faster connection interval (every BLE stack exposes this).
- Use Bluetooth Classic (not BLE) for higher-bandwidth, slightly faster — not always supported on every device.
- Move the latency-sensitive piece on-device (run it on Spectacles, not phone).
- Predict / interpolate on the receiver to mask the lag.

### Hiding latency in UX

When you can't reduce it:

- Optimistic local update — show the action immediately on the lens; reconcile when the data arrives.
- Predict the future — for moving content, extrapolate from velocity.
- Defer to audio — audio cues feel instant even when visual is delayed.

### Variance is worse than mean

Even when average latency is fine, occasional 500 ms spikes are jarring. Smoothing strategies help:

- Average over recent samples.
- Drop very stale samples ("too old" — discard rather than render).

## The transferable pattern

BLE latency is the same on every platform — it's the radio protocol. Three rules:

1. **Plan for 100-200 ms average.** Don't design for 10 ms.
2. **Variance hurts UX.** Smooth where you can.
3. **Move latency-sensitive logic on-device.** BLE is for non-critical traffic.

## Apply to your app

- What's the latency budget for each BLE-mediated interaction?
- Are you measuring actual latency in your test environment?
- What's your fallback when latency spikes?

## See also

[[ble-overview]] · [[mobile-to-lens-bridge]] · [[ble-debugging]]
