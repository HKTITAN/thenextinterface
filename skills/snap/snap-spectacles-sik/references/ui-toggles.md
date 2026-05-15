---
name: snap-spectacles-sik-ui-toggles
summary: Toggle component — boolean state UI with the right visual feedback for AR's slow glance.
metadata:
  internal: true
---

# UI toggles

## Concept

A toggle is a button that holds boolean state — "on / off" — with persistent visual feedback. The pattern looks trivial but is easy to get wrong on AR: the state change has to be visible in a glance (the user looks away and back), and the toggle has to feel distinct from a momentary button.

## How Snap provides it

SIK / UI Kit ships toggle prefabs. The canonical version:

- An Interactable that flips its `isOn` state on trigger-end.
- Two visual states — on and off — wired to the toggle's state.
- Sound on state change (typically a different cue per direction).

### Typical wiring

```typescript
@component
export class MyToggleHandler extends BaseScriptComponent {
  @input toggle: Toggle;

  onAwake(): void {
    this.toggle.onValueChanged.add((isOn) => {
      this.applyState(isOn);
    });
  }

  applyState(isOn: boolean): void {
    // update other parts of scene
  }
}
```

### Visual state design

For glanceable state:

- **Distinct shapes** between on and off (not just color shift). A filled circle vs an outlined circle reads at distance.
- **Strong contrast** between states. Bright vs dim, not pastel-vs-pastel.
- **Position cue** for "switch-style" toggles (knob position) — universally legible.

### Avoiding "did I toggle it?"

A toggle that flickered for half a second and reverted is confusing. The state should be **persistent and obviously visible** until changed.

### Multiple toggles

For a settings-style screen with multiple toggles:

- Group them in a Container (see [[ui-containers]]).
- Don't expect users to toggle many in a row — D-pad-style focus traversal is slow.
- Consider whether the configuration belongs on the phone instead.

### Accessibility

- Don't encode state by color alone (see [[../../meta/meta-display-design/references/additive-color-language]] for the general rule; applies on Spectacles too).
- Pair audio cues with the visual change.

## The transferable pattern

Toggles on display wearables share the same gotchas:

1. **Glanceable state.** The on/off must be readable in a glance.
2. **Shape + color + sound.** Multi-channel state encoding.
3. **Don't over-use.** Many toggles in a row is a phone-app pattern, not a glasses-app pattern.

## Apply to your app

- For each toggle, can a user tell the state in a 1-second glance? If not, redesign the visual.
- Are you using shape difference + color difference? Both?
- Is there an audio cue when state changes?

## See also

[[ui-buttons]] · [[interactables]] · [[../snap-spectacles-design/SKILL]]
