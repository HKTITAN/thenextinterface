---
name: snap-spectacles-design-motion-comfort
summary: Avoiding motion sickness — what triggers it on AR glasses, the design rules that prevent it.
metadata:
  internal: true
---

# Motion comfort

## Concept

Motion sickness on AR glasses is real and ships with the platform. The triggers are well-understood — visual-vestibular mismatch, low frame rate, head-locked motion — and avoidable with design discipline. Designers from VR / gaming have the vocabulary; designers from phones often don't.

## How Snap provides it

Snap's comfort guidance covers this; the underlying physiology is universal across stereoscopic display platforms.

### What triggers motion sickness

1. **Frame rate drops.** Below 60 fps the visual lag from head motion creates a mismatch with vestibular signals. Below 45 fps it's bad.
2. **Visual-vestibular mismatch.** The user's body says they're still; the visuals say they're moving (or vice versa). The brain's response: nausea.
3. **Head-locked content during head motion.** UI that doesn't move with the world while the head turns creates a "swimming" sensation.
4. **Acceleration in virtual content.** Even small camera shakes or AR object accelerations can trigger when sustained.
5. **Persistent peripheral motion.** Things flickering at the edge of FOV are disorienting.

### Design rules to prevent

- **Hold 60 fps minimum.** Profile aggressively to keep it there.
- **No head-locked content longer than 1-2 seconds** at a time.
- **Don't move the camera in code.** Spectacles' camera is the user's head — your code shouldn't simulate motion (which is a classic VR-sickness trigger).
- **Animations: short and damped.** Avoid persistent motion in peripheral content.
- **No flashing patterns.** Also epilepsy-relevant.

### Specific anti-patterns

- A reticle that bounces or pulses head-locked → vestibular conflict.
- An AR character that runs alongside the user, head-locked → moving content + head-locked = nausea.
- An overview map that auto-scrolls in the corner → sustained peripheral motion.
- A loading-bar animation across the FOV → peripheral motion + sustained.

### Specific good patterns

- Static or slow-fade content transitions.
- Body-locked panels (they move with the user's body, matching the vestibular signal).
- World-locked AR objects (the eye understands them as objects in space).
- Subtle "appearance" animations under 300 ms.

### User variance

Susceptibility to motion sickness varies enormously:

- Gamers / VR users: high tolerance.
- General population: lower.
- Some users: extreme sensitivity, will get sick from minor triggers.

Design for the bottom of the tolerance range — your edge users dictate your floor.

### Recovery and exit

Provide an obvious "exit" — pinch to dismiss the lens, take off the glasses. Don't trap a sick user inside a lens.

### Test methodology

Real-user testing for motion comfort:

- 10-20 minutes of typical use.
- Multiple users with varied tolerance.
- Sitting, standing, walking conditions.
- Note any reports of "weird feeling" — that's an early warning.

## The transferable pattern

Motion-sickness rules are physiological:

- Oculus's classic VR-comfort guidelines.
- Apple Vision Pro's HIG on motion.
- Spectacles' same constraints.

Three rules:

1. **Frame rate is your floor.** Below 60 = uncomfortable.
2. **Match visuals to vestibular signals.** Don't simulate motion you don't have.
3. **Test with real users at the bottom of the tolerance range.**

## Apply to your app

- What's your minimum frame rate in real conditions?
- Is any UI moving in a way that conflicts with body motion?
- Have you tested with someone who's never used AR before?

## See also

[[performance-budget]] · [[head-locked-vs-world-locked]] · [[comfort-rules]] · [[../../meta/meta-display-design/references/motion-safety]]
