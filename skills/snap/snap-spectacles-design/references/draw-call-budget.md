---
name: snap-spectacles-design-draw-call-budget
summary: Draw calls — the per-frame GPU operations that dominate Spectacles perf; how to cut them.
metadata:
  internal: true
---

# Draw-call budget

## Concept

A draw call is a single command from CPU to GPU to render something. Each call has setup overhead — material swaps, state changes — independent of how many polygons it renders. On Spectacles, draw-call count often hits the perf budget before polycount does. Cutting draw calls is usually the highest-leverage optimisation.

## How Snap provides it

Snap doesn't publish a single canonical draw-call ceiling; the Spectacles best-practices docs guide toward "fewer is better." Working envelope:

- **Under 100 per frame:** comfortable.
- **100-200 per frame:** working but watch.
- **200+:** likely cause of frame drops.

(These are rough; verify against your specific scene's profile.)

### Where draw calls come from

- Each unique material → its own draw call per object using it.
- Each unique texture set → potentially a draw call boundary.
- Many small meshes → many draw calls even if total polys are low.
- UI elements: each text, image, button often = one draw call.

### Cutting draw calls

**Merge materials:**

- Combine multiple textures into a texture atlas.
- Use shader features (e.g., colour tints) instead of separate materials for variants.

**Merge meshes:**

- Combine static meshes that share a material into one mesh.
- "Static batching" is the term in Unity; Lens Studio has similar combine-mesh tooling.

**Instancing:**

- For many copies of the same object (particles, identical props), use GPU instancing — one draw call covers many instances.

**Reduce UI elements:**

- Group small UI pieces into combined sprites.
- Use shader variants instead of separate transparent overlays.

**Audit invisible objects:**

- Disabled SceneObjects can still cost if components are active. Verify.

### When draw-call count is unavoidable

Some scenes legitimately need many draw calls:

- Many distinct visual elements (a busy AR room).
- Complex UI with many interactive elements.

In those cases, trim polycount and shader cost per draw call to compensate.

### Quick wins

In order of typical effort / impact:

1. Hide / disable obvious unused objects. Free win.
2. Combine materials where the visual is identical or near-identical.
3. Atlas textures for UI.
4. Replace many small meshes with one merged mesh (where they don't need to move independently).

## The transferable pattern

Draw-call optimisation is a universal AR / VR concern:

- Quest's draw-call-per-frame target is similar.
- Vision Pro is more forgiving but still rewards reduction.
- Spectacles is tighter than both.

Three rules:

1. **Count first** — profile shows you the number.
2. **Merge materials.** Often the biggest single win.
3. **Instance for repetition.**

## Apply to your app

- What's your current draw-call count?
- Where's the highest cluster (which scene, which object set)?
- Have you tried material merging?

## See also

[[performance-budget]] · [[profiling]] · [[thermal-budget]]
