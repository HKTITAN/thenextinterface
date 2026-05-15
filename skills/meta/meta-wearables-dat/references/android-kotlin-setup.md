---
name: meta-wearables-dat-android-kotlin-setup
summary: Wiring DAT into an Android app — Gradle through GitHub Packages, manifest entries, and the GITHUB_TOKEN requirement.
metadata:
  internal: true
---

# Android / Kotlin setup

## Concept

Android DAT is delivered as Maven artifacts through GitHub Packages, which is unusual enough that it surprises every first integrator. You need a GitHub personal access token with `read:packages` scope just to download the SDK. After that, the manifest carries metadata that mirrors iOS's Info.plist plumbing.

## How Meta provides it

Per <https://wearables.developer.meta.com/docs/develop/dat/build-integration-android/>:

### Gradle artifacts

- Group: `com.meta.wearable`
- Core artifact: `mwdat-core`
- Camera artifact: `mwdat-camera`
- Mock device artifact: `mwdat-mockdevice`
- Current version: `0.7.0` (verify before integrating)

### Repository configuration

`settings.gradle.kts` (or your repository block):

```kotlin
maven {
  url = uri("https://maven.pkg.github.com/facebook/meta-wearables-dat-android")
  credentials {
    username = providers.gradleProperty("gpr.user").orNull
      ?: System.getenv("GITHUB_USERNAME")
    password = providers.gradleProperty("gpr.key").orNull
      ?: System.getenv("GITHUB_TOKEN")
  }
}
```

The `GITHUB_TOKEN` needs only `read:packages` scope — it does not need repo access.

For CI, set `GITHUB_USERNAME` and `GITHUB_TOKEN` as build secrets.

### AndroidManifest

Permissions:

```xml
<uses-permission android:name="android.permission.BLUETOOTH" />
<uses-permission android:name="android.permission.BLUETOOTH_CONNECT" />
<uses-permission android:name="android.permission.INTERNET" />
<uses-permission android:name="android.permission.CAMERA" />
```

Metadata under `<application>`:

```xml
<meta-data
  android:name="com.meta.wearable.mwdat.APPLICATION_ID"
  android:value="@string/mwdat_application_id" />
<meta-data
  android:name="com.meta.wearable.mwdat.CLIENT_TOKEN"
  android:value="@string/mwdat_client_token" />
<meta-data
  android:name="com.meta.wearable.mwdat.DAM_ENABLED"
  android:value="true" />
```

Intent filter for the Meta AI callback (replace `your.scheme`):

```xml
<intent-filter>
  <action android:name="android.intent.action.VIEW" />
  <category android:name="android.intent.category.DEFAULT" />
  <category android:name="android.intent.category.BROWSABLE" />
  <data android:scheme="your.scheme" />
</intent-filter>
```

### Minimum versions

- Android Studio Flamingo or newer.
- minSdk 29 (Android 10) per the toolkit getting-started docs.

### Common failure modes

- `GITHUB_TOKEN` missing → Gradle resolution fails on the SDK package.
- `DAM_ENABLED` missing → registration succeeds but permission requests fail silently.
- BLUETOOTH_CONNECT missing on API 31+ → device discovery fails.

## The transferable pattern

When an Android SDK is distributed through GitHub Packages (rather than Maven Central or JitPack), three things follow:

1. **Auth is required to download**, not just to publish.
2. **CI must inject credentials**, usually as secrets.
3. **First-integrator friction is high** — document the auth step prominently in your own README.

This pattern also appears with private vendor SDKs that haven't yet been published more broadly. Don't be surprised if you see it again.

## Apply to your app

- Where is `GITHUB_TOKEN` stored for your local dev — `local.properties`, an env var, or a `gradle.properties` under `~/.gradle`?
- Have you confirmed CI can resolve the package? Run a clean build in CI before assuming the next push works.
- Have you guarded `MWDAT.APPLICATION_ID` and `MWDAT.CLIENT_TOKEN` so they aren't committed in plaintext?

## See also

[[ios-swift-setup]] · [[registration-flow]] · [[permissions-model]]
