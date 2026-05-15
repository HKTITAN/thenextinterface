---
name: snap-spectacles-sik-hand-visualization
summary: Visualising the user's hands — when to show, when to hide, and the realism trade-offs.
metadata:
  internal: true
---

# Hand visualization

## Concept

SIK can render a visual representation of the user's tracked hands — sometimes as a hand mesh, sometimes as a glow at the fingertips, sometimes as nothing. The default is "show something so the user can see what's tracking." Whether you keep it depends on your lens's centre of attention.

## How Snap provides it

The SIK features page (<https://developers.snap.com/spectacles/spectacles-frameworks/spectacles-interaction-kit/features/overview>) lists Hand Visualization as one of the nine core SIK feature areas.

Typical configurations:

- **Hand mesh** — a 3D mesh of the user's hand, rendered translucent. Useful for grounding the user's sense of where their hand is in the AR scene.
- **Fingertip indicators** — small dots at the index fingertip and thumb tip. Lighter weight; sufficient for poke / pinch feedback.
- **Pinch glow** — a halo when the pinch gesture fires; emphasises the action.
- **Off** — show nothing. Appropriate when the lens is full-scene immersive and the hand visual would distract.

### Performance

Hand visualisation costs:

- Hand mesh: highest. The mesh updates per frame with the tracked hand pose.
- Fingertip dots: cheapest.
- Off: free.

Per the [[../snap-spectacles-design/references/performance-budget]], a heavy lens may want to drop hand-mesh in favour of fingertip indicators.

### When visualisation helps

- The user is interacting with small UI; visual feedback aids targeting.
- The user is new to AR; grounding their hand in the scene helps build mental model.
- The lens has minimal other scene content; hand visual provides "I see something happening."

### When visualisation hurts

- The lens is content-dense; the hand visual occludes content.
- The user is moving in space; the hand visual feels jittery.
- Outdoor / bright contexts where the hand visual washes out anyway.

### Switching at runtime

You can toggle hand visualisation from script — useful for "show during onboarding, hide during gameplay."

## The transferable pattern

Hand visualisation on AR / VR platforms makes the same trade-offs:

- Show during onboarding / unfamiliar UI.
- Hide during content-dense or sustained-attention modes.
- Performance cost matters at the edge — don't ship hand-mesh on a lens that's already struggling.

Same calculus on Quest, Vision Pro, and any AR platform with hand-tracking.

## Apply to your app

- Is your default "show hand mesh" or "show nothing"? What does your app's center-of-attention suggest?
- During your highest-attention scene, is hand visualisation helping or distracting?
- Does your lens drop hand visualisation at low perf budget? Should it?

## See also

[[hand-interactor]] · [[interaction-manager]] · [[../snap-spectacles-design/references/performance-budget]]
