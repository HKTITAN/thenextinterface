---
name: meta-wearables-dat-registration-flow
summary: One-time registration with the Meta AI app — the deep-link round-trip your app does once, before it can ever see a device.
metadata:
  internal: true
---

# Registration flow

## Concept

Before your app can see any glasses, it has to **register** with the Meta AI app. This is a one-time per-user, per-app handshake mediated through a deep link: your app calls `startRegistration`, the Meta AI app opens, the user approves, the Meta AI app deep-links back to your app. If any link in that chain breaks, registration silently fails and the device list is permanently empty.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/dat/permissions-requests/> and the integration docs:

### iOS

```swift
try Wearables.configure()
try Wearables.shared.startRegistration()

// In your URL handler (SceneDelegate / App):
try Wearables.shared.handleUrl(url)

// Observe state:
let cancellable = wearables.registrationStateStream()
  .sink { state in /* registered / pending / failed */ }
```

### Android

```kotlin
Wearables.initialize(context)

fun requestRegistration(activity: Activity) {
  Wearables.startRegistration(activity)
}

lifecycleScope.launch {
  Wearables.registrationState.collect { state ->
    when (state) { /* ... */ }
  }
}
```

### What's actually happening

1. `startRegistration` opens the Meta AI app with parameters identifying your app (`AppID`, `ClientToken`).
2. The user sees a permission UI inside Meta AI — "Allow [YourApp] to access your glasses?"
3. On approval, Meta AI deep-links back to your app via your registered URL scheme (`AppLinkURLScheme` on iOS, `intent-filter` on Android).
4. Your app calls `handleUrl(url)` (iOS) or the Android equivalent to complete the round-trip.
5. The registration state stream emits `registered`.

### Developer Mode caveat

Per the permissions docs:

> "When developer mode is activated, registration is always allowed. However, only one 3rd party app can remain registered at a time in Developer Mode."

So during dev, every time a teammate tests on the same phone, the previously-registered app is bumped out. Track which build is currently registered if you're sharing a phone.

### Unregistration

Users unregister through the Meta AI app at any time. Your app should not assume registration persists — re-check on resume.

## The transferable pattern

Wearable / accessory SDKs that pair via a vendor's companion app generally use a three-leg deep-link flow:

1. Your app → vendor app (with credentials).
2. Vendor app shows user-facing approval UI.
3. Vendor app → your app (with result).

The pattern fails most often at link configuration — wrong URL scheme, wrong intent-filter, missing handler in the app's URL processing. When a registration-style integration silently fails, audit the deep-link plumbing before audit the SDK code.

## Apply to your app

- Have you tested the full deep-link round-trip *from a cold start*? Sometimes warm-app round-trips work where cold-start ones fail.
- Does your app handle the case where the Meta AI app is not installed? Show the user a helpful error, don't crash.
- Does your post-registration code wait for the state stream to emit `registered`, or does it assume registration completed immediately after `startRegistration` returned? The latter is a race condition.

## See also

[[ios-swift-setup]] · [[android-kotlin-setup]] · [[permissions-model]] · [[session-lifecycle]]
