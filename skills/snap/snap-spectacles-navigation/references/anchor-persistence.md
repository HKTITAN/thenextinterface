---
name: snap-spectacles-navigation-anchor-persistence
summary: Spatial anchors that survive across lens sessions and across users — the "drop a virtual sign, come back tomorrow, it's still there" pattern.
metadata:
  internal: true
---

# Anchor persistence

## Concept

A spatial anchor is a point in space your lens marks for AR content. Persistent anchors survive across lens sessions (the user can re-open the lens and the content is still in the same place). Multi-user persistent anchors survive across users (multiple users see the same content in the same place). Both unlock long-lived AR experiences — but require infrastructure.

## How Snap provides it

The `Spatial Persistence` sample in <https://github.com/specs-devs/samples> uses the Spatial Anchor API with cloud-backed persistence.

### Persistence levels

- **Session-only:** the anchor lasts while the lens is running. Default; trivial.
- **Single-user persistent:** the anchor survives across sessions, but only for the user who created it. Stored locally or in user-bound cloud state.
- **Multi-user persistent (shared):** the anchor is visible to other users at the same location. Stored in shared cloud state ([[../snap-spectacles-ai/references/snap-cloud]] or similar).

### The cloud anchor pattern

1. User drops an anchor — your lens creates a spatial anchor and uploads its localisation data to your backend.
2. Another user (or the same user, later) arrives at the location.
3. The lens queries your backend for nearby anchors.
4. The lens uses the localisation data + current visual features to recover the anchor's position.
5. Your AR content renders at the anchor's position.

### Localisation data

A persistent anchor includes:

- Coarse position (GPS, for cloud lookup).
- Visual features (a small fingerprint of the surrounding scene, for fine alignment).
- Anchor pose (orientation in space).

The visual features are the load-bearing bit — without them, "go to GPS X" can't align AR to centimetres.

### Failure modes

- **Localisation fails** — the visual scene has changed too much (lighting, occlusion, rearranged furniture). The anchor exists in the database but the lens can't find it in space.
- **Anchor near GPS but wrong place** — multiple visually similar areas (e.g., two corners of a uniform corridor). GPS narrows it; visual disambiguates. When both are weak, anchor is wrong.
- **Stale anchors** — the user dropped an anchor a month ago; the space has changed.

### Multi-user anchors and Sync Kit

For two users seeing the same anchored content in real-time, combine persistent anchors with Sync Kit (see [[../snap-spectacles-sync/SKILL]]):

- Both users localise to the same persistent anchor.
- Their lens views are in the same coordinate system relative to the anchor.
- Sync Kit handles their per-user state (positions, avatars, interactions).

### Privacy

Persistent anchors capture and store visual features of the user's environment. Same privacy considerations as Custom Locations.

## The transferable pattern

Persistent anchors on AR platforms:

- Apple ARKit's AR Anchor + AR World Map.
- Google's Cloud Anchors.
- Niantic's Lightship VPS.
- Spectacles Spatial Anchor API.

Three rules:

1. **Localisation depends on visual stability.** Spaces that change wreck old anchors.
2. **GPS + visual is the right pairing.** GPS alone isn't enough; visual alone has lookup problems.
3. **Plan anchor lifecycle.** When do anchors expire? Never? Or after N days?

## Apply to your app

- Does your lens need persistence? Session-only is fine for many cases.
- If yes, single-user or shared?
- What's your visual-features storage strategy — your backend, Snap Cloud, vendor's service?

## See also

[[custom-locations]] · [[gps-fusion]] · [[location-ar]] · [[../snap-spectacles-sync/SKILL]]
