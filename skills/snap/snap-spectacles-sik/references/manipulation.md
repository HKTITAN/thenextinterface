---
name: snap-spectacles-sik-manipulation
summary: InteractableManipulation — translate, scale, rotate; one-handed and two-handed; the "make this thing draggable" component.
metadata:
  internal: true
---

# InteractableManipulation

## Concept

InteractableManipulation is the component you attach when you want an Interactable to be **moveable** — translated by drag, scaled by two-handed pinch-spread, rotated by twist. It bundles the math and the input-handling so a draggable in your scene is one component, not a hundred lines.

## How Snap provides it

### What it does

Attached to an Interactable, InteractableManipulation enables:

- **Translation** — the user grabs (pinches near the Interactable) and moves their hand; the Interactable follows.
- **Scaling** — if two hands grab the Interactable, moving them apart / together scales.
- **Rotation** — depending on configuration, either twisting one hand or rotating the imaginary line between two hands rotates the Interactable.

### Configuration

The component exposes flags for which axes / operations are enabled:

- `enableTranslation`
- `enableScaling`
- `enableRotation`
- Per-axis constraints (e.g., translate only on Y).
- Min / max scale, rotation snap angles.

### One-handed vs two-handed

- **One-handed:** translation always available; rotation may follow hand orientation (configurable).
- **Two-handed:** scaling and "between-hand" rotation only fire when both hands are tracked.

### Pivot point

The pivot — the centre of scaling / rotation — defaults to the Interactable's transform origin. For two-handed scaling, it's the midpoint between the two grip points.

### Common failure modes

- **Two-handed scaling jitters** — usually because hand-tracking noise dominates at small scales. Smooth or add a deadzone.
- **Rotation drifts when user lets go** — the Interactable kept rotating from accumulated angular velocity. Add damping.
- **Translation feels "heavy"** — too much smoothing in the lerp. Tune down.

### Custom manipulation logic

If InteractableManipulation isn't enough, you can subscribe to the underlying trigger events on the Interactable and apply your own math. See [[custom-interactor]] for the full custom path.

## The transferable pattern

"Manipulation" components in scene-graph engines all converge on the same shape:

- Unity: `XR Grab Interactable`.
- Quest: `OVRGrabbable`.
- Vision Pro: `RealityKit gesture` modifiers.
- Spectacles: `InteractableManipulation`.

Three rules across vendors:

1. **One component, multiple operations.** Don't write your own translate-by-drag from scratch.
2. **Constrain axes early.** "Move only on Y" is a different UX than "move freely."
3. **Two-handed scale is harder than it looks.** Test with users; tune smoothing.

## Apply to your app

- For each draggable in your app, what operations should be enabled? Translation only? All three?
- Have you constrained axes that don't make sense? (A wall-mounted display probably shouldn't translate freely in 3D.)
- Are scales bounded so a user can't accidentally shrink an Interactable to zero?

## See also

[[interactables]] · [[hand-interactor]] · [[anchor-dynamics]] · [[custom-interactor]]
