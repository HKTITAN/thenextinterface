---
name: snap-spectacles-sik-ui-buttons
summary: PinchButton and related button prefabs — the most-used SIK UI element, plus the "why isn't my button clicking" diagnostics.
metadata:
  internal: true
---

# UI buttons (PinchButton)

## Concept

A button on Spectacles is an Interactable with visual + audio feedback that fires an action on trigger-end. SIK ships `PinchButton` as the canonical prefab, plus variants for different interaction patterns. Buttons are the most-used UI element on Spectacles and the most common source of "it doesn't work" reports — usually because of collider sizing or scene-graph issues.

## How Snap provides it

### PinchButton

The canonical button prefab from SIK / UI Kit. Drag it into the scene, set its label, wire its `onTriggerEnd` to your handler.

### What it bundles

- An Interactable component.
- A Collider sized for the visual.
- A label (text component).
- Hover / pressed / disabled visual states.
- Optional audio cues on hover / press.

### Wiring an action

```typescript
@component
export class MyButtonHandler extends BaseScriptComponent {
  @input button: Interactable;  // wire the PinchButton's Interactable

  onAwake(): void {
    this.button.onTriggerEnd.add((event) => {
      this.doAction();
    });
  }

  doAction(): void { /* user pressed it */ }
}
```

### "Why isn't my button clicking?"

Diagnostic order:

1. **Collider size.** Is the Collider matching the visual? Make it 2× the visual footprint and re-test.
2. **InteractionManager.** Is there exactly one in the scene?
3. **Hand-tracking range.** Direct-pinch only works near (~5 cm). If the button is at arm's length, use cursor / indirect.
4. **Ancestor consumption.** See [[event-cascading]] — an ancestor Interactable might be eating the event.
5. **Event subscription timing.** Is your subscription in `onAwake` or `onStart`? `onAwake` may run before the button's `onAwake`.
6. **Trigger vs hover.** Are you wired to `onTriggerEnd` or accidentally to `onHoverEnter`?

### Variants

- **PinchButton** — pinch to activate.
- **PokeButton** — direct-poke (touch with fingertip) to activate.
- **Toggle Button** — see [[ui-toggles]].
- **Holding Button** — fires events for sustained press.

### Audio feedback

A button without an audio cue feels broken even when it works. SIK ships default audio for hover / press; you can replace them for brand consistency.

### Multi-button screens

For screens with multiple buttons:

- Make them visually distinct (color, position).
- Avoid placing them too close together — finger / cursor accuracy isn't perfect.
- Use a Container or ContainerFrame to organise — see [[ui-containers]].

## The transferable pattern

Buttons on AR / VR platforms all face the same trade-offs:

1. **Larger than the visual.** Collider sizing is the #1 failure cause.
2. **Audio cue per state.** Hover + press at minimum.
3. **Trigger-end, not trigger-start.** Users want to abort a gesture by moving away before releasing.

Same calculus on Quest UI Toolkit, Vision Pro buttons, web pointer events.

## Apply to your app

- For every button in your app, what's the collider relative to the visual? Should be 1.5-2× linear.
- Does your button have hover + pressed audio? If not, why?
- Are you wired to `onTriggerEnd`, not `onTriggerStart`?

## See also

[[interactables]] · [[hand-interactor]] · [[event-cascading]] · [[ui-toggles]]
