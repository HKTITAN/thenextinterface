---
name: snap-spectacles-build-spectacles-vs-specs
summary: Spectacles 5th gen (dev kit, available now) vs Specs (consumer, 2026) — what's the same, what's not, what to design around.
metadata:
  internal: true
---

# Spectacles (dev kit) vs Specs (consumer 2026)

## Concept

Snap currently ships **Spectacles** as a developer-kit hardware platform — Snap OS, Lens Studio, the full developer story. Consumer-class **Specs** are slated for 2026 and will share the Lens Studio toolchain. The frameworks documented on the Snap dev site are forward-compatible, but a few practical things differ.

## How Snap provides it

Per Snap's marketing and the developer hub:

- **Spectacles (5th gen, 2024-2025):** Standalone AR glasses, dev-kit only. Snap OS. Hand-tracking, world-tracking, voice, BLE, fetch. Runs Lens Studio lenses directly. Available to developers via the Spectacles programme.
- **Specs (consumer, planned 2026):** "Everything built with Lens Studio will be compatible with Specs, coming in 2026" — per Snap AR blog. Consumer pricing and distribution.

### What's stable across both

- Lens Studio is the editor.
- TypeScript scripting model.
- Spectacles Interaction Kit, UI Kit, Sync Kit, Mobile Kit, Navigation Kit, Auth Kit — all forward-compatible per Snap's stated plan.
- Asset Library packages targeted at "Spectacles" are intended to run on Specs as well.

### What may differ (verify when Specs ships)

- **Form factor and ergonomics.** Consumer Specs likely lighter, with longer battery; design constraints (FOV, weight, IPD) may shift.
- **Tracking quality.** Consumer hardware may have different sensors than dev-kit.
- **App-store / distribution model.** Specs will likely have a consumer-facing lens-discovery story stronger than the dev-kit's My Lenses portal.
- **Permissions UX.** Consumer-facing flows may add friction the dev-kit doesn't have.

### Implications for code written today

Per Snap's compatibility commitment, code that targets current Spectacles should run on Specs. But **don't bake hardware-specific assumptions into your code**:

- Don't hard-code FOV degrees.
- Don't assume specific camera resolutions.
- Don't depend on a sensor that may be absent on consumer hardware.
- Treat capability detection (`global.deviceInfoSystem.getCapability(...)`) as the canonical API.

## The transferable pattern

When a vendor ships a dev kit before a consumer SKU, two rules apply:

1. **Build to the SDK contract, not to the hardware.** Capability flags, not version checks.
2. **Plan for distribution to change.** Consumer launches reshape the publishing path.

This applies on Meta (DAT today, broader 2026 distribution), Apple (visionOS dev-kit phase to consumer launch), and Snap itself.

## Apply to your app

- Are you hard-coding any hardware-specific value (FOV, camera resolution, sensor presence)? Replace with a capability check.
- Is your distribution plan dependent on the dev-kit's My Lenses portal, or does it survive a consumer launch?
- Is your lens design useful on a consumer-grade comfort budget — fewer minutes per wear?

## See also

[[snap-os]] · [[lens-studio-5]] · [[my-lenses-portal]] · [[../snap-spectacles-design/SKILL]]
