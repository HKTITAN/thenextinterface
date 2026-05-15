---
name: snap-spectacles-navigation-large-area-mapping
summary: Covering a building, a campus, a block — strategies when one Custom Location isn't enough.
metadata:
  internal: true
---

# Large-area mapping

## Concept

Custom Locations work well for bounded spaces — a room, a gallery, a plaza. When the space is large (a building with many rooms, a campus, a city block), one Custom Location can't cover it. The pattern is to **stitch** multiple Custom Locations together with handoff logic between them.

## How Snap provides it

Snap's tooling supports multi-Custom-Location workflows; verify the current stitching approach in the Custom Locations docs.

### Strategies

**1. Per-zone Custom Locations**

- Map each zone (room) as its own Custom Location.
- The lens detects which zone the user is in (visual recognition or GPS proximity).
- Anchor content per-zone.

Pros: each zone is independent; map updates per zone.
Cons: transition zones (doorways) may be ambiguous.

**2. Hierarchical Custom Locations**

- A top-level Custom Location for the whole building's "anchor scaffold."
- Per-floor or per-room sub-locations refining within the scaffold.

Pros: consistent global frame.
Cons: complex to set up.

**3. Hybrid GPS + Custom Locations**

- Outdoor / between-buildings: GPS + visual fusion.
- Inside specific buildings: switch to that building's Custom Location.

Pros: scalable to city-scale apps.
Cons: handoff at building entrances needs care.

### Practical patterns

- **Doorways are transition zones.** Visual relocalisation can happen as the user crosses; smooth the AR overlay over a second or two.
- **Provide signage in real space.** "You are entering the museum's main hall" — both the museum and your AR should orient the user.
- **Pre-load adjacent zones.** When user is in zone A, pre-fetch zone B's anchors so transition is fast.

### When to give up on stitching

If your use case truly needs a continuous map of a large area:

- City-scale: use VPS-class providers (Lightship, ARCore Geospatial) or GPS-only with reduced accuracy.
- Building-scale: stitch Custom Locations.
- Block-scale: GPS + visual fusion is often acceptable.

### Maintenance

Each Custom Location requires re-mapping when the space changes. For 20 zones, that's 20 re-mappings. Plan the team / process.

## The transferable pattern

Large-area persistent AR is a hard problem across vendors. Three strategies recur:

1. **Stitch many small maps.**
2. **One large map (VPS-class).**
3. **Hybrid GPS + spot maps.**

Spectacles can do all three; the right one depends on your scope and maintenance budget.

## Apply to your app

- What's your actual scope — room, building, block, city?
- How many Custom Locations does that imply?
- What's your maintenance plan?

## See also

[[custom-locations]] · [[anchor-persistence]] · [[gps-fusion]] · [[indoor-vs-outdoor]]
