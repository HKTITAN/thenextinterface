---
name: snap-spectacles-sik-event-cascading
summary: Bubble and trickle — how events propagate through ancestor Interactables, and how to consume vs let-bubble.
metadata:
  internal: true
---

# Event cascading

## Concept

When an Interactor fires a trigger on an Interactable, the event doesn't stop at the target — it **bubbles up** through any ancestor Interactables in the scene-graph. This is how a parent ContainerFrame can "know" when one of its child buttons is pressed without subscribing per-button. It's also how events get unintentionally consumed by ancestors, leading to "my child Interactable's event doesn't fire."

## How Snap provides it

The SIK interaction-system doc describes the InteractionManager as using a "bubble-up / trickle-down approach." In practice:

### Bubble (default)

An event fires on the target Interactable. Then it bubbles up: ancestor Interactables in the SceneObject hierarchy receive the same event in turn. Each ancestor can:

- **Observe** — read the event, don't change its state. Bubbling continues.
- **Consume** — mark the event handled; bubbling stops.

### Why bubble

The common case: a button inside a panel. The button knows its own trigger handler (run the button's action); the panel might want to know "any of my children was triggered" for state tracking. The bubble lets the panel observe without subscribing to every child.

### When ancestors accidentally consume

If an ancestor Interactable's logic consumes (or its component code intercepts) before the child's handler runs, the child appears broken. Diagnostic: walk up the scene-graph from the target; check each ancestor for Interactable components and their event handling.

### Trickle (less common)

Some event types may also trickle *down* — from root to target — letting ancestors filter or preempt before the target sees the event. Trickle is the rarer flow; most app code only deals with bubble.

### Practical patterns

**Pattern: button in a container**

```
Container (Interactable, listens for any child trigger)
  ├── Button A (Interactable, has its own onTriggerEnd handler)
  └── Button B (Interactable, has its own onTriggerEnd handler)
```

A triggers on B → B's handler runs → event bubbles to Container → Container's handler runs.

**Pattern: ancestor catches the event before child**

If the Container's handler consumes the event before bubbling further, A and B never get to act. Audit this.

### Debugging cascade issues

When an event doesn't fire as expected:

1. Confirm the target Interactable has a Collider in the right place.
2. Walk up the scene-graph for Interactable ancestors; look for handlers that might consume.
3. Verify the InteractionManager is single and configured.
4. Use the Logger to print event arrivals at each level.

## The transferable pattern

Event-bubbling models are universal in scene-graph and document-graph systems:

- Web: pointer events bubble through DOM ancestors.
- Unity UI: pointer-down bubbles via `IPointerDownHandler`.
- React: synthetic events bubble.
- Spectacles SIK: same model on Interactables.

Three rules:

1. **Bubble is the default expectation.** Code as if events will pass through ancestors.
2. **Consume only when you mean it.** Consuming silently can break siblings.
3. **Test the tree, not just the target.** Ancestors are part of the contract.

## Apply to your app

- Are any of your Interactable ancestors consuming events you intended for children?
- Is your bubble-listener (e.g., a container catching child events) doing useful work, or is it noise?
- Have you traced an event path with logging when something doesn't fire?

## See also

[[interaction-manager]] · [[interactables]] · [[ui-containers]]
