---
name: snap-spectacles-build-scene-objects
summary: SceneObject + Component — the scene graph nouns, how transforms compose, and how scripts find what they need.
metadata:
  internal: true
---

# SceneObject and Component

## Concept

A Lens Studio scene is a tree of **SceneObjects**. Each SceneObject has a Transform and a list of **Components** (visual, audio, behaviour, script). All behaviour reaches the rest of the scene through this graph: parent / child / sibling traversal, name-based find, or `@input` references wired in the editor. Get this model right and most other things follow.

## How Snap provides it

### The scene graph

- The scene is a tree rooted at the scene root.
- Each SceneObject has one Transform.
- A SceneObject can have many Components (one Transform, plus visual, audio, script, etc.).
- Child SceneObjects inherit transforms from parents.

### Finding things from script

```typescript
// Direct reference, wired in the editor:
@input target: SceneObject;

// Programmatic find by name (slow; avoid in onUpdate):
const obj = global.scene.findObjectByName("MyObject");

// Walk children:
for (let i = 0; i < this.sceneObject.getChildrenCount(); i++) {
  const child = this.sceneObject.getChild(i);
}

// Get a specific component on the same object:
const visual = this.sceneObject.getComponent("Component.VisualComponent");
```

### Transform manipulation

```typescript
const t = this.sceneObject.getTransform();
t.setWorldPosition(vec3.zero());
t.setLocalRotation(quat.angleAxis(Math.PI / 2, vec3.up()));
t.setWorldScale(vec3.one());
```

`vec3` and `quat` are global helpers in Lens Studio.

### Common SceneObject patterns

- **Anchor:** an empty SceneObject parenting other objects that should move together.
- **Container:** a SceneObject with a Container component (from SIK / UI Kit) that holds UI children.
- **Spawner:** a script that instantiates prefabs as children of itself.

### Coordinate space

- World space: relative to the scene root.
- Local space: relative to the immediate parent.
- Use world for things that should stay placed in space; local for things that should move with their parent.

### Performance notes

- `findObjectByName` is O(n) and walks the tree. Don't call it in `onUpdate`; cache the reference in `onAwake`.
- Setting transforms every frame is cheap; computing them from scratch is not.
- Empty SceneObjects are nearly free; use them liberally for organisation.

## The transferable pattern

Scene-graph engines (Unity, Three.js, Reality Composer Pro, Godot, Lens Studio) share the same conceptual model:

1. **Tree of objects, each with components.**
2. **Transforms compose down the tree.**
3. **Direct references > find-by-name** for runtime efficiency.

When porting code between scene-graph engines, the *concepts* transfer one-to-one; only the API names change.

## Apply to your app

- Are you finding SceneObjects by name inside `onUpdate`? Cache the reference.
- Do your transforms make sense in world or local space, given how the parent moves?
- Are you using empty SceneObjects to organise hierarchy, or is everything flat at the root?

## See also

[[typescript-programming-model]] · [[prefabs]] · [[lifecycle-hooks]]
