---
name: meta-wearables-build-paths
summary: Web Apps vs Device Access Toolkit — the decision tree, with the "which path can build what" comparison.
metadata:
  internal: true
---

# Build paths

## Concept

Meta exposes two developer paths into wearables. Each is a different *category* of app, not just a different SDK. Choosing the wrong one early forces a complete rewrite later.

## How Meta provides it

**Web Apps** (Meta Ray-Ban Display only):

- The app is an HTML/CSS/JavaScript page served from your HTTPS URL. The glasses runtime loads it and renders it on the in-lens display.
- The page runs *on the glasses*. There is no companion mobile app required for your build — the user pairs MRBD with their Meta AI app once, then loads your URL through the developer-mode UI.
- Surface: 600×600 px viewport, dark backgrounds for the additive waveguide, focus-driven navigation via Neural Band and Cap Touch mapping to arrow keys.
- Docs: <https://wearables.developer.meta.com/docs/develop/webapps>.

**Device Access Toolkit (DAT)** (Ray-Ban Meta and Oakley families; MRBD camera-receive only):

- You ship a *mobile app* on iOS or Android. The glasses are a sensor + audio surface for that mobile app. Your app pairs with the glasses through the Meta AI app and accesses camera, mic, and motion sensors.
- iOS uses Swift Package Manager (`github.com/facebook/meta-wearables-dat-ios`); Android uses Gradle (`com.meta.wearable:mwdat-core:0.7.0` via GitHub Packages).
- Surface: streaming video at HIGH/MEDIUM/LOW (720×1280, 504×896, 360×640 px) at 2/7/15/24/30 fps, with automatic quality adaptation under bandwidth pressure.
- App Store publishing is not yet supported — distribution is via release channels of up to 100 testers (as of 2026-05).
- Docs: <https://wearables.developer.meta.com/docs/develop/dat>.

## The transferable pattern

Smart-glasses platforms generally offer two kinds of build path:

1. **Glasses-as-runtime** — your code runs on the glasses themselves. Most expressive, most constrained surface. Meta's Web Apps. Snap's Lens Studio lenses.
2. **Glasses-as-peripheral** — your code runs on a host (phone or PC); the glasses contribute sensors and output. Most flexible, lowest latency to the dev's existing app. Meta's DAT. Xreal's NRSDK over DP.

Match the path to your app's centre of gravity. If the app is a new on-glass experience (a HUD, a lens, an overlay), use glasses-as-runtime. If the app is an existing mobile app that wants glasses sensors, use glasses-as-peripheral.

## Apply to your app

- Where does your app's code actually run today — on a phone, in a browser, in Unity, in Lens Studio?
- Is your feature a *new* glasses-first experience, or an extension to an existing mobile app?
- If both — and the user is asking for both — pick the higher-leverage path first and stub the other.

## See also

[[device-matrix]] · [[display-vs-no-display]] · [[version-dependencies]] · [[../meta-display-webapps/SKILL]] · [[../meta-wearables-dat/SKILL]]
