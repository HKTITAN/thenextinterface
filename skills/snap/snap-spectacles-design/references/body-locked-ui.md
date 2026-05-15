---
name: snap-spectacles-design-body-locked-ui
summary: Body-locked UI — the underused middle option between head-lock and world-lock, perfect for persistent panels.
metadata:
  internal: true
---

# Body-locked UI

## Concept

Body-locked UI is the panel that "floats with you" — it stays in front of the user even as they walk, but doesn't follow their head. You can look around, talk to someone, glance at a coffee shop window — the panel doesn't yank with your gaze. When you look back forward, it's right there. This is the most comfortable anchor for persistent UI, and most lenses don't use it because the smoothing logic is non-trivial.

## How Snap provides it

The SIK / UI Kit doesn't ship a "body-lock" prefab with one click (as of 2026-05; verify). You build it from primitives:

### Implementation sketch

```typescript
@component
export class BodyLockedPanel extends BaseScriptComponent {
  @input target: SceneObject;            // the panel
  @input offsetForward: number = 1.5;    // metres in front of user's body
  @input offsetDown: number = -0.3;      // metres below eye level
  @input smoothingTau: number = 0.8;     // seconds

  private currentPos: vec3 = vec3.zero();

  onUpdate(): void {
    const userPos = this.getUserBodyPosition();
    const userHeading = this.getUserBodyHeading();  // yaw only

    const targetPos = userPos
      .add(userHeading.forward().uniformScale(this.offsetForward))
      .add(vec3.up().uniformScale(this.offsetDown));

    // Smooth toward target
    const dt = getDeltaTime();
    const lerpFactor = 1 - Math.exp(-dt / this.smoothingTau);
    this.currentPos = vec3.lerp(this.currentPos, targetPos, lerpFactor);

    this.target.getTransform().setWorldPosition(this.currentPos);
  }
}
```

The trick is using **body** position + heading (yaw only), not head pose. The user's head rotates; the panel doesn't. The user walks; the panel comes with them.

### Body position estimation

Spectacles doesn't have a separate body tracker, but you can estimate:

- Body height ≈ head height minus an offset (~30 cm).
- Body heading ≈ low-pass-filtered head heading (the body rotates more slowly than the head).
- Body position ≈ head position projected to ground.

Low-pass filtering the heading is what makes body-lock feel right.

### Tuning the smoothing

- **Too rigid** (low tau): the panel jitters with breathing, step bounce.
- **Too soft** (high tau): the panel lags noticeably when the user turns.
- **Sweet spot:** 0.5-1.0 second tau for the heading low-pass; the panel feels "soft."

### Distance from user

- Too close (< 0.5 m): convergence fatigue, near-clip risks.
- Too far (> 3 m): hard to read, depth perception loses it.
- Sweet spot: 1-2 m in front.

### Vertical placement

Below eye level is more comfortable than at eye level (matches reading posture). 20-30 cm below eye level is a common starting point.

### When body-lock breaks down

- **User sits down / stands up:** body height changes; the panel may need to re-anchor.
- **User turns 180° quickly:** smoothing lags; the panel takes a second to swing around. Acceptable; some lenses snap-relocate on quick turns.
- **User lies down:** the body assumptions break completely. Few lenses handle this; it's usually fine to not handle it.

## The transferable pattern

Body-locked UI is one of the under-explored sweet spots on glasses:

- Apple Vision Pro's "window" placement is approximately body-locked.
- Custom Quest apps build body-lock themselves.
- Spectacles same — DIY for now.

Three rules:

1. **Yaw-only follow.** Don't lock pitch / roll; users tilt their heads.
2. **Smooth aggressively.** Tau 0.5-1.0 s.
3. **Distance: 1-2 m.** Closer fatigues; farther doesn't read.

## Apply to your app

- Do you have any persistent UI that's currently head-locked? Switch to body-locked.
- What's your smoothing tau? Iterate while wearing the lens.
- Test sitting down and quickly turning — does the panel handle it?

## See also

[[head-locked-vs-world-locked]] · [[comfort-rules]] · [[motion-comfort]]
