---
name: meta-wearables-dat-permissions-model
summary: DAT permissions — camera + mic at the app level, "allow once" vs "always", multi-device unification.
metadata:
  internal: true
---

# Permissions model

## Concept

DAT permissions are a layer above OS permissions. After registration, your app *separately* requests camera, microphone, etc., and the Meta AI app shows the user a prompt — distinct from the OS-level camera prompt. Two prompts, two grant states. The model is unusual enough that developers regularly miss the second one.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/dat/permissions-requests/>:

### Permission types

The full enum lives in the SDK reference (`com_meta_wearable_dat_core_types_permission` for Android; `mwdatcore_permission` for iOS). The two most common values:

- `Permission.CAMERA` — camera + photo capture streams.
- `Permission.MICROPHONE` — mic capture stream.

### Request flow (iOS)

```swift
let status = try await wearables.checkPermissionStatus(.camera)
if status != .granted {
  let result = try await wearables.requestPermission(.camera)
  // result is .granted / .denied / etc.
}
```

### Request flow (Android)

Uses an `ActivityResult` contract:

```kotlin
private val launcher = registerForActivityResult(
  Wearables.RequestPermissionContract()
) { result -> /* PermissionStatus */ }

suspend fun ask(permission: Permission): PermissionStatus =
  permissionMutex.withLock {
    suspendCancellableCoroutine { cont ->
      permissionContinuation = cont
      launcher.launch(permission)
    }
  }
```

A mutex is recommended — sequential prompts only.

### Grant options

The Meta AI app shows the user two grant options:

- **Allow once** — temporary; will be re-requested next session.
- **Allow always** — persistent until the user revokes.

### Multi-device behaviour

> "Permission granted on any linked device allows your app to use that feature."

If the user has two pairs of glasses linked, granting camera on one grants it on both for your app.

### Failure modes

- Unregistered app → permission requests fail.
- Permission denied → device appears in stream but features that require the permission silently produce no data.
- Pending OS-level permission (Bluetooth, camera) → can mask the DAT-level prompt.

## The transferable pattern

When a vendor SDK adds a permission layer above OS permissions, three things follow:

1. **Two-level grants.** Your code must check both.
2. **Different prompt UI.** Users may not realise the vendor-level prompt is for them; surface explanation in your own onboarding.
3. **Revocation can happen at either level.** Plan for both.

Designing your onboarding around this dual-layer reality matters more than the API surface itself.

## Apply to your app

- Where in your onboarding do you explain that the user is about to see two prompts (OS + Meta AI)? Most users will be confused; pre-empt it.
- Have you covered the "user grants camera once and you re-request next session" flow? It feels broken to the user if not warned.
- If a user has multiple glasses, does your UX reflect that the permission is app-wide, not device-wide?

## See also

[[registration-flow]] · [[session-lifecycle]] · [[ios-swift-setup]] · [[android-kotlin-setup]]
