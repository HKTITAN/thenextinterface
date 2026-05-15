---
name: snap-spectacles-design-fov-safe-zone
summary: FOV safe zone on Spectacles — where content reads comfortably and where it doesn't.
metadata:
  internal: true
---

# FOV safe zone

## Concept

Spectacles' display covers a slice of the user's field of view — not the whole thing. Within that slice, there's a **safe zone** where content reads comfortably; outside it, content gets clipped, distorted, or sits at the periphery where the eye doesn't naturally rest. Designing content into the safe zone (not the entire display area) is the difference between "comfortable to use" and "annoying."

## How Snap provides it

Snap publishes display geometry numbers in the Spectacles best-practices docs; verify current FOV figures when designing.

### Approximate envelope (verify per current hardware)

Spectacles' approximate FOV is in the tens of degrees per eye (specific numbers vary by hardware revision). Within that:

- **Centre 60-70%** — primary safe zone. Content here is comfortable for sustained viewing.
- **Outer 30-40%** — peripheral region. Acceptable for brief glances, but content here may clip, distort at the edge, or be ignored by the eye.

### Practical rules

- **Primary content in the centre.** Buttons, text, the focal point of the lens.
- **Status indicators in the outer ring.** Glanceable peripherals — battery, connection, time.
- **Don't fill to the edge.** Even when you can, the edge is uncomfortable.

### Margin from the edge

Typical margin: leave 10-20% padding from the display edge. This prevents content from sitting at the visual cliff where peripheral vision drops off.

### Stereo considerations

Spectacles is binocular. Content placed at extreme left / right may not appear in both eyes equally — left-eye content cropped from right-eye view feels wrong.

For binocular comfort:

- Place content closer to the centre.
- Avoid relying on extreme stereo separation for effect.
- Test in stereo simulation mode in Lens Studio Preview Panel.

### Depth and convergence

Content at different virtual depths converges at different points in the user's binocular vision:

- Far content (~5+ m virtual): minimal convergence, easy.
- Near content (~0.5 m): significant convergence; can fatigue.
- Very near (< 0.3 m): may not converge at all; double-vision risk.

Aim virtual content at 1-3 m for sustained reading.

## The transferable pattern

Every display-glasses platform has a safe zone:

- Vision Pro's "comfort zone" guidance.
- Quest's safe area for UI in immersive apps.
- Spectacles' FOV envelope.

Three rules:

1. **Centre > periphery.** The eye rests in the middle.
2. **Margin from the edge.** Don't fill to the cliff.
3. **Depth budget.** Don't place sustained content too near.

## Apply to your app

- Audit each screen: is the primary content in the centre 70%?
- Are you using the periphery for anything important?
- Is content placed at virtual depths where it reads comfortably?

## See also

[[comfort-rules]] · [[head-locked-vs-world-locked]] · [[text-legibility]]
