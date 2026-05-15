---
name: snap-spectacles-navigation-map-component
summary: Rendering a map / mini-map inside a lens — when to show one, what to show on it, and why most lenses shouldn't.
metadata:
  internal: true
---

# Map component

## Concept

A map (or mini-map) inside a lens shows the user's position and surrounding context — much like a phone-map app, transplanted to the user's display. Useful in some lenses; overkill in most. The mini-map answers "where am I in this place?" — but the AR overlays often answer that better.

## How Snap provides it

The Navigation Kit includes map-component prefabs (verify current API surface in the docs). The pattern:

- A flat texture or 3D plane rendered in the user's view.
- Map tiles (typically vector) rendered to the texture.
- User position + heading marked on the map.
- POIs / route polylines layered on top.

### When a map helps

- **Multi-stop routes** where the user wants context for "where am I in the whole trip."
- **Discovery** of POIs the user can't see directly (around the corner).
- **Indoor floor plans** for buildings without good signage.

### When a map hurts

- **The AR overlay already shows what the user needs** — a duplicate map is redundant.
- **The lens is glance-driven** — a map needs sustained attention.
- **The lens is performance-constrained** — map rendering is expensive.

### Mini-map vs full map

- **Mini-map** (small, persistent, head-anchored) — most useful for orientation.
- **Full map** (large, opens on demand) — useful for "where's the next station?" lookups, but high cost.

For glasses, mini-map is almost always the right level.

### Anchor model for the map

- **Head-locked** mini-map (always visible, follows head) — OK but easy to clutter.
- **Body-locked** mini-map (floats with user, ignores head rotation) — feels less intrusive.
- **World-locked** map (the map is a sign in the world) — works for specific use cases.

Recommend body-lock for persistent maps.

### Performance

- Map tile rendering is expensive — each tile is a separate texture / draw call.
- Avoid rendering the map every frame at full quality. Throttle updates to every ~1 second.
- Vector tiles outperform raster tiles for legibility at the small sizes glasses use.

## The transferable pattern

In-AR maps appear on most AR platforms:

- Apple Vision Pro can show MapKit views in immersive spaces.
- Quest's apps sometimes embed map widgets.
- Spectacles' Navigation Kit ships the pattern.

Three rules:

1. **Mini-map by default.** Full maps are exceptions.
2. **Body-lock.** Head-lock is uncomfortable; world-lock is for specific cases.
3. **Throttle updates.** Map tiles are expensive.

## Apply to your app

- Does your lens need a map at all, or does AR overlay cover the orientation need?
- If yes, is it mini-map or full-map?
- What's the anchor type?

## See also

[[route-planning]] · [[places-api]] · [[../snap-spectacles-design/SKILL]]
