---
name: meta-wearables-dev-preview-status
summary: What's in dev preview, what's GA, and what's still gated — the state of Meta wearables development as of 2026-05.
metadata:
  internal: true
---

# Dev preview status

## Concept

Meta's wearables developer platform is partly in public preview, partly in private preview, and partly not yet open. Knowing which is which dictates whether you can ship next week or wait until 2026.

## How Meta provides it

As of 2026-05 (verify before acting; this is the layer that drifts fastest):

- **Device Access Toolkit — public developer preview.** Available to any developer who signs up at <https://wearables.developer.meta.com>. iOS via SPM (`github.com/facebook/meta-wearables-dat-ios`); Android via Gradle through GitHub Packages (`com.meta.wearable:mwdat-core`, current version 0.7.0). **App Store publishing not yet supported** — distribution is via release channels of up to 100 testers.
- **Web Apps for Meta Ray-Ban Display — developer preview.** Requires MRBD hardware, Meta AI app v272+, glasses software v125+, and Developer Mode enabled in the Meta AI app. URLs must be HTTPS. Share to testers via the Share link in App Settings.
- **DAT for MRBD — limited.** "Receiving camera imagery, not displaying anything on the HUD" per the launch coverage and Meta's own statements. The HUD is Web Apps territory today.
- **Oakley Meta Vanguard support in DAT — coming.** Listed in announcements but verify at <https://wearables.developer.meta.com/wearables/faq/>.
- **Broader public distribution** — Meta has stated 2026 as the target for opening publishing to "the broader community"; specifics vary by path.

References:

- "Meta's New SDK Lets Developers Build Apps For Its Smart Glasses" — RoadtoVR / UploadVR coverage.
- Wearables FAQ — <https://developers.meta.com/wearables/faq/>.
- Web Apps setup — <https://wearables.developer.meta.com/docs/develop/webapps/setup/>.

## The transferable pattern

Smart-glasses platforms are in a perpetual "preview" state. Three rules of thumb when reading a vendor's distribution docs:

1. **Stamp every status fact with a date** — "as of 2026-05" — because the doc may not.
2. **Separate "available to dev" from "shippable to public."** They are almost never the same thing.
3. **Watch the tester cap.** A 100-tester limit is fine for a beta but lethal for a product launch. Plan distribution paths off the *eventual* GA model, not today's preview cap.

## Apply to your app

- Is your build path GA or preview today? If preview, what's the announced GA date?
- Does your distribution plan fit within today's preview caps? If not, what date are you waiting on?
- Have you stamped this date in your build notes so you can re-verify when Meta moves the goalposts?

## See also

[[distribution-2026]] · [[version-dependencies]] · [[build-paths]]
