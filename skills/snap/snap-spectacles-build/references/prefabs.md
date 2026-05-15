---
name: snap-spectacles-build-prefabs
summary: Prefabs — composition units for scenes, with the compile-first warning when instantiating them.
metadata:
  internal: true
---

# Prefabs

## Concept

A Prefab is a pre-built SceneObject (often with children, components, and scripts) saved as an asset and instantiated at runtime. Prefabs are how you compose scenes from reusable parts and how Sync Kit instantiates networked objects across users. The pattern is familiar (Unity prefab, Unreal blueprint), with one Spectacles-specific warning about compilation order.

## How Snap provides it

### Creating

In Lens Studio:

1. Build the SceneObject hierarchy you want.
2. Drag it into the Resources panel (or right-click → Save as Prefab).
3. The prefab appears as an asset; the in-scene instance becomes a *prefab instance*.

### Instantiating from script

```typescript
@input prefab: ObjectPrefab;

onStart(): void {
  const instance = this.prefab.instantiate(this.sceneObject);
  instance.getTransform().setWorldPosition(somePosition);
}
```

`instantiate(parent)` returns a SceneObject. Pass the parent you want the new instance under (or `null` for scene-root).

### The compile-first warning

From the Sync Kit getting-started:

> "complete TypeScript compilation before instantiating prefabs to avoid corrupt components with broken script references."

In practice:

- When you change a script that a prefab references, Lens Studio re-compiles. Until the compile completes, the prefab's script-component references can be stale.
- Instantiating a prefab in this stale window leaves the new SceneObject with broken script components — the script attaches but doesn't run, and the inspector shows red text where the reference should be.
- The fix: watch the Logger for a clean compile pass, then instantiate.

If you're scripting prefab instantiation from `onAwake`, this rarely matters — by the time `onAwake` runs on device, compilation is done. The problem mostly hits in-editor preview workflows.

### Networked prefab instantiation (Sync Kit)

When Sync Kit's `Instantiator` instantiates a prefab, it does so on every connected device. The script-component reference must therefore be valid on every device — i.e., the script must compile cleanly for everyone. Compile errors that block instantiation appear as silent failures on remote peers.

### Prefab variants

Lens Studio supports prefab variants (a prefab derived from another prefab with overrides). Use for design-token-style variation (e.g., a "primary" vs "secondary" button prefab) rather than for behaviour changes.

## The transferable pattern

Prefabs / prefab-equivalents exist across all scene-graph engines:

- Unity: Prefab + PrefabUtility.
- Unreal: Blueprint.
- Three.js: Group + clone.
- Reality Composer Pro: USDZ asset.
- Lens Studio: ObjectPrefab.

The rules generalise: compose with prefabs, instantiate with parent / position / rotation, watch for script-reference fragility.

## Apply to your app

- What's your scene's smallest reusable unit? That's a prefab candidate.
- Are you re-instantiating heavy prefabs in `onUpdate`? Cache instances or pool them.
- After changing a script that a prefab uses, do you wait for the Logger compile-clean before testing? You should.

## See also

[[scene-objects]] · [[typescript-programming-model]] · [[../snap-spectacles-sync/SKILL]]
