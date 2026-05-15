---
name: snap-spectacles-navigation-route-planning
summary: Computing a route between two points — Places API routing endpoints, polyline rendering, turn-by-turn.
metadata:
  internal: true
---

# Route planning

## Concept

Routing is the "how do I get there" half of navigation: the user picks a destination, your lens computes a path, then walks them through it step by step. The compute happens via the Places API (or equivalent routing service); the UX happens in your lens — show the next step, advance as the user walks, audio cue on turns.

## How Snap provides it

The `Outdoor Navigation` sample shows the canonical pattern.

### Flow

1. Get user position (GPS).
2. Get destination (POI from Places API, or user-specified).
3. Call the routing endpoint:
   - Input: start lat/lng, end lat/lng, mode (walking / transit / driving).
   - Output: a polyline of waypoints, plus textual instructions per step.
4. Render the route:
   - Optional 3D path on the ground (AR arrows).
   - Mini-map polyline.
   - Next-step text overlay.
5. As user walks, advance through steps.

### Step advancement

A step is "walk to the next intersection." Detection that the user has reached the step:

- GPS proximity to the step's start point.
- Optionally: visual tracking confirms the user has moved.

When step boundary crossed: switch to next-step UI, play audio cue.

### Audio cues

Critical — see [[../../meta/meta-display-design/references/audio-cues]]. The user looks at the world, not the lens; audio is the primary channel for "turn now."

### Recompute / reroute

If the user deviates from the route:

- Wait a beat (might be a brief detour).
- If deviation persists, call routing endpoint again with current position.
- Update the polyline; resume from the new step.

### UX patterns

- **Single next step** visible at any time (see [[../../meta/meta-display-design/references/transit-pattern]] for the pattern — applies on Spectacles too).
- **Distance / time to next step** prominent.
- **Direction arrow** for "turn left in 50 m" type cues.
- **Don't show the whole route** — overwhelming.

### Latency

- Initial route calc: 500 ms - 2 s.
- Reroute: same.
- Step-advancement: real-time (local logic).

### Multi-mode

Walking + transit routes interleave modes:

- "Walk 200 m to the station."
- "Take the bus 5 stops."
- "Walk 300 m to destination."

Each leg gets its own UI; transitions between legs need clear cues ("get off here").

## The transferable pattern

Routing APIs across vendors are nearly identical in shape:

- Google Directions.
- Mapbox Directions.
- Apple Maps directions.

The lens-side UX is the differentiator — first-party glasses navigation (Meta's pedestrian nav, Snap's) all converge on the same single-step-at-a-time pattern.

Three rules:

1. **One step visible.** Always.
2. **Audio is mandatory.** The user's eyes are elsewhere.
3. **Reroute gracefully.** Detours happen.

## Apply to your app

- For routing, are you showing one step at a time?
- Is every step paired with an audio cue?
- What does reroute look like — silent, or visible "recomputing"?

## See also

[[places-api]] · [[map-component]] · [[../../meta/meta-display-design/references/transit-pattern]]
