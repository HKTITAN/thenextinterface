---
name: meta-wearables-dat-app-store-blockers
summary: Why a DAT-using iOS app can't currently hit the App Store — the MFi and privacy-manifest reasons, and the 2026 unblock.
metadata:
  internal: true
---

# App Store blockers

## Concept

Plenty of DAT apps build and run; **zero of them ship to the iOS App Store as of 2026-05.** The block isn't Meta's policy — it's Apple's. DAT integrates Bluetooth external accessories, which puts the app into Apple's MFi program, and Apple's privacy-manifest rules add another gate. Both are surmountable, but not yet for DAT publishers.

## How Meta provides it

From the iOS integration doc (<https://wearables.developer.meta.com/docs/develop/dat/build-integration-ios/>) and Meta's developer FAQ:

> "Publishing to the App Store is not currently supported."

And:

> "Meta expects to release the ability to publish to the broader community in 2026."

The two specific Apple-side issues:

1. **MFi program** — apps that communicate with external Bluetooth accessories (declared via `UISupportedExternalAccessoryProtocols`) generally need to be enrolled in Apple's MFi program for the relevant accessory category. MFi is invite-based and partner-mediated, not self-serve.
2. **Privacy Manifests** — Apple's `PrivacyInfo.xcprivacy` requirements for SDKs require third-party SDKs to declare data collection and reasons for API usage. DAT (and Meta's transitive dependencies) need a manifest acceptable to App Store Connect.

Both are tractable. The timing is gated on:

- Meta packaging DAT for MFi distribution (or Apple offering a path that doesn't require it).
- Meta publishing privacy manifests acceptable to App Store Connect.

Until then, **production distribution is via release channels** (up to 100 testers — see [[release-channels]]).

### Android side

Play Store distribution for DAT-using Android apps has fewer regulatory blockers in principle (no MFi equivalent) but is also gated by Meta's broader 2026 distribution rollout. The release-channel model applies to Android too.

## The transferable pattern

Wearable SDKs that bridge Bluetooth accessories on iOS generally hit the MFi gate. This is **not unique to Meta**:

- Older Snap Spectacles (the Bluetooth-tethered ones) faced a similar pattern.
- Many third-party fitness-wearable SDKs lived in TestFlight for years before broad distribution.
- Brilliant Frame uses standard BLE (no MFi gate) — same accessory category, different regulatory path.

When your wearable SDK requires MFi, plan distribution timeline around the partner program's pace, not your engineering's.

## Apply to your app

- What's your distribution plan for production? Release channels today, App Store later?
- Are you tracking Meta's 2026 distribution announcements? They'll move; verify before claiming a launch window.
- For Android, are you ready to publish via Play Store once Meta opens it, or do you also need internal-only distribution?

## See also

[[release-channels]] · [[../meta-wearables/references/distribution-2026]] · [[../meta-wearables/references/dev-preview-status]]
