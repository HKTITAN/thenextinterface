---
name: snap-spectacles-sik-interactables
summary: Interactable component — what makes a SceneObject responsive, the collider requirement, and the state machine.
metadata:
  internal: true
---

# Interactable

## Concept

An Interactable is any SceneObject that an Interactor can target. The component is small — it's mostly a declaration ("I'm targetable") plus an event bus. The real behaviour comes from its **Collider** (which the Interactor raycasts against) and its state transitions (hover, trigger).

## How Snap provides it

### Required components

For a SceneObject to be a working Interactable:

1. An `Interactable` component (the SIK script).
2. A `Collider` component (Box, Sphere, Mesh — any flavour).
3. (Optional) Visual / Audio / other components for feedback.

Without the Collider, no Interactor can hit it. Without the Interactable component, the Collider is invisible to SIK.

### Collider sizing rules

- **Direct-pinch / direct-poke (near):** make the collider larger than the visual — 2× linear is a reasonable floor. Users miss precise gestures.
- **Cursor / indirect (far):** still oversize, but less aggressively — the cursor reports a fixed reticle.
- **Two-handed manipulation:** the collider has to span both grip points; consider a single bounding collider over the whole gripped object.

### States

An Interactable has these implicit states from the InteractionManager's perspective:

| State | Means |
|---|---|
| Idle | Not targeted by any Interactor |
| Hover | At least one Interactor's target is this Interactable; no trigger active |
| Trigger | An Interactor is mid-gesture on this Interactable |
| Canceled | Trigger started but was canceled (tracking lost) |

State changes fire events: `OnHoverEnter`, `OnHoverExit`, `OnTriggerStart`, `OnTriggerUpdate`, `OnTriggerEnd`, `OnTriggerCanceled`.

### Hooking up events

```typescript
@component
export class MyHandler extends BaseScriptComponent {
  @input interactable: Interactable;

  onAwake(): void {
    this.interactable.onTriggerEnd.add((event) => {
      // The Interactor (event.interactor) just released on this Interactable.
    });
    this.interactable.onHoverEnter.add((event) => {
      // Feedback on hover — highlight, sound, halo.
    });
  }
}
```

### Multiple Interactors at once

An Interactable can be targeted by multiple Interactors simultaneously (e.g., both hands hovering). Each gets its own event stream; the Interactable can decide how to react (consume both, prioritise the first, etc.).

### Common failure modes

- **No collider** → silent. The Interactable never fires.
- **Collider mesh too detailed** → expensive raycast. Use a simpler bounding shape.
- **Trigger fires on a parent ancestor instead of the intended target** → see [[event-cascading]] for how to consume or let-bubble.

## The transferable pattern

Hit-target abstractions in scene-graph engines all look like this:

- Unity: an `IPointerClickHandler` plus a Collider.
- Reality Composer Pro: a tappable component plus a collision shape.
- Web: an element plus pointer-events.

Three rules:

1. **Hit area is bigger than visual area.**
2. **Behaviour is on events, not on per-frame polling.**
3. **State changes drive feedback** (hover halo, trigger glow, idle quiet).

## Apply to your app

- Is every Interactable in your scene paired with a Collider of appropriate size?
- Are you using a mesh collider where a box would do? Box is cheaper.
- Are you providing hover feedback so the user knows the Interactable is targeted?

## See also

[[interaction-manager]] · [[hand-interactor]] · [[event-cascading]] · [[manipulation]]
