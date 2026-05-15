---
name: snap-spectacles-sik-mobile-interactor
summary: MobileInteractor — the user's smartphone as a controller, calibrated with Spectacles for a 6DoF ray + tap.
metadata:
  internal: true
---

# MobileInteractor

## Concept

MobileInteractor turns the user's phone into a 6DoF controller — the phone's pose is tracked relative to Spectacles, and its screen acts as a trigger surface. It's the right answer when hand-tracking is unreliable (sunlight, gloves) and when you want precise input for things hand gestures aren't great at.

## How Snap provides it

Per the SIK architecture and the Spectacles Mobile Kit docs:

### How it pairs

The phone runs a calibration flow (typically through a companion app like the Lens Studio Mobile App or a Snap Cloud-backed pairing) that aligns its pose with Spectacles. Once calibrated, the phone's position and orientation are reported as an Interactor.

### What the phone provides

- **6DoF pose** — the phone's position + orientation, used as a ray origin for far interaction.
- **Touch surface** — taps on the phone screen translate to trigger events.
- **Buttons** — phone volume buttons can also map to interaction events.

### When to use it

- Precise pointing where hand-tracking jitters.
- Outdoor sunlight contexts where hand-tracking degrades.
- Hands-busy scenarios where the user already holds the phone.
- As an alternative for accessibility — some users prefer phone input over hand gestures.

### Limitations

- Requires the user to hold a phone — defeats some of the glasses-only value proposition.
- Pairing introduces friction.
- The phone screen is small and battery-burning.

### Where it composes well with [[../snap-spectacles-mobile-kit/SKILL]]

Mobile Kit is the broader phone-Spectacles bridge. MobileInteractor is its interaction-specific surface. If you're already using Mobile Kit for other phone-side compute, adding MobileInteractor is incremental cost.

### Event flow

Same as other Interactors — events route through InteractionManager, hit-test against Interactables, fire OnHover and OnTrigger events. The user's code doesn't need to know "this came from phone vs hand vs cursor."

## The transferable pattern

Phone-as-controller is one of the most flexible input options on glasses:

- Spectacles MobileInteractor.
- Apple Vision Pro's iPhone keyboard / trackpad pairing.
- Quest's phone-pairing accessibility flow.
- Xreal Beam Pro is essentially "the phone *is* the controller."

The pattern transfers: when hands are unreliable, the phone is a reliable second input. The trade-off is friction — the user must reach for and hold the phone.

## Apply to your app

- Does your app have a fallback path when hand-tracking is unreliable?
- If you offer phone-as-controller, is pairing one-time or every-session? Make it one-time if possible.
- Is your UX expecting the user's hands to be free, or are you using both hand + phone as input?

## See also

[[hand-interactor]] · [[cursor-interactor]] · [[interaction-manager]] · [[../snap-spectacles-mobile-kit/SKILL]]
