---
name: snap-spectacles-build-release-channels
summary: Experimental APIs, public APIs, and how Snap separates "available in Lens Studio" from "shippable to the public."
metadata:
  internal: true
---

# Release channels and Experimental APIs

## Concept

Not every API in Lens Studio is shippable. Snap explicitly marks some as **Experimental** — they work in development but distribution is restricted. Mistaking an Experimental API for a public one is a common cause of "the lens won't pass review" reports.

## How Snap provides it

### Where Experimental APIs live

- Marked in the docs at <https://developers.snap.com/spectacles> with explicit "Experimental" labels.
- Marked in Lens Studio's API surfaces (sometimes as a separate package, sometimes with a flag).
- Enabled per project by toggling **Experimental APIs** in Project Settings.

### Implications of using Experimental APIs

- Your lens loads and runs in development.
- On publishing, the lens is marked as "experimental" in My Lenses.
- Distribution may be capped or gated — sometimes restricted to your own devices, sometimes to a closed-tester audience.
- The API may change without notice — Experimental is "we may change this."

### Examples of Experimental surfaces (verify against current docs)

- Newer SnapML model formats.
- Newer hand-tracking surfaces.
- Some Connected Lenses features at any given time.
- New sensor / capture APIs as they roll out.

### How to check if your lens uses Experimental APIs

- The Experimental APIs setting in Project Settings is toggled.
- The lens type indicator in My Lenses says "Experimental."
- The Logger warns at compile time.

### Moving from Experimental to public

Snap promotes APIs from Experimental to public on its own cadence. There's no developer-side action; you check the docs periodically and update your project settings when an API graduates.

### Mixing channels

A lens can mostly use public APIs and one Experimental API and still be marked "experimental." There's no partial classification — if you use Experimental, the whole lens is treated as such.

## The transferable pattern

Wearable platforms commonly have **tiered API surfaces** to ship features early without committing to long-term contract:

- Snap: Experimental APIs.
- Meta DAT: developer preview (most of the surface is currently here).
- Apple: beta APIs in seeded Xcode versions.

The pattern across vendors:

1. **Read each API's tier carefully.** It's not a "may break" caveat; it's a distribution gate.
2. **Plan for the API to change.** If it's load-bearing for your product, weigh whether to accept that risk.
3. **Track promotions.** When an API graduates, your lens can shed its "experimental" label.

## Apply to your app

- Does your lens use any Experimental API? List them with rationale (why you need them, what happens if they change).
- If yes, what's your distribution plan? Are you OK with the experimental gate, or do you need to find a public-API alternative?
- Have you set up a recurring check of the docs to catch when APIs graduate?

## See also

[[permissions-flow]] · [[my-lenses-portal]] · [[../snap-spectacles-ai/SKILL]]
