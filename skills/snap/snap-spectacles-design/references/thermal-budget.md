---
name: snap-spectacles-design-thermal-budget
summary: Thermal throttling on Spectacles — when the device gets warm, it slows down; design to avoid it.
metadata:
  internal: true
---

# Thermal budget

## Concept

Spectacles is a battery-powered head-mounted device with finite thermal capacity. Sustained heavy load (graphics, ML, camera streaming) heats it up; the OS responds by throttling — lower frame rate, lower brightness, sometimes feature disabling. A lens that's fine for 5 minutes can become unusable at minute 15. Plan thermals as a first-class constraint.

## How Snap provides it

Snap's thermal behaviour is OS-level; specific throttling thresholds aren't published. Empirical patterns:

### What heats Spectacles

- **GPU load** (rendering complex scenes) — primary.
- **CPU load** (heavy scripts, ML inference) — secondary.
- **Camera streaming** — sustained capture warms the camera module.
- **Radio activity** (BLE, network) — minor but additive.
- **Ambient temperature** — hot rooms / direct sun reduce headroom.

### What thermal throttling looks like

- Frame rate drops over time even if scene complexity hasn't changed.
- Display dims slightly (auto-brightness reducing to save power).
- ML inference slows.
- Eventually, the lens may be forced to close.

### Designing for thermal

**Don't sustain peak load.** A spike of heavy rendering is fine; sustained 100% GPU is not.

**Idle states are real.** When the user isn't actively interacting, idle harder — reduce frame rate, disable inference, drop scene complexity.

**Time-bound demanding features.** If your lens has a sustained-vision-model phase, time-box it. After N minutes, fall back to a lighter mode.

**Pulse rather than hold.** A 5-second burst of computation every 30 seconds is much friendlier than constant lower-grade load.

### Testing for thermal

- Run your lens for 20-30 minutes continuously.
- Note frame rate at minute 1, 10, 20, 30.
- A 30%+ drop indicates throttling.
- Test in warm conditions if your users might be outdoors / in summer.

### Recovery

After throttling kicks in:

- The device needs time to cool. Minutes, not seconds.
- During recovery, performance stays reduced even if load drops.
- Cool-down is faster if the user pauses or removes the glasses.

### Battery overlap

Thermal and battery often correlate — the things that heat (GPU, camera) also drain. Reducing one usually helps both. See [[battery-budget]].

## The transferable pattern

Thermal budgets on wearables are universal:

- Apple Watch throttles under sustained load.
- Quest reduces frame rate when hot.
- Spectacles' approach is OS-mediated similarly.

Three rules:

1. **Idle hard.** Not-doing-things is the cheapest path.
2. **Pulse, don't hold.** Spike then rest.
3. **Test long sessions.** Five-minute tests don't surface thermal issues.

## Apply to your app

- Have you tested a 20+ minute continuous session?
- Does your lens have aggressive idle states when the user isn't acting?
- What's your sustained-load feature, and can it be time-bounded?

## See also

[[performance-budget]] · [[battery-budget]] · [[profiling]]
