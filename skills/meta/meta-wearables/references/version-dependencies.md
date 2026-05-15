---
name: meta-wearables-version-dependencies
summary: The exact Meta AI app, glasses firmware, and host OS versions each path requires — and where the breaks happen.
metadata:
  internal: true
---

# Version dependencies

## Concept

Both build paths require minimum versions of three independent things: the Meta AI mobile app, the glasses firmware, and the host OS. A mismatch shows up not as "your code is wrong" but as "pairing silently fails" or "the device doesn't appear in the device list."

## How Meta provides it

Per the docs (verify each before shipping; these versions ratchet up):

### Web Apps (Meta Ray-Ban Display)

Source: <https://wearables.developer.meta.com/docs/develop/webapps/setup/>

- **MRBD glasses firmware:** v125 or later.
- **Meta AI app:** v272 or later.
- **Host OS:** iOS or Android (same OS requirements as the Meta AI app itself — iOS 15.2+ / Android 10+ per the DAT toolkit setup page).
- **Developer Mode** enabled in the Meta AI app: Settings → App Info → tap version 5 times → Enable.

### Device Access Toolkit (Ray-Ban Meta, Oakley, MRBD camera-receive)

Source: <https://wearables.developer.meta.com/docs/getting-started-toolkit/>

- **Glasses firmware:** v20+ for Ray-Ban Meta; v21+ for MRBD. (Different track from Web Apps' v125 — Web Apps' v125 number is the MRBD-specific firmware track.)
- **Meta AI app:** v254+ for DAT (lower than Web Apps' v272+ requirement because DAT shipped earlier).
- **Host OS:** iOS 15.2+ for iOS DAT (requires Xcode 14.0+ to build); Android 10+ for Android DAT (requires Android Studio Flamingo or newer).
- **iOS DAT SDK:** distributed via Swift Package Manager — `https://github.com/facebook/meta-wearables-dat-ios`.
- **Android DAT SDK:** distributed via Gradle through GitHub Packages — group `com.meta.wearable`, current artifact version `0.7.0`. Requires a GitHub personal access token with `read:packages` scope set via `GITHUB_TOKEN` or `local.properties`.

### How a user verifies versions

Glasses firmware (from the user's phone):

```
Meta AI app → Devices → <device> → settings gear → General → About → Release Version
```

Meta AI app version:

```
Meta AI app → Settings → App Info → version number
```

## The transferable pattern

Smart-glasses platforms have **three-layer version stacks**: device firmware, companion-app version, and host OS. The most common pairing failures come from the middle layer (the companion app) being too old, not the SDK or the firmware. When a developer reports "the glasses don't show up in my device list," the diagnostic order is:

1. Companion app version (most common cause).
2. Glasses firmware version.
3. Developer Mode enablement.
4. Host OS version.
5. SDK version.

## Apply to your app

- Have you documented the minimum versions your app supports — for each of glasses firmware, companion app, host OS, SDK?
- Does your install / onboarding flow check these and explain mismatches to the user, or does it fail silently?
- When you ship, do you ratchet your minimum companion-app version to current, or do you support an older one for compatibility?

## See also

[[dev-preview-status]] · [[build-paths]] · [[../meta-wearables-dat/SKILL]] · [[../meta-display-webapps/SKILL]]
