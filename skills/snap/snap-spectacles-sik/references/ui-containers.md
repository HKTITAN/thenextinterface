---
name: snap-spectacles-sik-ui-containers
summary: Container and ContainerFrame — the layout primitives for grouping UI; how children get sized, anchored, and event-routed.
metadata:
  internal: true
---

# UI containers

## Concept

A Container is the layout primitive that groups other UI elements into a unit. ContainerFrame adds a visible chrome (border, title bar). Both make it easier to compose UIs that respect Spectacles's anchor model, focus order, and glanceable design. Without containers, scenes tend to grow flat and hard to maintain.

## How Snap provides it

SIK / UI Kit ships:

- **Container** — a SceneObject with a layout component and an Interactable. Auto-arranges children based on configuration.
- **ContainerFrame** — Container + visible frame chrome.
- **ScrollContainer / ScrollView** — Container with scrollable contents (see [[ui-sliders]] for limits).
- **RadialMenu** — Container that arranges children in a circle.

### Layout

Containers expose layout properties:

- Direction (horizontal, vertical, radial).
- Spacing between children.
- Padding inside the frame.
- Alignment of children.

The SIK / UI Kit components handle the math; you set the configuration in the editor or via script.

### Anchoring

A Container can be world-locked, body-locked, or head-locked — see [[anchor-dynamics]]. The whole group of children moves with the Container's anchor. Use this to keep UI panels stable as the user moves.

### Event routing

A Container is typically an Interactable; events on children bubble through it (see [[event-cascading]]). This means:

- Container-level handlers can "know" any child was activated.
- Container-level state (e.g., "menu is open") can affect children.
- Beware Container handlers that consume events meant for children.

### When to use which

| Use case | Component |
|---|---|
| Group of buttons in a row | Container with horizontal layout |
| Settings panel with frame | ContainerFrame |
| Scrollable list | ScrollContainer (with the list-pattern caveats) |
| Radial picker | RadialMenu |
| Free-form layout | Loose SceneObjects under an empty parent — no Container component |

### Performance

Containers with many children cost per-frame layout work. For >20 children, prefer pagination (split across multiple containers) over one giant container.

### Common failure modes

- **Container's Interactable consumes child events** — see [[event-cascading]].
- **Layout doesn't update when children added at runtime** — most containers need a relayout call after dynamic changes.
- **Anchor jumps when Container is enabled** — initial anchor calculation runs on enable; pre-position before showing.

## The transferable pattern

Layout containers on AR / VR platforms share the same conceptual model:

- Unity Canvas with Layout Groups.
- Vision Pro's RealityKit anchor + layout.
- Spectacles SIK Containers.

Three rules:

1. **Compose with containers.** Flat scenes don't scale.
2. **Anchor the container, not the children.** Children move with the parent.
3. **Watch event-routing.** Containers in event-bubble paths are subtle.

## Apply to your app

- Are your UI groups using Containers, or floating loosely under the scene root?
- Have you set the anchor type on the Container (world / body / head) intentionally?
- Are any Container handlers consuming events you wanted children to receive?

## See also

[[anchor-dynamics]] · [[event-cascading]] · [[ui-buttons]] · [[ui-sliders]]
