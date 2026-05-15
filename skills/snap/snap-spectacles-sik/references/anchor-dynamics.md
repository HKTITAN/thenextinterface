---
name: snap-spectacles-sik-anchor-dynamics
summary: Anchor dynamics — pinning interactive content in place so it stays put when the user moves.
metadata:
  internal: true
---

# Anchor dynamics

## Concept

Spectacles is head-mounted, so the camera (the user's viewpoint) moves with the user's head. Most interactive content should *not* move with the head — buttons stuck to your face don't work. Anchor dynamics is the SIK pattern for keeping interactive content in place — world-locked, body-locked, or head-locked, depending on the use case.

## How Snap provides it

The SIK features overview lists "Anchor Dynamics" as a core feature area. The framing distinguishes three anchor types:

### World-locked

- The Interactable stays at a fixed world position.
- The user can walk around it.
- Used for: AR objects in the user's environment (a virtual TV on a wall, a 3D model on the floor).
- Implementation: a regular SceneObject with a world transform; nothing special.

### Body-locked

- The Interactable stays at a position relative to the user's body (typically the chest or hip).
- The user can rotate their head freely; the Interactable doesn't move.
- Used for: a stable UI panel that "floats with the user" but doesn't disorient.
- Implementation: a script that updates the Interactable's world position to track the user's body, smoothing out head rotation.

### Head-locked

- The Interactable stays at a fixed offset from the user's head.
- The user looks around; the Interactable goes with them.
- Used for: HUD overlays, transient notifications, always-visible status.
- Implementation: attach the Interactable as a child of the camera SceneObject (or equivalent).

### When to use which

| Use case | Anchor type |
|---|---|
| Persistent AR object | World-locked |
| Floating UI panel ("my dashboard") | Body-locked |
| HUD-style notification | Head-locked |
| Cursor / reticle | Head-locked (effectively) |
| Most lens content | World-locked or body-locked |

### Head-locked is a trap

Head-locking is the lazy default — "just attach to the camera." It's also the most disorienting and the most likely to cause motion-sickness reports. Use head-lock only when:

- The content needs to be *always* in view (status, notification).
- The interaction is fleeting (1-2 seconds before dismiss).
- The visual doesn't move with frequency-matched head rotation (which causes visual lag perception).

For most interactions, body-lock or world-lock.

### Smoothing body-lock

A naive body-lock that snaps to the user's chest position jitters with every breath / step. Smooth aggressively (low-pass filter, ~0.5-1 second tau) so the Interactable feels like a "soft float," not a "rigid attachment."

## The transferable pattern

Anchor types on display wearables are universal:

- Vision Pro: window, volume, and shared spaces with different anchoring rules.
- Quest: world-locked vs body-locked vs HUD content.
- Spectacles: same three categories.

Three rules across vendors:

1. **World-lock if it makes sense in space.**
2. **Body-lock for soft-floating UI.**
3. **Head-lock sparingly** — only when always-visible truly serves the user.

## Apply to your app

- For each Interactable, which anchor type does it use? Is it the right one?
- If you're using head-lock, have you tested for motion comfort? Real wearing, not editor.
- Is your body-locked UI smoothed enough? Naive tracking jitters.

## See also

[[interactables]] · [[manipulation]] · [[../snap-spectacles-design/SKILL]]
