---
name: snap-spectacles-sik-custom-interactor
summary: Writing your own interactor — when the built-in HandInteractor / CursorInteractor / MobileInteractor aren't enough.
metadata:
  internal: true
---

# Custom Interactor

## Concept

99% of Spectacles lenses live happily inside the built-in interactors. The remaining 1% — gaze-only patterns, voice-triggered selection, multi-modal interactors, external-sensor integration — need a custom Interactor. SIK's architecture is designed for this; you subclass the base Interactor class and provide a target + trigger state per frame.

## How Snap provides it

The SIK architecture (<https://developers.snap.com/spectacles/spectacles-frameworks/spectacles-interaction-kit/architecture>) treats Interactors as pluggable: anything that can produce a "current target Interactable" and a "trigger state" can register with the InteractionManager.

### What you implement

At minimum:

1. A class that produces, per frame:
   - The current target Interactable (or null).
   - The current trigger state (idle, trigger-start, trigger-update, trigger-end).
2. Registration with the InteractionManager on `onAwake` or `onStart`.

The base SIK code handles the rest — dispatching events to the target, bubbling through ancestors, etc.

### Example pattern (sketch)

```typescript
@component
export class VoiceInteractor extends BaseScriptComponent {
  @input interactionManager: InteractionManager;
  private currentTarget: Interactable | null = null;

  onAwake(): void {
    // subscribe to voice events from ASR module
    voiceModule.onCommand.add((command) => {
      if (command === "select") this.fireTrigger();
    });
  }

  private fireTrigger(): void {
    // find the Interactable the user is looking at via gaze
    // (you'd use a gaze raycaster here)
    const target = this.gazeRaycaster.getCurrentTarget();
    if (target) {
      this.interactionManager.fireTriggerStart(this, target);
      this.interactionManager.fireTriggerEnd(this, target);
    }
  }
}
```

(Actual API surface may differ — verify with the SIK reference when implementing.)

### When custom Interactor is the right answer

- The lens uses an input that SIK doesn't ship (an external IMU peripheral, a voice ASR signal).
- The lens needs a multi-modal interactor (gaze + voice, gaze + foot pedal).
- The lens experiments with novel interaction patterns not yet codified.

### When it isn't

- The case can be solved with custom Interactable logic on top of built-in interactors. Often the right answer.
- The case is "the built-in feels wrong" — usually fixable by tuning the prefab, not by writing a new interactor.

### Risks

- **You're now responsible for hit-testing.** The InteractionManager does the dispatch, but figuring out what the user "means" to target is on you.
- **Compatibility risk.** Future SIK versions may change the Interactor contract; your custom code needs maintenance.
- **Subtle bugs.** Custom interactors often have race conditions on trigger state — easy to fire twice or never.

### Verify before shipping

- Hit-testing matches user intuition across the FOV.
- Trigger-start always paired with trigger-end (or cancel) — no orphans.
- Co-existence with built-in interactors (do you take priority, or share?).

## The transferable pattern

Interaction-system extensibility on AR platforms tends to be implemented through the same pattern:

- Unity XR Interaction Toolkit's `XRBaseInteractor`.
- Reality Composer Pro custom gesture recognisers.
- Spectacles SIK's pluggable Interactors.

Three rules:

1. **Use built-ins first.** Custom is expensive.
2. **Match the contract exactly.** Producing a target + trigger state is the contract.
3. **Test co-existence with built-ins.** Most apps don't replace; they augment.

## Apply to your app

- Are you actually building something novel, or is your need solvable inside built-in Interactors?
- If custom: what's your hit-testing strategy?
- How do you co-exist with hand / cursor / mobile interactors? Priority? Mode-switching?

## See also

[[interaction-manager]] · [[interactables]] · [[mobile-interactor]]
