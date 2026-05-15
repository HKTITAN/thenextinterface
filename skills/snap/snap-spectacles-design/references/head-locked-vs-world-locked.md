---
name: snap-spectacles-design-head-locked-vs-world-locked
summary: Head-lock, body-lock, world-lock — what each feels like and when to use which.
metadata:
  internal: true
---

# Head-lock vs world-lock vs body-lock

## Concept

Every piece of UI in a Spectacles lens is anchored somewhere. The anchor choice — head-lock, body-lock, world-lock — determines comfort, focus, and what kind of experience the lens delivers. Most lenses default to head-lock because it's easiest; most lenses are worse for it.

## How Snap provides it

The three options (also covered as a SIK pattern in [[../snap-spectacles-sik/references/anchor-dynamics]]):

### Head-locked

- Content stays at a fixed offset from the camera (the user's head).
- User looks around; content follows.
- Always visible.

**Feels like:** floaters in the user's view. Convenient but disorienting if sustained.

### Body-locked

- Content stays at a position relative to the user's body (chest / hip).
- User rotates head; content stays put.
- User walks; content moves with them.

**Feels like:** a soft floating panel in front of the user. Comfortable for sustained use.

### World-locked

- Content stays at a fixed world position.
- User can walk around it; turn away; come back to it.

**Feels like:** an object in the real world. Most natural; most demanding to set up.

### When to use which

| Use case | Anchor |
|---|---|
| Brief notification (1-2 s) | Head |
| Status indicator (always-on, peripheral) | Head |
| HUD compass / reticle | Head |
| Persistent UI panel ("my menu") | Body |
| Tutorial / contextual hints | Body |
| AR content placed in the user's environment | World |
| Game objects, virtual characters | World |
| Anchored installations (museum exhibit) | World (via Custom Locations) |

### Why head-lock disorients

The eye expects content to stay still relative to the world. When the user moves their head, real-world objects shift in view but visually-locked content doesn't — creating a vestibular mismatch. For brief content (a flash notification), the brain forgives it. For sustained content, it nauseates.

### Smoothing body-lock

A naive body-lock that follows the body rigidly jitters with every breath, every step. Use a low-pass filter (tau ~0.5-1 s) so the panel feels like it's floating, not pinned.

### When head-lock is the right answer

Genuinely rare:

- A safety overlay that must be visible no matter what (motion-safety, emergency alerts).
- A momentary state change (transient notification, "saved" toast).
- A reticle for cursor-driven interaction (see [[../snap-spectacles-sik/references/cursor-interactor]]).

If you're using head-lock because "I don't know where else to put it," that's the wrong reason. Pick body or world.

## The transferable pattern

The anchor hierarchy is universal across all display-glasses platforms:

- Vision Pro: window / volume / immersive — analogous to head / body / world.
- Quest: same conceptual model.
- Meta Ray-Ban Display Web Apps: simpler (everything is effectively head-locked, but the duration is short).

Three rules:

1. **Default to world or body, not head.**
2. **Smooth body-locked content.**
3. **Time-limit head-locked content.**

## Apply to your app

- For each piece of content, which anchor type? Justify per piece, not per app.
- Is anything head-locked for more than a couple of seconds? Re-anchor.
- Is body-locked content smooth, or does it jitter?

## See also

[[body-locked-ui]] · [[motion-comfort]] · [[../snap-spectacles-sik/references/anchor-dynamics]]
