---
name: snap-spectacles-design-comfort-rules
summary: Vergence-accommodation, IPD, eye fatigue — the physiological rules that decide how long users can wear your lens.
metadata:
  internal: true
---

# Comfort rules

## Concept

Display glasses are physiologically demanding. Your eyes converge to look at virtual content while focusing at a fixed display plane — a mismatch (vergence-accommodation conflict) that fatigues quickly if you ignore it. Your IPD (inter-pupillary distance) may or may not match the device's. Pupil position drifts with eye fatigue. None of this happens on phones; all of it shapes Spectacles UX.

## How Snap provides it

Snap's comfort guidance lives in the Spectacles best-practices design pages; verify current numbers as the hardware evolves.

### Vergence-accommodation conflict

- **Vergence:** the eyes' inward turn to look at a near object.
- **Accommodation:** the eyes' lens-focus on a near object.

In real life, they're coupled — both adjust together for whatever depth you're looking at. In stereoscopic display glasses, they decouple — the eyes converge to whatever the stereo cues say, but they're still focused on the device's fixed display plane.

The mismatch is small at far virtual depths and large at near virtual depths. Sustained near-content fatigues quickly.

### Practical depth rules

- **Far content (3+ m virtual depth):** comfortable for sustained viewing.
- **Mid content (1-3 m):** comfortable for typical 5-15 minute sessions.
- **Near content (0.3-1 m):** fatiguing within a few minutes.
- **Very near (< 0.3 m):** may not converge at all; double-vision risk.

Design persistent UI at 1-3 m. Pop-up near content (a button the user is about to pinch) at near depth, but briefly.

### IPD

- Adult IPDs range ~55-72 mm.
- Spectacles may or may not have adjustable IPD; check current hardware spec.
- If IPD is fixed, users at the extremes of the range may experience some discomfort; design content with margin so slight stereo mismatch doesn't feel broken.

### Session length

- **< 5 min:** most users tolerate aggressive design choices.
- **5-15 min:** typical session; comfort rules become important.
- **15-30 min:** real-life wear; comfort rules dominate.
- **> 30 min:** few users sustain; design accordingly.

Plan your lens for the session length it actually needs.

### Eye fatigue signs

If your test users report:

- Headaches after 10 min → likely vergence-accommodation conflict; pull content further back.
- Eye strain → likely too-small text or low contrast.
- Tearing / dryness → reduce session length, give break cues.
- "Heavy" feeling → physical weight, not your lens's fault.

### Brightness

- Use the platform's auto-brightness; don't lock the display.
- Avoid full-screen bright content for long durations (induces fatigue).
- Dim during sustained-attention sequences if possible.

## The transferable pattern

Vergence-accommodation rules are physiological, not vendor-specific:

- Vision Pro's HIG calls out the same constraint.
- Quest's design docs.
- All display glasses have to navigate it.

Three rules:

1. **Sustained content far** (3+ m virtual depth).
2. **Brief content can be near.**
3. **Session length × content depth = comfort.** Long + near = bad.

## Apply to your app

- For each piece of sustained content, what's its virtual depth?
- What's your target session length, and does your design fit?
- Have you tested wearing the lens for the actual target duration?

## See also

[[motion-comfort]] · [[fov-safe-zone]] · [[head-locked-vs-world-locked]]
