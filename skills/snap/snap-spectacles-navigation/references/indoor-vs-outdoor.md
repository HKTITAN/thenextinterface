---
name: snap-spectacles-navigation-indoor-vs-outdoor
summary: GPS doesn't work indoors; visual tracking degrades differently. The single biggest distinction in location AR.
metadata:
  internal: true
---

# Indoor vs outdoor

## Concept

Location AR splits along a single hard line: GPS works outdoors and not indoors. That one fact rewrites everything else — tracking model, anchoring strategy, UX expectations, design language. Building a lens that's "outdoor-and-indoor" usually means building two different code paths under one app.

## How Snap provides it

### Outdoor

- GPS available, accurate to 5-20 m.
- Sky view helps GPS lock; urban canyons degrade it.
- Visual tracking has lots of features to track (buildings, signs).
- Lighting variable: sun, shade, dusk.

Standard outdoor pattern:

1. GPS for coarse positioning.
2. Visual tracking for fine alignment.
3. POIs from Places API.
4. Compass / heading from device.

### Indoor

- GPS unavailable or wildly inaccurate (often shows you outside the building).
- Visual tracking is the only positioning source.
- Lighting more consistent (indoor lighting), but textures sometimes featureless (blank walls).
- Floor / ceiling close — different visual scene.

Standard indoor pattern:

1. Visual tracking from start.
2. [[custom-locations]] for site-specific anchoring.
3. No GPS at all (don't even try).
4. UX assumes user is in a known mapped space.

### Transition zones

The most painful case: a lens that has to work as the user walks from outside (GPS) to inside (no GPS). The transition is often jarring — content can "jump" as the positioning source switches.

Handling:

- Detect transition (GPS confidence drops + visual tracking ramps up).
- Smooth the handoff over a few seconds.
- Avoid showing fast-moving AR labels during the transition.

### UX implications

- **Outdoor labels** are typically far (the coffee shop is 50 m away). Accuracy slack OK.
- **Indoor labels** are typically close (the exhibit is 2 m away). Accuracy matters.
- **Routing**: outdoor uses GPS polylines; indoor uses visual waypoints.

### Don't conflate

Building one lens that "just works indoor and outdoor" usually means:

- Two code paths.
- Two anchoring strategies.
- Two sets of failure modes.
- Two sets of UI affordances ("waiting for GPS" vs "looking for known features").

Be explicit. Don't pretend they're the same.

## The transferable pattern

The indoor / outdoor split is universal in AR:

- ARKit's GeoAnchors are outdoor-only.
- Niantic's Lightship VPS varies by environment.
- Spectacles' approach mirrors the same split.

Three rules:

1. **Don't fight the GPS / no-GPS line.** Design for both modes.
2. **Communicate which mode the lens is in.** The user should know if they're being positioned by GPS or visual.
3. **Test the transition.** It's where lenses fall over.

## Apply to your app

- Is your lens indoor, outdoor, or both?
- If both, do you have explicit mode handling for each?
- Have you tested the indoor / outdoor transition?

## See also

[[location-ar]] · [[gps-fusion]] · [[custom-locations]]
