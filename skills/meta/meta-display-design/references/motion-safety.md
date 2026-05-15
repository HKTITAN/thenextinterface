---
name: meta-display-design-motion-safety
summary: Designing for the user who is walking, driving as a passenger, biking, or carrying things — the design rules become safety rules.
metadata:
  internal: true
---

# Motion safety

## Concept

Display glasses are worn while moving. The user is often walking, riding transit, biking, or driving (as a passenger). Anything that takes their full attention away from the world has a real cost. Design rules in this category aren't "best practices" — they're safety constraints, and getting them wrong can hurt people.

## How Meta provides it

Meta hasn't published a formal safety doc, but the launch and developer materials are consistent:

- Open-ear audio (the user can still hear traffic, conversations).
- 2% light leakage — the user's vision is mostly the world, not the display.
- Pedestrian navigation listed as a first-party use case — Meta is designing for moving users.
- No "do not use while moving" restriction is implied; the platform expects motion use.

### Design rules for motion

1. **Single-glance always.** If your app needs sustained attention, it can't ship for motion contexts.
2. **Audio fallback for every visual.** A turn cue is "look down at the street ahead" — your app must support that.
3. **No critical text the user needs to read in motion.** Names, addresses, instructions: should also be spoken aloud or simplified to a glanceable symbol.
4. **Slow update cadence.** Frequent changes pull attention; refresh on event or every several seconds, not continuously.
5. **No animations that demand attention.** A pulsing red overlay would steal eye focus from a road.
6. **One-glance abort.** The user needs to be able to dismiss / pause the app in a single gesture.

### Specific motion contexts

- **Walking:** primary scenario. Design floor.
- **Transit (subway, bus):** less safety-critical, more glance opportunity. Still avoid sustained.
- **Biking:** very safety-critical. Audio-only flows are better than visual for active operation.
- **Driving as a driver:** **don't.** Even glanceable HUD glasses can be a distraction; Meta hasn't shipped driver-targeted features. Don't either, unless you've cleared regulatory / legal review.
- **Carrying / hands-busy:** see [[cooking-pattern]] for the same principles.

### Visual-content safety floor

- No bright flashing patterns (epilepsy risk).
- No content the user might lean toward to read (head movement off-axis is unsafe in motion).
- No sustained text blocks. Short fragments only.

## The transferable pattern

Motion safety on display wearables is a universal concern:

- Apple Vision Pro requires safety mode for walking.
- Aviation HUDs have decades of cognitive-load research baked in.
- Bike-computer manufacturers have lawyer-approved patterns for in-motion use.

The pattern transfers: **assume the user is moving until you have a reason to assume otherwise; design the floor for motion, and let stationary use enjoy the lift.**

## Apply to your app

- Walk around the block while using your app. Did it work? Did it feel safe?
- Are you displaying anything the user would have to stop walking to read?
- Are there audio fallbacks for every visual cue, including subtle state changes?
- Do you have a single-gesture abort?

## See also

[[transit-pattern]] · [[accessibility]] · [[audio-cues]]
