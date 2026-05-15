---
name: snap-spectacles-sik-hand-interactor
summary: HandInteractor — direct-pinch and direct-poke at near range (~5 cm); the canonical near-field input.
metadata:
  internal: true
---

# HandInteractor

## Concept

HandInteractor turns the user's tracked hand into an Interactor. The two gestures it exposes — **direct-pinch** (index + thumb meeting) and **direct-poke** (finger touching the Interactable) — are near-field; they only fire within roughly 5 cm of the Interactable's collider. If you've placed a button at arm's length, direct-pinch will silently fail.

## How Snap provides it

Per the SIK architecture doc and the interaction-system reference (<https://developers.snap.com/spectacles/spectacles-frameworks/spectacles-interaction-kit/features/interactionsystem>):

### Gestures

| Gesture | Trigger | Range |
|---|---|---|
| Direct-pinch | Index + thumb tip meet within / near the Interactable's collider | Near (~5 cm of collider) |
| Direct-poke | Index fingertip enters the Interactable's collider | Touch (zero-distance, must enter) |
| Indirect-pinch | Index + thumb meet, but with a raycast from the hand to a far Interactable | Far (works via a ray cast from hand origin) |

Indirect-pinch is typically used in concert with [[cursor-interactor]] for far-target selection. Direct-pinch + direct-poke is the near pattern.

### Setting up

1. The default SIK prefab includes left-hand and right-hand HandInteractor instances.
2. Hand-tracking has to be enabled in the project (it usually is by default for Spectacles).
3. Interactables you want pinch-able need a Collider sized for hand proximity — recommend 2× the visual footprint.

### Hand-tracking limits

- Hand tracking degrades when the hand is outside the camera FOV.
- Bright sunlight can produce dropouts.
- Hand tracking has a small startup delay each session.

When hand tracking is lost mid-gesture, SIK fires `OnTriggerCanceled` (not `OnTriggerEnd`). Your code should treat canceled as "do not apply the action."

### Typical pattern

```typescript
@component
export class MyButton extends BaseScriptComponent {
  @input interactable: Interactable;

  onAwake(): void {
    this.interactable.onTriggerEnd.add((event) => {
      // user pinched + released on this Interactable
      this.doAction();
    });
  }

  doAction(): void { /* ... */ }
}
```

### Where direct-pinch silently fails

- Interactable's collider is smaller than the visual footprint → user pinches the visual but lands outside the collider.
- Interactable is at arm's length → out of direct-pinch range; need indirect-pinch / cursor.
- The user's hand isn't tracked at the moment of pinch → event doesn't fire.

## The transferable pattern

Near-field hand gestures on AR platforms split into two flavours:

1. **Direct** (the hand has to be at the object). Spectacles direct-pinch. Quest's "Direct Interaction." Vision Pro's near-pinch on close UI.
2. **Indirect** (the hand points at the object from a distance, gesture activates remotely). Spectacles indirect-pinch via cursor. Quest's "Ray Interaction." Vision Pro's pinch-while-looking.

Three rules across vendors:

1. **Size colliders for the gesture.** Bigger than the visual is fine.
2. **Test in both lighting conditions.** Outdoor / indoor tracking can differ.
3. **Treat cancel as not-trigger.** Lost tracking = no action.

## Apply to your app

- Are your Interactables at arm's length or near-field? If far, are you also using cursor / indirect?
- What's your collider sizing relative to the visual? Recommend at least 2× linear.
- What does your action do on `OnTriggerCanceled`? Should be nothing (revert).

## See also

[[interactables]] · [[cursor-interactor]] · [[interaction-manager]] · [[manipulation]]
