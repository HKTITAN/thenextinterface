---
name: meta-wearables-dat-error-handling
summary: Functional Result types — `.fold`, `.onSuccess`, `.onFailure` — and the failure modes worth handling explicitly.
metadata:
  internal: true
---

# Error handling

## Concept

DAT's API surface returns `Result` types — Kotlin `Result<T>` on Android, `Result<T, Error>` patterns on iOS. Errors aren't thrown; they're values. This is unusual for an iOS SDK and surprises Swift developers used to `throws`. The functional style is also what lets the SDK communicate failure causes precisely.

## How Meta provides it

### Android

```kotlin
session.addStream(config).fold(
  onSuccess = { stream -> /* use stream */ },
  onFailure = { error, _ ->
    when (error.code) {
      ErrorCode.PERMISSION_DENIED -> requestPermission()
      ErrorCode.SESSION_STOPPED -> recreateSession()
      else -> log.error(error.description)
    }
  }
)
```

`.fold()` is the canonical handling pattern; `.onSuccess { }` / `.onFailure { }` are the chainable alternatives.

### iOS

iOS uses Swift's `Result` plus async/throws hybrids:

```swift
do {
  let stream = try await session.addStream(configuration: config)
  // use stream
} catch let error as WearablesError {
  switch error.code {
  case .permissionDenied: await requestPermission()
  case .sessionStopped: await recreateSession()
  default: log.error(error.description)
  }
}
```

### Failure modes worth handling explicitly

| Cause | What to do |
|---|---|
| `PERMISSION_DENIED` | Re-request through Meta AI (see [[permissions-model]]). |
| `SESSION_STOPPED` | The session is dead. Create a new one. See [[session-lifecycle]]. |
| `NO_DEVICE_FOUND` | The user hasn't paired a device yet, or the glasses are off. Surface in UI. |
| `BLUETOOTH_DISABLED` | OS-level Bluetooth is off. Prompt user. |
| `REGISTRATION_REQUIRED` | App isn't registered. Re-run [[registration-flow]]. |
| `BANDWIDTH_INSUFFICIENT` | Rare — the ladder usually handles this. May surface during cold start. |

### What not to do

- Don't swallow errors and continue. The SDK won't recover state for you.
- Don't retry indefinitely. `PERMISSION_DENIED` doesn't fix itself; user action is required.
- Don't assume English error descriptions are stable. Match on `error.code`, not on `error.description`.

## The transferable pattern

Modern Bluetooth-wearable SDKs lean toward typed-error returns rather than exceptions because the failure surface is large and category-driven (permissions, connectivity, hardware state, network). Pattern across vendors:

1. **Match on enum, not string.** Stable contract.
2. **Map each enum to a UX response.** "What does the user see when this fails?" — answer once, per error code.
3. **Log the full error in dev; surface the user-relevant subset in production.** Strip stack traces from user-facing copy.

## Apply to your app

- For each documented error code, do you know the user-facing UX? Make the table.
- Are you logging error codes (not just messages) so you can correlate production reports?
- Have you tested at least one error path — kill Bluetooth mid-stream and see what fires?

## See also

[[session-lifecycle]] · [[bandwidth-ladder]] · [[threading-model]]
