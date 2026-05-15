---
name: snap-spectacles-build-permissions-flow
summary: Lens permissions — what your lens has to declare, what the user sees, and the Experimental APIs gate.
metadata:
  internal: true
---

# Permissions flow

## Concept

Spectacles lenses run sandboxed. To use camera, mic, location, internet, BLE, or other sensitive surfaces, your lens has to declare the permission, and the user has to approve it on first run. Some surfaces are gated further behind an Experimental APIs flag. Knowing what triggers a permission prompt helps you design onboarding that doesn't feel hostile.

## How Snap provides it

### Where permissions live

- Lens Studio surfaces a permissions panel in the project settings.
- You declare which permissions your lens uses — camera, microphone, location, internet, BLE, etc.
- At runtime, on first launch of your lens on a user's Spectacles, Snap OS prompts the user to approve.

### What the user sees

- A native Snap OS prompt: "This lens wants to use [camera / mic / etc.]. Allow?"
- Granular per-permission grants.
- Permissions persist until the user revokes.

### Permission types (verify each against latest docs)

- **Camera** — for camera-feed access (see [[../snap-spectacles-ai/SKILL]] for ML on camera).
- **Microphone** — for audio capture (ASR, voice features).
- **Location** — for GPS / navigation use cases.
- **Internet / Fetch** — for HTTP requests.
- **Bluetooth** — for BLE peripherals (see [[../snap-spectacles-mobile-kit/SKILL]]).
- **Connected Lenses (multiplayer)** — for Sync Kit sessions.

### Experimental APIs gate

Some APIs are marked **Experimental** by Snap. Using them requires:

1. Enabling the Experimental APIs flag in your project settings.
2. The lens is marked as "experimental" in My Lenses.
3. Some distribution channels may be restricted.

Experimental APIs include newer / less-stable surfaces — verify each in the docs before adopting in a lens you plan to ship publicly.

### Denied-permission behaviour

If the user denies a permission:

- Your lens still loads, but the corresponding API returns empty / null.
- Design for this gracefully — don't crash, show a friendly message, allow the user to re-grant in settings.

### Re-requesting

Snap OS doesn't let your lens repeatedly prompt for denied permissions. The user has to grant through device settings if they change their mind.

## The transferable pattern

Permissions on wearables come in three flavours:

1. **OS-level prompts** — sandboxed lenses ask the OS for surfaces (Snap OS, Apple visionOS, AOS).
2. **Vendor-level prompts** — the vendor mediates above OS perms (Meta's DAT with its own permission layer; see [[../../meta/meta-wearables-dat/references/permissions-model]]).
3. **App-level prompts** — your lens explains *why* before triggering the system prompt; primes the user.

The third level is the one you control — pre-priming the user with "we'll ask for camera next; here's why" makes grants more likely.

## Apply to your app

- Which permissions does your lens need? List them in your README so contributors aren't surprised.
- Does your lens explain *why* a permission is needed *before* the system prompt fires?
- What happens if the user denies camera permission? Graceful fallback, or crash?
- Are you using any Experimental APIs? If yes, what's the timeline for them to graduate to public?

## See also

[[deploy-to-device]] · [[release-channels]] · [[../../meta/meta-wearables-dat/references/permissions-model]]
