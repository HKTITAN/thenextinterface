---
name: meta-display-webapps-neural-band-gesture-mapping
summary: How Meta Neural Band gestures land as standard browser KeyboardEvents in a Web App.
metadata:
  internal: true
---

# Neural Band → KeyboardEvent

## Concept

The Meta Neural Band is an EMG wristband that recognises finger and hand gestures. Your Web App **does not see EMG signals or gesture metadata** — the runtime translates each recognised gesture into a standard `KeyboardEvent`. You write a regular keyboard handler; the runtime does the gesture recognition.

For the hardware behind the band, see [[../meta-wearables/references/neural-band]]. This node is about what reaches the page.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/webapps/build/>:

| Gesture | Reaches the page as |
|---|---|
| Pinch (index + thumb) | `Enter` |
| Thumb swipe left across index | `ArrowLeft` |
| Thumb swipe right across index | `ArrowRight` |
| Thumb swipe up across index | `ArrowUp` |
| Thumb swipe down across index | `ArrowDown` |
| (Reserved system gesture) | Not delivered to the page — opens system menu |

What this means in practice:

- Handle `keydown` on the document. The events are normal `KeyboardEvent`s; `event.key` is `"Enter"`, `"ArrowLeft"`, etc.
- The runtime does not emit a "pinch" event you can subscribe to. If you want to know "did the user pinch?", the answer is "did Enter fire?"
- The runtime does not currently expose pinch+rotate as a continuous event. Don't design for it on the Web Apps path.
- Multi-key combinations (e.g., Shift+Arrow) are not part of the gesture vocabulary.

Important: per <https://wearables.developer.meta.com/docs/develop/webapps/build/>, voice and text input are explicitly not yet supported in Web Apps. If you need text input from voice, it's not available today on the Web Apps path.

## The transferable pattern

When a smart-glasses platform abstracts hardware input to a discrete-event API, design for that API, not for what the hardware *could* do. The temptation is to assume "EMG = rich input"; the reality is "EMG = D-pad until the platform exposes more." The same pattern applies to:

- Apple Watch's Digital Crown rotation (exposed as scalar input only).
- TV remotes (D-pad + select; many models have richer hardware that apps don't see).
- Trackpads on hand-controllers (often abstracted to swipes, not raw position).

Two operational corollaries:

1. **Don't infer state from key cadence.** "Two quick down-arrows" is not a swipe.
2. **Don't assume a release event.** `keydown` is the source of truth; `keyup` may not arrive symmetrically on every gesture.

## Apply to your app

- Have you written one `keydown` handler at the document level, or many at the element level? Document level is simpler given the focus model.
- If you tried to detect "pinch+hold," you're inferring something the platform doesn't promise. Find a different interaction.
- Is your gesture vocabulary inside this table? If a flow requires Shift+Arrow or a two-finger gesture, it can't ship on MRBD today.

## See also

[[focusable-d-pad]] · [[cap-touch-input]] · [[../meta-wearables/references/neural-band]]
