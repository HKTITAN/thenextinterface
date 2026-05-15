---
name: snap-spectacles-build-typescript-programming-model
summary: TypeScript script components — the primary unit of behaviour in a Spectacles lens, plus the JavaScript fallback story.
metadata:
  internal: true
---

# TypeScript programming model

## Concept

A Spectacles lens is a scene plus script components. Each script is a TypeScript (or JavaScript) class attached to a SceneObject; the runtime calls lifecycle methods (`onAwake`, `onStart`, `onUpdate`) and your code reads inputs, mutates the scene, and emits events. The model is class-based, component-attached, and similar to Unity at a high level — but everything is TypeScript, runs in Lens Studio's runtime, and compiles before the lens loads.

## How Snap provides it

### Language

- **TypeScript** is the recommended path. Lens Studio compiles `.ts` files before lens load.
- **JavaScript** also works; you'll see `.js` files in older projects and samples.
- The compile step matters: if a `.ts` file fails to compile, Lens Studio reports the error in the Logger, and any script-component reference that depended on it shows as broken in the scene.

### Script-component pattern

```typescript
@component
export class MyBehavior extends BaseScriptComponent {
  @input
  speed: number = 1.0;

  @input
  target: SceneObject;

  onAwake(): void {
    // Called once when the lens loads. Wire up references.
  }

  onStart(): void {
    // Called once after all onAwakes. Safe to interact with other components.
  }

  onUpdate(deltaTime: number): void {
    // Called every frame. Keep cheap.
  }
}
```

- `@component` decorates a class as a Lens Studio script component.
- `@input` decorates a property as an editor-settable input (visible in the Inspector).
- `BaseScriptComponent` is the base class everything extends.

### Lifecycle order

`onAwake` → `onStart` → `onUpdate` (per frame) → (script-specific events) → eventual destruction.

`onAwake` runs in scene-graph order; `onStart` runs after all `onAwakes` complete. Use `onAwake` for self-init; `onStart` for cross-component references that need every component initialised.

### Events

Scripts can subscribe to events on other components or globals:

```typescript
const callback = this.createEvent("UpdateEvent");
callback.bind((eventData) => { /* ... */ });
```

Event types include `UpdateEvent`, `LateUpdateEvent`, `TapEvent`, framework-specific (`onTriggerEnd` from SIK), etc.

### Compile gotcha

From the Sync Kit getting-started: "complete TypeScript compilation before instantiating prefabs to avoid corrupt components with broken script references."

In practice: edit your script, wait for the Logger to show a clean compile, *then* drag the script onto a SceneObject or instantiate a prefab that uses it. Saving a project mid-compile sometimes leaves stale references.

## The transferable pattern

Component-based scene-graph SDKs (Unity, Unreal Blueprint, Reality Composer Pro, Lens Studio) share three patterns:

1. **Scripts attach to objects;** behaviour lives in components, not in standalone code.
2. **The editor surfaces inputs** via decorators or property panels.
3. **Lifecycle hooks** (awake / start / update) are the entry points; you don't run an event loop.

When new to one of these, the learning curve is the same: stop thinking in "files and functions," start thinking in "scenes, objects, and behaviours."

## Apply to your app

- Have you separated init logic (`onAwake`) from cross-component init (`onStart`)? Mixing them causes ordering bugs.
- Is any of your `onUpdate` doing heavy work? Move to events.
- When the Logger reports a compile error, do you fix it before continuing, or stack new edits on top? Stack-on-top usually compounds.

## See also

[[scene-objects]] · [[prefabs]] · [[lifecycle-hooks]] · [[lens-studio-5]]
