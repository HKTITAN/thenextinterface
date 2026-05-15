---
name: meta-display-design-glanceable-principle
summary: The 2-second budget — if a screen can't be understood in a glance, it doesn't belong on glasses.
metadata:
  internal: true
---

# Glanceable principle

## Concept

The display on MRBD exists for glances, not gazes. The user looks up, gets a piece of information, looks away. The whole interaction is two seconds. Designs that ignore this become "phone apps you wear" — and they don't get used after the novelty wears off.

## How Meta provides it

Meta's published use cases (per the launch blog, <https://www.meta.com/blog/meta-ray-ban-display-ai-glasses-connect-2025/>) cluster around glanceable scenarios:

- Live captions and translation — read what's being said right now.
- Pedestrian navigation — see the next step.
- Messaging previews — read who said what, dismiss or reply.
- Music control — see what's playing, change tracks.

What's notably absent: long-form reading, browsing, multi-step configuration. Those are phone tasks.

The Web Apps build doc reinforces the same constraint:

- "Avoid scrolling" (see [[../meta-display-webapps/references/viewport-600]]) — you can't doom-scroll on a glance.
- 88 px tap targets, 16-24 px type minimums — bigger means fewer items per screen.
- D-pad-only input — no fast complex selection.

### What the 2-second budget enforces

- One primary action per screen.
- Information density tuned for "see and act," not "read and consider."
- State changes that the user can absorb without re-reading.

### What fails this rule

- A "settings" screen with 10 toggles. Users will never glance through 10 toggles.
- A "feed" of items that scrolls. Use a paginated list and limit cards.
- A form with multiple fields. Voice or phone-side configuration owns this; glasses don't.

## The transferable pattern

The glanceable principle applies across all display-class wearables, not just MRBD:

- Brilliant Frame's monocular display: the budget is closer to one second.
- Apple Watch (closely related class): "raise to wake" enforces a similar budget.
- AirGo Vision and minimal-display glasses: audio cues plus tiny visual states.

The rule generalises: **the duration of attention a user gives to the device sets the surface area of the interaction.** If you can't make your app work in the actual attention budget the user has, the surface is wrong.

## Apply to your app

- Time yourself glancing at one of your screens. Can you describe what it does in two seconds? (If you have to look twice, it's not glanceable.)
- For each screen, what does the user *know* after two seconds — and what do they *do*?
- If a screen needs more than a glance, is it really a glasses screen, or is it a phone screen that should redirect to the phone?

## See also

[[single-glance-decisions]] · [[micro-app-archetypes]] · [[motion-safety]] · [[../meta-display-webapps/references/viewport-600]]
