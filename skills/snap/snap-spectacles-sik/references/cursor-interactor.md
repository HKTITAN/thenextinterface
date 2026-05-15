---
name: snap-spectacles-sik-cursor-interactor
summary: CursorInteractor — gaze-driven cursor for far interaction; pairs with indirect-pinch to act at distance.
metadata:
  internal: true
---

# CursorInteractor

## Concept

When the Interactable is at arm's length or further, direct-pinch can't reach it. The cursor is SIK's solution: a gaze-driven (or hand-pointed) ray that targets a far Interactable, combined with an indirect-pinch from the hand to fire the trigger. The cursor renders as a visible indicator at the target so the user knows what they're aiming at.

## How Snap provides it

Per the SIK interaction-system docs:

### How it works

1. A cursor Interactor casts a ray (gaze direction, hand direction, or combined).
2. The ray hits an Interactable's collider.
3. Visual feedback — usually a dot or reticle — renders at the hit point.
4. When the user pinches (indirect-pinch), the trigger fires on the cursored Interactable.

### What drives the ray

- **Gaze-driven** — the ray follows the user's head direction (Spectacles tracks head position; eye-gaze may also factor in on supported hardware).
- **Hand-driven** — the ray casts from the hand's index-finger direction or palm.
- The default SIK setup combines both, with hand priority when the hand is raised.

### Visual feedback

The cursor is itself a SceneObject — usually a small reticle, dot, or crosshair. SIK ships a default cursor visual; you can replace it with your own brand-styled element.

### Interaction with [[hand-interactor]]

- When the user's hand is *near* an Interactable (within ~5 cm), HandInteractor takes precedence.
- When the user's hand is *far*, the cursor takes over.
- The transition is usually seamless; if not, check that both interactors are wired and the priority hasn't been overridden.

### Common failure modes

- **No visible cursor** — the cursor visual is disabled or behind another object. Bring it forward.
- **Cursor "sticks" on the wrong target** — overlapping colliders. Use raycast layers or move colliders.
- **Pinch fires but cursor target was wrong** — the cursor moved between user intent and pinch landing. Add a small dwell threshold or smoothing.

### Cursor without gaze

For users who can't / shouldn't use gaze (head-tracking issues, accessibility needs), SIK supports hand-only cursoring. Wiring depends on the cursor configuration in the SIK prefab.

## The transferable pattern

Far-interaction cursors on AR platforms come in three flavours:

1. **Pure gaze** — head-direction ray, click via separate gesture. Spectacles, Vision Pro, Quest.
2. **Pure hand** — index-direction ray. Spectacles indirect-pinch, Quest controller ray.
3. **Hybrid** — gaze plus hand override. Spectacles default.

The rules generalise:

1. **Cursor must be visible** — otherwise the user is guessing.
2. **Pinch / click separate from cursoring** — the cursor positions, the gesture commits.
3. **Test with users who don't have steady gaze** — head tremor, glasses fit, motion all affect.

## Apply to your app

- Is your cursor visible against the background you expect (additive display rules — bright reticle)?
- Are your far Interactables sized appropriately for cursor accuracy (larger than near ones)?
- Do you test with the user's head slightly off-axis? Real-world wearing isn't lab-perfect.

## See also

[[hand-interactor]] · [[interaction-manager]] · [[interactables]] · [[hand-visualization]]
