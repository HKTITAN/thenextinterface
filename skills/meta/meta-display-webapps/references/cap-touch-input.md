---
name: meta-display-webapps-cap-touch-input
summary: Temple Cap Touch produces the same arrow-key + Enter event stream as the Neural Band — and includes pinch.
metadata:
  internal: true
---

# Cap Touch input

## Concept

MRBD has a capacitive touch surface on the temple, called Cap Touch. It exists so the user can drive the glasses without the Neural Band. From the Web App's point of view, Cap Touch is **indistinguishable from the Neural Band** at the event level — both produce the same `KeyboardEvent`s. The only thing different is the user's gesture.

## How Meta provides it

Per the testing docs (<https://wearables.developer.meta.com/docs/develop/webapps/test/>):

The glasses support "up/down/left/right swipes and index pinch or tap" — and "a middle pinch bringing up a menu offering restart, resume, and permissions management."

| User input | Reaches the page as |
|---|---|
| Temple swipe up | `ArrowUp` |
| Temple swipe down | `ArrowDown` |
| Temple swipe left | `ArrowLeft` |
| Temple swipe right | `ArrowRight` |
| Index pinch / temple tap | `Enter` |
| Middle pinch | Not delivered — opens system menu |

The system menu is the load-bearing rule. **Do not bind any meaning to the middle pinch.** It's how the user reaches the system controls (restart, resume, permissions); intercepting it would break a recovery path.

## The transferable pattern

When a platform offers two redundant input devices that converge at the event layer, your code must remain device-agnostic. Two specific consequences:

1. **You can't distinguish "is the user wearing the band?" from "is the user using Cap Touch?"** That's by design; the platform is hiding the difference.
2. **The secondary input is the failure-mode for the primary.** Test Cap Touch occasionally even if you assume Neural Band is the default. If a key flow doesn't work on Cap Touch, it doesn't work when the band is charging.

## Apply to your app

- Has every flow in your app been validated using only Cap Touch (no Neural Band)?
- Are you accidentally binding anything to a gesture that doesn't fire from Cap Touch? (Pinch+rotate, for example — not a Cap Touch gesture.)
- Are you suppressing or stealing the middle-pinch event in any way? Audit and remove.

## See also

[[neural-band-gesture-mapping]] · [[focusable-d-pad]] · [[../meta-wearables/references/cap-touch]]
