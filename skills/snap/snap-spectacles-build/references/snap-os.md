---
name: snap-spectacles-build-snap-os
summary: Snap OS — the operating system on Spectacles, its version cadence, and what to check when a lens fails to deploy.
metadata:
  internal: true
---

# Snap OS

## Concept

Snap OS is the operating system running on Spectacles. Lenses are sandboxed apps inside it. Your code talks to Snap OS through Lens Studio's scripting APIs, but you almost never need to think about Snap OS directly — *except* when a feature requires a specific version, in which case you'll spend hours debugging "the API exists in Lens Studio but doesn't work on device."

## How Snap provides it

- **Version naming:** Snap OS v5.x.x — see the Sync Kit getting-started doc (<https://developers.snap.com/spectacles/spectacles-frameworks/spectacles-sync-kit/getting-started>) for an explicit minimum example (Snap OS 5.59+).
- **Updates:** Spectacles auto-update when paired with Lens Studio (or via the Spectacles mobile app — verify per device).
- **Version check:** Lens Studio surfaces a warning at deploy time if your Snap OS is below the project's minimum. The warning is the source of truth — heed it.

### Snap OS version dependencies

Each framework's getting-started page pins a minimum Snap OS:

- Sync Kit: 5.59+ (as of 2026-05).
- Other frameworks: check individual docs.

### How to read a "feature works in Lens Studio but not on device" report

The diagnostic order:

1. **Snap OS version on the device** — out of date?
2. **Experimental API flag** — using one without enabling experimental? See [[release-channels]].
3. **Permissions** — denied at runtime? See [[permissions-flow]].
4. **TypeScript compile** — partial compile may have left stale stubs.
5. **Asset Library packages** — old framework versions can lag Snap OS.

### Update cadence

- Snap pushes Snap OS updates frequently during the dev-kit period.
- Some breaking changes happen at minor-version boundaries — read the release notes.
- "Beta" Snap OS versions are sometimes available; opt in only if you need a pre-release feature.

## The transferable pattern

Wearable platforms with vendor-owned OS updates exhibit two patterns:

1. **The OS is invisible until it isn't.** You never think about Snap OS until a deploy fails.
2. **Editor + OS + framework versions are linked.** Updating one without the others creates subtle bugs.

This applies on Apple (visionOS releases gated to Xcode versions), Meta (firmware gated to Meta AI app versions; see [[../../meta/meta-wearables/references/version-dependencies]]), and any wearable with vendor-mediated OS updates.

## Apply to your app

- What Snap OS version is on your test Spectacles right now? Check before debugging anything unfamiliar.
- Does your README declare a minimum Snap OS version that contributors need?
- When you get a "doesn't work on device" report, do you ask the version first or last? Make it first.

## See also

[[lens-studio-5]] · [[deploy-to-device]] · [[release-channels]]
