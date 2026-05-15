---
name: snap-spectacles-build-lifecycle-hooks
summary: onAwake, onStart, onUpdate and friends — when each fires, the order to expect, and what to do where.
metadata:
  internal: true
---

# Lifecycle hooks

## Concept

A Lens Studio script component runs through a small number of lifecycle hooks. Knowing the order — and what's safe to do in each — eliminates a class of bugs that look like "the lens works sometimes."

## How Snap provides it

The Lens Studio scripting API exposes these hooks (via the `createEvent`/`bindOnEvent` pattern, or as override methods on `BaseScriptComponent` in TypeScript):

| Hook | Fires | What to do here |
|---|---|---|
| `onAwake` | Once when the lens loads, in scene-graph order. | Wire up own references, get components. Don't touch other scripts yet. |
| `onStart` | Once, after all `onAwake`s in the lens have completed. | Wire up cross-component references that need siblings initialised. |
| `onUpdate` | Every frame. Default order is unspecified across components. | Cheap per-frame work (transforms, simple state). |
| `onLateUpdate` | Every frame, after all `onUpdate`s. | Camera / parent following, "I need everyone else to have moved first." |
| `onEnable` / `onDisable` | When the SceneObject is enabled / disabled. | Subscribe / unsubscribe to events; pause / resume work. |
| `onDestroy` | When the SceneObject is destroyed. | Free resources, unbind events. |

### Lifecycle ordering pitfalls

- **Cross-component references in `onAwake` are unsafe.** The other component may not have run its `onAwake` yet. Use `onStart`.
- **Event subscriptions** should happen in `onEnable` and be removed in `onDisable` — otherwise enabling / disabling an object leaks subscriptions.
- **`onUpdate` order is not deterministic.** If component A's update depends on component B's update, use `onLateUpdate` for A or restructure.

### Event syntax in TypeScript

```typescript
onAwake(): void {
  const updateEvent = this.createEvent("UpdateEvent");
  updateEvent.bind((eventData) => {
    // runs every frame
  });
}
```

Or via the method-override pattern (Lens Studio recognises the names):

```typescript
onAwake(): void { /* ... */ }
onStart(): void { /* ... */ }
onUpdate(eventData: UpdateEventArgs): void { /* ... */ }
```

### Tracking time

`onUpdate` event data includes a `getDeltaTime()` for per-frame timing:

```typescript
onUpdate(): void {
  const dt = getDeltaTime(); // or eventData.getDeltaTime() inside the callback
  // ...
}
```

For total elapsed time, accumulate `dt` yourself or use `getTime()`.

## The transferable pattern

Lifecycle-hook patterns exist in every scene-graph engine:

- Unity: `Awake` → `Start` → `Update` → `LateUpdate`.
- Unreal: `BeginPlay` → `Tick`.
- React: render → effect.
- Lens Studio: same general shape.

Three rules:

1. **Self-init in awake, cross-init in start.**
2. **Per-frame work in update.**
3. **Camera / following / "after everyone else" in lateUpdate.**

## Apply to your app

- Are you putting cross-component setup in `onAwake`? Move it to `onStart`.
- Is your `onUpdate` doing work that depends on another script's `onUpdate` having run? Move it to `onLateUpdate`.
- Are you cleaning up subscriptions on `onDisable` / `onDestroy`? If not, you'll leak.

## See also

[[typescript-programming-model]] · [[scene-objects]] · [[prefabs]]
