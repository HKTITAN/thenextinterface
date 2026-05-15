---
name: meta-wearables-cap-touch
summary: MRBD's temple Cap Touch controls — directional swipes and pinch-equivalents native to the glasses, no wristband required.
metadata:
  internal: true
---

# Cap Touch controls

## Concept

Cap Touch is the on-glasses capacitive control surface on Meta Ray-Ban Display's temple. It exists so the user can drive MRBD without the Neural Band — useful when the band is charging, lost, or simply not worn. From a developer's point of view, it produces the same event stream as the Neural Band: arrow-key equivalents and an Enter equivalent.

## How Meta provides it

Per the Web Apps build docs (<https://wearables.developer.meta.com/docs/develop/webapps/build/>) and the on-glasses testing docs (<https://wearables.developer.meta.com/docs/develop/webapps/test/>):

- Up / down / left / right swipes on the temple → arrow key events.
- Index pinch / tap → `Enter` (selection).
- Middle pinch → brings up the system menu (restart, resume, permissions).
- The middle pinch is **system-reserved**. Your app does not see it. Do not try to bind it.

Cap Touch and Neural Band produce the **same event stream** at the app layer. If your code handles `ArrowUp`, it handles both — there's no separate event type.

## The transferable pattern

When a platform offers redundant input methods that converge into one event stream, treat the event stream as the source of truth. Don't ask "is this a Neural Band tap or a Cap Touch tap" — the platform deliberately abstracts that away to give users a fallback when the primary input fails.

Two corollaries:

1. **Test with the secondary input.** Most users will have the primary input most of the time, but the secondary input is the failure-mode you don't want to ship broken. For MRBD, the secondary is Cap Touch; test there.
2. **Reserve no app behaviour that needs both.** If a flow requires the Neural Band's pinch+rotate, your Cap Touch users can't complete it. That's a UX bug today.

## Apply to your app

- Is every flow in your app completable using only arrow keys + Enter?
- Are you testing on Cap Touch occasionally — or only with the Neural Band?
- Are you accidentally consuming the middle-pinch (system menu) somewhere? Reserve it.

## See also

[[neural-band]] · [[voice-input]] · [[../meta-display-webapps/references/focusable-d-pad]]
