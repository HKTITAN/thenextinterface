---
name: snap-spectacles-navigation-gps-fusion
summary: GPS + visual tracking fusion — when GPS is enough, when visual takes over, how to handle the handoff.
metadata:
  internal: true
---

# GPS fusion

## Concept

GPS tells you where the user is, roughly. Visual tracking tells you how the user has moved since the last known reference. Combined, they bridge the gap between "city-block accuracy" and "centimetre accuracy" — without either alone being sufficient for most location AR. The fusion logic is mostly handled by the platform; your job is to design UX that gracefully handles the modes.

## How Snap provides it

Spectacles fuses GPS with visual SLAM (Simultaneous Localisation and Mapping) automatically — your lens reads a single position that's already the best fusion of available signals. But the underlying signals have failure modes you should account for.

### GPS strengths

- Absolute global position.
- Works through walls, fog, fabric.
- Doesn't drift over time.

### GPS weaknesses

- Indoor: poor or no signal.
- Urban canyons: multipath errors, > 50 m off.
- Accuracy: ~5-20 m outdoor good conditions, much worse otherwise.
- High latency for first fix (cold start: tens of seconds).

### Visual tracking strengths

- Centimetre-class relative motion.
- Works indoor.
- Low latency once initialised.

### Visual tracking weaknesses

- No absolute frame — it's relative to where you started.
- Drifts over distance / time.
- Loses tracking in featureless areas (blank walls, fog).
- Can't see in the dark.

### How they fuse

The platform uses GPS for absolute reference and visual for fine motion. When GPS is strong, it corrects visual drift. When GPS is weak, visual carries until GPS recovers.

### Designing for the fusion modes

Your UX should reflect the current fusion confidence:

- **High GPS + good visual** — full features. Show fine-grained AR overlays.
- **GPS only (visual lost)** — show coarse overlays; warn about precision.
- **Visual only (GPS lost, e.g., indoor)** — fall back to [[custom-locations]] or visual-anchored content.
- **Neither** — gracefully degrade. Don't show speculative AR.

### Mode signals

The platform exposes confidence signals (via DeviceInfoSystem or equivalent). Your lens can read:

- GPS accuracy (metres).
- Visual tracking state (good / degraded / lost).

Use these to switch UX modes.

### Common failure modes

- **AR labels visibly drifting** as the user walks — visual tracking is accurate but GPS is also "correcting" with noisy data. Filter GPS aggressively.
- **AR overlays in the wrong place** outdoors — GPS error. Show user-facing "GPS accuracy poor" indicator.
- **Long initialisation** at lens start — GPS cold start. Show "locating you" UI.

## The transferable pattern

GPS + visual fusion is universal in location AR:

- ARKit's GeoTracking fuses GPS with ARKit's visual.
- Niantic Lightship fuses GPS with VPS.
- Spectacles fuses similarly.

Three rules:

1. **Treat fusion as a property of the moment.** Modes change; UI should reflect.
2. **Cold start is slow.** Plan for the locate phase.
3. **Indoor is visual-only.** Design that path explicitly.

## Apply to your app

- Does your lens UX adapt when GPS accuracy drops?
- What does your lens look like at cold start?
- How indoor-friendly is your fallback?

## See also

[[location-ar]] · [[indoor-vs-outdoor]] · [[custom-locations]] · [[anchor-persistence]]
