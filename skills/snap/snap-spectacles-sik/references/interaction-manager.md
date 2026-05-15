---
name: snap-spectacles-sik-interaction-manager
summary: The central InteractionManager — one per scene, owns the bubble/trickle event flow and the active interactor registry.
metadata:
  internal: true
---

# InteractionManager

## Concept

InteractionManager is SIK's central nervous system. It receives input from every Interactor (hand, cursor, mobile), runs hit-testing against Interactables in the scene, and dispatches events along the bubble/trickle path. There's exactly one in a scene; if you have zero, nothing fires; if you have more than one, behaviour is undefined.

## How Snap provides it

Per the SIK architecture doc (<https://developers.snap.com/spectacles/spectacles-frameworks/spectacles-interaction-kit/architecture>):

The three classes:

- **Interactors** — provide input. HandInteractor (hand-tracking), MobileInteractor (phone controller), CursorInteractor (gaze-driven cursor).
- **Interactables** — receive events. Components attached to SceneObjects with Colliders.
- **InteractionManager** — runs the loop. Reads each Interactor's pose, raycasts / proximity-tests against Interactables, dispatches the event chain.

### Adding it to a scene

The standard setup:

1. Install SIK from the [[../../snap-spectacles-build/references/asset-library]].
2. Drag the `SpectaclesInteractionKit.prefab` into your scene hierarchy.
3. The prefab contains an InteractionManager component and the default Interactors.
4. The InteractionManager auto-discovers Interactables in the scene.

### Per-frame loop

Conceptually:

```
for each Interactor:
  determine current target (raycast / proximity)
  if target changed: fire OnHoverExit on old, OnHoverEnter on new
  if user "triggers" (pinch, poke, button-press):
    fire OnTriggerStart on target
    bubble up the ancestor chain
  if user releases:
    fire OnTriggerEnd
    bubble up
```

The bubble (event flowing up from target to ancestors) is documented; ancestor Interactables can listen for events on their descendant targets — see [[event-cascading]].

### Event types

| Event | Fires when |
|---|---|
| `OnHoverEnter` | Interactor's target becomes this Interactable |
| `OnHoverExit` | Interactor leaves |
| `OnTriggerStart` | User initiates the activation gesture |
| `OnTriggerUpdate` | While the gesture is held |
| `OnTriggerEnd` | User releases |
| `OnTriggerCanceled` | Gesture was canceled (e.g., hand-tracking lost) |

### Common failure modes

- **No InteractionManager in scene** → no events fire anywhere.
- **Two InteractionManagers** → events fire twice or once unpredictably. Delete one.
- **Interactable has no Collider** → raycast misses; no events.
- **Collider is the wrong size** → user "clearly" pinches the visual; gesture lands outside the collider; no event.

## The transferable pattern

Interaction systems on wearables share this architecture:

- **Input source** (hand, gaze, controller).
- **Hit target** (collider, region, mesh).
- **Central dispatcher** (event loop).

Same shape on:

- Unity's Event System for VR / AR.
- Reality Composer Pro's gesture system.
- Web's pointer-event model.

The pattern transfers: never reinvent the dispatcher; never trust the input without the hit-test.

## Apply to your app

- Is there exactly one InteractionManager in your scene? Verify.
- Are your event subscriptions bound at the right lifecycle moment ([[../../snap-spectacles-build/references/lifecycle-hooks]])?
- Have you tested what happens when an Interactor's target is `null` (e.g., user pointing at empty space)? Your code should handle it gracefully.

## See also

[[interactables]] · [[event-cascading]] · [[hand-interactor]] · [[cursor-interactor]]
