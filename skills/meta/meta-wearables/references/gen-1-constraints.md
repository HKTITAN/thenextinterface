---
name: meta-wearables-gen-1-constraints
summary: What's reduced on Ray-Ban Meta Gen 1 vs Gen 2 — the older hardware your code still has to work on.
metadata:
  internal: true
---

# Ray-Ban Meta Gen 1 constraints

## Concept

Ray-Ban Meta Gen 1 (the original 2023 model) is still in active use and supported by DAT. It has measurably less hardware than Gen 2, and code that assumes Gen 2's capabilities can crash or quietly fail on Gen 1. If your app targets "Ray-Ban Meta," it almost certainly targets both.

## How Meta provides it

The Wearables Device Access Toolkit documents Ray-Ban Meta Gen 1 and Gen 2 as supported (see <https://wearables.developer.meta.com/docs/getting-started-toolkit/>) but does not currently publish a per-generation capability table. Empirical differences reported by Meta and third-party reviewers:

- **Camera resolution and quality** — Gen 2 has an upgraded camera; Gen 1's HIGH-quality stream caps lower than Gen 2's. The DAT automatic ladder may negotiate Gen 1 streams down to MEDIUM or LOW more aggressively under bandwidth pressure.
- **Battery and thermal headroom** — Gen 1 throttles streaming earlier under load. Long sessions on Gen 1 will hit a thermal cap that Gen 2 reaches later.
- **AI on-device features** — Multimodal Meta AI features rolled out later to Gen 1 than Gen 2; some are still Gen 2-only.
- **Firmware version** — Gen 1 and Gen 2 receive different firmware tracks. Version-dependency checks must include both.

What does **not** differ:

- Both run DAT integrations with the same SDK API surface — your Swift/Kotlin code is identical.
- Both expose the same `StreamConfiguration` parameter set; the runtime simply negotiates lower bands on Gen 1.

## The transferable pattern

When a platform supports two generations of the same hardware, treat the older generation as a *narrower runtime envelope* rather than as a "different device." Code defensively:

- Don't assume a specific resolution arrives — let the automatic ladder pick.
- Detect throttling and degrade gracefully (drop frame rate, drop overlay quality).
- Always test on the older device before claiming Gen 1 support.

Smart-glasses generations age fast; design your app's degradation behaviour as a first-class concern.

## Apply to your app

- Have you tested on a Gen 1 device, or only Gen 2? If only Gen 2, you don't yet know if your app ships on Gen 1.
- What does your app do when the DAT auto-ladder drops resolution to LOW (360×640)? Is the experience still usable?
- Are you guarding any feature behind a Gen 2-only AI capability? Document the fallback.

## See also

[[device-matrix]] · [[version-dependencies]] · [[../meta-wearables-dat/SKILL]]
