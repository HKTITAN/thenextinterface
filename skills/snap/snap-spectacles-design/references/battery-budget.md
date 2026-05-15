---
name: snap-spectacles-design-battery-budget
summary: What drains Spectacles battery — render load, camera, ML, BLE — and how to slow it.
metadata:
  internal: true
---

# Battery budget

## Concept

Spectacles is battery-powered. Your lens shares the budget with system features (Snap OS, voice, capture). A lens that runs the device dry in 20 minutes won't see real-world use. Battery and thermal correlate, but battery has its own dimensions worth tracking.

## How Snap provides it

Snap doesn't publish per-operation battery cost numbers explicitly. Empirical pattern of cost (relative):

| Operation | Battery cost |
|---|---|
| Display rendering at 60 fps | High (the display backlight + GPU) |
| Camera streaming | High |
| SnapML inference (continuous) | High |
| Audio playback | Medium |
| BLE (idle) | Low |
| BLE (active, frequent packets) | Medium |
| GPS reading | Low |
| Script-only logic | Low |

### Lens battery life expectations

- A typical lens consumes ~10-30% of an idle baseline.
- Heavy lenses (continuous camera + ML + rendering) can halve overall battery life.
- Plan for the user's session length — if your lens needs 30 minutes, the user needs at least that much battery.

### Reducing battery cost

**Render less often when possible.**

- Drop to 30 fps during idle (when user isn't interacting).
- Skip rendering when content hasn't changed (mostly automatic, but verify).

**Camera frame rate.**

- 30 fps camera is cheaper than 60 fps.
- For ML feeds, lower frame rate is often acceptable.

**ML inference cadence.**

- Continuous inference is expensive.
- Event-driven inference (only when user looks at something, or pinches) saves heavily.

**Audio.**

- Playing audio is cheap; persistent loops add up.
- Spatial audio is heavier than mono.

**Radio.**

- BLE itself is light, but bandwidth-heavy patterns (every-frame state sync) cost more.
- WiFi for high-bandwidth (when paired through a network) is heavier.

### Surfacing battery to the user

For long-session lenses:

- Show battery indicator (Snap OS may do this; check).
- If lens detects low battery, offer to save state and exit.

### Charging context

The charging case extends total session length to ~30 hours (per the Meta MRBD launch announcement; verify for Spectacles' charging case). Lens UX can assume "user has the case" as a likely state but not guaranteed.

## The transferable pattern

Battery on wearables:

- Apple Watch's complications shape battery cost.
- Brilliant Frame's tiny battery makes every operation count.
- Spectacles is in between.

Three rules:

1. **Idle is the cheapest state.**
2. **Camera + ML continuous = battery killers.** Event-drive.
3. **Render at the rate you need, not the rate you can.**

## Apply to your app

- What's your lens's expected session length?
- For each continuous feature (camera, ML, audio), is it always-on or event-driven?
- Have you measured battery drain over a 30-minute test session?

## See also

[[thermal-budget]] · [[performance-budget]] · [[../snap-spectacles-ai/references/snapml-pipeline]]
